# V6 (corrected): four measures on the 2,505 points of the system, as a SET (no date order, no row index, no sorting).
#   Input : R1/data/jspreadsheet.xlsx. The system = records with all QWERTY values <= 37 and Abc <= 7 (2,505 records).
#   s = 7 gaps of QWERTY taken AS GIVEN in the file (no sorting; the script stops if a row is not strictly increasing):
#       s1 = Q-1, s2 = W-Q-1, s3 = E-W-1, s4 = R-E-1, s5 = T-R-1, s6 = y-T-1, s7 = 37-y.
#   Row order of X = lexicographic order of (s, id): a canonical order of the SET, independent of dates.
#   Reference-free formulations are used and checked: affine rank = rank([X | 1]) - 1 ; the lattice of differences
#   is the same for every reference point (checked with two different references).
#   Smith normal form: own implementation + sympy + gcd of maximal minors (three independent routes, asserted equal).
#   Part 5 repeats measures (1)-(2) on the whole element (s, C, phi) and (s, C, phi, h); h needs the previous date
#   in the file, which is stated in the output.
#   Run from the repository root:  python3 s11_alphabet/V6_four_measures/V6_four_measures.py
import sys, os, csv, hashlib, datetime, warnings, itertools, math
from fractions import Fraction
warnings.filterwarnings("ignore")
import openpyxl, sympy
from sympy.matrices.normalforms import smith_normal_form
SRC = "R1/data/jspreadsheet.xlsx"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "X_2505x7.csv")
print("python", sys.version.split()[0], "; sympy", sympy.__version__, "; input", SRC, "sha256", hashlib.sha256(open(SRC, "rb").read()).hexdigest())
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = [(int(r[0]), as_date(r[1]), [int(r[k]) for k in range(2, 8)], int(r[8]))
       for r in list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]]
dates_sorted = sorted(d for _, d, _, _ in raw); prev_date = {dates_sorted[i]: dates_sorted[i - 1] for i in range(1, len(dates_sorted))}
T0 = datetime.date(2011, 3, 1)  # a Tuesday: phi = 0 on Tuesdays

# ---------------- 0. input as a set ----------------
sel = [(rid, d, q, c) for rid, d, q, c in raw if max(q) <= 37 and c <= 7]
nonincr = [rid for rid, d, q, c in sel if not all(q[k] < q[k + 1] for k in range(5))]
print("records in file: %d ; selected (all QWERTY <= 37 and Abc <= 7): %d ; selected rows NOT strictly increasing as given: %d"
      % (len(raw), len(sel), len(nonincr)))
if nonincr: print("STOP: non-increasing rows", nonincr); sys.exit(1)
pts = []
for rid, d, q, c in sel:
    s = [q[0] - 1, q[1] - q[0] - 1, q[2] - q[1] - 1, q[3] - q[2] - 1, q[4] - q[3] - 1, q[5] - q[4] - 1, 37 - q[5]]
    pts.append((s, rid, str(d), c, (d - T0).days % 7, (d - prev_date[d]).days if d in prev_date else None))
pts.sort(key=lambda t: (t[0], t[1]))           # canonical order of the set: lexicographic (s, id), no dates
X = [p[0] for p in pts]
with open(OUT, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "date", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "C", "phi", "h"])
    for s, rid, d, c, ph, h in pts: w.writerow([rid, d] + s + [c, ph, "" if h is None else h])
print("X: %d rows x %d columns (int), rows in lexicographic order of (s, id) ; written to %s with C, phi, h ; sha256 %s"
      % (len(X), len(X[0]), os.path.basename(OUT), hashlib.sha256(open(OUT, "rb").read()).hexdigest()))

# ---------------- sanity ----------------
neg = sum(1 for r in X if min(r) < 0); bad = sum(1 for r in X if sum(r) != 31)
print("\nSANITY: rows with some s_i < 0: %d ; rows with sum != 31: %d" % (neg, bad))
if neg or bad or len(X) != 2505: print("SANITY FAILED -> stop"); sys.exit(1)
print("SANITY PASSED")

# ---------------- helpers ----------------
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
def hermite_rows(M):
    """unimodular integer row operations -> a basis of the row lattice (echelon; reduction above pivots is not needed
    for the invariant factors, which depend only on the lattice; checked below by two independent routes)"""
    M = [r[:] for r in M if any(r)]; basis = []
    for c in range(len(M[0]) if M else 0):
        while True:
            nz = [r for r in M if r[c] != 0]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[c])); p = nz[0]
            M = [r if r is p or r[c] == 0 else [a - (r[c] // p[c]) * b for a, b in zip(r, p)] for r in M]
            M = [r for r in M if any(r)]
        nz = [r for r in M if r[c] != 0]
        if nz: basis.append(nz[0]); M = [r for r in M if r is not nz[0]]
    return basis
def smith_invariants(M):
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
                badp = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t] != 0]
                if not badp: break
                A[t] = [a + b for a, b in zip(A[t], A[badp[0][0]])]
        inv.append(abs(A[t][t])); t += 1
    return inv
def sympy_inv(M):
    S = smith_normal_form(sympy.Matrix(M), domain=sympy.ZZ)
    return sorted(abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i] != 0)
