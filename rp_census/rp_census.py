#!/usr/bin/env python3
"""rp_census.py - deterministic census of reference-point checks in git repos.

Scans EVERY blob reachable in a repo (all remote-ref tips + all history), including
content inside .gz / .zip / .docx / .xlsx and text extracted from .pdf, against the
user's reference points (P1-P3, I1-I3, S1-S3, D1-D4; no additions, no exclusions).

Two detectors per key:
  A = lexical (words / notation naming the property)
  B = structural (column names, numeric signatures, PASS/FAIL/count patterns)
Overlap A∩B is reported per key (Chapman estimate is printed for reference only:
A and B are both lexical, so they are NOT independent; an independent capture
comes from a separate blind agent run).

Nothing in the repo is executed or modified; content is read via git cat-file.

usage: rp_census.py <repo_dir> <repo_name> <out_dir> <scratch_extract_dir>
(phase 1 extracts every unit to text in scratch; phase 2 matches with ripgrep)
outputs (in out_dir):
  <name>_blobs.tsv      one row per blob: blob, size, ext, at_tip, n_paths, intro_commit, intro_date, first_path, refs(<=5)
  <name>_units.tsv      one row per scanned unit (blob or archive member): blob, member, ext, class, status, n_lines
  <name>_hits.tsv.gz    first 20 matching lines per (unit, key, detector), with excerpt
  <name>_hitcounts.tsv  number of matching lines per (unit, key, detector)
  <name>_summary.tsv    per key x detector x class: unique blobs
"""
import gzip, io, os, re, subprocess, sys, tempfile, zipfile, collections
from multiprocessing import Pool

