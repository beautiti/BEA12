"""MachineStates scan (Kiki2) -- search, tag and classify scripts and outputs of "machine states" (K = number of
machine states) in beautiti/Mor + beautiti/Mor99, all refs (live remote branches + stale remote-tracking refs of
branches deleted on the server + local branches), all history (deleted files, unmerged commits), all archives
(.zip/.gz/.tar.gz/.tgz, opened recursively, every member read).

All regexes run with re.I (case-insensitive: matches upper and lower case).
Paths Kiki/ and Kiki2/ (outputs of the earlier agent and of this scan) are excluded from the search.

Outputs (Kiki2/out/):
  ms_candidates.tsv  every object (blob or archive member) with at least one machine-state hit, with features
  ms_scan.out        counts, per-ref coverage, regex hit totals
  refs.tsv           every ref scanned: repo, ref, live-on-server?, tip commit, #commits
"""
import subprocess, re, os, io, sys, zipfile, gzip, tarfile, hashlib, collections, urllib.parse, ast, time

REPOS = {'Mor': ('/home/user/Mor', 'https://github.com/beautiti/Mor'),
         'Mor99': ('/home/user/mor99', 'https://github.com/beautiti/Mor99')}
OUT = '/home/user/Mor/Kiki2/out'
os.makedirs(OUT, exist_ok=True)
EXCL_PREFIX = ('Kiki/', 'Kiki2/')

# ---- the user's three K regexes, verbatim, compiled with re.I ----
RX_MS    = re.compile(r'(?:clauses?\s*=|vars\s*=|UNSAT|\bSAT\b|cnf|solver|symbols\s*=|planted|reset\s*=\s*(?:q0|free))', re.I)
RX_FIBER = re.compile(r'(?:N_A|segment|Abc|z\s*=\s*K|C\s*<=|C\s*\\in|\bz_?mod)', re.I)
RX_BASE  = re.compile(r'(?:k.?kernel|base\s*\d|digits|Thue|Morse|Cobham|Zeckendorf)', re.I)
# ---- expansion: objects of machine states only (re.I) ----
RX_MS_EXT = re.compile(r'(?:\bmealy\b|\bmoore\b|\bDFA\b|\bNFA\b|finite[\s_-]*state|state[\s_-]*machine|automat(?:on|a)\b'
                       r'|no\s+machine\s+with|machine\s+with\s+k|\bk\s*<=\s*\d+\s+states|\bnum_states\b|\bn_states\b|\bk_states\b'
                       r'|\bstates\s*=\s*\d|\bq0\b|free[\s_-]*start|reset[\s_-]*conflict|myhill|nerode'
                       r'|\bpysat\b|\bpycosat\b|cadical|glucose|minisat|lingeling|maplechrono|\bIDPool\b|\bCardEnc\b|\bPBEnc\b'
                       r'|\bdrat\b|dimacs|^p\s+cnf\s|add_clause|append_formula|\.solve\(|get_model|sat_states'
                       r'|input\s+prefix|different\s+output|output\s+alphabet|transition\s+(?:table|function)|minimal\s+(?:machine|automaton)'
                       r'|מצבי\s*מכונה|מספר\s+(?:ה)?מצבים|מכונת\s+(?:מילי|mealy)|אוטומט|מצב\s+(?:ה)?התחלה|חסם\s+(?:תחתון|עליון)[^\n]{0,20}מצבים|מצבים:)', re.I | re.M)
# run line: K=n ... UNSAT|SAT  (re.I)
# a run line also needs a solver keyword on the same line (otherwise re.I lets "Sat" = Saturday through)
RX_RUN = re.compile(r'^(?=[^\n]*(?:clauses|vars|unsat|solver|cadical|glucose|minisat|states|planted|steps|symbols|reset|blocks))'
                    r'[^\n]*?(?<![A-Za-z_])k\s*=\s*\d+\b[^\n]{0,260}?\b(?:UNSAT|SAT)\b', re.I | re.M)
