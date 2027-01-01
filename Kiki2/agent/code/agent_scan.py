"""Agent (follower) scan for "machine states" scripts and outputs -- independent of Claude's Kiki2/code.

Differences from Claude's scan, on purpose (each is a place where Claude could have missed something):
  * refs: everything under refs/ (remote-tracking, local, plus refs/agentpull/* = GitHub PR heads 1-9 and
    refs/agentsha/* = commits of branches deleted on the server, fetched by SHA from the GitHub push events).
  * every blob is read whatever its extension (no extension allow-list); .docx/.xlsx/.pptx text is pulled from
    their XML, .pdf text via pdftotext, so a run table inside a document is at least seen.
  * archives: .zip/.tar/.tar.gz/.tgz/.gz/.bz2/.xz, recursive to depth 6; a truncated .gz is decompressed as far
    as it goes (zlib.decompressobj) instead of being dropped.
  * the three K expressions of the user run verbatim with re.I; the machine-state expansion RX_AG is broader
    than Claude's RX_MS_EXT (solver status lines, DRAT verification, JSON k/status, clique / incompatibility
    lower bounds on k, kissat & co., 'p cnf' written from code, Hebrew terms).
  * signature: sha256 of the content listed in ANY checksum-like file (SHA256SUMS*, *.sha256, MANIFEST*,
    *checksum*, *hashes*, *.json/.tsv whose name says sha/hash/manifest), in any line format, plus .sig sha512.
Output: Kiki2/agent/out/ag_candidates.tsv (one row per object location with any hit), ag_scan.out (counts).
All regexes: re.I.
"""
import subprocess, re, os, io, sys, zipfile, gzip, tarfile, bz2, lzma, zlib, hashlib, collections, urllib.parse, time, json

REPOS = {'Mor': ('/home/user/Mor', 'https://github.com/beautiti/Mor'),
         'Mor99': ('/home/user/mor99', 'https://github.com/beautiti/Mor99')}
OUT = '/home/user/Mor/Kiki2/agent/out'
os.makedirs(OUT, exist_ok=True)
EXCL_PREFIX = ('Kiki/', 'Kiki2/')

# ---- the user's three K expressions, verbatim, re.I ----
RX_MS    = re.compile(r'(?:clauses?\s*=|vars\s*=|UNSAT|\bSAT\b|cnf|solver|symbols\s*=|planted|reset\s*=\s*(?:q0|free))', re.I)
RX_FIBER = re.compile(r'(?:N_A|segment|Abc|z\s*=\s*K|C\s*<=|C\s*\\in|\bz_?mod)', re.I)
RX_BASE  = re.compile(r'(?:k.?kernel|base\s*\d|digits|Thue|Morse|Cobham|Zeckendorf)', re.I)
# ---- agent expansion: objects of machine states only (re.I) ----
RX_AG = re.compile(
    r'(?:\bmealy\b|\bmoore\b|\bDFA\b|\bNFA\b|finite[\s_-]*state|state[\s_-]*machine|automat(?:on|a)\b|\bq0\b'
    r'|myhill|nerode|reset[\s_-]*conflict|free[\s_-]*start|no\s+machine\s+with|minimal\s+(?:machine|automaton)'
    r'|\bnum_?states\b|\bn_?states\b|\bk_?states\b|\bstates\s*=\s*\d|\b\d+\s+states\b'
    r'|clique\s+lower\s+bound|lower\s+bound\s+on\s+k|incompatible\s+pairs|contradictory|admissible\s+k|\bk\s*>=\s*\d+'
    r'|\bpysat\b|\bpycosat\b|cadical|kissat|glucose|minisat|lingeling|picosat|cryptominisat|maplechrono|\bz3\b'
    r'|drat[-_]?trim|\bdrat\b|dimacs|p\s+cnf|bootstrap_with|add_clause|append_formula|\bIDPool\b|\bCardEnc\b|get_model'
    r'|\bs\s+(?:UN)?SATISFIABLE\b|\bUNSATISFIABLE\b|lemmas\s+checked|\bRUP\b'
    r'|"k"\s*:\s*\d+|"result"\s*:\s*"(?:UN)?SAT|"status"\s*:\s*"(?:UN)?SAT|\bK\s*=?\s*\d+\s*(?:->|:|=>)\s*(?:UN)?SAT\b'
    r'|witness\s+simulation|transition\s+(?:table|function)'
    r'|מצבי\s*מכונה|מכונת\s+(?:מילי|mealy)|אוטומט|מספר\s+(?:ה)?מצבים)', re.I)
