#!/usr/bin/env python3
"""Stage 2 ("verified"): recompute, on the raw record file, every check that the bindings in 03_build.py need,
separately for every population. Nothing here reads a number from the 29 files; numbers come from the raw file only.

Inputs (read-only):
  RAW_CSV  = mapping/decisions/input_from_raw_S.csv (4,558 rows; date,id,segment,N_A,K,Q,W,E,R,T,y,Abc)
  TABLE_06 = git blob a565641e9f243993410c86739a95c613b1b1967d (robot/06_LAWS_DEFINITIONS_S.md), definition 3.2,
             lines 422-432: the regime table (dates, N_A, K, M4 wording). Used to confirm the regime of every row.
Outputs:
  ../raw/populations.tsv     one row per record with its regime and its membership in every population
  ../POPULATIONS.json        the population dictionary (predicate + n), computed here
  ../raw/verification.tsv    one row per (check, variant, population)
  ../raw/verify_log.txt
Conventions (decisions, written out):
  * pairs = consecutive rows of the file (file order = date order, asserted), both rows inside the population.
  * gap_i = d_{i+1} - d_i in days (the h of the pair i -> i+1); h_prev_i = d_i - d_{i-1}.
  * φ = weekday with Sunday = 0 (the convention quoted in Z2.phi: "φ_n = d_n mod 7 וראשון = 0").
  * x = the six values Q,W,E,R,T,y sorted ascending; C = Abc; state s = (x, C).
  * colex rank = Σ_k binom(x_k − 1, k) (k = 1..6); z = K_r·rank + (C − 1).
"""
import collections, csv, datetime as dt, hashlib, io, json, os, re, subprocess
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
RAW = os.path.join(OUT, 'raw')
REPO = os.environ.get('MOR_REPO', '/home/user/Mor')
RAW_CSV = os.environ.get('RAW_CSV', os.path.join(REPO, 'mapping/decisions/input_from_raw_S.csv'))
T06_BLOB = 'a565641e9f243993410c86739a95c613b1b1967d'
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    LOG.append(s)
    print(s)


rb = open(RAW_CSV, 'rb').read()
R = list(csv.DictReader(io.StringIO(rb.decode('utf-8'))))
log('RAW_CSV', os.path.relpath(RAW_CSV, REPO), 'rows', len(R), 'sha256', hashlib.sha256(rb).hexdigest())
try:
    t06 = subprocess.run(['git', '-C', REPO, 'cat-file', 'blob', T06_BLOB], check=True, stdout=subprocess.PIPE).stdout
except subprocess.CalledProcessError:
    t06 = open(os.path.join(OUT, 'inputs', 'TABLE_06_blob_a565641e.md'), 'rb').read()
t06 = t06.decode('utf-8').splitlines()
TAB = []
for ln in range(419, 433):
    m = re.match(r'^\| (S\d+) \| (\d{4}-\d\d-\d\d) \| (\d{4}-\d\d-\d\d) \| ([\d,]+) \| (\d+) \| (\d+) \| (\S+) \| ([^|]+) \| (.+) \|$', t06[ln])
    if m:
        TAB.append(dict(seg=m.group(1), frm=m.group(2), to=m.group(3), n=int(m.group(4).replace(',', '')),
                        NA=int(m.group(5)), K=int(m.group(6)), M4=m.group(9).strip(), line=ln + 1, raw=t06[ln]))
assert len(TAB) == 11
log('06 §3.2 regime table: 11 rows, lines', TAB[0]['line'], '..', TAB[-1]['line'], '(blob', T06_BLOB[:8] + ')')

D = []
for i, z in enumerate(R):
    d = dt.date.fromisoformat(z['date'])
    x = tuple(sorted(int(z[k]) for k in ('Q', 'W', 'E', 'R', 'T', 'y')))
    C, K, NA = int(z['Abc']), int(z['K']), int(z['N_A'])
    rank = sum(comb(x[k] - 1, k + 1) for k in range(6))
    D.append(dict(i=i, id=z['id'], date=d, seg=z['segment'], x=x, C=C, K=K, NA=NA, phi=(d.weekday() + 1) % 7,
                  rank=rank, z=K * rank + (C - 1)))