KEYS = {
 # ---------- user's 3 core reference points ----------
 'P1_welldef_totality': (
   r"well.?defin|totality|functional(ity| dependenc| check)|u1\s*=\s*u2|f\(u1\)|same input|phi\^?-1|Φ⁻¹|Φ\^-1|inverse.{0,20}(identity|\bid\b)|decode\(encode|unrank\(rank|is a function",
   r"\binjective\b|n_contra|contra_classes|\bconflicts?\b\s*[=:]\s*\d|\bmax_class\b|is_function|\bcollisions?\s*[=:]\s*\d"),
 'P2_sat_refutation': (
   r"non-?empty|\bnot empty\b|tautolog|contradict|\bunsat|\bsat\b|refut|proper subset|⊊|subsetneq|omega_def|Ω_def",
   r"17,?960,?084,?863|omega_size|\|omega\|\s*[=:]|\|Ω\|\s*[=:]|n_feasible|feasible\s*[=:]\s*\d|empty\s*[=:]\s*(true|false)|\bs\s*=\s*(sat|unsat)"),
 'P3_reparam_invariance': (
   r"reparametri|\bslack|change of (variables|representation)|representation.{0,25}invarian|gap (vector|coordinates)",
   r"5,?245,?786|c\(42,\s*6\)|887,?503,?681|1,?232,?644|31\^6|36\^6|\(31/36\)|0\.4077|2,?324,?784.{0,60}(=|==).{0,20}2,?324,?784"),
 # ---------- Identity ----------
 'I1_zero_residual': (
   r"residual|lhs\s*-\s*rhs|lhs\s*==?\s*rhs|telescop|vandermonde|m[oö]bius|mu\s*\*\s*zeta|μ\s*\*\s*ζ|hamming|sum.{0,6}s_?i\s*=|Σ\s*s",
   r"(diff|delta|residual|err(or)?|mismatch(es)?|hamming)\w*\s*[=:]\s*0(\.0+)?\b|max_abs\w*\s*[=:]\s*0\b|ratio\s*[=:]\s*1(\.0+)?\b"),
 'I2_forall_vs_counterexample': (
   r"counter-?example|\bfor all\b|∀|\bforall\b|universal(ly)? (quantif|hold|true)|holds? for every",
   r"(violations?|counterexamples?|mismatch(es)?|failures?|\bfails?)\s*[=:]\s*\d+|\b\d+\s+(pass|fail)(ed)?\b|\b(pass|fail)\b"),
 'I3_scope_omega_vs_O': (
   r"exhaustiv|on all of|over all of|full enumeration|entire (space|domain)|in-?sample|out-?of-?sample|observed only|only on (the )?(observed|data)|universal vs|deductive|observational",
   r"\[enum\]|\[proof\]|\[emp\]|16,?273,?488|2,?324,?784|16,?211,?398|10,?898,?616"),
 # ---------- Structure ----------
 'S1_trivial_vs_free_extremes': (
   r"lagrange|orbit.?stabili|myhill|nerode|ehrhart|boolean lattice|trivial group|symmetric group|automorphism|\bscc\b|strongly connected|complete graph|memoryless|degenerate face|hypercube|\bsimplex|\bagl\(|1/d!",
   r"\|g\|\s*[=:]|\|h\|\s*[=:]|\borbits?\s*[=:]\s*\d|stabili[sz]er\s*[=:]|n_states|\|q\|\s*[=:]|n_classes|num_scc|scc_count|n_scc|\bvol(ume)?\s*[=:]\s*[\d.]"),
 'S2_minimality_irreducibility': (
   r"redundan|irreducib|leave.?one.?out|drop(ping)? (each|one|the) constraint|remov(e|ing) (each|one|the) constraint|minimal (set|order|memory)|memory order|markov.?m|order m.?-.?1|implied constraint",
   r"removed?_constraint|without_c\d|drop_c\d|omega_minus|k_star|\bk\*\s*[=:]\s*\d|\border\s*[=:]\s*\d.{0,40}conflict|maxlag"),
 'S3_block_regime_boundaries': (
   r"within.?block|per.?block|cross(ing)?.?block|across.?block|per.?regime|within.?regime|cross.?regime|block boundar|regime boundar",
   r"\bblock_id\b|\bblocks?\s*[=:]\s*\d|\bn_blocks\b|regime\s*[=:]\s*s\d+|\bs(1[01]|[1-9])\b\s*[:=|,]\s*\d"),
 # ---------- Data ----------
 'D1_inclusion_coverage': (
   r"coverage|unobserved|not observed|never observed|outside (the )?(space|omega|Ω|delta|Δ|domain)|o\s*\\\s*omega|subset of (omega|Ω)|⊆|\bvalidity\b",
   r"\|im\s*\(?o\)?\||n_observed|observed\s*[=:]\s*\d|unobserved\s*[=:]\s*\d|coverage\s*[=:]\s*[\d.]+|outside\s*[=:]\s*\d|not_in_omega"),
 'D2_exact_counts': (
   r"\btransitions?\b|multiplicit|duplicat|\bdistinct\b|unique (rows|records|x|states)|row count|record count",
   r"\b1,?749\b|\b1,?748\b|\b4,?558\b|n_records|n_transitions|\bn_dom\b|n_unique|n_distinct|len\(t\)"),
 'D3_observed_vs_axiomatic_bounds': (
   r"observed (range|bounds?|min|max)|attained|axiomatic bound|law range|conv\(o\)|convex hull|theoretical (min|max|bound)",
   r"\bmin\w*\s*[=:]\s*\d|\bmax\w*\s*[=:]\s*\d|\bbounds?\s*[=:]|\brange\s*[=:]\s*[\[(]"),
 'D4_lossless_roundtrip': (
   r"lossless|round.?trip|equals_sorted_input|raw.{0,30}(match|identical|equal)|byte.?identical|bit.?identical|re-?encod|history leak",
   r"\b[0-9a-f]{64}\b|rows_in|rows_out|n_rows\s*[=:]\s*\d|\b(equal|identical|match)(es)?\s*[=:]\s*true"),
}

OUTPUT_EXT = {'txt', 'out', 'log', 'tsv', 'csv', 'json', 'jsonl', 'sha256', 'sig', 'dot', 'cnf', 'drat'}
CODE_EXT = {'py', 'sh', 'c', 'r', 'js', 'ipynb'}
PROSE_EXT = {'md', 'pdf', 'docx', 'html', 'tex', 'patch'}
MAXLINE = 4000   # lines longer than this are scanned in 4000-char windows


def ext_of(name):
    b = name.rsplit('/', 1)[-1].strip('"').lower()
    return b.rsplit('.', 1)[-1] if '.' in b else ''


def cls_of(ext):
    if ext in OUTPUT_EXT: return 'output'
    if ext in CODE_EXT: return 'code'
    if ext in PROSE_EXT: return 'prose'
    return 'other'


