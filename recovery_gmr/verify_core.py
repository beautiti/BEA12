"""Independent re-run of core S-system checks on the raw colex table.
Regimes are renamed S1..S11 -> GMR1..GMR11. Input: stage2_colex_formal.csv (4,558 rows)."""
import csv, sys, datetime as dt
from math import comb
rows = list(csv.DictReader(open(sys.argv[1])))
G = lambda s: 'GMR' + s[1:]
R = []
for r in rows:
    x = tuple(int(r[k]) for k in 'QWERTy'); C = int(r['Abc'])
    R.append(dict(t=dt.date.fromisoformat(r['date']).toordinal(), d=r['date'], id=int(r['id']),
                  g=G(r['segment']), NA=int(r['N_A']), K=int(r['K']), x=x, C=C))
out = []; P = lambda *a: out.append(' '.join(str(v) for v in a))
n = len(R); P('records', n, 'transitions', n - 1)
# Z1
phi = lambda t: (t - 1) % 7  # Monday=0 with proleptic ordinal (0001-01-01 is Monday -> ordinal 1)
z1 = sum((phi(R[i+1]['t']) - phi(R[i]['t']) - (R[i+1]['t'] - R[i]['t'])) % 7 == 0 for i in range(n-1))
P('Z1 phi_{n+1}=phi_n+h_n mod 7:', f'{z1}/{n-1}')
# regimes contiguous
segs = []
for r in R:
    if not segs or segs[-1][0] != r['g']: segs.append([r['g'], r['d'], r['d'], 0, r['NA'], r['K']])
    segs[-1][2] = r['d']; segs[-1][3] += 1
P('regime segments', len(segs), 'distinct', len({s[0] for s in segs}))
for s in segs: P('  ', *s)
P('boundary transitions', sum(R[i]['g'] != R[i+1]['g'] for i in range(n-1)))
# M1, M3, S1/S2 sums
def m_of(x, C, NA):
    y = sorted(x + (C,)); return [y[0]-1] + [y[i]-y[i-1] for i in range(1, 7)] + [NA - y[6]]
def g_of(x, NA): return [x[0]-1] + [x[i]-x[i-1]-1 for i in range(1, 6)] + [NA - x[5]]
ok = sum(all(x < y for x, y in zip(r['x'], r['x'][1:])) and all(k+1 <= r['x'][k] <= r['NA']-6+k+1 for k in range(6)) for r in R)
P('M1:', f'{ok}/{n}')
P('M3 1<=C<=K:', f"{sum(1 <= r['C'] <= r['K'] for r in R)}/{n}")
P('S1 sum g = N_A-6:', f"{sum(sum(g_of(r['x'], r['NA'])) == r['NA']-6 for r in R)}/{n}")
P('S2 sum m = N_A-1:', f"{sum(sum(m_of(r['x'], r['C'], r['NA'])) == r['NA']-1 for r in R)}/{n}")
rank = lambda x: sum(comb(x[k]-1, k+1) for k in range(6))
P('S4 z mod K = C-1:', f"{sum((r['K']*rank(r['x'])+r['C']-1) % r['K'] == r['C']-1 for r in R)}/{n}")
j = lambda r: sum(v < r['C'] for v in r['x'])
# M4
for g in ('GMR9', 'GMR10', 'GMR11'):
    sub = [r for r in R if r['g'] == g]
    P(f'{g}: n={len(sub)} max j={max(j(r) for r in sub)} C<=x4: {sum(r["C"] <= r["x"][3] for r in sub)} C<=x5: {sum(r["C"] <= r["x"][4] for r in sub)}')
T1 = [r for r in R if r['K'] == r['NA']]
P('Type I (K=N_A) C not in x:', f"{sum(r['C'] not in r['x'] for r in T1)}/{len(T1)}")
# ---- GMR11 ----
S = [r for r in R if r['g'] == 'GMR11']; m = len(S)
P('GMR11 records', m, 'transitions', m-1, 'distinct states', len({(r['x'], r['C']) for r in S}))
dup = [r for r in S if r['C'] in r['x']]; P('GMR11 C in x (collision):', len(dup))
same = [i for i in range(m-1) if j(S[i]) == j(S[i+1])]
P('GMR11 j_{n+1}=j_n:', f'{len(same)}/{m-1}', ' j changes:', m-1-len(same))
L1 = lambda a, b: sum(abs(u-v) for u, v in zip(a, b))
def ys(r): return sorted(r['x'] + (r['C'],))
viol = eq = eq_same = 0
for i in range(m-1):
    a, b = S[i], S[i+1]
    lhs = L1(ys(a), ys(b)); rhs = L1(a['x'], b['x']) + abs(a['C']-b['C'])
    viol += lhs > rhs; eq += lhs == rhs; eq_same += (lhs == rhs and i in same)
P('GMR11 non-expansion ||dy||<=||dx||+|dC| violations:', viol, f'/ {m-1}', ' equality:', eq, ' equality & same j:', eq_same, f'/{len(same)}')
# blocks (A1a: regime change, or h>=7 in GMR8-11 / h>=14 in GMR1-7)
def brk(i):
    h = R[i+1]['t'] - R[i]['t']; g = R[i+1]['g']
    return R[i]['g'] != g or h >= (7 if int(g[3:]) >= 8 else 14)
starts = [0] + [i+1 for i in range(n-1) if brk(i)]
lens = [b - a for a, b in zip(starts, starts[1:] + [n])]
i0 = next(i for i, r in enumerate(R) if r['g'] == 'GMR11')
P('GMR11 block lengths:', [L for s, L in zip(starts, lens) if s >= i0])
bl = {}; 
for k, (s, L) in enumerate(zip(starts, lens)):
    for q in range(s, s+L): bl[q] = k
inb = [q for q in range(i0, n-1) if bl[q] == bl[q+1]]
P('GMR11 within-block transitions:', len(inb), ' j kept within blocks:', sum(j(R[q]) == j(R[q+1]) for q in inb))
P('all-regime blocks:', len(lens), ' gaps (h>=thr, no regime change):', sum(1 for i in range(n-1) if brk(i) and R[i]['g'] == R[i+1]['g']))
print('\n'.join(out))
