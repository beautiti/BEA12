"""F2 - THE COORDINATES IN THE LATTICE-POINT SPACE; THE BASE SPACE AND THE STRUCTURE OF EACH COMPONENT (exact, exhaustive).
 T1  Lambda = {S subset [37], |S| = 6} and Delta = {s in Z>=0^7 : sum s = 31} are in bijection by
     s(S) = (S1-1, S2-S1-1, ..., S6-S5-1, 37-S6); verified by enumerating ALL of Lambda and ALL of Delta.
 T2  componentwise order on S (S <= S' iff S_k <= S'_k for all k) makes Lambda a lattice: componentwise min/max of two
     strictly increasing tuples is strictly increasing (proof: min(a_k,b_k) < min(a_{k+1},b_{k+1}) since a_k<a_{k+1}, b_k<b_{k+1};
     same for max). Checked exhaustively on all pairs of Lambda(6,12) and on all pairs of the S11 elements. Distributive, being a
     sublattice of the product of chains Z^6; distributivity checked exhaustively on all triples of Lambda(3,9).
     Rank function rk(S) = sum S - 21, range 0..186.
 T3  C = {1..7} is a chain.
 T4  the w factor: anchored week compositions 7*Delta_1 = {(a, 7-a) : a = 0..7}; the grid reading is the point (4,3).
     In the nominal factor W = {3, 4} the gap and the phase determine each other: w = 3 <-> Tue, w = 4 <-> Sat.
 Base spaces: D_nom = Delta x C x {3,4};  D_phase = Delta x C x Z/7 (every element lies here)."""
import os, csv, datetime, warnings
from itertools import combinations
from math import comb
warnings.filterwarnings('ignore')
import openpyxl
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), tuple(int(v) for v in r[2:8]), int(r[8])))
rows.sort()
seg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, r in enumerate(rows) if seg[r[0].isoformat()] == 'S11']
N, K = 37, 6
gap = lambda S: (S[0] - 1,) + tuple(S[j + 1] - S[j] - 1 for j in range(K - 1)) + (N - S[-1],)
def inv(s):
    acc, out = 0, []
    for j in range(K): acc += s[j]; out.append(acc + j + 1)
    return tuple(out)
# T1
img = set(); bad = 0
for S in combinations(range(1, N + 1), K):
    s = gap(S); bad += (min(s) < 0 or sum(s) != 31 or inv(s) != S); img.add(s)
def comps(t, p):
    if p == 1: yield (t,); return
    for a in range(t + 1):
        for r in comps(t - a, p - 1): yield (a,) + r
L = set(comps(31, 7))
print(f'T1: |Lambda| = {comb(N, K)} enumerated; failures (s<0, sum!=31, inverse!=S): {bad}; distinct images {len(img)}; '
      f'|Delta| enumerated independently {len(L)}; image == Delta: {img == L}')
print('    vertices of Delta:', sorted(p for p in L if sum(1 for v in p if v) == 1))
el = [rows[i][1] for i in idx]
print(f'    the {len(el)} S11 elements: s(S) in Delta for all: {all(gap(S) in L for S in el)}; distinct points: {len(set(map(gap, el)))}')
# T2
def closed(A):
    bad = 0
    for x, y in combinations(A, 2):
        m = tuple(map(min, x, y)); M = tuple(map(max, x, y))
        bad += not (all(m[j] < m[j + 1] for j in range(len(m) - 1)) and all(M[j] < M[j + 1] for j in range(len(M) - 1)))
    return bad
L12 = list(combinations(range(1, 13), 6))
print(f'T2: meet/join closure failures on all {comb(len(L12), 2)} pairs of Lambda(6,12): {closed(L12)}; '
      f'on all {comb(len(el), 2)} pairs of S11 elements: {closed(el)}')
L39 = list(combinations(range(1, 10), 3)); db = 0
mt = lambda x, y: tuple(map(min, x, y)); jn = lambda x, y: tuple(map(max, x, y))
for x in L39:
    for y in L39:
        for z in L39:
            db += mt(x, jn(y, z)) != jn(mt(x, y), mt(x, z))
print(f'    distributivity failures on all {len(L39) ** 3} triples of Lambda(3,9): {db}')
rk = [sum(S) - 21 for S in combinations(range(1, N + 1), K)]
print(f'    rank rk(S) = sum S - 21 on Lambda(6,37): min {min(rk)}, max {max(rk)}')
# T3
Cv = sorted({rows[i][2] for i in idx})
print('T3: C value set', Cv, '; chain:', all(Cv[j] < Cv[j + 1] for j in range(len(Cv) - 1)))
# T4
W7 = [(a, 7 - a) for a in range(8)]
print('T4: anchored week compositions 7*Delta_1:', W7, '; |7*Delta_1| =', len(W7), '; grid point (4,3) in it:', (4, 3) in W7)
TUE = 1; ph = lambda d: (d.weekday() - TUE) % 7
pairs = {((rows[i][0] - rows[i - 1][0]).days, ph(rows[i][0])) for i in idx}
nom = {(3, 0), (4, 4)}
print('    on elements with (w, phase) in the nominal set {(3,Tue),(4,Sat)}: w determines phase and phase determines w:',
      all(((w == 3) == (p == 0)) for (w, p) in pairs & nom))
inD = sum(1 for i in idx if ((rows[i][0] - rows[i - 1][0]).days, ph(rows[i][0])) in nom)
print(f'BASE SPACES: |D_nom| = |Delta| x |C| x |{{3,4}}| = {len(L)} x {len(Cv)} x 2 = {len(L) * len(Cv) * 2}; '
      f'S11 elements inside D_nom: {inD}; outside D_nom: {len(idx) - inD}')
print(f'             |D_phase| = |Delta| x |C| x |Z/7| = {len(L)} x {len(Cv)} x 7 = {len(L) * len(Cv) * 7}; S11 elements inside: {len(idx)}')
