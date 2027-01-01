"""k04 - is the system still described by a simplex after adding w? Exact integer arithmetic only.
 Definition: a k-simplex is the convex hull of k+1 affinely independent points; it has exactly k+1 vertices, and every point
 has UNIQUE barycentric coordinates. The number of vertices is invariant under any affine bijection, so a polytope with more
 than dim+1 vertices is not a simplex in any affine coordinates.
 (a) Delta: 7 vertices 31e_i, affinely independent; barycentric coordinates of every observed s are s/31 (unique).
 (b) D = Delta x [1,7]_C x [w_min,w_max]: conv(D) = conv(P), P = products of vertices (7 x 2 x 2 = 28 points), because every
     point of each factor is a convex combination of that factor's vertices. Each p in P is proved a vertex by a certificate:
     a linear functional that is maximal at p and strictly smaller at the 27 other points of P.
 (c) explicit affine dependency among vertices (simplex vertices must be independent).
 (d) the same for w in {3,4}, and for the Tuesday-anchored week (a, 7-a), a in {3,4} i.e. inside the 1-simplex 7*Delta_1.
 (e) every fibre Delta x {(C,w)} is a 6-simplex."""
import os, csv, datetime, warnings
from fractions import Fraction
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
    return r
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
s = [gaps(rows[i][1]) for i in idx]; w = [(rows[i][0] - rows[i - 1][0]).days for i in idx]
V = [[31 if j == i else 0 for j in range(7)] for i in range(7)]
# (a)
rV = rank_mod([[1] + v for v in V], P[0])
bary = all(sum(Fraction(q[i], 31) * V[i][j] for i in range(7)) == q[j] for q in s for j in range(7))
print(f'(a) Delta: vertices 7; rank [1|vertices] = {rV} (= 7 -> affinely independent); dimension {rV - 1}; '
      f'barycentric coords s/31 reproduce all {len(s)} observed s: {bary}; sum of coords = 1 for all: {all(sum(q) == 31 for q in s)}')
def vertex_report(name, P_, wsign_vals):
    """P_: list of (i, c, g) -> point; certificate functional 1000*s_i + sc*C + sg*w with signs from the extreme values."""
    pts = {(i, c, g): V[i] + [c, g] for i in range(7) for c in (1, 7) for g in wsign_vals}
    ok = 0
    for (i, c, g), p in pts.items():
        f = [1000 if j == i else 0 for j in range(7)] + [1 if c == 7 else -1, 1 if g == max(wsign_vals) else -1]
        val = lambda q: sum(a * b for a, b in zip(f, q))
        others = [val(q) for k, q in pts.items() if k != (i, c, g)]
        ok += all(val(p) > o for o in others)
    dim = rank_mod([[1] + q for q in pts.values()], P[0]) - 1
    print(f'{name}: generating points {len(pts)}; certified vertices {ok}; dimension {dim}; a {dim}-simplex has {dim + 1} vertices '
          f'-> simplex: {ok == dim + 1}')
    a, b, c2, d2 = pts[(0, 1, wsign_vals[0])], pts[(1, 7, wsign_vals[0])], pts[(0, 7, wsign_vals[0])], pts[(1, 1, wsign_vals[0])]
    print(f'    affine dependency among vertices: v(0,C=1) + v(1,C=7) = v(0,C=7) + v(1,C=1) (same w): '
          f'{[x + y for x, y in zip(a, b)] == [x + y for x, y in zip(c2, d2)]}')
# (b),(c)
vertex_report(f'(b) D_obs = Delta x [1,7] x [{min(w)},{max(w)}]', None, [min(w), max(w)])
vertex_report('(d1) D_34 = Delta x [1,7] x {3,4}', None, [3, 4])
# (d2) Tuesday-anchored week (a, 7-a): points (31e_i, a, 7-a)
pts = {(i, a): V[i] + [a, 7 - a] for i in range(7) for a in (3, 4)}
cert = 0
for (i, a), p in pts.items():
    f = [1000 if j == i else 0 for j in range(7)] + [1 if a == 4 else -1, 0]
    v = lambda q: sum(x * y for x, y in zip(f, q))
    cert += all(v(p) > v(q) for k, q in pts.items() if k != (i, a))
dim = rank_mod([[1] + q for q in pts.values()], P[0]) - 1
print(f'(d2) Delta x {{(4,3),(3,4)}} (week composition in 7*Delta_1, no C): points {len(pts)}; certified vertices {cert}; dimension {dim}; '
      f'simplex needs {dim + 1} vertices -> simplex: {cert == dim + 1}')
seg1 = rank_mod([[1, 3, 4], [1, 4, 3]], P[0]) - 1
print(f'      the week factor alone {{(3,4),(4,3)}}: dimension {seg1}, 2 vertices -> it IS a 1-simplex: {seg1 + 1 == 2}')
# (e) fibres
fib = rank_mod([[1] + v + [5, 3] for v in V], P[0])
print(f'(e) fibre Delta x {{(C=5, w=3)}}: rank [1|vertices] = {fib} -> 7 affinely independent vertices, a 6-simplex: {fib == 7}')
print('ANSWER: Delta (the S-component) is a 6-simplex; D = Delta x C x w is a product of a simplex with two segments, it has')
print('        more vertices than dim+1, hence it is NOT a simplex in any affine coordinates; the simplex describes each fibre.')