assert all(D[i]['date'] < D[i + 1]['date'] for i in range(len(D) - 1)), 'file is not in strict date order'
bad = [d['id'] for d in D if not any(t['frm'] <= d['date'].isoformat() <= t['to'] and t['seg'] == d['seg']
                                       and t['NA'] == d['NA'] and t['K'] == d['K'] for t in TAB)]
log('rows whose segment/N_A/K disagree with the 06 §3.2 date table:', len(bad))
assert not bad
cnt = collections.Counter(d['seg'] for d in D)
log('records per regime:', dict(sorted(cnt.items(), key=lambda kv: int(kv[0][1:]))), 'sum', sum(cnt.values()))
log('table counts equal computed counts:', all(t['n'] == cnt[t['seg']] for t in TAB))
for i, d in enumerate(D):
    d['gap'] = (D[i + 1]['date'] - d['date']).days if i + 1 < len(D) else None
    d['h_prev'] = (d['date'] - D[i - 1]['date']).days if i > 0 else None

# ------------------------------------------------------------------ populations
SEGS = [t['seg'] for t in TAB]
POPS = collections.OrderedDict()
POPS['POP-ALL'] = ('כל השורות של input_from_raw_S.csv = משטרים S1..S11', lambda d: True)
for t in TAB:
    POPS['POP-' + t['seg']] = (f"segment == {t['seg']} (תאריך ב-[{t['frm']}, {t['to']}], N_A={t['NA']}, K={t['K']}; 06 §3.2 שורה {t['line']})",
                               (lambda s: (lambda d: d['seg'] == s))(t['seg']))
POPS['POP-Z1966'] = ('z mod 7 = C − 1, z = K_r·colex(x) + (C − 1), על כל 4,558 השורות', lambda d: d['z'] % 7 == d['C'] - 1)
POPS['GRP-S9-S7-S2'] = ('segment ∈ {S9, S7, S2} (ערבוב משטרים)', lambda d: d['seg'] in ('S9', 'S7', 'S2'))
MEM = {p: [d for d in D if f(d)] for p, (pred, f) in POPS.items()}
for p in POPS:
    log(f'population {p}: n = {len(MEM[p])}')
assert len(MEM['POP-ALL']) == 4558 and len(MEM['POP-S11']) == 1749 and sum(len(MEM['POP-' + s]) for s in SEGS) == 4558
json.dump({'source': 'computed by scripts/02_verify.py from input_from_raw_S.csv; regime of every row confirmed against 06 §3.2',
           'populations': {p: {'predicate': POPS[p][0], 'n': len(MEM[p]),
                               'main_document': p in ('POP-ALL', 'POP-S11', 'POP-S1', 'POP-S3', 'POP-S4', 'POP-S5', 'POP-S6', 'POP-S8', 'POP-S10')}
                           for p in POPS},
           'separate_report': ['POP-Z1966', 'GRP-S9-S7-S2', 'POP-S9', 'POP-S7', 'POP-S2'],
           'note': 'S9+S7+S2 = %d records, not 1,966. The 1,966 records are the rows where z mod 7 = C − 1; they are a population of their own and are not a union of whole regimes.' % len(MEM['GRP-S9-S7-S2'])},
          open(os.path.join(OUT, 'POPULATIONS.json'), 'w'), ensure_ascii=False, indent=1)
subs = []
import itertools
for r in range(1, 12):
    for c in itertools.combinations(SEGS, r):
        if sum(cnt[s] for s in c) == 1966:
            subs.append(c)