def to_text(data):
    if b'\x00' in data[:8192]:
        return None
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return data.decode('latin-1')


def xml_text(data):
    t = data.decode('utf-8', 'replace')
    t = re.sub(r'</w:p>|</row>|</si>|<br/>', '\n', t)
    return re.sub(r'<[^>]+>', ' ', t)


def expand(name, data, depth=0):
    """yield (member, ext, status, text) units for a blob; nothing is executed."""
    e = ext_of(name)
    if e == 'gz' and depth < 2:
        try:
            inner = gzip.decompress(data)
        except Exception as ex:
            yield (name, 'gz', 'gz_error:%s' % type(ex).__name__, None); return
        yield from expand(name[:-3], inner, depth + 1); return
    if e in ('zip', 'docx', 'xlsx') and depth < 2:
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
        except Exception as ex:
            yield (name, e, 'zip_error:%s' % type(ex).__name__, None); return
        for zi in z.infolist():
            if zi.is_dir():
                continue
            try:
                d = z.read(zi)
            except Exception as ex:
                yield (name + '!' + zi.filename, ext_of(zi.filename), 'member_error:%s' % type(ex).__name__, None); continue
            if e in ('docx', 'xlsx'):
                if zi.filename.endswith('.xml') and ('word/document' in zi.filename or 'sharedStrings' in zi.filename or 'worksheets/' in zi.filename):
                    yield (name + '!' + zi.filename, e, 'ok', xml_text(d))
            else:
                for u in expand(zi.filename, d, depth + 1):
                    yield (name + '!' + u[0], u[1], u[2], u[3])
        return
    if e == 'pdf':
        with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
            f.write(data); f.flush()
            r = subprocess.run(['pdftotext', '-layout', f.name, '-'], capture_output=True)
        if r.returncode != 0:
            yield (name, 'pdf', 'pdf_error', None); return
        yield (name, 'pdf', 'ok', r.stdout.decode('utf-8', 'replace')); return
    t = to_text(data)
    if t is None:
        yield (name, e, 'binary_skipped', None); return
    yield (name, e, 'ok', t)


def work(arg):
    blob, name, data, udir = arg
    out = []
    for i, (member, e, status, text) in enumerate(expand(name, data)):
        mem = '' if member == name else member[len(name):] if member.startswith(name) else member
        fn = ''
        n = 0
        if text is not None:
            n = text.count('\n') + 1
            fn = '%s__%d.txt' % (blob, i)
            with open(os.path.join(udir, fn), 'w', encoding='utf-8', errors='replace') as f:
                f.write(text)
        out.append((fn, blob, mem, e, cls_of(e), status, n))
    return out


def git(repo, *a):
    return subprocess.run(['git', '-C', repo, '-c', 'core.quotepath=off'] + list(a), capture_output=True, check=True).stdout


