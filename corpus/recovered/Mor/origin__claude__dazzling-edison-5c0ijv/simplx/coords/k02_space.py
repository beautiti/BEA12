"""k02 - the lattice-point space of the coordinates of k01, proved by complete enumeration, and the base space D with the
structure of every component written out. Self-contained (reads the raw file again).
 Delta: the map S=(S1<..<S6) subset [37] -> s=(S1-1, S2-S1-1, ..., S6-S5-1, 37-S6) in Z>=0^7 with sum 31 is checked to be
        a BIJECTION onto {s in Z>=0^7 : sum s = 31} by enumerating ALL 6-subsets of [37] and ALL such s independently.
 C:     the set of Abc values; structure = chain (order); addition is not used.
 w:     days since the previous draw; structure = positive integers with order and addition (sums of consecutive w are
        elapsed days - checked); the observed value set G and the two-value model {3,4} are both written out."""
import os, csv, datetime, warnings
from itertools import combinations
from collections import Counter
from math import comb
warnings.filterwarnings('ignore')
import openpyxl
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), sorted(int(v) for v in r[2:8]), int(r[8])))
rows.sort()
seg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, r in enumerate(rows) if seg[r[0].isoformat()] == 'S11']
N, K = 37, 6
def gaps(S): return (S[0] - 1,) + tuple(S[j + 1] - S[j] - 1 for j in range(K - 1)) + (N - S[-1],)
def inv(s):
    out, acc = [], 0
    for j in range(K):
        acc += s[j]; out.append(acc + j + 1)
    return out
# (A) full enumeration of 6-subsets
img = set(); bad = 0
for S in combinations(range(1, N + 1), K):
    s = gaps(S)
    if min(s) < 0 or sum(s) != N - K or inv(s) != list(S): bad += 1
    img.add(s)
print(f'6-subsets of [{N}] enumerated: {comb(N, K)}; images with s>=0, sum={N-K}, and inverse(s)=S failing: {bad}; distinct images: {len(img)}')
# (B) independent enumeration of the lattice points of 31*Delta_6
def comps(total, parts):
    if parts == 1: yield (total,); return
    for a in range(total + 1):
        for rest in comps(total - a, parts - 1): yield (a,) + rest
L = set(comps(N - K, K + 1))
print(f'lattice points {{s in Z>=0^7 : sum s = {N-K}}} enumerated: {len(L)}; equal to the image set: {L == img}; C(37,6) = {comb(37, 6)}')
print('vertices of the simplex (points with one nonzero coordinate):', sorted(p for p in L if sum(1 for v in p if v) == 1))
# observed S11 states in Delta
obs = [gaps(rows[i][1]) for i in idx]
print('S11 states mapped into Delta:', len(obs), '; all in the lattice set:', all(p in L for p in obs), '; distinct:', len(set(obs)))
# C
Cv = sorted({rows[i][2] for i in idx}); print('C component: value set', Cv, '; |C| =', len(Cv), '; structure: chain', ' < '.join(map(str, Cv)))
# w
w = [(rows[i][0] - rows[i - 1][0]).days for i in idx]
G = sorted(set(w))
print('w component: observed value set G =', G, '; |G| =', len(G))
print('w additivity: sum of w over S11 =', sum(w), '; date(last S11) - date(predecessor of first) =',
      (rows[idx[-1]][0] - rows[idx[0] - 1][0]).days, '; equal:', sum(w) == (rows[idx[-1]][0] - rows[idx[0] - 1][0]).days)
n34 = sum(1 for v in w if v in (3, 4))
print(f'states with w in {{3,4}}: {n34}; with w outside {{3,4}}: {len(w) - n34}')
dL = len(L)
print(f'|D_obs| = |Delta| x |C| x |G| = {dL} x {len(Cv)} x {len(G)} = {dL * len(Cv) * len(G)}')
print(f'|D_34|  = |Delta| x |C| x |{{3,4}}| = {dL} x {len(Cv)} x 2 = {dL * len(Cv) * 2}')