# a computation result line about K machine states (broader than Claude's RX_RUN; re.I)
RX_RUN2 = re.compile(
    r'^[^\n]*?(?:(?<![A-Za-z_])k\s*[=:]\s*\d+|(?<![A-Za-z_])k\d+(?![\d.])|"k"\s*:\s*\d+|\bstates\s*=\s*\d+)'
    r'[^\n]{0,300}?(?:\b(?:UN)?SAT(?:ISFIABLE)?\b|\bINDET|\bTIMEOUT\b|\bUNKNOWN\b)', re.I | re.M)
RX_SOLVER_STATUS = re.compile(r'^s\s+(?:UN)?SATISFIABLE\s*$|^s\s+UNKNOWN\s*$', re.I | re.M)
RX_DRAT_VERIFIED = re.compile(r'(?:s\s+VERIFIED|VERIFIED:\s*top-level|lemmas\s+checked)', re.I)
RX_CLIQUE = re.compile(r'(?:clique\s+lower\s+bound\s+on\s+k|lower\s+bound\s+on\s+k|incompatible\s+pairs|contradictory\s*\d|contexts\s+\d+.*contradictory'
                       r'|admissible\s+k)', re.I)
RX_DIMACS = re.compile(rb'^p\s+cnf\s+\d+\s+\d+', re.M | re.I)
SHA256_ANY = re.compile(rb'(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])', re.I)
SIG_HEX = re.compile(rb'^\s*([0-9a-f]{128})\s*', re.I)
BIN_EXT = {'.png', '.jpg', '.jpeg', '.gif', '.npy', '.npz', '.pkl', '.pyc', '.bin', '.pem', '.lock'}
ARCH = ('.zip', '.tar', '.tar.gz', '.tgz', '.gz', '.bz2', '.xz', '.tar.bz2', '.tar.xz', '.cnf.gz', '.drat.gz')
OFFICE = ('.docx', '.xlsx', '.pptx')

def unq(p):
    if len(p) > 1 and p[0] == '"' and p[-1] == '"':
        p = p[1:-1].encode('latin-1', 'backslashreplace').decode('unicode_escape').encode('latin-1').decode('utf-8', 'replace')
    return p

def git(repo, *a, text=False):
    return subprocess.run(['git', '-c', 'core.quotePath=false', '-C', repo, *a], capture_output=True, check=True, text=text).stdout

def ext_of(name):
    b = name.rsplit('/', 1)[-1].lower()
    for e in ('.tar.gz', '.tgz', '.tar.bz2', '.tar.xz', '.cnf.gz', '.drat.gz'):
        if b.endswith(e): return e
    return os.path.splitext(b)[1] or '(none)'

def is_checksum_name(n):
    n = n.rsplit('/', 1)[-1].lower()
    return (n.startswith(('sha256sums', 'manifest', 'checksum', 'hashes')) or n.endswith(('.sha256', '.sha256sums'))
            or re.search(r'(sha256|sha-256|checksum|hashes|manifest)', n) is not None)

def link(repo, commit, path):
    return f"{REPOS[repo][1]}/blob/{commit}/{urllib.parse.quote(path)}"

