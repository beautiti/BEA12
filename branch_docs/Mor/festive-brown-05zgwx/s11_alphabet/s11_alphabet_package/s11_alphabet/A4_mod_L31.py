# A4: the owner's definition L31 = 31*A6, quotient (affine lattice {sum s = 31}) / L31 ~ (Z/31)^6.
# Part 1: exact facts of the quotient restricted to Delta = 31*Delta_6.
# Part 2: one global clock d (days on the helix Z), all 1748 transitions, no branches:
#         test s' = A s + b(C) (mod L31) exactly over F_31 (31 is prime), and variants with the clock step.
import sys, warnings, datetime, itertools, math
warnings.filterwarnings("ignore")
import openpyxl
SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
Q = 31
print("=== PART 1: the quotient on Delta ===")
print("s ~ s'  <=>  s - s' in 31*A6. For s, s' with equal sum, s - s' is in A6, so s ~ s' <=> s_i = s'_i (mod 31) for every i.")
print("number of classes of the affine lattice mod L31: 31^6 =", Q ** 6)
# classes hit by Delta: enumerate all 6-subsets of [37] -> s, reduce mod 31
seen = set(); vert = 0
for x in itertools.combinations(range(1, 38), 6):
    s = (x[0] - 1,) + tuple(x[i + 1] - x[i] - 1 for i in range(5)) + (37 - x[5],)
    if max(s) == 31: vert += 1
    seen.add(tuple(v % Q for v in s))
print("points of Delta:", math.comb(37, 6), "; vertices:", vert, "; classes hit:", len(seen),
      "-> the map Delta -> torus is injective except that the", vert, "vertices fall into ONE class (31e_i - 31e_j in L31)")
print("fraction of the torus covered by Delta: %d / %d = %.6f" % (len(seen), Q ** 6, len(seen) / Q ** 6))
cnt = {}
for r in itertools.product(range(Q), repeat=2): pass
print("a class with representative r in {0..30}^7, sum r = 0 mod 31 lies in Delta only if sum r = 31 (or r = 0, the vertex class);")
print("   the representative sums 0, 31, 62, ..., 186 are all possible, so 'wrapping' lands in Delta only on the sum-31 slice")

def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]
recs = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5))
d0 = recs[i0 - 1][0]; X = []; prev = d0
for d, q, c in recs[i0:]:
    x = sorted(q); s = [x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [37 - x[5]]
    X.append(dict(s=s, C=c, h=(d - prev).days, dd=(d - d0).days)); prev = d
n = len(X)
print("\n=== PART 2: one global clock d (days since %s), %d events, %d transitions, no branches ===" % (d0, n, n - 1))
print("d_t = d_{t-1} + h_t on all transitions:", all(X[t]["dd"] == X[t - 1]["dd"] + X[t]["h"] for t in range(1, n)))

def consistent(A, b, P):
    m = [[v % P for v in r] + [w % P] for r, w in zip(A, b)]; r = 0
    for c in range(len(A[0])):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]; inv = pow(m[r][c], P - 2, P); m[r] = [(v * inv) % P for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]; m[i] = [(a - f * bb) % P for a, bb in zip(m[i], m[r])]
        r += 1
    return all(row[-1] == 0 for row in m[r:]), r
def onehot(c): return [1 if c == k else 0 for k in range(1, 8)]
feats = {
 "s'_i = A_i.s + b_i(C)            [b arbitrary function of C]": lambda a, b: a["s"] + onehot(a["C"]),
 "s'_i = A_i.s + b_i(C) + g_i*h'   [+ clock step of the new event]": lambda a, b: a["s"] + onehot(a["C"]) + [b["h"]],
 "s'_i = A_i.s + b_i(C) + g_i*h' + e_i*d' [+ clock position]": lambda a, b: a["s"] + onehot(a["C"]) + [b["h"], b["dd"]],
}
pairs = list(zip(X, X[1:]))
for name, f in feats.items():
    A = [f(a, b) for a, b in pairs]
    res = []
    for i in range(7):
        ok, rk = consistent(A, [b["s"][i] for a, b in pairs], Q)
        lo, hi = 0, len(pairs)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if consistent(A[:mid], [b["s"][i] for a, b in pairs[:mid]], Q)[0]: lo = mid
            else: hi = mid - 1
        res.append((ok, rk, lo))
    print(" ", name, "\n    unknowns per coordinate:", len(A[0]),
          "; per coordinate i=0..6 (solution?, rank, longest consistent prefix):", res)
print("\nC-law over F_7 on the same global clock: d' mod 7 is the weekday phase, already a column in A3;")
print("A3 found no solution with (s, C, h, phase), so the C-law has no solution on the global clock either.")