log('unions of whole regimes with exactly 1,966 records:', len(subs))
with open(os.path.join(RAW, 'populations.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    w.writerow(['row', 'id', 'date', 'segment', 'x', 'C', 'K', 'N_A', 'phi_sun0', 'gap_to_next', 'rank', 'z'] + list(POPS))
    for d in D:
        w.writerow([d['i'] + 2, d['id'], d['date'], d['seg'], ','.join(map(str, d['x'])), d['C'], d['K'], d['NA'], d['phi'],
                    d['gap'], d['rank'], d['z']] + [int(POPS[p][1](d)) for p in POPS])

# ------------------------------------------------------------------ checks
ROWS = []


def row(check, variant, pop, num, den, value, verdict, detail=''):
    ROWS.append([check, variant, pop, len(MEM[pop]), num, den, value, verdict, detail])


def pairs(pop):
    ids = {d['i'] for d in MEM[pop]}
    return [(D[i], D[i + 1]) for i in sorted(ids) if i + 1 in ids]


def function_test(pop, key, val, variant, check):
    """deterministic extraction: is val a function of key on the observed pairs of this population?"""
    P = pairs(pop)
    g = collections.defaultdict(set)
    occ = collections.Counter()
    ex = {}
    for a, b in P:
        k = key(a, b)
        if k is None:
            continue
        g[k].add(val(a, b))
        occ[k] += 1
        ex.setdefault(k, []).append(b['date'].isoformat())
    rep = [k for k in g if occ[k] >= 2]
    wit = [k for k in g if len(g[k]) >= 2]
    verdict = 'FUNCTION ON DATA (no conflicting key)' if not wit else 'NOT A FUNCTION (%d conflicting keys)' % len(wit)
    if not rep:
        verdict += '; no key repeats, so the test cannot refute'
    detail = ''
    if wit:
        k = sorted(wit, key=lambda k: ex[k][0])[0]
        detail = 'first witness: key %s at %s' % (k, ', '.join(ex[k][:4]))
    row(check, variant, pop, len(wit), len(g), f'pairs={len(P)}; distinct keys={len(g)}; repeated keys={len(rep)}; conflicting keys={len(wit)}',
        verdict, detail)
    return len(P), len(g), len(rep), len(wit)


for pop in POPS:
    P = pairs(pop)
    # Z1 / D2 / Z2: φ_{n+1} ≡ φ_n + h (mod 7), h = gap of the pair (index convention h_n in Z1/D2, h_{n+1} in Z2)
    ok = sum(1 for a, b in P if (b['phi'] - a['phi'] - a['gap']) % 7 == 0)
    row('C-WEEKDAY', 'φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)', pop, ok, len(P), f'{ok}/{len(P)}',
        'ANALYTIC IDENTITY' if ok == len(P) else 'FAIL')
    # exact shape of item 4: is the increment Δ a function of the current state s_t = φ_t alone?
    function_test(pop, lambda a, b: a['phi'], lambda a, b: a['gap'], 'Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t))', 'C-DELTA-OF-STATE')
    # w.weeks quote: gap values and weekdays with more than one gap value (both groupings)
    for nm, kf in (('grouped by φ of the earlier record (φ_n)', lambda a, b: a['phi']), ('grouped by φ of the later record (φ_{n+1})', lambda a, b: b['phi'])):
        gg = collections.defaultdict(set)
        for a, b in P:
            gg[kf(a, b)].add(a['gap'])
        multi = sorted(k for k in gg if len(gg[k]) > 1)
        row('C-GAP-BY-WEEKDAY', nm, pop, len(multi), 7, f'distinct gap values={len({a["gap"] for a, b in P})}; weekdays present={len(gg)}; weekdays with >1 gap value={len(multi)} {multi}',
            'COMPUTED')
    # distinct states
    nxc = len({(d['x'], d['C']) for d in MEM[pop]})
    nx = len({d['x'] for d in MEM[pop]})
    row('C-DISTINCT-STATES', 's = (x, C)', pop, nxc, len(MEM[pop]), f'{nxc}/{len(MEM[pop])}', 'ALL DISTINCT' if nxc == len(MEM[pop]) else 'REPEATS')
    row('C-DISTINCT-STATES', 'x only', pop, nx, len(MEM[pop]), f'{nx}/{len(MEM[pop])}', 'ALL DISTINCT' if nx == len(MEM[pop]) else 'REPEATS')
    # first-order maps (items 1, 8, 11, 12): x -> x', s -> s', with inputs
    function_test(pop, lambda a, b: a['x'], lambda a, b: b['x'], 'x_{n+1} = F(x_n)', 'C-F')
    function_test(pop, lambda a, b: (a['x'], a['C']), lambda a, b: (b['x'], b['C']), 's_{n+1} = F(s_n), s = (x, C)', 'C-F')
    function_test(pop, lambda a, b: (a['x'], a['C'], a['gap']), lambda a, b: (b['x'], b['C']), 's_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n', 'C-F')
    function_test(pop, lambda a, b: (a['x'], a['C'], a['gap'], b['phi']), lambda a, b: (b['x'], b['C']), 's_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1})', 'C-F')
    function_test(pop, lambda a, b: (a['x'], a['C'], a['h_prev'], b['phi']) if a['h_prev'] is not None else None, lambda a, b: (b['x'], b['C']),
                  's_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1}', 'C-F')
    # match.exact quote: C_{n+1} = f(C_n, h, weekday pair)
    function_test(pop, lambda a, b: (a['C'], a['gap'], (a['phi'], b['phi'])), lambda a, b: b['C'], 'C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n', 'C-C-F')
    function_test(pop, lambda a, b: (a['C'], a['h_prev'], (a['phi'], b['phi'])) if a['h_prev'] is not None else None, lambda a, b: b['C'],
                  'C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1}', 'C-C-F')
    # not requested, kept for the population example: z mod 7 = C − 1 and ΔC ≡ Δz (mod 7); M4 wordings
    ok = sum(1 for d in MEM[pop] if d['z'] % 7 == d['C'] - 1)
    row('C-ZMOD7', 'z mod 7 = C − 1 (z = K_r·rank + C − 1)', pop, ok, len(MEM[pop]), f'{ok}/{len(MEM[pop])}', 'HOLDS' if ok == len(MEM[pop]) else 'PARTIAL')
    ok = sum(1 for d in MEM[pop] if d['C'] not in d['x'])
    row('C-M4', 'C ∉ x', pop, ok, len(MEM[pop]), f'{ok}/{len(MEM[pop])}', 'HOLDS' if ok == len(MEM[pop]) else 'PARTIAL')
    ok = sum(1 for d in MEM[pop] if d['C'] <= d['x'][3])
    row('C-M4', 'C ≤ x₄', pop, ok, len(MEM[pop]), f'{ok}/{len(MEM[pop])}', 'HOLDS' if ok == len(MEM[pop]) else 'PARTIAL')

# T4 "5 witnesses": number of x values that repeat with different successors, per population, is in C-F above.
# 1981 quote: consecutive duplicate state
dup = [(a, b) for a, b in pairs('POP-ALL') if a['x'] == b['x'] and a['C'] == b['C']]
for a, b in dup:
    nx = D[b['i'] + 1]
    row('C-1981-DUP', 'consecutive identical s = (x, C)', 'POP-' + a['seg'], 1, 1,
        f"{a['date']} = {b['date']} = {a['x']}+{a['C']}; next {nx['date']} = {nx['x']}+{nx['C']}", 'FOUND',
        'F(s) = s would force the next state to equal s; it does not' if (nx['x'], nx['C']) != (b['x'], b['C']) else '')
log('consecutive identical states in the whole file:', len(dup))
# arithmetic quoted in a formula-10 statement
row('C-NVIABLE', 'C(37,6)·7 (S11 parameters N_A = 37, K = 7)', 'POP-S11', comb(37, 6) * 7, 1, f'{comb(37, 6)}·7 = {comb(37, 6) * 7}', 'COMPUTED')
row('C-NVIABLE', 'C(37,6)·8 (S10 parameters N_A = 37, K = 8)', 'POP-S10', comb(37, 6) * 8, 1, f'{comb(37, 6)}·8 = {comb(37, 6) * 8}', 'COMPUTED')

with open(os.path.join(RAW, 'verification.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    w.writerow(['check', 'variant', 'population', 'n_records', 'numerator', 'denominator', 'value', 'verdict', 'detail'])
    for i, r in enumerate(ROWS, start=2):
        w.writerow(r)
log('verification rows:', len(ROWS))
open(os.path.join(RAW, 'verify_log.txt'), 'w').write('\n'.join(LOG) + '\n')
