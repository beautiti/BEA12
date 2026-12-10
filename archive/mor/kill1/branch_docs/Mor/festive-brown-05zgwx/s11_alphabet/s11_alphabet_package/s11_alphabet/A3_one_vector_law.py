# A3: one vector X_t = (s_t, C_t, h_t) on one clock; h is the clock (point (4,3) or (3,4) of 7*Delta_1),
# sigma(h) = 7 - h. Tests, exactly over F_7, the declared law C' = w.s + alpha*C + beta (mod 7),
# globally and per clock branch, and the clock law h_{t+1} = sigma(h_t). Counting / exact linear algebra only.
import sys, warnings, datetime, collections
warnings.filterwarnings("ignore")
import openpyxl
SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]
recs = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5))
X = []; prev = recs[i0 - 1][0]
for d, q, c in recs[i0:]:
    x = sorted(q); s = [x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [37 - x[5]]
    g = (d - prev).days; prev = d
    X.append(dict(s=s, x=x, C=c, h=g, ph=(d.weekday() - 1) % 7, d=d))
n = len(X); P = 7

print("=== CLOCK: h as the point (h, 7-h) of 7*Delta_1, sigma(h) = 7 - h ===")
nomX = [x["h"] in (3, 4) and x["ph"] == {3: 0, 4: 4}[x["h"]] for x in X]
print("events on the nominal clock {(3,Tue),(4,Sat)}:", sum(nomX), "of", n)
cl = sum(1 for a, b in zip(X, X[1:]) if a["h"] in (3, 4) and b["h"] == 7 - a["h"])
both = sum(1 for a, b in zip(X, X[1:]) if a["h"] in (3, 4))
print("clock law h_{t+1} = 7 - h_t : holds on", cl, "of", both, "transitions leaving h in {3,4} ; of all", n - 1, "transitions:", cl)
print("on the nominal clock the coordinates h and phase are one coordinate: h=3 <-> Tue, h=4 <-> Sat (one Z/2 clock bit)")

def solve_f7(A, b):
    """exact consistency of A u = b over F_7; returns (consistent, rank, solution or None)."""
    m = [r[:] + [v] for r, v in zip(A, b)]; ncol = len(A[0]); r = 0; piv = []
    for c in range(ncol):
        p = next((i for i in range(r, len(m)) if m[i][c] % P), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]; inv = pow(m[r][c], P - 2, P)
        m[r] = [(v * inv) % P for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] % P:
                f = m[i][c]; m[i] = [(a - f * bb) % P for a, bb in zip(m[i], m[r])]
        piv.append(c); r += 1
    ok = all(row[-1] % P == 0 for row in m[r:])
    sol = None
    if ok:
        sol = [0] * ncol
        for i, c in enumerate(piv): sol[c] = m[i][-1]
    return ok, r, sol

def test(name, pairs, feat):
    A = [feat(a) for a, b in pairs]; bvec = [b["C"] % P for a, b in pairs]
    ok, rk, sol = solve_f7(A, bvec)
    print("  %-58s transitions %4d unknowns %2d rank %2d -> %s" % (name, len(pairs), len(A[0]), rk,
          "SOLUTION EXISTS " + str(sol) if ok else "NO solution over F_7 (inconsistent)"))

pairs_all = list(zip(X, X[1:]))
br = collections.defaultdict(list)
for a, b in pairs_all: br[(a["h"], a["ph"])].append((a, b))
nom_br = {"Tue->Sat (from h=3,Tue)": br[(3, 0)], "Sat->Tue (from h=4,Sat)": br[(4, 4)]}
F = {
 "C' = w.s + alpha*C + beta":                 lambda a: [v % P for v in a["s"]] + [a["C"] % P, 1],
 "C' = w.x + alpha*C + beta  (x = sorted S)": lambda a: [v % P for v in a["x"]] + [a["C"] % P, 1],
 "C' = w.s + alpha*C + gamma*h + delta*ph + beta": lambda a: [v % P for v in a["s"]] + [a["C"] % P, a["h"] % P, a["ph"], 1],
}
print("\n=== LAW over F_7, global (all 1748 transitions) ===")
for k, f in F.items(): test(k, pairs_all, f)
print("\n=== LAW over F_7, per clock branch (skew product: one law per value of h) ===")
for bn, pr in nom_br.items():
    print(" branch", bn)
    for k, f in F.items(): test(k, pr, f)
# smallest inconsistent prefix (how early the law breaks), per branch, for the first law
print("\n=== how many first transitions of each branch admit a common solution (first law) ===")
for bn, pr in list(nom_br.items()) + [("all", pairs_all)]:
    lo, hi = 0, len(pr)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        ok = solve_f7([F["C' = w.s + alpha*C + beta"](a) for a, b in pr[:mid]], [b["C"] % P for a, b in pr[:mid]])[0]
        lo, hi = (mid, hi) if ok else (lo, mid - 1)
    print("  %-26s longest consistent prefix: %d of %d transitions (9 unknowns)" % (bn, lo, len(pr)))
