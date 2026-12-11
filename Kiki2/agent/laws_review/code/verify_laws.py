"""Independent checks of law claims against the raw data (stage2_colex_formal.csv, sha256 fd6e00da...).
usage: python3 -I verify_laws.py <stage2.csv>"""
import sys, csv, hashlib, datetime, math
from math import comb, log2
from collections import Counter, defaultdict
P = sys.argv[1]
print('sha256', hashlib.sha256(open(P, 'rb').read()).hexdigest())
R = []
for r in csv.DictReader(open(P)):
    x = tuple(sorted(int(r[k]) for k in 'Q W E R T y'.split()))
    d = datetime.date.fromisoformat(r['date'])
    R.append(dict(d=d, t=d.toordinal(), id=int(r['id']), seg=r['segment'], NA=int(r['N_A']), K=int(r['K']), x=x, C=int(r['Abc'])))
print('records', len(R))
segs = defaultdict(list)
for i, r in enumerate(R): segs[r['seg']].append(i)
def brk(seg, h): return h >= (7 if int(seg[1:]) >= 8 else 14)

# 1. M4 evidential weight (type II): records where the bound can bind, and expected violations if C were independent uniform in 1..K
print('\n[1] M4 evidential weight')
for s, k in [('S9', 5), ('S10', 4), ('S11', 4), ('S2', 2)]:
    I = segs[s]; K = R[I[0]]['K']
    bind = [i for i in I if R[i]['x'][k-1] < K]
    exp = sum((K - R[i]['x'][k-1]) / K for i in I if R[i]['x'][k-1] < K)
    viol = sum(1 for i in I if R[i]['C'] > R[i]['x'][k-1])
    print(f'  {s} C<=x{k}: records {len(I)}, binding-possible {len(bind)}, expected violations under independent uniform C {exp:.2f}, observed {viol}')
    if s == 'S9':
        b4 = [i for i in I if R[i]['x'][3] < K]; e4 = sum((K - R[i]['x'][3]) / K for i in b4); v4 = sum(1 for i in I if R[i]['C'] > R[i]['x'][3])
        print(f'  S9 C<=x4: binding-possible {len(b4)}, expected violations {e4:.2f}, observed {v4}')
tI = [i for i in range(len(R)) if R[i]['K'] == R[i]['NA']]
expI = sum(6 / R[i]['NA'] for i in tI)
print(f'  type I C notin x: records {len(tI)}, expected collisions if C uniform on 1..N_A {expI:.1f}, observed {sum(1 for i in tI if R[i]["C"] in R[i]["x"])}')

# 2. overlap |x_n & x_{n+1}| vs hypergeometric expectation (within regime, all transitions)
print('\n[2] overlap distribution vs independent random 6-sets (hypergeometric)')
obs = Counter(); exp = Counter()
for s, I in segs.items():
    NA = R[I[0]]['NA']
    for a, b in zip(I, I[1:]):
        obs[len(set(R[a]['x']) & set(R[b]['x']))] += 1
        for k in range(7): exp[k] += comb(6, k) * comb(NA - 6, 6 - k) / comb(NA, 6)
for k in range(7): print(f'  overlap {k}: observed {obs[k]}, expected {exp[k]:.2f}')

# 3. C_{n+1} == C_n vs 1/K (type II)
print('\n[3] C repeats')
for s in ['S9', 'S10', 'S11']:
    I = segs[s]; K = R[I[0]]['K']
    rep = sum(1 for a, b in zip(I, I[1:]) if R[a]['C'] == R[b]['C'])
    print(f'  {s}: C_n+1==C_n {rep} of {len(I)-1}, expected {(len(I)-1)/K:.1f}')

# 4. P9: (rank mod K)+1 <= x4 vs (z mod K)+1 <= x4 in S11
print('\n[4] P9 rank vs z')
def rank(x): return sum(comb(v - 1, k) for k, v in enumerate(x, 1))
bad = []
for i in segs['S11']:
    r = R[i]; rk = rank(r['x']); z = r['K'] * rk + r['C'] - 1
    if (rk % 7) + 1 > r['x'][3]: bad.append((r['d'].isoformat(), r['id'], r['x'], r['C']))
    assert (z % 7) + 1 <= r['x'][3]
print('  with z: 1749/1749; with rank fails', len(bad), bad)

# 5. S3 repeated state and its two continuations
print('\n[5] S3 repeated state')
I = segs['S3']
for a, b in zip(I, I[1:]):
    if R[a]['x'] == R[b]['x'] and R[a]['C'] == R[b]['C']:
        c = I[I.index(b) + 1]
        for u, v in [(a, b), (b, c)]:
            h = R[v]['t'] - R[u]['t']
            print(f"  {R[u]['d']} id{R[u]['id']} {R[u]['x']},{R[u]['C']} -> {R[v]['d']} id{R[v]['id']} {R[v]['x']},{R[v]['C']}  phi(Sun=0) {R[u]['t']%7}->{R[v]['t']%7} h={h} floor(h/7)={h//7} year_change={R[u]['d'].year!=R[v]['d'].year}")
alls = Counter((r['x'], r['C']) for r in R)
print('  states occurring twice anywhere (all regimes):', [(k, v) for k, v in alls.items() if v > 1])
allx = Counter(r['x'] for r in R)
print('  x-sets occurring more than once:', sum(1 for v in allx.values() if v > 1))

# 6. MDL formula k*|S|*(log2 k+log2 7) (+7 log2 k for free start)
print('\n[6] description length')
def L(k, S, free=False): return k * S * (log2(k) + log2(7)) + (7 * log2(k) if free else 0)
for k, S in [(17, 15), (18, 15), (19, 15), (17, 16), (18, 16), (17, 17), (16, 17), (411, 16), (411, 17)]:
    print(f'  k={k} |S|={S}: {L(k,S):.0f} bits; free start {L(k,S,True):.0f}')
n11 = len(segs['S11'])
print('  1741*log2(16,211,398) =', round(1741 * log2(16211398)), '; 1741*log2(16,263,286) =', round(1741 * log2(16263286)), '; 1741*log2 7 =', round(1741 * log2(7)))

# 7. S11 AP1 blocks
print('\n[7] S11 blocks')
I = segs['S11']; starts = [0] + [j + 1 for j, (a, b) in enumerate(zip(I, I[1:])) if brk('S11', R[b]['t'] - R[a]['t'])]
sizes = [e - s for s, e in zip(starts, starts[1:] + [len(I)])]
print('  starts', starts, 'sizes', sizes, 'in-block transitions', sum(s - 1 for s in sizes))
