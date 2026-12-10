"""Audit of exactly two folders, at the exact commits given by the user:
  F1 = simplx/                   at commit 9e91e1cb990764b7e57f0c8d86de189a74c98af8
  F2 = branch2_protocol_review/  at commit e569520c2846d2faece168f7be3a352de6e676c8
Read-only (git objects only). Nothing outside these two folders is counted.
Usage: python3 -I audit_two_folders.py   (run inside a clone of beautiti/Mor that has both commits)
"""
import subprocess, re, json, csv, io, hashlib
from collections import Counter

F = {'F1': ('9e91e1cb990764b7e57f0c8d86de189a74c98af8', 'simplx'),
     'F2': ('e569520c2846d2faece168f7be3a352de6e676c8', 'branch2_protocol_review')}


def git(*a):
    return subprocess.check_output(['git', *a])


import os
os.chdir(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip())  # paths are repo-relative


def kind(p):
    if p.endswith(('.py', '.sh')):
        return 'code'
    if p.endswith(('.txt', '.json', '.png')):
        return 'output'
    if p.endswith('.csv'):
        return 'data/ledger'
    if p.endswith('.md'):
        return 'report'
    return 'other'


files = {}
for k, (c, d) in F.items():
    br = git('branch', '-r', '--contains', c).decode().split()
    msg = git('log', '-1', '--format=%h %ad %s', c).decode().strip()
    lst = git('ls-tree', '-r', '-l', c, d + '/').decode().strip().split('\n')
    files[k] = []
    print(f'== {k}: {d}/ at {c[:10]}  (branches containing the commit: {br})')
    print(f'   commit: {msg}')
    for line in lst:
        meta, path = line.split('\t')
        size = int(meta.split()[3])
        blob = git('show', f'{c}:{path}')
        files[k].append((path, size, blob))
        print(f'   {kind(path):12s} {size:8d}  sha256 {hashlib.sha256(blob).hexdigest()[:16]}  {path}')
    cnt = Counter(kind(p) for p, _, _ in files[k])
    print(f'   counts: {dict(cnt)}  total {len(files[k])}')

# ------------------------------------------------------------------ code <-> output pairing
print('\n== PAIRING: every code must have an output and every output a code')
for k in F:
    code = [p for p, _, _ in files[k] if kind(p) == 'code']
    outs = [p for p, _, _ in files[k] if kind(p) == 'output']
    for p in code:
        stem = p.rsplit('/', 1)[1].rsplit('.', 1)[0]
        tag = stem.split('_')[0]
        m = [o for o in outs if (stem in o) or (re.search(rf'/{tag}\.json$', o))]
        print(f'   {k} code {p}: matching output files: {m}')
    paths = [p for p, _, _ in files[k]]
    print(f'   {k} manifest (*.sha256) present: {any(p.endswith(".sha256") or "MANIFEST" in p for p in paths)}; '
          f'stdout capture files (*.txt) present: {sum(p.endswith(".txt") for p in paths)}')

# ------------------------------------------------------------------ F1 specifics
print('\n== F1 specifics')
f1 = {p: b for p, _, b in files['F1']}
s02 = json.loads(f1['simplx/results/s02.json'])
print(f"   s02: Gale-comparable ordered pairs among observed S11 states = {s02['gale_pairs']}; "
      f"pairs used in the S7 automorphism test = {s02['n_pairs_tested']} "
      f"({100*s02['n_pairs_tested']/s02['gale_pairs']:.1f}%)")
src02 = f1['simplx/s02_space_S11.py'].decode()
for i, l in enumerate(src02.split('\n'), 1):
    if 'if len(pairs) > 200000' in l:
        print(f'   s02_space_S11.py:{i}: {l.strip()}   <- the test stops collecting pairs here (not exhaustive)')
print('   results present for:', sorted(p for p in f1 if p.startswith('simplx/results/')))
print('   s04_affine_degrees.py has a result file:', any('s04' in p for p in f1 if p.startswith('simplx/results/')))
src04 = f1['simplx/s04_affine_degrees.py'].decode()
for pat in [r'ntr = \(3 \* n\) // 4', 'DEGS = ', "for w in \\(3, 7, 5\\)"]:
    for i, l in enumerate(src04.split('\n'), 1):
        if re.search(pat, l):
            print(f'   s04_affine_degrees.py:{i}: {l.strip()}')
