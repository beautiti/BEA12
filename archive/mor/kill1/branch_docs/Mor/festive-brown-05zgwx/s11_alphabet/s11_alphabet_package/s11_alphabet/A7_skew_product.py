# A7: the owner's definitions, exactly.  Element X_t = (s_t, C_t, phi_t, h_t), 10 integer coordinates:
#   s_t in 31*Delta_6 (7 gaps of QWERTY, sum 31); C_t in {1..7} (label, no group, no sum constraint);
#   phi_t in Z/7 (weekday, Tue = 0, = d_t mod 7 on the helix); h_t = d_t - d_{t-1} in T (observed steps).
# Base B = Z/7 x T ; fibre F = 31*Delta_6 x {1..7} ; total X = B x F as a set, skew (B drives F) in the dynamics.
# Regimes (owner's partition, made a precise rule; precedence r3 > r2 > r1 > r3'):
#   r3 shift/skip : h_t >= 5, or the element is in a week next to an empty week, or its phase pattern is shifted (off-nominal, h<=4)
#   r2 triple     : the element is in a Tuesday-anchored week holding 3 elements (e.g. (2,2,3))
#   r1 core       : (phi_t, h_t) in {(0,3), (4,4)}  [Sat->Tue 3 days, Tue->Sat 4 days]
# Three proofs: ALGEBRAIC (S7 permutations; delta s as a function of C; switching only through B),
# GEOMETRIC (layers of distance to the boundary; step polytopes per regime), COMBINATORIAL (regime SFT, entropy,
# zeta function, directed path homology). Counting and exact arithmetic only; no probability model.
import sys, warnings, datetime, itertools, collections, math
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
from scipy.spatial import ConvexHull
SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
R = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8]))
           for r in list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:])