RX_DIMACS = re.compile(rb'^p\s+cnf\s+\d+\s+\d+', re.M)
SOLVER_MODS = {'pysat', 'pycosat', 'z3', 'pulp', 'ortools'}
SOLVER_CALLS = re.compile(r'^(Cadical\d*|Glucose\d*|Minisat\d*|Lingeling|MapleChrono|Solver|CardEnc|PBEnc|IDPool|'
                          r'add_clause|append_formula|solve|solve_limited|get_model|Optimize)$', re.I)
SHA256_LINE = re.compile(rb'^([0-9a-f]{64})\s+\*?(.+?)\s*$', re.M | re.I)
TEXT_EXT = {'.py', '.out', '.txt', '.log', '.md', '.tsv', '.csv', '.json', '.sh', '.cnf', '.drat', '.ipynb', '.yaml',
            '.yml', '.html', '.dot', '.svg', '.tex', '.sat', '.dimacs', '(none)', '.err', '.res', '.patch', '.jsonl', '.c', '.in', '.diff', '.cfg', '.toml'}
SIG_HEX = re.compile(rb'^\s*([0-9a-f]{128})\s*', re.I)
def unq(p):
    if len(p) > 1 and p[0] == '"' and p[-1] == '"':
        p = p[1:-1].encode('latin-1', 'backslashreplace').decode('unicode_escape').encode('latin-1').decode('utf-8', 'replace')
    return p

def git(repo, *a, inp=None, text=False):
    return subprocess.run(['git', '-c', 'core.quotePath=false', '-C', repo, *a], input=inp, capture_output=True, check=True, text=text).stdout

def ext_of(name):
    b = name.rsplit('/', 1)[-1].lower()
    for e in ('.tar.gz', '.tgz'):
        if b.endswith(e): return e
    return os.path.splitext(b)[1] or '(none)'

def link(repo, commit, path):
    return f"{REPOS[repo][1]}/blob/{commit}/{urllib.parse.quote(path)}"

t0 = time.time()
# ---------------- refs ----------------
live = {}
refrows = []
for rn, (r, _) in REPOS.items():
    live[rn] = set(l.split('refs/heads/', 1)[1] for l in git(r, 'ls-remote', '--heads', 'origin', text=True).splitlines())
    for l in git(r, 'for-each-ref', '--format=%(objectname) %(refname)', 'refs/remotes/origin', 'refs/heads', text=True).splitlines():
        sha, ref = l.split()
        if ref.endswith('/HEAD'): continue
        short = ref.replace('refs/remotes/origin/', '').replace('refs/heads/', '')
        kind = 'remote' if ref.startswith('refs/remotes/') else 'local'
        n = git(r, 'rev-list', '--count', sha, text=True).strip()
        refrows.append((rn, kind, short, short in live[rn], sha, n))
with open(f'{OUT}/refs.tsv', 'w') as f:
    f.write('repo\tref_kind\tbranch\tlive_on_server\ttip\tcommits\n')
    for x in refrows: f.write('\t'.join(map(str, x)) + '\n')

# ---------------- blobs: every (blob, path, introducing commit) in all history ----------------
blob_occ = collections.defaultdict(list)   # (repo, blob) -> [(commit, date, path, status)]
for rn, (r, _) in REPOS.items():
    out = git(r, 'log', '--all', '--raw', '--no-abbrev', '--no-renames', '--format=C %H %ad', '--date=short', text=True)
    cur = None
    for l in out.splitlines():
        if l.startswith('C '): cur = l.split()[1:3]; continue
        if l.startswith(':'):
            meta, path = l.split('\t', 1); path = unq(path)
            f = meta.split(); new, status = f[3], f[4]
            if path.startswith(EXCL_PREFIX): continue
            if new != '0' * 40 and f[1] != '160000':
                blob_occ[(rn, new)].append((cur[0], cur[1], path, status))
    # completeness check: every blob reachable from any ref (rev-list --all --objects); blobs not seen in the log
    # (e.g. introduced only inside a merge commit) get their commit from `git log --all --find-object`
    for l in git(r, 'rev-list', '--all', '--objects', text=True).splitlines():
        if ' ' not in l: continue
        s, p = l.split(' ', 1)
        if p.startswith(EXCL_PREFIX) or (rn, s) in blob_occ: continue
        if git(r, 'cat-file', '-t', s, text=True).strip() != 'blob': continue
        c = git(r, 'log', '--all', '-m', '--format=%H %ad', '--date=short', f'--find-object={s}', text=True).split()
        if c: blob_occ[(rn, s)].append((c[-2], c[-1], p, 'M(merge)'))