class Cat:
    def __init__(self, repo):
        self.p = subprocess.Popen(['git', '-C', repo, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def get(self, sha):
        self.p.stdin.write(sha.encode() + b'\n'); self.p.stdin.flush()
        hdr = self.p.stdout.readline().split()
        n = int(hdr[2]); d = self.p.stdout.read(n); self.p.stdout.read(1); return d

def office_text(data):
    try:
        z = zipfile.ZipFile(io.BytesIO(data)); parts = []
        for n in z.namelist():
            if n.endswith('.xml') and ('word/' in n or 'sheet' in n or 'sharedStrings' in n or 'slides/' in n):
                parts.append(re.sub(rb'<[^>]+>', b' ', z.read(n)))
        return b'\n'.join(parts)
    except Exception:
        return b''

def pdf_text(data):
    try:
        p = subprocess.run(['pdftotext', '-q', '-', '-'], input=data, capture_output=True, timeout=60); return p.stdout
    except Exception:
        return b''

def gunzip_partial(data):
    d = zlib.decompressobj(16 + zlib.MAX_WBITS); out = []
    try:
        out.append(d.decompress(data))
    except Exception:
        pass
    return b''.join(out)

def members(name, data, depth=0):
    """yield (member_path, bytes, note) recursively"""
    low = name.lower()
    try:
        if data[:4] == b'PK\x03\x04' and not low.endswith(OFFICE):
            z = zipfile.ZipFile(io.BytesIO(data))
            for i in z.infolist():
                if i.is_dir(): continue
                b = z.read(i); yield i.filename, b, ''
                if depth < 6 and ext_of(i.filename) in ARCH:
                    for mp, mb, nt in members(i.filename, b, depth + 1): yield i.filename + '!/' + mp, mb, nt
        elif low.endswith(('.tar', '.tar.gz', '.tgz', '.tar.bz2', '.tar.xz')):
            t = tarfile.open(fileobj=io.BytesIO(data), mode='r:*')
            for m in t.getmembers():
                if not m.isfile(): continue
                b = t.extractfile(m).read(); yield m.name, b, ''
                if depth < 6 and ext_of(m.name) in ARCH:
                    for mp, mb, nt in members(m.name, b, depth + 1): yield m.name + '!/' + mp, mb, nt
        elif low.endswith('.gz'):
            inner = name.rsplit('/', 1)[-1][:-3]; note = ''
            try:
                b = gzip.decompress(data)
            except Exception as ex:
                b = gunzip_partial(data); note = f'TRUNCATED({type(ex).__name__}): {len(b)} bytes recovered'
            yield inner, b, note
            if depth < 6 and ext_of(inner) in ARCH:
                for mp, mb, nt in members(inner, b, depth + 1): yield inner + '!/' + mp, mb, nt
        elif low.endswith('.bz2'):
            inner = name.rsplit('/', 1)[-1][:-4]; yield inner, bz2.decompress(data), ''
        elif low.endswith('.xz'):
            inner = name.rsplit('/', 1)[-1][:-3]; yield inner, lzma.decompress(data), ''
    except Exception as ex:
        yield '__ERROR__:' + type(ex).__name__ + ':' + str(ex)[:100], b'', 'error'

# fast substring prefilter (lower-cased bytes): every regex above needs at least one of these substrings
PREFILTER = [w.encode() for w in ('sat', 'cnf', 'solver', 'clause', 'symbols', 'planted', 'reset', 'mealy', 'moore', 'dfa',
             'nfa', 'automat', 'state', 'q0', 'myhill', 'nerode', 'machine', 'clique', 'lower bound', 'contradict', 'admissible',
             '>=', '"k"', 'cadical', 'kissat', 'glucose', 'minisat', 'lingeling', 'z3', 'drat', 'dimacs', 'idpool', 'cardenc',
             'get_model', 'lemmas', 'rup', 'witness', 'transition', 'timeout', 'unknown', 'indet',
             'מצב', 'מכונ', 'אוטומט')]
PY_SOLVER = re.compile(r'^\s*(?:from|import)\s+(pysat|pycosat|z3|ortools|pulp|pyeda|dd)\b', re.M)
SUBPROC_SOLVER = re.compile(r'(?:cadical|kissat|minisat|glucose|picosat|cryptominisat|lingeling|drat-trim|z3)\b', re.I)

def features(name, data):
    e = ext_of(name)
    d = dict(ext=e, size=len(data), sha256=hashlib.sha256(data).hexdigest(), sha512=hashlib.sha512(data).hexdigest())
    d['dimacs'] = bool(RX_DIMACS.search(data[:8192]))
    if e in ('.cnf', '.drat') or d['dimacs'] or e in ('.cnf.gz', '.drat.gz'):
        data = data[:200000]
    if e == '.pdf': data = pdf_text(data); d['note_text'] = 'pdftotext'
    elif e in OFFICE: data = office_text(data); d['note_text'] = 'office-xml'
    if len(data) > 8 * 1024 * 1024:
        data = data[:8 * 1024 * 1024]; d['truncated_scan'] = '8MiB'
    s = data.decode('utf-8', 'replace')
    agent_ok = any(w in data.lower() for w in PREFILTER)
    d['prefilter'] = '' if agent_ok else 'no agent keyword (agent regexes skipped; user regexes ran)'
    for k, rx in (('u_ms', RX_MS), ('u_fiber', RX_FIBER), ('u_base', RX_BASE), ('ag', RX_AG), ('run2', RX_RUN2),
                  ('sstat', RX_SOLVER_STATUS), ('dratv', RX_DRAT_VERIFIED), ('clique', RX_CLIQUE)):
        if not agent_ok and k not in ('u_ms', 'u_fiber', 'u_base'):
            ms = []
        else:
            ms = rx.findall(s) if k not in ('run2',) else [m.group(0) for m in rx.finditer(s)]
        d[k] = len(ms)
        if k in ('u_ms', 'ag'): d[k + '_terms'] = ','.join(sorted({(m if isinstance(m, str) else m[0]).lower().strip()[:28] for m in ms}))[:400]
        if k == 'run2': d['run_sample'] = (ms[0].strip()[:200] if ms else '')
    d['py_solver'] = ','.join(sorted(set(PY_SOLVER.findall(s)))) if e in ('.py', '.ipynb', '(none)') else ''
    d['subproc_solver'] = int(bool(re.search(r'subprocess|os\.system|Popen|check_output', s) and SUBPROC_SOLVER.search(s))) if e in ('.py', '.ipynb') else 0
    d['writes_pcnf'] = int(bool(re.search(r'p cnf', s))) if e in ('.py', '.ipynb', '.sh', '.c', '(none)') else 0
    d['shebang'] = int(s[:2] == '#!')
    return d

t0 = time.time()
refrows = []; blob_occ = collections.defaultdict(list); tip_blobs = collections.defaultdict(set)
for rn, (r, _) in REPOS.items():
    for l in git(r, 'for-each-ref', '--format=%(objectname) %(refname)', text=True).splitlines():
        sha, ref = l.split()
        if ref.endswith('/HEAD'): continue
        refrows.append((rn, ref, sha, git(r, 'rev-list', '--count', sha, text=True).strip()))
        for x in git(r, 'ls-tree', '-r', sha, text=True).splitlines():
            m, p = x.split('\t', 1)
            if not unq(p).startswith(EXCL_PREFIX): tip_blobs[(rn, m.split()[2])].add(ref)
    out = git(r, 'log', '--all', '--raw', '--no-abbrev', '--no-renames', '-m', '--format=C %H %ad', '--date=short', text=True)
    cur = None
    for l in out.splitlines():
        if l.startswith('C '): cur = l.split()[1:3]; continue
        if l.startswith(':'):
            meta, path = l.split('\t', 1); path = unq(path); f = meta.split()
            if path.startswith(EXCL_PREFIX) or f[3] == '0' * 40 or f[1] == '160000': continue
            blob_occ[(rn, f[3])].append((cur[0], cur[1], path))
    for l in git(r, 'rev-list', '--all', '--objects', text=True).splitlines():
        if ' ' not in l: continue
        s, p = l.split(' ', 1)
        if p.startswith(EXCL_PREFIX) or (rn, s) in blob_occ: continue
        if git(r, 'cat-file', '-t', s, text=True).strip() != 'blob': continue
        c = git(r, 'log', '--all', '-m', '--format=%H %ad', '--date=short', f'--find-object={s}', text=True).split()
        if c: blob_occ[(rn, s)].append((c[-2], c[-1], p))
with open(f'{OUT}/ag_refs.tsv', 'w') as f:
    f.write('repo\tref\ttip\tcommits\n')
    for x in refrows: f.write('\t'.join(x) + '\n')

cats = {rn: Cat(r) for rn, (r, _) in REPOS.items()}
rows, errs, checks, sigs = [], [], collections.defaultdict(list), collections.defaultdict(list)
stats = collections.Counter(); arch_cache = {}
member_names = []
COLS_BASE = ['repo', 'blob', 'member', 'note', 'path', 'all_paths', 'commit', 'date', 'link', 'in_tips', 'deleted_everywhere']

def collect_checks(where, name, data):
    if is_checksum_name(name):
        hs = {h.decode().lower() for h in SHA256_ANY.findall(data)}
        for h in hs: checks[h].append(where)
        stats['checksum_files'] += 1
    if name.lower().endswith('.sig'):
        m = SIG_HEX.match(data)
        if m: sigs[m.group(1).decode().lower()].append(where)
        stats['sig_files'] += 1

def keep(ft):
    return ft['u_ms'] or ft['ag'] or ft['run2'] or ft['dimacs'] or ft['sstat'] or ft['dratv'] or ft['clique'] or ft['ext'] in ('.cnf', '.drat')

import pickle
SHARD, NSH = int(os.environ.get('SHARD', '0')), int(os.environ.get('NSHARD', '1'))
done = 0
for (rn, sha), occ in blob_occ.items():
    if int(sha[:6], 16) % NSH != SHARD: continue
    done += 1
    if done % 500 == 0: print(f'[shard {SHARD}] {done} blobs, {time.time()-t0:.0f}s', flush=True)
    occ.sort(key=lambda x: x[1]); commit, date, path = occ[0]
    tips = tip_blobs.get((rn, sha), set())
    base = dict(repo=rn, blob=sha, path=path, all_paths=' | '.join(sorted({o[2] for o in occ}))[:600], commit=commit, date=date,
                link=link(rn, commit, path), in_tips=';'.join(sorted(t.replace('refs/remotes/origin/', 'o/').replace('refs/heads/', 'h/') for t in tips))[:300],
                deleted_everywhere=not tips, member='', note='')
    stats['blobs'] += 1
    e = ext_of(path)
    if e in BIN_EXT: stats['skipped_binary:' + e] += 1; continue
    data = cats[rn].get(sha)
    collect_checks(f'{rn}:{path}', path, data)
    if path.lower().endswith('.sig'): continue
    if e in ARCH or (data[:4] == b'PK\x03\x04' and e not in OFFICE):
        stats['archives'] += 1
        key = hashlib.sha1(data).hexdigest()
        if key not in arch_cache:
            arch_cache[key] = []
            for mp, mb, note in members(path, data):
                if note == 'error': errs.append((rn, path, base['link'], mp)); continue
                me = ext_of(mp)
                arch_cache[key].append((mp, note, me, len(mb), hashlib.sha256(mb).hexdigest()))
                collect_checks(f'{rn}:{path}!/{mp}', mp, mb)
                if note: errs.append((rn, path, base['link'], note))
                if me in BIN_EXT or mp.lower().endswith('.sig'):
                    stats['member_skipped:' + me] += 1; continue
                ft = features(mp, mb)
                if keep(ft): arch_cache[key][-1] = arch_cache[key][-1] + (ft,)
        for t in arch_cache[key]:
            mp, note, me, n, h = t[:5]
            stats['archive_members'] += 1
            member_names.append((rn, path, mp, h))
            if len(t) > 5: rows.append({**base, 'member': mp, 'note': note, **t[5]})
        continue
    ft = features(path, data)
    if keep(ft): rows.append({**base, **ft})

if NSH > 1:
    pickle.dump(dict(rows=rows, errs=errs, checks=dict(checks), sigs=dict(sigs), stats=stats, member_names=member_names,
                     refrows=refrows, nblobs=len(blob_occ)), open(f'{OUT}/shard{SHARD}.pkl', 'wb'))
    print(f'[shard {SHARD}] done {time.time()-t0:.0f}s'); sys.exit(0)
for x in rows:
    a = checks.get(x['sha256'], []); b = sigs.get(x['sha512'], [])
    x['signed'] = '+'.join(t for t, v in (('sha256', a), ('sig-sha512', b)) if v) or 'no'
    x['signed_by'] = ' ; '.join(a[:3] + b[:2])[:400]
cols = COLS_BASE + ['ext', 'size', 'sha256', 'signed', 'signed_by', 'dimacs', 'u_ms', 'u_ms_terms', 'u_fiber', 'u_base', 'ag', 'ag_terms',
                    'run2', 'run_sample', 'sstat', 'dratv', 'clique', 'py_solver', 'subproc_solver', 'writes_pcnf', 'shebang', 'note_text', 'truncated_scan']
with open(f'{OUT}/ag_candidates.tsv', 'w') as f:
    f.write('\t'.join(cols) + '\n')
    for x in rows: f.write('\t'.join(str(x.get(c, '')).replace('\t', ' ').replace('\n', ' ') for c in cols) + '\n')
with open(f'{OUT}/ag_archive_members.tsv', 'w') as f:
    f.write('repo\tarchive\tmember\tsha256\n')
    for x in member_names: f.write('\t'.join(x) + '\n')
with open(f'{OUT}/ag_archive_errors.tsv', 'w') as f:
    f.write('repo\tarchive\tlink\terror\n')
    for x in errs: f.write('\t'.join(x) + '\n')
with open(f'{OUT}/ag_checksums.tsv', 'w') as f:
    f.write('sha256\tlisted_in\n')
    for h, w in checks.items(): f.write(f'{h}\t{" ; ".join(w[:5])}\n')
with open(f'{OUT}/ag_scan.out', 'w') as f:
    p = lambda *a: print(*a, file=f)
    p(f'refs scanned: {len(refrows)}  (Mor {sum(1 for x in refrows if x[0]=="Mor")}, Mor99 {sum(1 for x in refrows if x[0]=="Mor99")})')
    p(f'distinct (repo,blob), all history, excluding Kiki/ Kiki2/: {len(blob_occ)}')
    for k, v in sorted(stats.items()): p(f'  {k}: {v}')
    p(f'candidate locations: {len(rows)} (blobs {sum(1 for x in rows if not x["member"])}, archive members {sum(1 for x in rows if x["member"])})')
    p(f'distinct sha256 in checksum-like files: {len(checks)}; .sig sha512: {len(sigs)}; archive errors/notes: {len(errs)}')
    p(f'elapsed {time.time()-t0:.0f}s')
print(open(f'{OUT}/ag_scan.out').read())
