"""F3 - DIMENSIONS (exact). Affine dimension = rank over Q of [1 | coordinates] - 1.
Lower bound: rank mod p (two primes) -- a nonzero minor mod p is a nonzero integer. Upper bound: #columns minus the number of
integer kernel vectors checked EXACTLY on every row (the relations sum s = 31, a + b = 7, sum of one-hot phase = 1).
Exact when the two bounds meet (column 'exact').
Coordinates: s = (s0..s6) in Delta; C in 1..7; nominal w-factor as the anchored week point (a, 7-a) in 7*Delta_1, a = w for
w in {3,4} (Sat: (4,3), Tue: (3,4)); full phase factor Z/7 as the one-hot vector e_phase in Z^7 (rotation acts by cyclic shift)."""
import os, csv, datetime, warnings
warnings.filterwarnings('ignore')
import openpyxl
P = (2147483647, 2147483629)
def rank_mod(M, p):
    A = [[v % p for v in r] for r in M]; r = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]; iv = pow(A[r][c], p - 2, p); A[r] = [v * iv % p for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
        if r == len(A): break
    return r
def aff(points, kernels):
    M = [[1] + list(q) for q in points]
    ok = all(sum(a * b for a, b in zip(row, k)) == 0 for k in kernels for row in M)
    kr = rank_mod(kernels, P[0]) if kernels else 0
    r = [rank_mod(M, p) for p in P]
    return r[0] - 1, r[0] == r[1] == len(M[0]) - (kr if ok else 0)
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), [int(v) for v in r[2:8]], int(r[8])))
rows.sort()
seg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, r in enumerate(rows) if seg[r[0].isoformat()] == 'S11']
gap = lambda S: [S[0] - 1] + [S[j + 1] - S[j] - 1 for j in range(5)] + [37 - S[5]]
ph = lambda d: (d.weekday() - 1) % 7
E = [(gap(rows[i][1]), rows[i][2], (rows[i][0] - rows[i - 1][0]).days, ph(rows[i][0])) for i in idx]
oh = lambda p: [1 if j == p else 0 for j in range(7)]
kS = lambda pre, post: [-31] + [0] * pre + [1] * 7 + [0] * post                 # sum s - 31 = 0
kW = lambda pre: [-7] + [0] * pre + [1, 1]                                    # a + b - 7 = 0
kP = lambda pre: [-1] + [0] * pre + [1] * 7                                   # sum one-hot - 1 = 0
V = [[31 if j == i else 0 for j in range(7)] for i in range(7)]
print('(value, exact)')
print('Delta (7 vertices):', aff(V, [kS(0, 0)]))
print('C (1..7):', aff([[c] for c in range(1, 8)], []))
print('nominal w-factor {(4,3),(3,4)} in 7*Delta_1:', aff([[4, 3], [3, 4]], [kW(0)]))
print('7*Delta_1 (all 8 points):', aff([[a, 7 - a] for a in range(8)], [kW(0)]))
print('phase factor Z/7 (one-hot):', aff([oh(p) for p in range(7)], [kP(0)]))
Dn = [v + [c, a, 7 - a] for v in V for c in (1, 7) for a in (3, 4)]
print('D_nom = Delta x C x {(4,3),(3,4)} (products of vertices):', aff(Dn, [kS(0, 3), kW(8)]))
Dp = [v + [c] + oh(p) for v in V for c in (1, 7) for p in range(7)]
print('D_phase = Delta x C x Z/7 (products of vertices):', aff(Dp, [kS(0, 8), kP(8)]))
nomE = [e for e in E if (e[2], e[3]) in {(3, 0), (4, 4)}]
print(f'observed: s of all {len(E)} elements:', aff([e[0] for e in E], [kS(0, 0)]))
print('observed: (s, C) of all elements:', aff([e[0] + [e[1]] for e in E], [kS(0, 1)]))
print(f'observed: (s, C, (a,7-a)) of the {len(nomE)} elements inside D_nom:', aff([e[0] + [e[1], e[2], 7 - e[2]] for e in nomE], [kS(0, 3), kW(8)]))
print(f'observed: (s, C, one-hot phase) of all {len(E)} elements (inside D_phase):', aff([e[0] + [e[1]] + oh(e[3]) for e in E], [kS(0, 8), kP(8)]))