# which blobs are present at which tips
tip_paths = collections.defaultdict(set)
for rn, kind, short, lv, sha, n in refrows:
    r = REPOS[rn][0]
    for l in git(r, 'ls-tree', '-r', sha, text=True).splitlines():
        m, p = l.split('\t', 1); p = unq(p)
        if p.startswith(EXCL_PREFIX): continue
        tip_paths[(rn, m.split()[2])].add((short, p))

def read_blob(rn, sha):
    return git(REPOS[rn][0], 'cat-file', 'blob', sha)

# ---------------- feature extraction ----------------
def py_features(src):
    mods, calls = set(), set()
    try:
        tree = ast.parse(src)
    except Exception:
        return None, mods, calls
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names: mods.add(a.name.split('.')[0])
        elif isinstance(n, ast.ImportFrom) and n.module:
            mods.add(n.module.split('.')[0])
        elif isinstance(n, ast.Call):
            fn = n.func.id if isinstance(n.func, ast.Name) else n.func.attr if isinstance(n.func, ast.Attribute) else ''
            if fn and SOLVER_CALLS.match(fn): calls.add(fn)
    return True, mods, calls

BIG = 2 * 1024 * 1024
def grep_matches(rx, data):
    """same pattern, case-insensitive, via GNU grep -P -i -o (PCRE); used for objects > 2 MiB for speed"""
    p = subprocess.run(['grep', '-P', '-i', '-o', '-a', '-e', rx.pattern], input=data, capture_output=True)
    return [m.decode('utf-8', 'replace') for m in p.stdout.splitlines()]

def features(name, data):
    e = ext_of(name)
    d = dict(ext=e, size=len(data))
    d['sha256'] = hashlib.sha256(data).hexdigest()
    d['sha512'] = hashlib.sha512(data).hexdigest()
    d['dimacs'] = bool(RX_DIMACS.search(data[:4096]))
    if e in ('.cnf', '.drat') or d['dimacs']:
        data = data[:200000]          # solver artefact: header region only (content is numbers)
    if len(data) > BIG:
        d['engine'] = 'grep -P -i'
        M = {k: grep_matches(rx, data) for k, rx in (('ms', RX_MS), ('ms_ext', RX_MS_EXT), ('fiber', RX_FIBER), ('base', RX_BASE), ('runs', RX_RUN))}
    else:
        d['engine'] = 'python re.I'
        head = data.decode('utf-8', 'replace')
        M = {k: [m.group(0) for m in rx.finditer(head)] for k, rx in (('ms', RX_MS), ('ms_ext', RX_MS_EXT), ('fiber', RX_FIBER), ('base', RX_BASE), ('runs', RX_RUN))}
    for k in ('ms', 'ms_ext', 'fiber', 'base', 'runs'): d[k] = len(M[k])
    d['run_sample'] = (M['runs'][0].strip()[:160] if M['runs'] else '')
    d['ms_terms'] = ','.join(sorted({m.lower().strip()[:24] for m in M['ms']}))[:300]
    d['ext_terms'] = ','.join(sorted({m.lower().strip()[:24] for m in M['ms_ext']}))[:300]
    head = data[:BIG].decode('utf-8', 'replace') if e == '.py' else ''
    d['py_ok'], d['mods'], d['calls'] = '', '', ''
    if e == '.py':
        ok, mods, calls = py_features(head)
        d['py_ok'] = 'ok' if ok else 'syntax_error'
        d['mods'] = ','.join(sorted(mods & SOLVER_MODS | ({'sympy'} & mods) | ({'networkx'} & mods)))
        d['calls'] = ','.join(sorted(calls))
    return d

