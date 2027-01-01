"""Audit of the simplx branch: inventory of code and outputs, duplicates, and textual evidence
(regular expressions over the source of every .py file) for the methodological features discussed in
AUDIT_REPORT.md.  Read-only: it changes nothing in the repository.

Definitions used (printed again in the output):
  code    = tracked files *.py, *.sh
  output  = tracked files *.txt, *.json, *.csv, *.png  EXCEPT the input data files listed in INPUTS
  report  = tracked files *.md
  archive = tracked *.zip, *.tar.gz (members are counted, not added to the totals)
A regex hit means that the pattern occurs in the source text. It is evidence of mention, not proof of use;
every hit that the report relies on is quoted with file:line in section E so it can be read directly.
"""
import hashlib, os, re, subprocess, sys, zipfile, tarfile
from collections import Counter, defaultdict

ROOT = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip()
os.chdir(ROOT)
files = subprocess.check_output(['git', 'ls-files'], text=True).split('\n')
files = [f for f in files if f and not f.startswith('simplx/audit/')]
head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
branch = subprocess.check_output(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], text=True).strip()
print(f'branch {branch}  commit {head}')
print(f'tracked files (excluding simplx/audit/ itself): {len(files)}')

INPUTS = {'R1/data/stage2_colex_formal.csv', 'simplx/data/stage2_colex_formal.csv'}


def kind(f):
    if f.endswith(('.py', '.sh')):
        return 'code'
    if f in INPUTS or '/uploads/' in f or f.endswith('.xlsx'):
        return 'input'
    if f.endswith(('.txt', '.json', '.csv', '.png')) or f.endswith('SHA256SUMS'):
        return 'output'
    if f.endswith('.md'):
        return 'report'
    if f.endswith(('.zip', '.tar.gz')):
        return 'archive'
    return 'other'


top = lambda f: f.split('/')[0] if '/' in f else '(root)'
tab = defaultdict(Counter)
for f in files:
    tab[top(f)][kind(f)] += 1
cols = ['code', 'output', 'report', 'input', 'archive', 'other']
print('\nA. INVENTORY per top-level folder')
print('folder'.ljust(34) + ''.join(c.rjust(9) for c in cols))
tot = Counter()
for k in sorted(tab):
    print(k.ljust(34) + ''.join(str(tab[k][c]).rjust(9) for c in cols))
    tot.update(tab[k])
print('TOTAL'.ljust(34) + ''.join(str(tot[c]).rjust(9) for c in cols))
ext = Counter(os.path.splitext(f)[1] or f for f in files if kind(f) in ('code', 'output'))
print('code/output by extension:', dict(sorted(ext.items())))

print('\nA2. ARCHIVES (members, of which .py)')
for f in files:
    if kind(f) == 'archive':
        names = zipfile.ZipFile(f).namelist() if f.endswith('.zip') else tarfile.open(f).getnames()
        print(f'  {f}: members {len(names)}, .py {sum(n.endswith(".py") for n in names)}')

print('\nB. DUPLICATE CODE (identical .py content at several paths)')
h = defaultdict(list)
for f in files:
    if f.endswith('.py'):
        h[hashlib.sha256(open(f, 'rb').read()).hexdigest()].append(f)
dups = {k: v for k, v in h.items() if len(v) > 1}
npy = sum(1 for f in files if f.endswith('.py'))
print(f'  .py files: {npy}; distinct contents: {len(h)}; contents present at >1 path: {len(dups)}; '
      f'files that are copies of another: {sum(len(v) - 1 for v in dups.values())}')
for v in sorted(dups.values(), key=lambda v: v[0])[:12]:
    print('   ', ' == '.join(v))

FEAT = {
    'RANDOM/SHUFFLE': r'shuffle|np\.random|default_rng|random\.(shuffle|sample|seed|randint|random)|surrogate|bootstrap',
    'PERMUTATION-TEST': r'permutation test|permutation-test|record order shuffled',
    'PROB/UNIFORM': r'uniform|chi2|chisq|chi-square|p_value|pvalue|p-value|binom|poisson|entropy|log2\(p|np\.log2\(pp',
    'GLOBAL-AVERAGE': r'global average|global averages|segment average',
    'INDEX z/colex': r'colex|\bdz\b|z_t|unrank|z = K|z=K',
    'W328 window': r'\b328\b|3649|3976',
    'W={Tue,Sat}': r'isin\(\[1, ?5\]\)|\(wd == 1\) \| \(wd == 5\)',
    'weekday 0..6': r'dayofweek|weekday\(\)',
    'gaps s / Delta': r'gaps_of|gaps_S_N|gap vector|\bDelta\b',
    'polynomial monomials': r'monomial',
    'Smith/HNF': r'smith|hermite|hnf',
    'Promotion/Rowmotion': r'rowmotion|promotion',
    'homomesy': r'homomes',
    'order-preservation of f / lattice hom.': r'f\(p\) ?<= ?f\(q\)|lattice homomorphism|order.preserving map|isotone',
}
print('\nC. FEATURE MATRIX: number of .py files per folder whose source matches the pattern')
for k, v in FEAT.items():
    print(f'  {k:40s} /{v}/')