s00 = json.loads(f1['simplx/results/s00.json'])
print(f"   s00: rows {s00['n_rows']}, S11 rows not on Tue/Sat = {s00['s11_non_tue_sat']}, weekday table S11 = {s00['weekday_table']['S11']}")
s03 = json.loads(f1['simplx/results/s03.json'])
print(f"   s03: S11 Tue<->Sat transitions = {s03['S11_alternation']} of {sum(map(sum, s03['S11_matrix']))}")
for nm in ['lib.py', 's00_data.py', 's01_regimes.py', 's02_space_S11.py', 's03_weekday.py', 's04_affine_degrees.py']:
    s = f1['simplx/' + nm].decode()
    hits = {key: [f'{nm}:{i}: {l.strip()[:90]}' for i, l in enumerate(s.split(chr(10)), 1) if re.search(pat, l, re.I)] for key, pat in
            {'random/shuffle': r'np\.random|shuffle|default_rng', 'uniform/probability': r'uniform|p_value|entropy|chi2',
             'W328': r'\b328\b|3649|3976', 'Tue/Sat filter': r'isin\(\[1, ?5\]\)|\(wd == 1\) \| \(wd == 5\)',
             'index z/colex as object': r'colex|\bdz\b'}.items()}
    print(f'   {nm}: ' + '; '.join(f'{k2}: {len(v)} line(s)' for k2, v in hits.items()))
    for k2, v in hits.items():
        for l in v:
            print(f'      [{k2}] {l}')

# ------------------------------------------------------------------ F2 specifics
print('\n== F2 specifics')
f2 = {p: b for p, _, b in files['F2']}
rep = f2['branch2_protocol_review/REPORT_v2.md'].decode()
print('   first line of REPORT_v2.md:', rep.split('\n')[0][:160])
for pat, label in [(r'L₀ = n·log₂\|D\|', 'reference code = counting code on D'),
                   (r'n × החלק', 'comparison: n x (share of the excluded set in D)'),
                   (r'\|D\| = 16,273,488', 'D used = Delta x [7] (no w)'),
                   (r'סטטיסטיקאי', 'human statistician required'),
                   (r'NIST|ASA', 'statistical-inference sources'),
                   (r'פונקציית המעבר|f: D', 'transition function f mentioned')]:
    ls = [i for i, l in enumerate(rep.split('\n'), 1) if re.search(pat, l)]
    print(f'   REPORT_v2.md lines matching /{pat}/ ({label}): {ls[:12]} (count {len(ls)})')
vsrc = f2['branch2_protocol_review/verify_report_claims.py'].decode()
for pat, label in [(r'ok = \(d\.Abc <= 7\)', 'S11 defined as last maximal run with Abc<=7'),
                   (r'n x \(share', 'n x share reference'), (r'DE|N_viol', 'E-rules (filters on states)'),
                   (r'monomial|F_?37|GF', 'polynomial transition law'), (r'dayofweek|weekday', 'weekday coordinate')]:
    ls = [i for i, l in enumerate(vsrc.split('\n'), 1) if re.search(pat, l)]
    print(f'   verify_report_claims.py lines /{pat}/ ({label}): {ls[:10]} (count {len(ls)})')
led = list(csv.DictReader(io.StringIO(f2['branch2_protocol_review/02_brave-brown_CHECK_LEDGER.csv'].decode('utf-8-sig'))))
print(f'   ledger rows: {len(led)}; sources: {len(set(r["מקור"] for r in led))}; scope counts: {dict(Counter(r["היקף"] for r in led))}')
print(f'   ledger categories: {dict(Counter(r["קטגוריה"] for r in led))}')
print(f'   ledger rows whose check mentions a transition law / f / next state: '
      f'{sum(bool(re.search(r"transition law|next state|f[(]|successor", r["הבדיקה"], re.I)) for r in led)}')
