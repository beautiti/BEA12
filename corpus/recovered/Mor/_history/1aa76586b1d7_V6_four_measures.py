# V6: four measures on the 2,505 points of the system, as specified by the owner.
#   Input : R1/data/jspreadsheet.xlsx. The system = records with all QWERTY values <= 37 and Abc <= 7 (2,505 records).
#           s = 7 gaps of QWERTY: s1 = Q-1, s2 = W-Q-1, s3 = E-W-1, s4 = R-E-1, s5 = T-R-1, s6 = y-T-1, s7 = 37-y.
#   Writes: X_2505x7.csv (the matrix X, one row per record, with id and date for checking).
#   Measures: (1) affine rank of D = X - x0 ; (2) lattice index = product of the non-zero invariant factors of the Smith
#   normal form of D (and of D in the basis e_i - e_{i+1}) ; (3) simplex vertices present (unique rows with max = 31) ;
#   (4) zero patterns (unique rows of X == 0).
#   Exact integer / rational arithmetic only. Run from the repository root:  python3 s11_alphabet/V6_four_measures/V6_four_measures.py
import sys, os, csv, hashlib, datetime, warnings
from fractions import Fraction
warnings.filterwarnings("ignore")
import openpyxl
SRC = "R1/data/jspreadsheet.xlsx"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "X_2505x7.csv")
print("python", sys.version.split()[0], "; input", SRC, "sha256", hashlib.sha256(open(SRC, "rb").read()).hexdigest())

# ---------------- 0. input ----------------
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]
recs = sorted((as_date(r[1]), int(r[0]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows)
X, meta = [], []
for d, rid, q, c in recs:
    if max(q) > 37 or c > 7: continue
    x = sorted(q)
    X.append([x[0] - 1, x[1] - x[0] - 1, x[2] - x[1] - 1, x[3] - x[2] - 1, x[4] - x[3] - 1, x[5] - x[4] - 1, 37 - x[5]])
    meta.append((rid, str(d)))
with open(OUT, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "date", "s1", "s2", "s3", "s4", "s5", "s6", "s7"])
    for (rid, d), r in zip(meta, X): w.writerow([rid, d] + r)
print("records in file: %d ; X: %d rows x %d columns (int) ; written to %s, sha256 %s"
      % (len(recs), len(X), len(X[0]), os.path.basename(OUT), hashlib.sha256(open(OUT, "rb").read()).hexdigest()))

# ---------------- sanity check ----------------
neg = [i for i, r in enumerate(X) if min(r) < 0]
bad = [i for i, r in enumerate(X) if sum(r) != 31]
print("\nSANITY: rows with some s_i < 0: %d ; rows with sum != 31: %d" % (len(neg), len(bad)))
if neg or bad or len(X) != 2505:
    print("SANITY FAILED -> stop"); sys.exit(1)
print("SANITY PASSED: all 2505 rows have s_i >= 0 for i = 1..7 and row sum = 31")

# ---------------- 1. affine rank ----------------
x0 = X[0]
D = [[a - b for a, b in zip(r, x0)] for r in X[1:]]
def rank_Q(M):
    M = [[Fraction(v) for v in r] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
ar = rank_Q(D)
print("\n(1) AFFINE RANK: reference x0 = X[0] = %s (id %s, %s) ; D = X - x0 has %d rows x 7 ; rank(D) over Q = %d (maximum possible 6)"
      % (x0, meta[0][0], meta[0][1], len(D), ar))

# ---------------- 2. lattice index (Smith normal form) ----------------
def hermite_rows(M):
    """integer row reduction (unimodular row operations) to an echelon basis of the row lattice"""
    M = [r[:] for r in M if any(r)]; basis = []; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        while True:
            nz = [r for r in M if r[c] != 0]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[c])); p = nz[0]
            M = [r if r is p or r[c] == 0 else [a - (r[c] // p[c]) * b for a, b in zip(r, p)] for r in M]
            M = [r for r in M if any(r)]
        nz = [r for r in M if r[c] != 0]
        if nz:
            p = nz[0]; basis.append(p); M = [r for r in M if r is not p]
    return basis
def smith_invariants(M):
    """invariant factors of an integer matrix by the classical Smith algorithm (row and column operations)"""
    A = [r[:] for r in M]; m, n = len(A), len(A[0]); inv = []; t = 0
    while t < min(m, n):
        piv = None
        for i in range(t, m):
            for j in range(t, n):
                if A[i][j] != 0 and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])): piv = (i, j)
        if piv is None: break
        i, j = piv; A[t], A[i] = A[i], A[t]
        for r in A: r[t], r[j] = r[j], r[t]
        while True:
            changed = False
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q: A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                if A[i][t] != 0: A[t], A[i] = A[i], A[t]; changed = True
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A: r[j] -= q * r[t]
                if A[t][j] != 0:
                    for r in A: r[t], r[j] = r[j], r[t]
                    changed = True
            if not changed:
                bad = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t] != 0]
                if not bad: break
                i, j = bad[0]; A[t] = [a + b for a, b in zip(A[t], A[i])]
        inv.append(abs(A[t][t])); t += 1
    return inv