# ---------------- archives ----------------
def members(name, data, depth=0):
    """yield (member_path, bytes) recursively for zip / tar(.gz) / gz"""
    low = name.lower()
    try:
        if low.endswith(('.xlsx', '.xls', '.docx', '.pptx')):
            return
        if data[:4] == b'PK\x03\x04' or low.endswith('.zip'):
            z = zipfile.ZipFile(io.BytesIO(data))
            for i in z.infolist():
                if i.is_dir(): continue
                b = z.read(i); yield i.filename, b
                if depth < 5 and (i.filename.lower().endswith(('.zip', '.gz', '.tgz', '.tar'))):
                    for mp, mb in members(i.filename, b, depth + 1): yield i.filename + '!/' + mp, mb
        elif low.endswith(('.tar.gz', '.tgz', '.tar')):
            t = tarfile.open(fileobj=io.BytesIO(data), mode='r:*')
            for m in t.getmembers():
                if not m.isfile(): continue
                b = t.extractfile(m).read(); yield m.name, b
                if depth < 5 and m.name.lower().endswith(('.zip', '.gz', '.tgz', '.tar')):
                    for mp, mb in members(m.name, b, depth + 1): yield m.name + '!/' + mp, mb
        elif low.endswith('.gz'):
            b = gzip.decompress(data); inner = name.rsplit('/', 1)[-1][:-3]
            yield inner, b
            if depth < 5 and inner.lower().endswith(('.zip', '.tar')):
                for mp, mb in members(inner, b, depth + 1): yield inner + '!/' + mp, mb
    except Exception as ex:
        yield '__ERROR__:' + type(ex).__name__ + ':' + str(ex)[:80], b''

# ---------------- main pass ----------------
rows = []
manifests = []   # (container description, link, sha256 -> name)
sigs = collections.defaultdict(list)   # sha512 hex -> .sig files
errors = []
stats = collections.Counter()
for (rn, sha), occ in blob_occ.items():
    occ.sort(key=lambda x: x[1])
    commit, date, path, status = occ[0]
    paths = sorted({o[2] for o in occ})
    e = ext_of(path)
    tips = tip_paths.get((rn, sha), set())
    deleted = not tips
    base = dict(repo=rn, blob=sha, path=path, all_paths=' | '.join(paths)[:600], commit=commit, date=date,
                link=link(rn, commit, path), in_tips=';'.join(sorted({t for t, _ in tips}))[:400], deleted_everywhere=deleted,
                member='')
    stats['blobs'] += 1
    is_arch = e in ('.zip', '.gz', '.tar.gz', '.tgz', '.tar')
    name_l = path.rsplit('/', 1)[-1].lower()
    is_man = name_l.startswith('sha256sums') or name_l.endswith(('.sha256', '.sha256sums')) or name_l.startswith('manifest')
    if name_l.endswith('.sig'):
        data = read_blob(rn, sha); m = SIG_HEX.match(data)
        if m: sigs[m.group(1).decode().lower()].append(f'{rn}:{path}')
        stats['sig_files'] += 1
        continue
    if not is_arch and e not in TEXT_EXT and not is_man:
        stats['skipped_binary_ext:' + e] += 1
        continue
    data = read_blob(rn, sha)
    if is_man:
        hs = {h.decode().lower(): n.decode('utf-8', 'replace') for h, n in SHA256_LINE.findall(data)}
        if hs: manifests.append((f'{rn}:{path}', base['link'], hs))
        stats['manifest_files'] += 1
    if is_arch:
        stats['archives'] += 1
        for mp, mb in members(path, data):
            if mp.startswith('__ERROR__'):
                errors.append((rn, path, base['link'], mp)); continue
            stats['archive_members'] += 1
            mlow = mp.rsplit('/', 1)[-1].lower()
            if mlow.endswith('.sig'):
                m = SIG_HEX.match(mb)
                if m: sigs[m.group(1).decode().lower()].append(f'{rn}:{path}!/{mp}')
                continue
            if mlow.startswith('sha256sums') or mlow.endswith(('.sha256', '.sha256sums')) or mlow.startswith('manifest'):
                hs = {h.decode().lower(): n.decode('utf-8', 'replace') for h, n in SHA256_LINE.findall(mb)}
                if hs: manifests.append((f'{rn}:{path}!/{mp}', base['link'], hs))
            me = ext_of(mp)
            if me not in TEXT_EXT or me in ('.zip',):
                continue
            ft = features(mp, mb)
            if ft['ms'] or ft['ms_ext'] or ft['runs'] or ft['dimacs'] or me in ('.cnf', '.drat'):
                rows.append({**base, 'member': mp, 'member_gitblob': hashlib.sha1(b'blob %d\0' % len(mb) + mb).hexdigest(), **ft})
        continue
    ft = features(path, data)
    if ft['ms'] or ft['ms_ext'] or ft['runs'] or ft['dimacs'] or e in ('.cnf', '.drat'):
        rows.append({**base, 'member_gitblob': '', **ft})