def main():
    repo, name, outd, udir = sys.argv[1:5]   # udir = scratch dir for extracted text (not committed)
    os.makedirs(outd, exist_ok=True); os.makedirs(udir, exist_ok=True)
    refs = [r for r in git(repo, 'for-each-ref', '--format=%(refname)', 'refs/remotes').decode().split() if not r.endswith('/HEAD')]
    paths = collections.defaultdict(set)
    for r in refs:
        for ent in git(repo, 'ls-tree', '-r', '-z', r).split(b'\0'):
            if not ent: continue
            meta, p = ent.split(b'\t', 1)
            mode, typ, sha = meta.split()
            if typ == b'blob':
                paths[sha.decode()].add((r.replace('refs/remotes/', ''), p.decode('utf-8', 'replace')))
    intro = {}
    cur = None
    log = git(repo, 'log', '--all', '--raw', '--no-abbrev', '--no-renames', '-c', '--format=@@%H %cs')
    for line in log.decode('utf-8', 'replace').splitlines():
        if line.startswith('@@'):
            cur = line[2:].split(); continue
        if line.startswith(':') and '\t' in line:
            meta, p = line.split('\t', 1)
            f = meta.split()
            new = f[-2] if len(f) >= 5 else None
            if new and set(new) != {'0'}:
                intro[new] = (cur[0], cur[1], p.split('\t')[-1])
    allblobs = set(paths) | set(intro)
    names = {b: (sorted(paths[b])[0][1] if paths.get(b) else intro[b][2]) for b in allblobs}
    with open(os.path.join(outd, name + '_blobs.tsv'), 'w') as fb:
        fb.write('blob\text\tat_tip\tn_paths\tintro_commit\tintro_date\tfirst_path\trefs\n')
        for b in sorted(allblobs):
            ps = sorted(paths.get(b, ()))
            ic = intro.get(b, ('', '', ''))
            fb.write('\t'.join([b, ext_of(names[b]), '1' if ps else '0', str(len(ps)), ic[0], ic[1], names[b],
                                ';'.join(sorted({r for r, _ in ps})[:5])]) + '\n')

    def feed():
        p = subprocess.Popen(['git', '-C', repo, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        for b in sorted(allblobs):
            p.stdin.write((b + '\n').encode()); p.stdin.flush()
            hdr = p.stdout.readline().split()
            if len(hdr) < 3 or hdr[1] != b'blob':
                yield (b, names[b], b'', udir); continue
            n = int(hdr[2]); d = p.stdout.read(n); p.stdout.read(1)
            yield (b, names[b], d, udir)
        p.stdin.close(); p.wait()

    units = {}
    with open(os.path.join(outd, name + '_units.tsv'), 'w') as fu, Pool(os.cpu_count()) as pool:
        fu.write('blob\tmember\text\tclass\tstatus\tn_lines\n')
        for res in pool.imap(work, feed(), chunksize=4):
            for fn, *u in res:
                fu.write('\t'.join(map(str, u)) + '\n')
                if fn: units[fn] = u
    # phase 2: ripgrep per key x detector over extracted text
    agg = collections.defaultdict(set)
    MAXPER = 20
    with gzip.open(os.path.join(outd, name + '_hits.tsv.gz'), 'wt', compresslevel=6) as fh, \
         open(os.path.join(outd, name + '_hitcounts.tsv'), 'w') as fc:
        fh.write('blob\tmember\text\tclass\tkey\tdet\tline_no\texcerpt\n')
        fc.write('blob\tmember\text\tclass\tkey\tdet\tn_matching_lines\n')
        for k, pats in KEYS.items():
            for det, pat in zip('AB', pats):
                cnt = collections.Counter()
                p = subprocess.Popen(['rg', '--no-config', '-a', '-uuu', '-i', '-n', '-H', '--no-heading',
                                      '--max-columns', '400', '--max-columns-preview', '-e', pat, udir],
                                     stdout=subprocess.PIPE)
                for raw in p.stdout:
                    line = raw.decode('utf-8', 'replace').rstrip('\n')
                    fpath, ln, txt = line.split(':', 2)
                    fn = os.path.basename(fpath)
                    u = units.get(fn)
                    if not u: continue
                    cnt[fn] += 1
                    if cnt[fn] <= MAXPER:
                        fh.write('\t'.join([u[0], u[1], u[2], u[3], k, det, ln, txt.replace('\t', ' ')[:200]]) + '\n')
                p.wait()
                if p.returncode > 1:
                    sys.exit('rg failed on %s %s rc=%d' % (k, det, p.returncode))
                for fn, c in sorted(cnt.items()):
                    u = units[fn]
                    fc.write('\t'.join([u[0], u[1], u[2], u[3], k, det, str(c)]) + '\n')
                    agg[(k, det, u[3])].add(u[0]); agg[(k, det, '*')].add(u[0])
    with open(os.path.join(outd, name + '_summary.tsv'), 'w') as fs:
        fs.write('key\tclass\tA_blobs\tB_blobs\tA_and_B\tchapman_N_hat(non-independent)\n')
        for k in KEYS:
            for c in ('*', 'output', 'code', 'prose', 'other'):
                A, B = agg.get((k, 'A', c), set()), agg.get((k, 'B', c), set())
                m = len(A & B)
                nh = ((len(A) + 1) * (len(B) + 1) / (m + 1) - 1) if (A or B) else 0
                fs.write('%s\t%s\t%d\t%d\t%d\t%.0f\n' % (k, c, len(A), len(B), m, nh))
    print(name, 'refs', len(refs), 'blobs', len(allblobs), 'at_tip', len(paths),
          'history_only', len(allblobs - set(paths)), 'text_units', len(units))


if __name__ == '__main__':
    main()
