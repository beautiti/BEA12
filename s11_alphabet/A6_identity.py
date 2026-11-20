# A6: identity of the EMPIRICAL system in space (S11). Space-level only:
#   E = set of points p = (s, C, h, phi) (and the clock coordinate d), G = set of pairs (p, p+) on the graph of f.
# No sorting of the file's columns (the given order Q<W<E<R<T<y is used as is; checked), no "space of all
# combinations", no label symmetry, no probability. Nothing below depends on the order of the rows except the
# definition p+ = the point with the next value of the clock coordinate d.
import sys, warnings, datetime, itertools, collections, math
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]
R = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8])) for r in rows)   # ordered by the clock d
i0 = next(i for i, r in enumerate(R) if r[0] == datetime.date(2011, 3, 5)); D0 = R[i0 - 1][0]
P = []; prev = D0
for d, x, c in R[i0:]:
    assert all(x[i] < x[i + 1] for i in range(5)), "given order not increasing"
    s = (x[0] - 1,) + tuple(x[i + 1] - x[i] - 1 for i in range(5)) + (37 - x[5],)   # 37 = observed max of the columns
    P.append(dict(x=x, s=s, C=c, h=(d - prev).days, phi=(d - D0).days % 7, d=(d - D0).days)); prev = d
n = len(P)
print("E: %d points; columns used exactly as given (strictly increasing on %d/%d); clock d = days since %s" % (n, n, n, D0))
print("observed coordinate ranges: x1..x6 in [%d,%d]; C in [%d,%d]; h in %s; phi in %s; d in [%d,%d]"
      % (min(min(p["x"]) for p in P), max(max(p["x"]) for p in P), min(p["C"] for p in P), max(p["C"] for p in P),
         sorted({p["h"] for p in P}), sorted({p["phi"] for p in P}), P[0]["d"], P[-1]["d"]))

# ---------- exact helpers ----------
def nullspace_Q(M):
    M = [[Fr(v) for v in r] for r in M]; m = len(M[0]); piv = []; r = 0
    for c in range(m):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [v / M[r][c] for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(m) if c not in piv]; basis = []
    for f in free:
        v = [Fr(0)] * m; v[f] = Fr(1)
        for i, c in enumerate(piv): v[c] = -M[i][f]
        basis.append(v)
    return basis
