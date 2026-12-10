"""Construction and exact certificate of the polytope P_128.

DEFINITION (pre-specified in config.json):
    P_128 := conv(S),  S := Phi(D) ⊂ Q ∩ Λ,  D = X × [7],  Q = 36Δ_7.
Coordinates: a point m ∈ Λ is represented by (m_0..m_6); m_7 = 36 - Σ_{i<7} m_i.
Every inequality is a·(m_0..m_6) <= b with integer a, b (a_7 = 0 in 8-dim form).

Outputs (p128/):
    vertices.csv   79 rows m_0..m_7, lexicographic order (this order is the pulling order)
    facets.csv     128 rows a_0..a_6,b (primitive integer normals), lexicographic order
    edges.csv      465 rows u,v (vertex indices, u<v)
    simplices.csv  2,915 rows of 8 vertex indices: pulling triangulation, vertices pulled in index order
    certificate.json  every verification below, with exact integers
Every check is exact (integer arithmetic) except that Qhull is used only to *propose*
facet hyperplanes; each proposed facet is then re-derived exactly from its vertex set.
"""
import itertools, json, os, sys, pathlib, functools, hashlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
from fractions import Fraction
from scipy.spatial import ConvexHull
import lib

T0 = time.time()
cfg = lib.load_cfg()
NA, K, SUM = cfg["space"]["N_A"], cfg["space"]["K"], cfg["space"]["lattice_sum"]
os.makedirs("p128", exist_ok=True)
cert = {}

# ---- 1. S = Phi(D), full enumeration
combs = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
ms = []
for c in range(1, K + 1):
    m, _ = lib.Phi_Psi(combs, np.full(len(combs), c, dtype=np.int64), NA)
    ms.append(m.astype(np.int16))
S = np.unique(np.concatenate(ms), axis=0).astype(np.int64)
del ms
cert["N_D"] = int(len(combs) * K); cert["N_S"] = int(len(S))
print("S:", len(S), flush=True)

# ---- 2. candidate vertices: m is not the midpoint of m±(e_a-e_b) inside S (necessary condition)
B = 64
key = lambda A: (A[:, :7] * (B ** np.arange(7))).sum(1)
ks = np.sort(key(S))
def inS(A):
    ok = (A >= 0).all(1)
    kk = key(A); i = np.minimum(np.searchsorted(ks, kk), len(ks) - 1)
    return ok & (ks[i] == kk)
cand = np.ones(len(S), bool)
for a, b in itertools.combinations(range(8), 2):
    e = np.zeros(8, np.int64); e[a] = 1; e[b] = -1
    cand &= ~(inS(S + e) & inS(S - e))
V = S[cand]                                   # lexicographic (np.unique order)
cert["n_candidates"] = int(len(V))
print("candidates:", len(V), flush=True)

# ---- 3. facets: proposed by Qhull, re-derived exactly from incident vertex sets
P7 = V[:, :7].astype(float)
hull = ConvexHull(P7)
assert len(hull.vertices) == len(V), "every candidate must be a vertex of its own hull"


