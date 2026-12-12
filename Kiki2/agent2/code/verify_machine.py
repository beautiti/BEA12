"""AGENT2 verification on the raw records (S11, 1,749 rows): recomputes, from 06_records_full.csv only,
the objects used in AGENT2_MACHINE_CONDITIONS.md.  Usage: python3 -I verify_machine.py <06_records_full.csv>
Coding: phi is converted to Tue=0 (as in 10_identity.py / A7_skew_product.py); h of the first row = 4
(distance to the previous file row 2011-03-01, as printed in 10_identity.txt line 33)."""
import csv, sys, itertools, collections, math
import numpy as np
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')))
n = len(R)
phi = [(int(r['phi']) - 2) % 7 for r in R]                      # Sun=0 -> Tue=0
h = [4] + [int(r['h']) for r in R[1:]]
x = [tuple(map(int, r['x'].split())) for r in R]
C = [int(r['C']) for r in R]
print('E0 rows', n, '; first', R[0]['date'], '; last', R[-1]['date'])
# --- SFT base: base law and the admissible-successor rule
print('E1 base law phi_{t+1} = phi_t + h_{t+1} mod 7 on', sum(phi[t+1] == (phi[t] + h[t+1]) % 7 for t in range(n-1)), 'of', n-1, 'steps')
base = list(zip(phi, h)); cells = sorted(set(base))
used = set(zip(base, base[1:]))
law = {(a, b) for a in cells for b in cells if (a[0] + b[1]) % 7 == b[0]}
print('E2 occupied base cells', len(cells), '; used pairs', len(used), '; law-admissible pairs on occupied cells', len(law),
      '; used but not admissible', len(used - law), '; admissible but unused', len(law - used))
succ = collections.defaultdict(set)
for a, b in zip(base, base[1:]): succ[a].add(b)
print('E3 occupied cells with >=1 observed successor', sum(1 for c in cells if succ[c]), 'of', len(cells),
      '; cell of last record', base[-1], 'has successors', len(succ[base[-1]]))
nh = collections.defaultdict(set)
for t in range(n-1): nh[base[t]].add(h[t+1])
print('E4 base cells whose next h is unique', sum(len(v) == 1 for v in nh.values()), 'of', len(nh))
# --- admissible next cells under the law alone, per occupied cell (permission set size)
adm = {a: sorted(b for b in cells if (a[0] + b[1]) % 7 == b[0]) for a in cells}
print('E5 law-admissible successor-set sizes per occupied cell (min,max)', min(map(len, adm.values())), max(map(len, adm.values())),
      '; every observed successor inside the admissible set:', all(b in adm[a] for a, b in used))
# --- regime word = 1-block code of the base cell (rule of 10_identity.py line 157-160)
def reg(p, hh):
    if (p, hh) in ((0, 3), (4, 4)): return '1'
    if hh == 2: return '2'
    return '3'
w = ''.join(reg(*b) for b in base)
print('E6 regime word: 1-block code of base cell; counts', dict(collections.Counter(w)))
allowed = {k: set(w[i:i+k] for i in range(n-k+1)) for k in range(1, 9)}
mfw = [u for k in range(2, 8) for u in map(''.join, itertools.product('123', repeat=k))
       if u not in allowed[k] and u[1:] in allowed[k-1] and u[:-1] in allowed[k-1]]
print('E7 minimal forbidden words (<=7):', len(mfw), mfw[:6], '; complexity p(k) k=1..7', [len(allowed[k]) for k in range(1, 8)])
def lam_order(k):
    V = sorted(allowed[k]); ix = {v: i for i, v in enumerate(V)}; A = np.zeros((len(V),)*2)
    for u in V:
        for v in V:
            if u[1:] == v[:-1] and (u + v[-1]) in allowed[k+1]: A[ix[u], ix[v]] = 1
    return max(abs(np.linalg.eigvals(A)))
print('E8 SFT of order k+1 on regime word, spectral radius, k=1..5:', [round(lam_order(k), 6) for k in range(1, 6)])
Ab = np.zeros((len(cells),)*2); ci = {c: i for i, c in enumerate(cells)}
for a, b in used: Ab[ci[a], ci[b]] = 1
lb = max(abs(np.linalg.eigvals(Ab))); print('E9 edge-shift of base graph: lambda', round(lb, 6), '; log', round(math.log(lb), 6))
# --- fibre: specification M4 and the permission set of the next C
print('E10 M4 (C <= x4) holds on', sum(c <= xx[3] for c, xx in zip(C, x)), 'of', n)
tot = 0
for xs in itertools.combinations(range(1, 38), 6):
    tot += sum(1 for c in range(1, 8) if c <= xs[3])
print('E11 |D| =', 7*math.comb(37, 6), '; |D after M4| =', tot, '; removed', 7*math.comb(37, 6) - tot)
# --- nonblocking of the construction language on the 1,749 rows (cylinder sizes of every prefix)
chains = [[math.comb(37, 6)] + [math.comb(37 - xx[k], 5 - k) for k in range(6)] for xx in x]
print('E12 rows whose every prefix cylinder |[x1..xk]| >= 1:', sum(all(v >= 1 for v in ch) for ch in chains), 'of', n,
      '; rows whose chain ends in exactly 1:', sum(ch[-1] == 1 for ch in chains), '; example row 0', x[0], chains[0])
print('E13 every x_k inside its prefix window [x_(k-1)+1, 31+k]:', sum(all(((xx[k-1] if k else 0) + 1) <= xx[k] <= 32 + k for k in range(6)) for xx in x), 'of', n)
# --- full shift on C, cylinder sets of length 2
M = collections.Counter(zip(C, C[1:]))
print('E14 C 2-cylinders [ab] nonempty', len(M), 'of 49 ; min count', min(M.values()))
# --- two copies of the input run in parallel: positions with the same input letter b_{t+1}, different output C_{t+1}
out = collections.defaultdict(set)
for t in range(n-1): out[base[t+1]].add(C[t+1])
print('E15 input letters (base cell of t+1) carrying >1 output C_{t+1}:', sum(len(v) > 1 for v in out.values()), 'of', len(out))
pairs = collections.Counter()
for t in range(n-1): pairs[base[t+1]] += 1
same_in = sum(v*(v-1)//2 for v in pairs.values())
diff_out = 0
bycell = collections.defaultdict(list)
for t in range(n-1): bycell[base[t+1]].append(C[t+1])
for v in bycell.values():
    cnt = collections.Counter(v); m = len(v); diff_out += m*(m-1)//2 - sum(c*(c-1)//2 for c in cnt.values())
print('E16 pairs of steps (two copies) reading the same input letter:', same_in, '; of them with different output:', diff_out)
# --- step-level event and trajectory-level event
st = set(zip(base, x, C)); print('E17 distinct full states (b,x,C):', len(st), 'of', n, '; distinct steps (state,next state):', len(set(zip(zip(base, x, C), list(zip(base, x, C))[1:]))))
brk = [t for t in range(1, n) if h[t] >= 7]
print('E18 steps with h>=7 (block boundaries):', len(brk), [(t, h[t]) for t in brk])