def minors_gcd(B, k):
    g = 0
    for cols in itertools.combinations(range(len(B[0])), k):
        g = math.gcd(g, int(sympy.Matrix([[r[c] for c in cols] for r in B]).det()))
    return g
def lattice_index(V, label):
    out = {}
    for name, ref in (("reference = first row of the canonical order", V[0]), ("reference = last row of the canonical order", V[-1])):
        D = [[a - b for a, b in zip(r, ref)] for r in V if r != ref]
        B = hermite_rows(D); r = len(B)
        own, sym, mg = sorted(smith_invariants(B)), sympy_inv(B), minors_gcd(B, r)
        prod = math.prod(own)
        assert own == sym, "own SNF %s != sympy %s" % (own, sym)
        assert prod == mg, "product %d != gcd of maximal minors %d" % (prod, mg)
        out[name] = (r, own, prod)
        print("    %s: %s ; rank of the row lattice %d ; invariant factors own %s = sympy %s ; product %d = gcd of the %dx%d minors %d"
              % (label, name, r, own, sym, prod, r, r, mg))
    assert len({v[2] for v in out.values()}) == 1, "index depends on the reference"
    return list(out.values())[0][2]

# ---------------- 1. affine rank ----------------
ar_h = rank_Q([r + [1] for r in X]) - 1
ar_d = rank_Q([[a - b for a, b in zip(r, X[0])] for r in X[1:]])
print("\n(1) AFFINE RANK of X: rank([X | 1]) - 1 = %d (reference-free) ; rank(X - X[0]) = %d ; maximum possible 6" % (ar_h, ar_d))
assert ar_h == ar_d

# ---------------- 2. lattice index ----------------
print("\n(2) LATTICE INDEX of the differences of X (Smith normal form):")
idx7 = lattice_index(X, "D in Z^7")
idx6 = lattice_index([[sum(r[:k + 1]) for k in range(6)] for r in X], "D in the basis e_i - e_{i+1} (partial sums)")
assert idx7 == idx6
print("    -> lattice index %d (1 = the differences generate the full lattice A6)" % idx7)

# ---------------- 3. simplex vertices present ----------------
U = sorted({tuple(r) for r in X}); vert = [r for r in U if max(r) == 31]
print("\n(3) SIMPLEX VERTICES PRESENT: unique rows %d ; unique rows with max(row) == 31: %d of 7 ; largest entry %d"
      % (len(U), len(vert), max(max(r) for r in X)))

# ---------------- 4. zero patterns ----------------
Z = sorted({tuple(int(v == 0) for v in r) for r in X}); by = {}
for z in Z: by.setdefault(sum(z), []).append(z)
print("\n(4) ZERO PATTERNS: unique rows of (X == 0): %d of 127 (all 2^7 patterns except 1111111, impossible since the row sum is 31)" % len(Z))
print("    by number of zero coordinates (0 = interior, 6 = vertex): %s" % {k: len(by.get(k, [])) for k in range(7)})
for z in Z: print("     ", "".join(map(str, z)))

# ---------------- 5. measures (1)-(2) on the whole element ----------------
print("\n(5) THE WHOLE ELEMENT (not only s). C = Abc ; phi = (date - Tuesday 2011-03-01) mod 7 ; h = date - previous date in the file")
Y3 = [p[0][:6] + [p[3], p[4]] for p in pts]
print("    (s, C, phi): affine rank rank([Y|1]) - 1 = %d of 8 (s has 6 free coordinates + C + phi)" % (rank_Q([r + [1] for r in Y3]) - 1))
i3 = lattice_index(Y3, "(s1..s6, C, phi) in Z^8")
Y4 = [p[0][:6] + [p[3], p[4], p[5]] for p in pts if p[5] is not None]
print("    (s, C, phi, h): h is defined on %d of %d points (the earliest date in the file has no previous date)" % (len(Y4), len(pts)))
print("    (s, C, phi, h): affine rank = %d of 9" % (rank_Q([r + [1] for r in Y4]) - 1))
i4 = lattice_index(Y4, "(s1..s6, C, phi, h) in Z^9")
print("    -> lattice index (s,C,phi) %d ; (s,C,phi,h) %d" % (i3, i4))
