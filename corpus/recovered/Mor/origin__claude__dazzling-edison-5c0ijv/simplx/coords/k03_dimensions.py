"""k03 - dimensions. Upper bound: when s0..s6 are all kept, the integer vector k=(-31,1,1,1,1,1,1,1,0,..) satisfies
[1|s] k = sum(s) - 31 = 0 exactly on every row (checked), so rank <= #columns - 1. Exact affine dimension = rank over Q of [1 | coordinates] minus 1.
Lemma: for an integer matrix, rank_Q >= rank mod p (a nonzero minor mod p is a nonzero integer) and rank_Q <= #columns;
so 'rank mod p = #columns' proves the exact rank over Q. Two primes are used.
Computed: affine dimension of Delta (its 7 vertices), of C (its value set), of w (its value set), of the product D
(product of the vertex sets), and of the OBSERVED S11 points, coordinate block by block."""
import os, csv, datetime, warnings
from itertools import product
warnings.filterwarnings('ignore')
import openpyxl
P = (2147483647, 2147483629)
def rank_mod(M, p):
    A = [[v % p for v in r] for r in M]; r = 0; m = len(A[0])
    for c in range(m):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]; iv = pow(A[r][c], p - 2, p); A[r] = [v * iv % p for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
        if r == len(A): break
    return r
def aff(points, kernel=None):
    """exact when lower bound (rank mod p) meets upper bound (#columns - #verified integer kernel vectors).
    kernel: integer vectors k with M k = 0 checked EXACTLY on every row (here only the simplex relation sum s - 31 = 0)."""
    M = [[1] + list(map(int, q)) for q in points]
    ks = [] if kernel is None else [kernel]
    ok = all(sum(a * b for a, b in zip(row, k)) == 0 for k in ks for row in M)
    r = [rank_mod(M, p) for p in P]
    upper = len(M[0]) - (len(ks) if ok else 0)
    return r[0] - 1, r[0] == r[1] == upper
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
gaps = lambda S: [S[0] - 1] + [S[j + 1] - S[j] - 1 for j in range(5)] + [37 - S[5]]
s = [gaps(rows[i][1]) for i in idx]; C = [rows[i][2] for i in idx]; w = [(rows[i][0] - rows[i - 1][0]).days for i in idx]
V = [[31 if j == i else 0 for j in range(7)] for i in range(7)]
print('affine dim of Delta (7 vertices in Z^7):', aff(V, [-31] + [1] * 7), ' [value, exact-by-lemma]')
print('affine dim of C (values 1..7):', aff([[c] for c in range(1, 8)]))
print('affine dim of w (observed values):', aff([[g] for g in sorted(set(w))]))
print('affine dim of D = Delta x C x w (products of vertices, s0..s6 kept):', aff([v + [c, g] for v in V for c in (1, 7) for g in (min(w), max(w))], [-31] + [1] * 7 + [0, 0]))
print('affine dim of observed s (s0..s6):', aff(s, [-31] + [1] * 7))
print('affine dim of observed s (s0..s5 only; s6 = 31 - sum):', aff([q[:6] for q in s]))
print('affine dim of observed (s, C):', aff([q + [c] for q, c in zip(s, C)], [-31] + [1] * 7 + [0]))
print('affine dim of observed (s, C, w):', aff([q + [c, g] for q, c, g in zip(s, C, w)], [-31] + [1] * 7 + [0, 0]))
print('affine dim of observed (s, C, w) restricted to w in {3,4}:', aff([q + [c, g] for q, c, g in zip(s, C, w) if g in (3, 4)], [-31] + [1] * 7 + [0, 0]))