def int_nullvec(rows):
    """primitive integer vector spanning the 1-dim nullspace of an integer matrix (exact, Fractions)."""
    A = [[Fraction(int(x)) for x in r] for r in rows]
    n = len(A[0]); piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    assert len(free) == 1, f"nullspace dim {len(free)}"
    v = [Fraction(0)] * n; v[free[0]] = Fraction(1)
    for i, c in enumerate(piv): v[c] = -A[i][free[0]]
    den = np.lcm.reduce([x.denominator for x in v]); w = [int(x * den) for x in v]
    g = np.gcd.reduce([abs(x) for x in w if x]); return [x // g for x in w]


facets = {}
for eq in hull.equations:
    on = tuple(np.where(np.abs(P7 @ eq[:7] + eq[7]) < 1e-7)[0])
    if on in facets.values(): continue
    Vf = V[list(on)][:, :7]
    a = int_nullvec([Vf[i] - Vf[0] for i in range(1, len(Vf))])
    b = int(np.dot(a, Vf[0]))
    vals = V[:, :7] @ np.array(a)
    if vals.max() > b: a = [-x for x in a]; b = -b; vals = -vals
    assert vals.max() == b and tuple(np.where(vals == b)[0]) == on
    facets[tuple(a) + (b,)] = on
Fk = sorted(facets)
F = np.array(Fk, dtype=np.int64)
A7, b7 = F[:, :7], F[:, 7]
cert["n_facets"] = int(len(F))

# ---- 4. exact containment: every point of S satisfies all facet inequalities  => conv(S) = conv(V)
viol = max(int((S[s:s + 2_000_000, :7] @ A7.T - b7).max()) for s in range(0, len(S), 2_000_000))
cert["max_violation_over_S"] = viol
assert viol <= 0
cert["vertices_subset_of_S"] = bool(np.all(inS(V)))

# ---- 5. face lattice, f-vector, Euler
inc = (V[:, :7] @ A7.T == b7)                # vertex-facet incidence (exact)
fs = [frozenset(np.where(inc[:, i])[0].tolist()) for i in range(len(F))]
def affdim(vs):
    X = V[sorted(vs)][:, :7]
    return int(np.linalg.matrix_rank((X - X[0]).astype(float))) if len(X) > 1 else 0
allf = set(fs); cur = set(fs)
while cur:
    nxt = {a & b for a in cur for b in fs if (a & b) and (a & b) not in allf}
    allf |= nxt; cur = nxt
top = frozenset(range(len(V)))
DIM = {f: affdim(f) for f in allf}; DIM[top] = 7
fvec = [sum(1 for f in allf if DIM[f] == d) for d in range(7)]
cert["f_vector"] = fvec
cert["euler_characteristic"] = int(sum((-1) ** d * x for d, x in enumerate(fvec)))
edges = sorted(tuple(sorted(f)) for f in allf if DIM[f] == 1)
assert all(len(e) == 2 for e in edges)
cert["n_edges"] = len(edges)

# ---- 6. pulling triangulation, vertices pulled in index (lexicographic) order
bydim = {}
for f in allf: bydim.setdefault(DIM[f], []).append(f)
@functools.lru_cache(None)
def pull(f):
    if len(f) == DIM[f] + 1: return [tuple(sorted(f))]
    v = min(f)
    out = []
    for g in bydim[DIM[f] - 1]:
        if g < f and v not in g:
            out += [tuple(sorted(s + (v,))) for s in pull(g)]
    return out
simp = pull(top)
cert["n_simplices_pulling_lex"] = len(simp)


def det_int(M):
    """exact determinant (Bareiss, Python ints)."""
    M = [list(map(int, r)) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[-1][-1]


vols = [abs(det_int([V[s[i], :7] - V[s[0], :7] for i in range(1, 8)])) for s in simp]
assert min(vols) > 0, "degenerate simplex"
cert["sum_normalized_volume_7!Vol"] = int(sum(vols))
cert["qhull_volume_times_7!"] = float(hull.volume * 5040)
cert["volume_match"] = abs(sum(vols) - hull.volume * 5040) < 1e-6 * sum(vols)
assert cert["volume_match"]

# ---- 7. lattice points of P vs S  (is S = P ∩ Λ ?)
inP = 0
comp = {}
def compositions(r, k):
    if (r, k) not in comp:
        c = np.array(list(itertools.combinations(range(r + k - 1), k - 1)), dtype=np.int64).reshape(-1, k - 1)
        bars = np.concatenate([np.full((len(c), 1), -1), c, np.full((len(c), 1), r + k - 1)], 1)
        comp[(r, k)] = np.diff(bars, axis=1) - 1
    return comp[(r, k)]
for m0 in range(SUM + 1):
    for m1 in range(SUM + 1 - m0):
        for m2 in range(SUM + 1 - m0 - m1):
            r = SUM - m0 - m1 - m2
            tail = compositions(r, 5)                    # m3..m7
            pts = np.concatenate([np.tile([m0, m1, m2], (len(tail), 1)), tail[:, :4]], 1)
            inP += int(((pts @ A7.T) <= b7).all(1).sum())
cert["lattice_points_P_cap_Lambda"] = inP
cert["S_equals_P_cap_Lambda"] = bool(inP == len(S))

# ---- write
np.savetxt("p128/vertices.csv", V, fmt="%d", delimiter=",", header="m0,m1,m2,m3,m4,m5,m6,m7", comments="")
np.savetxt("p128/facets.csv", F, fmt="%d", delimiter=",", header="a0,a1,a2,a3,a4,a5,a6,b  (a.(m0..m6) <= b)", comments="")
np.savetxt("p128/edges.csv", np.array(edges), fmt="%d", delimiter=",", header="u,v", comments="")
np.savetxt("p128/simplices.csv", np.array(simp), fmt="%d", delimiter=",", header="v0,v1,v2,v3,v4,v5,v6,v7", comments="")
for fn in ["vertices", "facets", "edges", "simplices"]:
    cert[f"sha256_{fn}.csv"] = hashlib.sha256(open(f"p128/{fn}.csv", "rb").read()).hexdigest()
cert["runtime_s"] = time.time() - T0
json.dump(cert, open("p128/certificate.json", "w"), indent=1)
print(json.dumps(cert, indent=1))
for k, want in [("n_facets", 128), ("n_candidates", 79), ("n_edges", 465), ("n_simplices_pulling_lex", 2915), ("euler_characteristic", 2)]:
    assert cert[k] == want, (k, cert[k], want)
print("P128 CERTIFIED")
