"""03: P_128 := conv(Phi(D)) built and certified exactly. Output: 03_P128.json
Coordinates (m_0..m_6), m_7 = 36 - sum. Facets a.(m_0..m_6) <= b, primitive integer a.
Qhull only proposes hyperplanes; every facet is re-derived exactly (Fractions) from its incident vertices."""
import itertools, json, os, functools
from fractions import Fraction
import numpy as np
from scipy.spatial import ConvexHull
OUT = os.environ["OUT"]; NA, K, SUM = 37, 7, 36
combs = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
ms = []
for c in range(1, K + 1):
    Y = np.sort(np.c_[combs, np.full(len(combs), c)], axis=1)
    ms.append(np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), NA - Y[:, 6]].astype(np.int16))
S = np.unique(np.concatenate(ms), axis=0).astype(np.int64); del ms
key = lambda A: (A[:, :7] * (64 ** np.arange(7))).sum(1)
ks = np.sort(key(S))
def inS(A):
    ok = (A >= 0).all(1); kk = key(A); i = np.minimum(np.searchsorted(ks, kk), len(ks) - 1)
    return ok & (ks[i] == kk)
cand = np.ones(len(S), bool)
for a, b in itertools.combinations(range(8), 2):
    e = np.zeros(8, np.int64); e[a] = 1; e[b] = -1
    cand &= ~(inS(S + e) & inS(S - e))           # m is not the midpoint of two points of S along e_a - e_b
V = S[cand]
P7 = V[:, :7].astype(float); hull = ConvexHull(P7)
assert len(hull.vertices) == len(V)
def nullvec(rows):
    A = [[Fraction(int(x)) for x in r] for r in rows]; n = len(A[0]); piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0: A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; assert len(free) == 1
    v = [Fraction(0)] * n; v[free[0]] = Fraction(1)
    for i, c in enumerate(piv): v[c] = -A[i][free[0]]
    den = int(np.lcm.reduce([x.denominator for x in v])); w = [int(x * den) for x in v]
    g = int(np.gcd.reduce([abs(x) for x in w if x])); return [x // g for x in w]
facets = {}
for eq in hull.equations:
    on = tuple(np.where(np.abs(P7 @ eq[:7] + eq[7]) < 1e-7)[0])
    if on in facets.values(): continue
    Vf = V[list(on), :7]; a = nullvec([Vf[i] - Vf[0] for i in range(1, len(Vf))]); b = int(np.dot(a, Vf[0]))
    vals = V[:, :7] @ np.array(a)
    if vals.max() > b: a = [-x for x in a]; b = -b; vals = -vals
    assert vals.max() == b and tuple(np.where(vals == b)[0]) == on
    facets[tuple(a) + (b,)] = on
F = np.array(sorted(facets), dtype=np.int64); A7, b7 = F[:, :7], F[:, 7]
viol = max(int((S[s:s + 2_000_000, :7] @ A7.T - b7).max()) for s in range(0, len(S), 2_000_000)); assert viol <= 0
inc = V[:, :7] @ A7.T == b7
fs = [frozenset(np.where(inc[:, i])[0].tolist()) for i in range(len(F))]
def adim(vs):
    X = V[sorted(vs), :7]; return int(np.linalg.matrix_rank((X - X[0]).astype(float))) if len(X) > 1 else 0
allf = set(fs); cur = set(fs)
while cur:
    nxt = {a & b for a in cur for b in fs if (a & b) and (a & b) not in allf}; allf |= nxt; cur = nxt
top = frozenset(range(len(V))); DIM = {f: adim(f) for f in allf}; DIM[top] = 7
fvec = [sum(1 for f in allf if DIM[f] == d) for d in range(7)]
edges = sorted(tuple(sorted(f)) for f in allf if DIM[f] == 1)
bydim = {}
for f in allf: bydim.setdefault(DIM[f], []).append(f)
@functools.lru_cache(None)
def pull(f):
    if len(f) == DIM[f] + 1: return [tuple(sorted(f))]
    v = min(f); out = []
    for g in bydim[DIM[f] - 1]:
        if g < f and v not in g: out += [tuple(sorted(s + (v,))) for s in pull(g)]
    return out
simp = pull(top)
def det_int(M):
    M = [list(map(int, r)) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n): M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[-1][-1]
vols = [abs(det_int([V[s[i], :7] - V[s[0], :7] for i in range(1, 8)])) for s in simp]
assert min(vols) > 0 and abs(sum(vols) - hull.volume * 5040) < 1e-6 * sum(vols)
# lattice points of P (is S = P ∩ Λ ?)
inP = 0; comp = {}
for m0 in range(SUM + 1):
    for m1 in range(SUM + 1 - m0):
        for m2 in range(SUM + 1 - m0 - m1):
            r = SUM - m0 - m1 - m2
            if r not in comp:
                c = np.array(list(itertools.combinations(range(r + 4), 4)), dtype=np.int64).reshape(-1, 4)
                comp[r] = np.diff(np.c_[np.full(len(c), -1), c, np.full(len(c), r + 4)], axis=1) - 1
            pts = np.c_[np.tile([m0, m1, m2], (len(comp[r]), 1)), comp[r][:, :4]]
            inP += int(((pts @ A7.T) <= b7).all(1).sum())
Qfacets = {f"m{i}>=0": any(np.array_equal(F[k], np.r_[-np.eye(7, dtype=int)[i], 0]) for k in range(len(F))) for i in range(7)}
Qfacets["m7>=0"] = any(np.array_equal(F[k], np.r_[np.ones(7, dtype=int), 36]) for k in range(len(F)))
cert = dict(N_S=int(len(S)), n_vertices=int(len(V)), n_facets=int(len(F)), n_edges=len(edges), f_vector=fvec,
            euler=int(sum((-1) ** d * x for d, x in enumerate(fvec))), max_violation_over_S=viol,
            n_simplices_pulling_lex=len(simp), volume_7fact=int(sum(vols)), lattice_points=inP, S_equals_P_cap_Lambda=inP == len(S),
            Q_facets_are_P_facets=Qfacets)
for k_, want in [("n_vertices", 79), ("n_facets", 128), ("n_edges", 465), ("n_simplices_pulling_lex", 2915), ("euler", 2)]:
    assert cert[k_] == want, (k_, cert[k_])
json.dump(dict(certificate=cert, vertices=V.tolist(), facets=F.tolist(), edges=[list(e) for e in edges], simplices=[list(s) for s in simp]),
          open(os.path.join(OUT, "03_P128.json"), "w"))
print("03 done", cert)