i0 = next(i for i, r in enumerate(R) if r[0] == datetime.date(2011, 3, 5)); D0 = R[i0 - 1][0]
assert D0.weekday() == 1, "anchor must be a Tuesday"
X = []; prev = D0
for d, x, c in R[i0:]:
    s = (x[0] - 1,) + tuple(x[i + 1] - x[i] - 1 for i in range(5)) + (37 - x[5],)
    dd = (d - D0).days
    X.append(dict(s=s, C=c, phi=dd % 7, h=(d - prev).days, d=dd, wk=dd // 7, date=str(d))); prev = d
n = len(X)

print("################ 0. THE ELEMENT X_t = (s_t, C_t, phi_t, h_t) : 7 + 1 + 1 + 1 = 10 integer coordinates ################")
print("s in 31*Delta_6 (s >= 0, sum = 31):", sum(min(p["s"]) >= 0 and sum(p["s"]) == 31 for p in X), "/", n)
print("C in {1..7}:", sum(1 <= p["C"] <= 7 for p in X), "/", n, "; phi in Z/7:", sum(0 <= p["phi"] <= 6 for p in X), "/", n)
T = sorted({p["h"] for p in X}); print("T (observed steps) =", T, "; |T| =", len(T))
print("phi_t = d_t mod 7 and phi_t = phi_{t-1} + h_t (mod 7):", all(X[t]["phi"] == (X[t-1]["phi"] + X[t]["h"]) % 7 for t in range(1, n)), "(on all", n - 1, "steps)")
print("distinct X_t:", len({(p["s"], p["C"], p["phi"], p["h"]) for p in X}), "/", n)

print("\n################ 1. BASE B, FIBRE F, TOTAL X ################")
print("|B| = |Z/7| x |T| = 7 x %d = %d ; occupied base points: %d" % (len(T), 7 * len(T), len({(p["phi"], p["h"]) for p in X})))
nD = math.comb(37, 6)
print("|F| = |31*Delta_6| x 7 = %d x 7 = %d ; |X| = |B| x |F| = %d" % (nD, 7 * nD, 7 * len(T) * 7 * nD))
print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
nxt = collections.defaultdict(set)
for t in range(n - 1): nxt[(X[t]["phi"], X[t]["h"])].add(X[t + 1]["h"])
print("is the next step h_{t+1} a function of the base point b_t? base points with one next step: %d of %d"
      % (sum(len(v) == 1 for v in nxt.values()), len(nxt)))

print("\n################ 2. REGIME PARTITION ################")
wk_count = collections.Counter(p["wk"] for p in X); allwk = range(X[0]["wk"], X[-1]["wk"] + 1)
empty = {k for k in allwk if wk_count[k] == 0}
def regime(p):
    if p["h"] >= 5 or (p["wk"] - 1) in empty: return "r3"
    if wk_count[p["wk"]] == 3: return "r2"
    if (p["phi"], p["h"]) in {(0, 3), (4, 4)}: return "r1"
    return "r3"
for p in X: p["r"] = regime(p)
cnt = collections.Counter(p["r"] for p in X)
print("elements per regime:", dict(sorted(cnt.items())), "; empty weeks:", len(empty))
cell = collections.defaultdict(set)
for p in X: cell[(p["phi"], p["h"])].add(p["r"])
mixed = {k: sorted(v) for k, v in cell.items() if len(v) > 1}
print("is the regime a function of the base point (phi, h)? base points carrying more than one regime: %d of %d -> %s"
      % (len(mixed), len(cell), mixed))
print("  -> the regime needs the week context (number of elements in the week, empty neighbour) in addition to (phi, h)")

print("\n################ 3. STEP VECTORS delta s = s_{t+1} - s_t in A6, per regime of the arriving element ################")
steps = collections.defaultdict(list)
for t in range(n - 1):
    a, b = X[t], X[t + 1]
    steps[b["r"]].append(dict(ds=tuple(y - x for x, y in zip(a["s"], b["s"])), C0=a["C"], C1=b["C"], s0=a["s"], s1=b["s"], b0=(a["phi"], a["h"]), r0=a["r"]))
def hnf_index(rows, m=6):
    rows = [list(r) for r in rows if any(r)]; out = []
    for col in range(m):
        while True:
            nz = [r for r in rows if r[col] != 0]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[col])); pv = nz[0]
            rows = [r if r is pv or r[col] == 0 else [x - (r[col] // pv[col]) * y for x, y in zip(r, pv)] for r in rows]
            rows = [r for r in rows if any(r)]
        nz = [r for r in rows if r[col] != 0]
        if not nz: return None
        out.append(abs(nz[0][col])); rows = [r for r in rows if r is not nz[0]]
    return math.prod(out)
for r in sorted(steps):
    S = steps[r]; D = [st["ds"] for st in S]
    L1 = [sum(abs(v) for v in ds) for ds in D]
    print(" %s: steps %d ; distinct delta s %d ; sum(delta s) = 0 on %d ; L1 norm min %d max %d ; lattice index in A6: %s"
          % (r, len(S), len(set(D)), sum(sum(ds) == 0 for ds in D), min(L1), max(L1), hnf_index([ds[:6] for ds in D])))

print("\n################ 4. ALGEBRAIC PROOF ################")
for r in sorted(steps):
    S = steps[r]
    perm = sum(1 for st in S if sorted(st["s0"]) == sorted(st["s1"]))
    best_sigma = collections.Counter()
    for st in S:
        for sg in itertools.permutations(range(7)):
            if tuple(st["s0"][i] for i in sg) == st["s1"]: best_sigma[sg] += 1
    f1 = collections.defaultdict(set); f2 = collections.defaultdict(set)
    for st in S: f1[st["C0"]].add(st["ds"]); f2[(st["C0"], st["C1"])].add(st["ds"])
    m1 = [k for k, v in f1.items() if len(v) == 1]; m2 = [k for k, v in f2.items() if len(v) == 1]
    multi2 = sum(1 for k in f2 if len([st for st in S if (st["C0"], st["C1"]) == k]) >= 2)
    print(" %s: (a) s_{t+1} is a permutation (S7, Weyl group of A6) of s_t: %d of %d steps ; most used sigma: %s"
          % (r, perm, len(S), best_sigma.most_common(1)))
    print("     (b) delta s is a function of C_t: cells with a single delta s %d of %d ; of (C_t, C_{t+1}): %d of %d (cells with >= 2 steps: %d, all of them carry several delta s: %s)"
          % (len(m1), len(f1), len(m2), len(f2), multi2, all(len(f2[k]) > 1 for k in f2 if len([st for st in S if (st["C0"], st["C1"]) == k]) >= 2)))
sw = collections.defaultdict(set)
for t in range(n - 1): sw[(X[t]["phi"], X[t]["h"])].add((X[t]["r"], X[t + 1]["r"]))
det = sum(1 for v in sw.values() if len({b for a, b in v}) == 1)
print(" (c) switching through B: base points b_t that determine the next regime: %d of %d" % (det, len(sw)))

print("\n################ 5. GEOMETRIC PROOF ################")
lay = collections.defaultdict(collections.Counter)
for p in X: lay[p["r"]][min(p["s"])] += 1
print(" layers (lattice distance to the boundary of 31*Delta_6 = min_i s_i), per regime:")
for r in sorted(lay): print("   %s: %s" % (r, dict(sorted(lay[r].items()))))
for r in sorted(steps):
    A = np.array([st["ds"][:6] for st in steps[r]], dtype=float)
    try:
        H = ConvexHull(A)
        inside = all((H.equations[:, :-1] @ np.zeros(6) + H.equations[:, -1]) < 0)
        print(" step polytope %s: dim 6 ; vertices %d of %d steps ; facets %d ; volume %.1f ; 0 in the interior: %s"
              % (r, len(H.vertices), len(A), len(H.simplices), H.volume, inside))
    except Exception as e:
        rk = np.linalg.matrix_rank(A - A[0]) if len(A) > 1 else 0
        print(" step polytope %s: lower-dimensional or too few points (affine rank %d of %d steps): %s" % (r, rk, len(A), type(e).__name__))

print("\n################ 6. COMBINATORIAL PROOF ################")
w = [p["r"] for p in X]; Rg = sorted(set(w)); idx = {r: i for i, r in enumerate(Rg)}
A = [[0] * len(Rg) for _ in Rg]; W = [[0] * len(Rg) for _ in Rg]
for a, b in zip(w, w[1:]): A[idx[a]][idx[b]] = 1; W[idx[a]][idx[b]] += 1
print(" regime alphabet:", Rg, "; weighted automaton (counts of each 2-word):")
for i, a in enumerate(Rg): print("   ", a, "->", {Rg[j]: W[i][j] for j in range(len(Rg))})
forb2 = [(a, b) for a in Rg for b in Rg if not A[idx[a]][idx[b]]]
w3 = collections.Counter(zip(w, w[1:], w[2:]))
forb3 = [t for t in itertools.product(Rg, repeat=3) if t not in w3]
print(" forbidden 2-words:", forb2, "; forbidden 3-words:", len(forb3), "of", len(Rg) ** 3, forb3)
def charpoly(M):
    k = len(M); Mf = [[Fr(v) for v in r] for r in M]; I = [[Fr(int(i == j)) for j in range(k)] for i in range(k)]
    c = [Fr(1)]; Mk = [[Fr(0)] * k for _ in range(k)]
    for m in range(1, k + 1):
        Mk = [[sum(Mf[i][l] * (Mk[l][j] + (c[-1] * I[l][j])) for l in range(k)) for j in range(k)] for i in range(k)]
        c.append(-sum(Mk[i][i] for i in range(k)) / m)
    return c   # det(zI - M) = sum c_m z^(k-m)
cp = charpoly(A)
print(" order-1 SFT on the regime alphabet: det(I - zA) =", " + ".join("(%s)z^%d" % (v, m) for m, v in enumerate(cp) if v != 0),
      "; zeta(z) = 1/det(I - zA)")
lam = max(abs(np.linalg.eigvals(np.array(A, float))))
print(" topological entropy log2(lambda_max) = %.6f (lambda_max = %.6f) [numerical eigenvalue, the only float step]" % (math.log2(lam), lam))
# order-2 SFT: states = allowed 2-words, edges = allowed 3-words
st2 = sorted({(a, b) for a, b in zip(w, w[1:])}); j2 = {s: i for i, s in enumerate(st2)}
A2 = np.zeros((len(st2), len(st2)))
for (a, b, c) in w3: A2[j2[(a, b)], j2[(b, c)]] = 1
lam2 = max(abs(np.linalg.eigvals(A2))); print(" order-2 SFT (states = allowed 2-words): entropy log2 = %.6f" % math.log2(lam2))

def path_homology(V, E):
    """GLMY directed path homology dims H0, H1 over Q for a digraph without loops."""
    E = sorted({(a, b) for a, b in E if a != b}); Es = set(E); vi = {v: i for i, v in enumerate(V)}; ei = {e: i for i, e in enumerate(E)}
    def rank(M):
        M = [[Fr(x) for x in r] for r in M if any(r)]; rk = 0; cols = len(M[0]) if M else 0
        for c in range(cols):
            p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
            if p is None: continue
            M[rk], M[p] = M[p], M[rk]
            for i in range(len(M)):
                if i != rk and M[i][c] != 0:
                    f = M[i][c] / M[rk][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
            rk += 1
        return rk
    d1 = [[0] * len(E) for _ in V]
    for j, (a, b) in enumerate(E): d1[vi[b]][j] += 1; d1[vi[a]][j] -= 1
    r1 = rank(d1); b0 = len(V) - r1
    P2 = [(a, b, c) for (a, b) in E for (b2, c) in E if b2 == b]
    bad = sorted({(a, c) for a, b, c in P2 if a != c and (a, c) not in Es}); bi = {e: i for i, e in enumerate(bad)}
    N = [[0] * len(P2) for _ in bad]
    for j, (a, b, c) in enumerate(P2):
        if a != c and (a, c) not in Es: N[bi[(a, c)]][j] -= 1
    # Omega_2 = ker N ; rank of d2 on Omega_2 = rank([d2 ; N]) - rank(N)
    d2 = [[0] * len(P2) for _ in E]
    for j, (a, b, c) in enumerate(P2):
        d2[ei[(b, c)]][j] += 1; d2[ei[(a, b)]][j] += 1
        if a != c and (a, c) in Es: d2[ei[(a, c)]][j] -= 1
    rN = rank(N) if bad else 0
    r2 = rank(d2 + N) - rN if P2 else 0
    return b0, (len(E) - r1) - r2
print(" directed path homology (GLMY, over Q) of the regime digraph: (dim H0, dim H1) =",
      path_homology(Rg, [(a, b) for a, b in zip(w, w[1:])]))
BV = sorted({(p["phi"], p["h"]) for p in X})
print(" directed path homology of the base digraph on the %d occupied base points: (dim H0, dim H1) =" % len(BV),
      path_homology(BV, [((X[t]["phi"], X[t]["h"]), (X[t + 1]["phi"], X[t + 1]["h"])) for t in range(n - 1)]))
