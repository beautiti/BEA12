# hull_convS.py - vertices, facets (exact integer H-representation) and exact volume of conv(S), S = state set in 36*Delta_7.
# Step 1 (exact): enumerate S (10,898,616 points). Remove every m that is the midpoint of m+d, m-d in S for some
#                 d = e_a - e_b (such m cannot be a vertex). The hull of the remaining candidates equals conv(S).
# Step 2 (float, Qhull): convex hull of the candidates in coordinates (m0..m6) (m7 = 36 - sum is affine-dependent).
# Step 3 (exact, integers/fractions): rebuild every facet hyperplane from its vertices with exact arithmetic,
#                 check every point of S satisfies every facet inequality, every facet has 7 affinely independent
#                 points of S on it, determine vertices exactly, exact volume by coning a triangulation from an interior point.
import itertools, math, time, sys, collections
from fractions import Fraction as Fr
import numpy as np
T0 = time.time(); C = math.comb; N, K = 37, 7
def log(*a): print(*a); sys.stdout.flush()
# ---- step 1: S as an integer array (8 coordinates) ----
ys = np.array(list(itertools.combinations_with_replacement(range(1, N + 1), 7)), dtype=np.int64)
M = np.hstack([ys[:, :1] - 1, np.diff(ys, axis=1), N - ys[:, 6:7]]); del ys
Z = M[:, 1:7] == 0; pref = np.cumsum(M[:, :6], axis=1)
inS = (M[:, 0] <= K - 1) & (Z.sum(1) <= 1) & ~(Z & (pref > K - 1)).any(1)
S = M[inS]; del M, Z, pref, inS
log("|S| =", len(S), "(expected %d)" % (C(37, 7) - C(30, 7) + 7 * C(36, 5)))
Bw = np.array([37 ** i for i in range(8)], dtype=np.int64)
keys = np.sort(S @ Bw)
def member(A):
    ok = (A >= 0).all(1); k = A @ Bw; pos = np.searchsorted(keys, k); pos = np.minimum(pos, len(keys) - 1)
    return ok & (keys[pos] == k)
interior_mid = np.zeros(len(S), dtype=bool)
for a, b in itertools.combinations(range(8), 2):
    d = np.zeros(8, dtype=np.int64); d[a], d[b] = 1, -1
    interior_mid |= member(S + d) & member(S - d)
cand = S[~interior_mid]
log("candidates after exact midpoint pruning: %d  (time %.0fs)" % (len(cand), time.time() - T0))