pyfiles = [f for f in files if f.endswith('.py')]
src = {f: open(f, encoding='utf-8', errors='replace').read() for f in pyfiles}
folders = sorted({top(f) for f in pyfiles})
print('feature'.ljust(42) + ''.join(fo[:12].rjust(13) for fo in folders))
hits = defaultdict(list)
for k, v in FEAT.items():
    row = []
    for fo in folders:
        c = 0
        for f in pyfiles:
            if top(f) == fo and re.search(v, src[f], re.I):
                c += 1
                hits[k].append(f)
        row.append(c)
    print(k.ljust(42) + ''.join(str(c).rjust(13) for c in row))
print('py files per folder'.ljust(42) + ''.join(str(sum(top(f) == fo for f in pyfiles)).rjust(13) for fo in folders))

print('\nD. FILES PER FEATURE (outside the zip_A/zip_B/blind_audit copies)')
for k in FEAT:
    L = [f for f in hits[k] if 'zip_' not in f and 'blind_audit' not in f]
    print(f'  {k}: {len(L)}: {L}')


def lines(f, pat, maxn=6):
    out = []
    for i, l in enumerate(open(f, encoding='utf-8', errors='replace'), 1):
        if re.search(pat, l, re.I):
            out.append(f'{f}:{i}: {l.strip()[:150]}')
            if len(out) >= maxn:
                break
    return out


print('\nE. EVIDENCE LINES used in the report')
EVID = [
    ('E1 W={Tue,Sat} filter inside simplx/code', 'simplx/code', r'isin\(\[1, ?5\]\)|\(wd == 1\) \| \(wd == 5\)'),
    ('E2 c01 tests static relations P(p)=0 and scalar conservation, not the map', 'simplx/code/c01_poly.py', r'static :|dynamic:|Phi\(p_\{t\+1\}\)'),
    ('E3 c04 compares a segment of f with the average over all of Delta', 'simplx/code/c04_homomesy.py', r'global'),
    ('E4 c05 MDL baseline = log2|D| per step (equal code length for every point of D)', 'simplx/code/c05_criteria.py', r'L0 ='),
    ('E5 c01 "generic rank" reference', 'simplx/code/c01_poly.py', r'generic rank'),
    ('E6 c06 bits saved relative to the whole fibre', 'simplx/code/c06_excess_check.py', r'log2\(\|fibre\|'),
    ('E7 q08/s04: W treated as 2 points', 'simplx/code/s04_lattice_closure.py', r'W a 2-point|two disjoint copies'),
    ('E8 investigation3 permutation tests', 'investigation3/i3_order.py', r'shuffl|permutation'),
    ('E9 investigation6 affine laws on pairs (d, d+h) grouped by day difference', 'investigation6/t_stage3.py', r'per day-difference|autonomous affine laws per h|pool / pool.sum'),
    ('E10 W328 used together with S11', 'examiner_recomputation/scripts/c2_sample.py', r'W328|328'),
    ('E11 index z as the object (signature)', 'analysis_scripts/signature/verify_signature.py', r'z'),
]
for title, path, pat in EVID:
    print(' ', title)
    targets = [f for f in pyfiles if f.startswith(path)]
    n = 0
    for f in targets:
        for l in lines(f, pat, 4):
            print('     ', l)
            n += 1
        if n >= 12:
            break

print('\nF. COVERAGE OF THE REQUIRED TESTS (pattern search over ALL .py files)')
REQ = {
    'polynomial MAP p_{t+1} = F(p_t) fitted per target coordinate (design matrix of p_t, targets p_{t+1})':
        r'targets?\s*=\s*.*\[1:\]|Y\s*=\s*X\[1:\]|next[-_ ]state coordinate',
    'affine map extracted from 9 affinely independent states (HNF)': r'affinely independent',
    'order preservation / lattice homomorphism of f': FEAT['order-preservation of f / lattice hom.'],
    'behaviour of f at the boundary faces s_i = 0 (transitions from boundary points)': r'boundary condition|from boundary|face s_i ?= ?0.*transition',
    'skew product s\' = A_c s + b_c per value of C': r'A_c|per value of C|per c-fibre|skew product',
}
for k, v in REQ.items():
    L = [f for f in pyfiles if re.search(v, src[f], re.I) and 'zip_' not in f]
    print(f'  {k}\n     /{v}/ -> {len(L)} file(s): {L}')
