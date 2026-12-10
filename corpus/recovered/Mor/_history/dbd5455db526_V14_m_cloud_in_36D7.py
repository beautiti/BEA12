# V14: the observed cloud in the merged simplex 36*Delta_7: m = A y + b, y = sorted(QWERTY + [C]), SYS = 2,505 records.
# Same measures as V6 did for s in 31*Delta_6: sanity, affine rank, lattice index (Smith normal form, own + sympy),
# vertices present, zero patterns, convex hull volume ratio, share of lattice points.
import warnings, math, itertools
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import openpyxl, sympy, numpy as np
from sympy.matrices.normalforms import smith_normal_form
from scipy.spatial import ConvexHull
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [([int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows if max(int(r[k]) for k in range(2, 8)) <= 37 and int(r[8]) <= 7]
M = []
for x, c in SYS:
    y = sorted(x + [c]); M.append([y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]])
n = len(M); N36 = math.comb(43, 7)
print("SYS %d ; m has 8 parts >= 0 with sum 36: %d of %d ; distinct m: %d" % (n, sum(min(m) >= 0 and sum(m) == 36 for m in M), n, len({tuple(m) for m in M})))
def rank_Q(Mx):
    Mx = [[Fr(v) for v in r] for r in Mx]; r = 0
    for col in range(len(Mx[0])):
        p = next((i for i in range(r, len(Mx)) if Mx[i][col] != 0), None)
        if p is None: continue
        Mx[r], Mx[p] = Mx[p], Mx[r]
        for i in range(len(Mx)):
            if i != r and Mx[i][col] != 0:
                f = Mx[i][col] / Mx[r][col]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[r])]
        r += 1
    return r
print("(1) affine rank of the m-cloud: rank([M|1]) - 1 = %d (maximum 7)" % (rank_Q([m + [1] for m in M]) - 1))
D = [[a - b for a, b in zip(m, M[0])] for m in M[1:]]
def hermite_rows(Mx):
    Mx = [r[:] for r in Mx if any(r)]; basis = []
    for c in range(len(Mx[0])):
        while True:
            nz = [r for r in Mx if r[c] != 0]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[c])); p = nz[0]
            Mx = [r if r is p or r[c] == 0 else [a - (r[c] // p[c]) * b for a, b in zip(r, p)] for r in Mx]
            Mx = [r for r in Mx if any(r)]
        nz = [r for r in Mx if r[c] != 0]
        if nz: basis.append(nz[0]); Mx = [r for r in Mx if r is not nz[0]]
    return basis
B = hermite_rows(D)
S = smith_normal_form(sympy.Matrix(B), domain=sympy.ZZ); inv = sorted(abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i] != 0)
g = 0
for cols in itertools.combinations(range(8), len(B)): g = math.gcd(g, int(sympy.Matrix([[r[c] for c in cols] for r in B]).det()))
print("(2) lattice index of the differences (Smith normal form, sympy): invariant factors %s ; product %d ; gcd of maximal minors %d" % (inv, math.prod(inv), g))
print("(3) vertices of 36*Delta_7 present (a part equal to 36): %d of 8 ; largest part %d" % (sum(max(m) == 36 for m in M), max(max(m) for m in M)))
Z = {tuple(int(v == 0) for v in m) for m in M}
print("(4) zero patterns: %d of 255 ; by number of zero parts: %s" % (len(Z), {k: sum(1 for z in Z if sum(z) == k) for k in range(8)}))
H = ConvexHull(np.array([m[:7] for m in M], float))
vol = 36 ** 7 / math.factorial(7)
print("(5) convex hull of the m-cloud (coordinates m0..m6): vertices %d ; volume %.1f ; volume of 36*Delta_7 %.1f ; ratio %.4f" % (len(H.vertices), H.volume, vol, H.volume / vol))
print("(6) cloud points / lattice points of 36*Delta_7: %d / %d = %.7f ; / image of the merge 10898616 = %.7f" % (n, N36, n / N36, n / 10898616))