B = hermite_rows(D)
inv = smith_invariants(B)
prod = 1
for v in inv: prod *= v
print("\n(2) LATTICE INDEX (Smith normal form of D, 2504 x 7):")
print("    integer row reduction of D gives a basis of the row lattice with %d rows" % len(B))
print("    non-zero invariant factors: %s ; product = %d" % (inv, prod))
Cb = [[sum(r[:k + 1]) for k in range(6)] for r in D]       # coordinates of each row of D in the basis e_i - e_{i+1}
assert all(sum(r) == 0 for r in D), "rows of D must lie in A6"
assert all([Cb[i][0]] + [Cb[i][k] - Cb[i][k - 1] for k in range(1, 6)] + [-Cb[i][5]] == D[i] for i in range(len(D))), "basis change check failed"
inv2 = smith_invariants(hermite_rows(Cb)); prod2 = 1
for v in inv2: prod2 *= v
print("    same in the basis e_i - e_{i+1} of A6 (2504 x 6): invariant factors %s ; product = %d" % (inv2, prod2))
try:
    import sympy
    from sympy.matrices.normalforms import smith_normal_form
    snf = smith_normal_form(sympy.Matrix(B), domain=sympy.ZZ)
    dg = [abs(int(snf[i, i])) for i in range(min(snf.shape)) if snf[i, i] != 0]
    print("    independent check with sympy %s smith_normal_form on the row basis: invariant factors %s" % (sympy.__version__, dg))
except Exception as e:
    print("    sympy check not run:", type(e).__name__, e)
print("    -> lattice index %d (1 = the differences generate the full lattice A6, no holes)" % prod)

# ---------------- 3. simplex vertices present ----------------
U = sorted({tuple(r) for r in X})
vert = [r for r in U if max(r) == 31]
print("\n(3) SIMPLEX VERTICES PRESENT: unique rows %d ; unique rows with max(row) == 31: %d (of 7 vertices of 31*Delta_6)%s"
      % (len(U), len(vert), " ; " + str(vert) if vert else ""))
print("    largest entry in X: %d" % max(max(r) for r in X))

# ---------------- 4. zero patterns ----------------
Z = sorted({tuple(int(v == 0) for v in r) for r in X})
print("\n(4) ZERO PATTERNS: unique rows of (X == 0): %d of 127 (127 = all 2^7 boolean patterns except 1111111, which is impossible because the row sum is 31 ; each pattern = one face of 31*Delta_6)"
      % len(Z))
nz = {}
for z in Z: nz.setdefault(sum(z), []).append(z)
print("    by number of zero coordinates (0 = interior): %s" % {k: len(v) for k, v in sorted(nz.items())})
print("    patterns (1 = coordinate equals 0):")
for z in Z: print("     ", "".join(map(str, z)))