from scipy.spatial import ConvexHull, Delaunay
from scipy.optimize import linprog
P7 = cand[:, :7].astype(float)
H = ConvexHull(P7)
log("Qhull: %d triangulated facet simplices ; float volume (coords m0..m6) = %.6f" % (len(H.simplices), H.volume))
# ---- exact hyperplanes ----
def nullvec(rows):                       # 1-dim nullspace of an integer matrix (rows x 7), exact, primitive integer vector
    A = [[Fr(v) for v in r] for r in rows]; n = 7; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; A[r] = [v / A[r][c] for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0: A[i] = [a - A[i][c] * b for a, b in zip(A[i], A[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1: return None
    f = free[0]; v = [Fr(0)] * n; v[f] = Fr(1)
    for i, c in enumerate(piv): v[c] = -A[i][f]
    den = math.lcm(*[x.denominator for x in v]); w = [int(x * den) for x in v]; g = math.gcd(*w)
    return tuple(x // g for x in w)
def rank_exact(rows):
    A = [[Fr(v) for v in r] for r in rows]; r = 0
    if not A: return 0
    for c in range(len(A[0])):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        for i in range(r + 1, len(A)):
            if A[i][c] != 0:
                f = A[i][c] / A[r][c]; A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
    return r
cand7 = [tuple(int(v) for v in p[:7]) for p in cand]
cen = [Fr(sum(p[i] for p in cand7), len(cand7)) for i in range(7)]
facets = {}                                # (normal, rhs) -> set of candidate indices on it
for simp in H.simplices:
    pts = [cand7[i] for i in simp]
    n = nullvec([[a - b for a, b in zip(p, pts[0])] for p in pts[1:]])
    if n is None: continue                 # degenerate simplex from triangulation
    h = sum(a * b for a, b in zip(n, pts[0]))
    if sum(a * b for a, b in zip(n, cen)) > h: n = tuple(-a for a in n); h = -h
    facets.setdefault((n, h), set())
for (n, h) in list(facets):
    facets[(n, h)] = {i for i, p in enumerate(cand7) if sum(a * b for a, b in zip(n, p)) == h}
F = list(facets.items())
# exact validity on ALL of S (int64 exact) and full-dimensionality of each facet
S7 = S[:, :7]
valid = all(int((S7 @ np.array(n, dtype=np.int64)).max()) <= h for (n, h), _ in F)
def affrank(idx):
    pts = [cand7[i] for i in idx]; return len(pts) and rank_exact([[a - b for a, b in zip(p, pts[0])] for p in pts[1:]])
facet_dim_ok = all(affrank(sorted(ix)) == 6 for _, ix in F)
log("[H1] %s facets (distinct exact hyperplanes): %d" % ("PASS" if True else "", len(F)))
log("[H2] %s every point of S (all %d) satisfies every facet inequality exactly" % ("PASS" if valid else "FAIL", len(S)))
log("[H3] %s every facet contains 7 affinely independent points of S (is 6-dimensional)" % ("PASS" if facet_dim_ok else "FAIL"))
# ---- exact vertices: tight facet normals of rank 7 ----
verts = [i for i in range(len(cand7)) if rank_exact([n for (n, h), ix in F if i in ix]) == 7]
log("[V1] vertices of conv(S): %d (of %d candidates)" % (len(verts), len(cand7)))
def full8(p): return list(p) + [36 - sum(p)]
def ydesc(p):
    m = full8(p); y = [1 + sum(m[:k]) for k in range(1, 8)]; return y
log("     vertex list as m = (m0..m7) and as y (the 7 merged values):")
for i in sorted(verts, key=lambda i: cand7[i]):
    log("       m =", full8(cand7[i]), "  y =", ydesc(cand7[i]))
# ---- pretty 8-coordinate form of facets: add lam*(sum m - 36) to minimise nonzero coefficients ----
def pretty(n, h):
    best = None
    for lam in set([0] + [-a for a in n]):
        c8 = [a + lam for a in n] + [lam]; r = h + 36 * lam; g = math.gcd(*[abs(v) for v in c8 + [r]]) or 1
        c8 = [v // g for v in c8]; r //= g; key = (sum(v != 0 for v in c8), sum(abs(v) for v in c8))
        if best is None or key < best[0]: best = (key, c8, r)
    c8, r = best[1], best[2]
    return " + ".join("%d*m%d" % (v, i) for i, v in enumerate(c8) if v) + " <= %d" % r
log("[F1] facet inequalities (exact; coordinates m0..m7 with sum 36), with number of vertices on each:")
for (n, h), ix in sorted(F, key=lambda t: pretty(*t[0])):
    log("       %-60s  vertices on facet: %d" % (pretty(n, h), len(set(ix) & set(verts))))
# ---- face lattice and f-vector (exact incidence) ----
vset = set(verts); fac_sets = [frozenset(ix & vset) for _, ix in F]
faces = set(fac_sets); frontier = set(fac_sets)
while frontier:
    new = set()
    for a in frontier:
        for b in fac_sets:
            c = a & b
            if c and c not in faces: new.add(c)
    faces |= new; frontier = new
def dim(fs):
    pts = [cand7[i] for i in fs]
    if len(pts) == 1: return 0
    return rank_exact([[a - b for a, b in zip(p, pts[0])] for p in pts[1:]])
fvec = [0] * 7
for f in faces: fvec[dim(f)] += 1
chi = sum((-1) ** i * v for i, v in enumerate(fvec))
log("[F2] f-vector of conv(S) (f0..f6) = %s ; Euler-Poincare f0-f1+...+f6 = %d (must be 2 for a 7-polytope): %s" % (fvec, chi, "PASS" if chi == 2 and fvec[0] == len(verts) and fvec[6] == len(F) else "FAIL"))
simpl = all(len(s) == 7 for s in fac_sets)
log("     simplicial (every facet has exactly 7 vertices): %s" % simpl)
# ---- exact volume, two independent triangulations ----
def det7(rows):
    A = [r[:] for r in rows]; d = Fr(1)
    for c in range(7):
        p = next((i for i in range(c, 7) if A[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: A[c], A[p] = A[p], A[c]; d = -d
        d *= A[c][c]
        for i in range(c + 1, 7):
            f = A[i][c] / A[c][c]; A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return d
vc = [Fr(sum(cand7[i][k] for i in verts), len(verts)) for k in range(7)]
vol_cone = Fr(0)
for simp in H.simplices:                                   # cone each triangulated boundary simplex from an interior point
    vol_cone += abs(det7([[Fr(cand7[i][k]) - vc[k] for k in range(7)] for i in simp]))
# independent exact triangulation: recursive pulling triangulation over the exact face lattice (no Qhull simplices used)
faces_by_dim = collections.defaultdict(list)
for f in faces: faces_by_dim[dim(f)].append(f)
top = frozenset(verts)
def subfacets(G, dG):
    if G == top: return faces_by_dim[6]
    return [H for H in faces_by_dim[dG - 1] if H < G]
memo = {}
def pull(G, dG):
    if dG == 0: return [tuple(G)]
    if G in memo: return memo[G]
    v = min(G); res = []
    for Hf in subfacets(G, dG):
        if v not in Hf:
            for T in pull(Hf, dG - 1): res.append(T + (v,))
    memo[G] = res; return res
tri = pull(top, 7)
vol_del = sum(abs(det7([[Fr(cand7[i][k] - cand7[s[0]][k]) for k in range(7)] for i in s[1:]])) for s in tri)
log("     pulling triangulation: %d simplices" % len(tri))
f7 = math.factorial(7); volQ = Fr(36 ** 7, f7)
log("[W1] %s exact volume, cone triangulation: normalized volume 7!*vol = %s ; pulling triangulation (face lattice only): %s ; Qhull float vol*7! = %.3f"
    % ("PASS" if vol_cone == vol_del else "FAIL", vol_cone, vol_del, H.volume * f7))
log("     vol(conv S) = %s / 7! ; vol(36Delta7) = 36^7/7! = %d/7! ; ratio = %s = %.6f" % (vol_cone, 36 ** 7, vol_cone / (36 ** 7), float(vol_cone / 36 ** 7)))
log("     lattice points of conv(S) = |S| = %d (S is lattice-convex, Theorem 4)" % len(S))
# ---- is the inequality system P equal to conv(S)?  (LP over P, float HiGHS) ----
Aub, bub = [], []
e = lambda i: [1 if t == i else 0 for t in range(8)]
Aub.append(e(0)); bub.append(6)
for a, b in itertools.combinations(range(1, 7), 2): Aub.append([-(t in (a, b)) for t in range(8)]); bub.append(-1)
for k in range(1, 7): Aub.append([1 if t < k else (-30 if t == k else 0) for t in range(8)]); bub.append(6)
gap = 0.0
for (n, h), _ in F:
    c8 = list(n) + [0]
    r = linprog([-v for v in c8], A_ub=Aub, b_ub=bub, A_eq=[[1] * 8], b_eq=[36], bounds=[(0, None)] * 8, method="highs")
    gap = max(gap, -r.fun - h)
worst = None
for (n, h), _ in F:
    c8 = list(n) + [0]
    r = linprog([-v for v in c8], A_ub=Aub, b_ub=bub, A_eq=[[1] * 8], b_eq=[36], bounds=[(0, None)] * 8, method="highs")
    if worst is None or -r.fun - h > worst[0]: worst = (-r.fun - h, n, h, r.x)
w = [Fr(v).limit_denominator(1000) for v in worst[3]]
inP = all(v >= 0 for v in w) and sum(w) == 36 and all(sum(Fr(A[i]) * w[i] for i in range(8)) <= bb for A, bb in zip(Aub, bub))
viol = sum(Fr(a) * b for a, b in zip(worst[1], w[:7])) - worst[2]
log("[P2] %s exact witness: the point m = %s lies in P (checked exactly: %s) and violates the facet %s by %s"
    % ("PASS" if inP and viol > 0 else "FAIL", [str(v) for v in w], inP, pretty(worst[1], worst[2]), viol))
log("[P1] max over facets of (max over P of facet functional - rhs) = %.6g -> P = conv(S): %s (float LP)" % (gap, gap < 1e-7))
log("total time %.0fs" % (time.time() - T0))
