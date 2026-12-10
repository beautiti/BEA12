# A8: the WHOLE empirical system as ONE STATIC point cloud: all 4,558 elements, no row index, no order,
# no steps, no regimes, no split. Only set-level and pairwise (p_i <-> p_j) properties.
# Element (owner's definition): X = (s, C, phi, h), 10 integer coordinates.
#   s : the 7 gaps of QWERTY. One common simplex for ALL points needs a common upper bound N >= max value = 49,
#       so s0 = x1 - 1, s_i = x_{i+1} - x_i - 1, s6 = 49 - x6, sum s = 43 (43*Delta_6). (31*Delta_6 = bound 37 holds
#       only for points with max <= 37; their number is reported.)
#   C : the Abc value, a label.  phi : weekday, Tue = 0 (Z/7).  h : days since the previous date in the file (clock d).
import sys, warnings, datetime, itertools, collections, math
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
from scipy.spatial import ConvexHull
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = [(as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8]))
       for r in list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]]
NB = int(sys.argv[2]) if len(sys.argv) > 2 else max(max(x) for d, x, c in raw)
n_all = len(raw)
CMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
dates = sorted(d for d, x, c in raw); prevd = {dates[i]: dates[i - 1] for i in range(1, len(dates))}
P = []
for d, x, c in raw:
    if max(x) > NB: continue
    if c > CMAX: continue             # points with C above the declared alphabet are ignored (owner's decision)          # points outside NB-6 simplex are ignored (owner's decision for bound 37)
    xs = sorted(x)                      # one record (19/04/1983) is not increasing as given; reported below
    s = (xs[0] - 1,) + tuple(xs[i + 1] - xs[i] - 1 for i in range(5)) + (NB - xs[5],)
    P.append(dict(x=xs, given=x, s=s, C=c, phi=(d.weekday() - 1) % 7, h=(d - prevd[d]).days if d in prevd else None))
n = len(P)
print("################ 0. THE CLOUD ################")
print("records in the file: %d ; kept (all QWERTY values <= %d and C <= %s): %d ; ignored: %d" % (n_all, NB, CMAX if CMAX < 10 ** 9 else "any", len(P), n_all - len(P)))
print("points: %d ; common bound N = %d -> s in %d*Delta_6 ; sum s = %d on %d / %d"
      % (n, NB, NB - 6, NB - 6, sum(sum(p["s"]) == NB - 6 and min(p["s"]) >= 0 for p in P), n))
print("columns not increasing as given:", [(p["given"]) for p in P if list(p["given"]) != p["x"]], "(set read as its sorted 6 values)")
in31 = sum(max(p["x"]) <= 37 for p in P)
print("points that lie in 31*Delta_6 (all values <= 37): %d ; points outside 31*Delta_6 (some value in 38..49): %d" % (in31, n - in31))
print("C <= 7 on %d points ; C > 7 on %d points (C kept as given, a label)" % (sum(p["C"] <= 7 for p in P), sum(p["C"] > 7 for p in P)))
print("C label values: %d distinct, range %d..%d ; phi values: %s ; h defined on %d points (the earliest date has no predecessor), values %s"
      % (len({p["C"] for p in P}), min(p["C"] for p in P), max(p["C"] for p in P), sorted({p["phi"] for p in P}),
         sum(p["h"] is not None for p in P), sorted({p["h"] for p in P if p["h"] is not None})))

