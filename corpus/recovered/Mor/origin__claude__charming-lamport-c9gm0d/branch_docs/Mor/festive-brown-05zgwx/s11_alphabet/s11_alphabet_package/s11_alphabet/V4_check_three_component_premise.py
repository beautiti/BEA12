# V4: checks the premise of the pasted critique ("s has three components, sum 31, so at most 528 / 435 distinct vectors")
# against the data. SYS = all QWERTY <= 37 and C <= 7 (owner's system). Exact integer arithmetic.
import warnings, datetime, math, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
from scipy.spatial import ConvexHull
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
S = []
for r in rows:
    x = sorted(int(r[k]) for k in range(2, 8)); c = int(r[8])
    if max(x) <= 37 and c <= 7: S.append((x[0] - 1,) + tuple(x[k + 1] - x[k] - 1 for k in range(5)) + (37 - x[5],))
A = np.array(S)
print("SYS vectors s:", len(S), "; number of components of s:", A.shape[1])
print("all entries integer and >= 0:", bool((A >= 0).all()), "; min per component:", A.min(0).tolist(), "; max per component:", A.max(0).tolist())
print("sum s = 31 on all vectors:", bool((A.sum(1) == 31).all()))
print("distinct vectors s:", len(set(S)))
print("premise check: nonnegative integer solutions of s1+s2+s3 = 31: C(33,2) =", math.comb(33, 2), "; with s_i >= 1: C(30,2) =", math.comb(30, 2))
print("actual space: nonnegative integer solutions of s0+...+s6 = 31: C(37,6) =", math.comb(37, 6), "; with all s_i >= 1: C(30,6) =", math.comb(30, 6))
M = [[Fr(int(v) - int(w)) for v, w in zip(row, A[0])] for row in A[1:]]
r = 0
for col in range(7):
    q = next((k for k in range(r, len(M)) if M[k][col] != 0), None)
    if q is None: continue
    M[r], M[q] = M[q], M[r]
    for k in range(len(M)):
        if k != r and M[k][col] != 0:
            f = M[k][col] / M[r][col]; M[k] = [a - f * b for a, b in zip(M[k], M[r])]
    r += 1
print("rank of the centred matrix (exact over Q): %d -> intrinsic affine dimension %d (7 components minus 1 linear constraint)" % (r, r))
H = ConvexHull(A[:, :6].astype(float))
print("convex hull of the s-cloud: vertices %d ; a 6-simplex has 7 vertices -> hull is a simplex: %s" % (len(H.vertices), len(H.vertices) == 7))
print("hull volume / volume of 31*Delta_6: %.4f" % (H.volume / (31 ** 6 / 720)))
print("cloud points / lattice points of 31*Delta_6: %d / %d = %.6f" % (len(set(S)), math.comb(37, 6), len(set(S)) / math.comb(37, 6)))