def rank_mod(A, p):
    A = np.array(A, dtype=np.int64) % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]; A[[r, k]] = A[[k, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        f = A[:, c].copy(); f[r] = 0; nzr = np.nonzero(f)[0]
        if len(nzr): A[nzr] = (A[nzr] - (f[nzr, None] * A[r]) % p) % p
        r += 1
        if r == rows: break
    return r
def monos(nv, k): return [e for deg in range(k + 1) for e in itertools.combinations_with_replacement(range(nv), deg)]
def evalmat(V, ms, p): 
    out = []
    for v in V:
        out.append([math.prod(v[i] for i in e) % p for e in ms])
    return out
P1, P2 = 2147483647, 1000000007

print("\n################ GEOMETRY ################")
print("--- G1 affine relations satisfied by ALL points (exact over Q) ---")
for name, f, lab in [
    ("file coordinates (x1..x6, C) + clock (d, h, phi)", lambda p: list(p["x"]) + [p["C"], p["d"], p["h"], p["phi"]], "x1 x2 x3 x4 x5 x6 C d h phi".split()),
    ("gap coordinates (s0..s6, C, h, phi)", lambda p: list(p["s"]) + [p["C"], p["h"], p["phi"]], "s0 s1 s2 s3 s4 s5 s6 C h phi".split())]:
    B = nullspace_Q([f(p) + [1] for p in P])
    rel = [" + ".join("%s*%s" % (v, l) for v, l in zip(b, lab + ["1"]) if v != 0) + " = 0" for b in B]
    print("  %-52s coords %d ; affine dim %d ; relations: %s" % (name, len(lab), len(lab) - len(B), rel if rel else "none"))
print("  (s0+...+s6 = 31 is the definition of s from x, not an observed law)")

print("--- G2 convex hull of the s-cloud in the 6 free coordinates (s0..s5) ---")
try:
    from scipy.spatial import ConvexHull
    H = ConvexHull(np.array([p["s"][:6] for p in P], dtype=float))
    on_hull = set(H.vertices)
    print("  hull vertices: %d of %d points ; facets (simplicial): %d ; hull volume in s0..s5: %.1f"
          % (len(on_hull), n, len(H.simplices), H.volume))
    print("  points strictly inside the empirical hull: %d" % (n - len(on_hull)))
except Exception as e:
    print("  convex hull not computed:", repr(e))

print("--- G3 order: componentwise order on x (= on partial sums of s) ---")
X = np.array([p["x"] for p in P]); C_ = np.array([p["C"] for p in P])
le = np.all(X[:, None, :] <= X[None, :, :], axis=2); np.fill_diagonal(le, False)
comp = int(le.sum())
order = np.argsort(X.sum(1)); best = np.ones(n, int)
for a_i, a in enumerate(order):
    prevs = order[:a_i][le[order[:a_i], a]]
    if len(prevs): best[a] = 1 + best[prevs].max()
match = maximum_bipartite_matching(csr_matrix(le.astype(np.int8)), perm_type="column")
width = n - int((match >= 0).sum())
print("  comparable ordered pairs: %d of %d ; height (longest chain): %d ; width (largest antichain, Dilworth): %d"
      % (comp, n * (n - 1), int(best.max()), width))
le2 = le & (C_[:, None] <= C_[None, :])
print("  with C included (product order on (x, C)): comparable pairs %d" % int(le2.sum()))

print("--- G4 metric: L1 distance on s ---")
S = np.array([p["s"] for p in P])
Dm = np.abs(S[:, None, :] - S[None, :, :]).sum(2); iu = np.triu_indices(n, 1); dd = Dm[iu]
np.fill_diagonal(Dm, 10 ** 6); nn = Dm.min(1)
print("  pairwise: min %d, max %d (diameter) ; nearest-neighbour distance: min %d, median %d, max %d"
      % (dd.min(), dd.max(), nn.min(), int(np.median(nn)), nn.max()))
print("  pairs at the minimum distance %d: %d" % (dd.min(), int((dd == dd.min()).sum())))

print("--- G5 fibres over the clock and over C (affine dim of the s-cloud in each fibre) ---")
def affdim(V):
    return len(V[0]) - len(nullspace_Q([list(v) + [1] for v in V])) if len(V) > 1 else 0
for key in ["phi", "h", "C"]:
    g = collections.defaultdict(list)
    for p in P: g[p[key]].append(p["s"][:6])
    print("  by %-3s:" % key, {k: (len(v), affdim(v)) for k, v in sorted(g.items())}, "(count, dim)")

print("\n################ ALGEBRA ################")
print("--- A1 lattice generated by the points (differences from the first point), index in Z^k ---")
def hnf_index(rows, m):
    rows = [r[:] for r in rows if any(r)]; out = []
    for col in range(m):
        while True:
            nz = [r for r in rows if r[col] != 0]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[col])); pv = nz[0]
            rows = [r if r is pv or r[col] == 0 else [a - (r[col] // pv[col]) * b for a, b in zip(r, pv)] for r in rows]
            rows = [r for r in rows if any(r)]
        nz = [r for r in rows if r[col] != 0]
        if not nz: return None
        out.append(abs(nz[0][col])); rows = [r for r in rows if r is not nz[0]]
    return math.prod(out)
for name, f, m in [("s0..s5", lambda p: list(p["s"][:6]), 6), ("(s0..s5, C)", lambda p: list(p["s"][:6]) + [p["C"]], 7),
                   ("(s0..s5, C, h, phi)", lambda p: list(p["s"][:6]) + [p["C"], p["h"], p["phi"]], 9)]:
    V = [f(p) for p in P]; base = V[0]
    print("  %-22s index: %s (1 = the points generate all of Z^%d affinely)" % (name, hnf_index([[a - b for a, b in zip(v, base)] for v in V[1:]], m), m))

print("--- A2 Hilbert function of E: dim of degree<=k polynomials restricted to E (rank of evaluation) ---")
vec = lambda p: list(p["s"][:6]) + [p["C"], p["h"], p["phi"]]
V = [vec(p) for p in P]
for k in range(1, 5):
    ms = monos(9, k); r1 = rank_mod(evalmat(V, ms, P1), P1)
    print("  vars (s0..s5, C, h, phi), degree <= %d: monomials %4d ; rank on E (mod %d) %4d ; polynomial relations of degree <= %d vanishing on E: %s"
          % (k, len(ms), P1, r1, k, "none" if r1 == len(ms) else ">= %d (check over Q)" % (len(ms) - r1)))

print("--- A3 the graph of f: polynomial relations between p and p+ (18 variables), degree <= 3 ---")
Gv = [vec(P[t]) + vec(P[t + 1]) for t in range(n - 1)]
for k in (1, 2, 3):
    ms = monos(18, k); A = evalmat(Gv, ms, P1); r1 = rank_mod(A, P1)
    msg = "NONE: no relation p+ ~ p of degree <= %d exists over Q (rank mod p is a lower bound for rank over Q)" % k if r1 == len(ms) else \
          "%d relations mod %d; second prime rank %d" % (len(ms) - r1, P1, rank_mod(evalmat(Gv, ms, P2), P2))
    print("  degree <= %d: monomials %4d ; pairs %d ; rank %4d -> %s" % (k, len(ms), len(Gv), r1, msg))

print("--- A4 symmetries of E: coordinate permutations sigma of s (S7), with C fixed or C -> 8 - C ---")
Es = {(p["s"], p["C"]) for p in P}
best = []
for sg in itertools.permutations(range(7)):
    if sg == tuple(range(7)): continue
    a = sum(1 for s, c in Es if (tuple(s[i] for i in sg), c) in Es)
    b = sum(1 for s, c in Es if (tuple(s[i] for i in sg), 8 - c) in Es)
    best.append((max(a, b), a, b, sg))
best.sort(reverse=True)
print("  largest overlap |sigma(E) ∩ E| over the 5039 non-identity permutations:", best[0][:3], "permutation", best[0][3])
rev = tuple(range(6, -1, -1))
print("  reversal s_i -> s_{6-i}: overlap with C fixed %d, with C -> 8-C %d" % next((a, b) for m_, a, b, sg in best if sg == rev))
Ess = {p["s"] for p in P}
print("  on s alone: largest overlap", max(sum(1 for s in Ess if tuple(s[i] for i in sg) in Ess) for sg in itertools.permutations(range(7)) if sg != tuple(range(7))))