print("\n################ 1. COINCIDENCES (pairs p_i = p_j in a component) ################")
for name, key in [("X = (s,C,phi,h)", lambda p: (p["s"], p["C"], p["phi"], p["h"])), ("s", lambda p: p["s"]),
                  ("(s,C)", lambda p: (p["s"], p["C"])), ("(C,phi,h)", lambda p: (p["C"], p["phi"], p["h"]))]:
    c = collections.Counter(key(p) for p in P)
    print("  %-16s distinct %5d of %d ; pairs i<j with equal value: %d" % (name, len(c), n, sum(v * (v - 1) // 2 for v in c.values())))

S = np.array([p["s"] for p in P], dtype=np.int16); X6 = np.array([p["x"] for p in P], dtype=np.int16)
print("\n################ 2. GEOMETRY ################")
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
    return m - r
Ph = [p for p in P if p["h"] is not None]
k = nullspace_Q([list(p["s"]) + [p["C"], p["phi"], p["h"], 1] for p in Ph])
print("G1 affine dimension of the cloud in (s0..s6, C, phi, h): %d (10 coordinates, %d affine relation(s): sum s = %d)" % (10 - k, k, NB - 6))
H = ConvexHull(S[:, :6].astype(float)); vol_simplex = (NB - 6) ** 6 / math.factorial(6)
print("G2 convex hull of the s-cloud (s0..s5): vertices %d of %d ; facets %d ; volume %.1f ; volume of %d*Delta_6 = %.1f ; ratio %.4f"
      % (len(H.vertices), n, len(H.simplices), H.volume, NB - 6, vol_simplex, H.volume / vol_simplex))
z = collections.Counter(int((r == 0).sum()) for r in S); dep = collections.Counter(int(r.min()) for r in S)
supp = collections.Counter(tuple(int(v > 0) for v in r) for r in S)
print("G3 faces: zero coordinates per point %s ; distinct support patterns (faces of Delta occupied) %d of 127 ; depth min_i s_i %s"
      % (dict(sorted(z.items())), len(supp), dict(sorted(dep.items()))))
nn = np.full(n, 10 ** 6); dmin = 10 ** 6; dmax = 0; pairs_min = 0
for i0 in range(0, n, 500):
    D = np.abs(S[i0:i0 + 500, None, :].astype(np.int32) - S[None, :, :]).sum(2)
    for a in range(D.shape[0]): D[a, i0 + a] = 10 ** 6
    nn[i0:i0 + 500] = D.min(1); dmax = max(dmax, int(D[D < 10 ** 6].max()))
md = int(nn.min())
for i0 in range(0, n, 500):
    D = np.abs(S[i0:i0 + 500, None, :].astype(np.int32) - S[None, :, :]).sum(2)
    pairs_min += int((D == md).sum())
print("G4 pairwise L1 distances on s: min %d (ordered pairs at min incl. self if 0: %d), diameter %d ; nearest-neighbour distance: min %d median %d max %d"
      % (md, pairs_min, dmax, nn.min(), int(np.median(nn)), nn.max()))
le = np.all(X6[:, None, :] <= X6[None, :, :], axis=2) & np.any(X6[:, None, :] != X6[None, :, :], axis=2)
comp = int(le.sum()); order = np.argsort(X6.sum(1)); best = np.ones(n, int)
for ai, a in enumerate(order):
    pv = order[:ai][le[order[:ai], a]]
    if len(pv): best[a] = 1 + best[pv].max()
mt = maximum_bipartite_matching(csr_matrix(le.astype(np.int8)), perm_type="column")
print("G5 componentwise order on x (Gale): comparable ordered pairs %d of %d ; height %d ; width (Dilworth) %d"
      % (comp, n * (n - 1), int(best.max()), n - int((mt >= 0).sum())))

print("\n################ 3. ALGEBRA ################")
def hnf_index(rows, m):
    rows = [list(map(int, r)) for r in rows if any(r)]; out = []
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
base = S[0, :6].astype(int)
print("A1 lattice generated by the cloud (differences), index in Z^6:", hnf_index([r[:6].astype(int) - base for r in S[1:]], 6))
def rank_mod(A, p=2147483647):
    A = np.array(A, dtype=np.int64) % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        kk = r + nz[0]; A[[r, kk]] = A[[kk, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        f = A[:, c].copy(); f[r] = 0; nzr = np.nonzero(f)[0]
        if len(nzr): A[nzr] = (A[nzr] - (f[nzr, None] * A[r]) % p) % p
        r += 1
        if r == rows: break
    return r
def monos(nv, kk): return [e for deg in range(kk + 1) for e in itertools.combinations_with_replacement(range(nv), deg)]
def evalm(V, ms, p=2147483647): return [[math.prod(v[i] for i in e) % p for e in ms] for v in V]
Vs = [list(map(int, r[:6])) for r in S]
for kk in range(1, 6):
    ms = monos(6, kk); r = rank_mod(evalm(Vs, ms))
    print("A2 Hilbert function, s-cloud (6 free coords), degree <= %d: monomials %d ; rank on the cloud %d ; vanishing polynomials: %s"
          % (kk, len(ms), r, "none" if r == len(ms) else ">= %d" % (len(ms) - r)))
Vf = [list(map(int, p["s"][:6])) + [p["C"], p["phi"], p["h"]] for p in Ph]
for kk in (2, 3):
    ms = monos(9, kk); r = rank_mod(evalm(Vf, ms))
    print("A2 Hilbert function, full (s0..s5, C, phi, h), degree <= %d: monomials %d ; rank %d ; vanishing polynomials: %s"
          % (kk, len(ms), r, "none" if r == len(ms) else ">= %d" % (len(ms) - r)))
Es = collections.Counter(p["s"] for p in P); Eset = set(Es)
best = (0, None)
for sg in itertools.permutations(range(7)):
    if sg == tuple(range(7)): continue
    moved = sum(1 for s in Eset if tuple(s[i] for i in sg) != s and tuple(s[i] for i in sg) in Eset)
    if moved > best[0]: best = (moved, sg)
rev = sum(1 for s in Eset if s[::-1] != s and s[::-1] in Eset)
print("A3 symmetries of the s-cloud (S7 = symmetry group of the simplex): largest number of points moved ONTO another point of the cloud: %d (permutation %s) ; reversal s_i -> s_{6-i}: %d"
      % best + (rev,) if False else
      "A3 symmetries of the s-cloud (S7 = symmetry group of the simplex): largest number of points moved onto another cloud point: %d of %d (permutation %s) ; reversal s_i -> s_(6-i): %d"
      % (best[0], len(Eset), best[1], rev))
for name, key in [("C", "C"), ("phi", "phi"), ("h", "h")]:
    g = collections.defaultdict(set)
    for p in P: g[p["s"]].add(p[key])
    print("A4 is %-3s a function of the position s?  positions carrying more than one value: %d of %d" % (name, sum(len(v) > 1 for v in g.values()), len(g)))

print("\n################ 4. COMBINATORICS ################")
lam = collections.Counter(tuple(sorted(p["s"], reverse=True)) for p in P)
def npart(m, parts, mx):
    if parts == 0: return int(m == 0)
    return sum(npart(m - a, parts - 1, a) for a in range(min(m, mx), -1, -1)) if m > 0 else 1
tot = npart(NB - 6, 7, NB - 6)
print("C1 S7-orbits of %d*Delta_6 = partitions of %d into <= 7 parts: %d ; orbits occupied by the cloud: %d ; largest orbit occupancy: %d"
      % (NB - 6, NB - 6, tot, len(lam), max(lam.values())))
print("C2 occupied faces of the simplex by dimension (number of nonzero coordinates - 1):",
      dict(sorted(collections.Counter(sum(f) - 1 for f in supp).items())), "(faces), points:", dict(sorted(collections.Counter(int((r > 0).sum()) - 1 for r in S).items())))
lab = collections.Counter((p["C"], p["phi"]) for p in P)
print("C3 label cells (C, phi) occupied: %d ; (C, phi, h): %d" % (len(lab), len({(p["C"], p["phi"], p["h"]) for p in P})))