# ---------------- signature (documentary SHA256 hash) ----------------
sig = collections.defaultdict(list)
for desc, lk, hs in manifests:
    for h, n in hs.items(): sig[h].append(f'{desc} [{n}]')
for x in rows:
    s = ['sha256: ' + y for y in sig.get(x['sha256'], [])] + ['sig-sha512: ' + y for y in sigs.get(x['sha512'], [])]
    x['signed'] = ('sha256' if x['sha256'] in sig else '') + ('+' if x['sha256'] in sig and x['sha512'] in sigs else '') + ('sig-sha512' if x['sha512'] in sigs else '') or 'no'
    x['signed_by'] = ' ; '.join(s)[:400]

cols = ['repo', 'blob', 'member', 'member_gitblob', 'path', 'all_paths', 'commit', 'date', 'link', 'in_tips', 'deleted_everywhere',
        'ext', 'size', 'sha256', 'signed', 'signed_by', 'dimacs', 'ms', 'ms_ext', 'fiber', 'base', 'runs', 'py_ok', 'mods', 'calls',
        'ms_terms', 'ext_terms', 'engine', 'sha512', 'run_sample']
with open(f'{OUT}/ms_candidates.tsv', 'w') as f:
    f.write('\t'.join(cols) + '\n')
    for x in rows:
        f.write('\t'.join(str(x.get(c, '')).replace('\t', ' ').replace('\n', ' ') for c in cols) + '\n')
with open(f'{OUT}/manifests.tsv', 'w') as f:
    f.write('manifest\tlink\tn_hashes\n')
    for desc, lk, hs in manifests: f.write(f'{desc}\t{lk}\t{len(hs)}\n')
with open(f'{OUT}/archive_errors.tsv', 'w') as f:
    f.write('repo\tarchive\tlink\terror\n')
    for x in errors: f.write('\t'.join(x) + '\n')
with open(f'{OUT}/ms_scan.out', 'w') as f:
    p = lambda *a: print(*a, file=f)
    p(f'refs scanned: {len(refrows)}  (Mor {sum(1 for x in refrows if x[0]=="Mor")}, Mor99 {sum(1 for x in refrows if x[0]=="Mor99")})')
    p(f'distinct (repo,blob) in all history, excluding Kiki/ Kiki2/: {len(blob_occ)}')
    for k, v in sorted(stats.items()): p(f'  {k}: {v}')
    p(f'candidate objects (any machine-state hit): {len(rows)}  (repo blobs {sum(1 for x in rows if not x["member"])}, archive members {sum(1 for x in rows if x["member"])})')
    p(f'manifests with sha256 lines: {len(manifests)}; distinct hashes {len(sig)}; candidates signed: {sum(1 for x in rows if x["signed"]!="no")}; .sig files {stats["sig_files"]} distinct sha512 {len(sigs)}')
    p(f'archive read errors: {len(errors)}')
    p(f'elapsed {time.time()-t0:.0f}s')
print(open(f'{OUT}/ms_scan.out').read())
