# 1_hull_certificate.py - exact certificate of P_128 = conv(S) in 36*Delta_7: vertices, facets, face lattice, edges, triangulation,
# lattice-point count and volume. Every decision is made in exact integer / rational arithmetic (cddlib with GMP).
# Floating point (scipy Qhull) is used ONLY as an independent second method whose result is compared with the exact one (H4, W1).
# Single output: geometric_study/1_hull_certificate.json (the certificate; the run log is stored inside it under "log").
# Coordinates: m = (m0..m7), sum 36; computations use (m0..m6), m7 = 36 - (m0+..+m6).
# Run from the repository root:  python3 -I geometric_study/1_hull_certificate.py
import itertools, math, time, sys, collections, platform
from fractions import Fraction as Fr
import numpy as np, scipy, cdd, cdd.gmp
from scipy.spatial import ConvexHull
T0 = time.time(); C = math.comb; N, K = 37, 7

LOG = []
def log(*a): LOG.append(" ".join(str(x) for x in a))
def check(tag, ok, msg):
    log("[%s] %s %s" % (tag, "PASS" if ok else "FAIL", msg))
    if not ok: print("\n".join(LOG), file=sys.stderr); raise SystemExit("stopped at failed check %s" % tag)
def rank_exact(rows):
    A = [[Fr(v) for v in row] for row in rows]
    if not A: return 0
    rk = 0
    for col in range(len(A[0])):
        piv = next((i for i in range(rk, len(A)) if A[i][col] != 0), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]
        for i in range(rk + 1, len(A)):
            if A[i][col] != 0:
                f = A[i][col] / A[rk][col]; A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk
def affine_dim(pts):
    pts = list(pts)
    return -1 if not pts else rank_exact([[a - b for a, b in zip(p, pts[0])] for p in pts[1:]])
def primitive(v):
    den = math.lcm(*[Fr(x).denominator for x in v]); w = [int(Fr(x) * den) for x in v]; g = math.gcd(*w) or 1
    return tuple(x // g for x in w)
def det_exact(rows):
    A = [[Fr(v) for v in row] for row in rows]; n = len(A); d = Fr(1)
    for col in range(n):
        piv = next((i for i in range(col, n) if A[i][col] != 0), None)
        if piv is None: return Fr(0)
        if piv != col: A[col], A[piv] = A[piv], A[col]; d = -d
        d *= A[col][col]
        for i in range(col + 1, n):
            f = A[i][col] / A[col][col]; A[i] = [a - f * b for a, b in zip(A[i], A[col])]
    return d
log("environment: Python %s ; numpy %s ; scipy %s ; pycddlib (cddlib with GMP rationals)" % (platform.python_version(), np.__version__, scipy.__version__))

# ===== 1. all lattice points of Q = 36*Delta_7, and S =====
Y = np.array(list(itertools.combinations_with_replacement(range(1, N + 1), 7)), dtype=np.int16)
Q = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), N - Y[:, 6:7]]).astype(np.int16); del Y
check("S1", len(Q) == C(43, 7) and bool((Q.sum(1) == 36).all()), "lattice points of 36*Delta_7: %d = C(43,7), all with sum 36" % len(Q))
Z = Q[:, 1:7] == 0; pref = np.cumsum(Q[:, :6].astype(np.int32), axis=1)
S_mask = (Q[:, 0] <= K - 1) & (Z.sum(1) <= 1) & ~(Z & (pref > K - 1)).any(1); del Z, pref
S = Q[S_mask].astype(np.int64)
check("S2", len(S) == C(37, 7) - C(30, 7) + 7 * C(36, 5), "|S| = %d = C(37,7) - C(30,7) + 7*C(36,5) (definition: Corollary 2.1)" % len(S))

# ===== 2. exact pruning of points that cannot be vertices =====
# Lemma: if m, m+d, m-d all lie in S (d != 0) then m = midpoint, so m is not a vertex of conv(S); removing all such m keeps conv(S).
Bw = np.array([37 ** i for i in range(8)], dtype=np.int64); keys = np.sort(S @ Bw)
def member(A):
    k = A @ Bw; pos = np.minimum(np.searchsorted(keys, k), len(keys) - 1)
    return (A >= 0).all(1) & (keys[pos] == k)
is_mid = np.zeros(len(S), dtype=bool)
for a, b in itertools.combinations(range(8), 2):
    d = np.zeros(8, dtype=np.int64); d[a], d[b] = 1, -1
    is_mid |= member(S + d) & member(S - d)
cand = [tuple(int(v) for v in p[:7]) for p in S[~is_mid]]
check("C1", len(cand) > 0, "candidates after exact midpoint pruning (d = e_a - e_b, 28 directions): %d   (time %.0fs)" % (len(cand), time.time() - T0))

# ===== 3. METHOD A (exact): V -> H by double description, cddlib with GMP rationals =====
Vmat = cdd.gmp.matrix_from_array([[1] + list(p) for p in cand], rep_type=cdd.RepType.GENERATOR)
Hrows = cdd.gmp.copy_inequalities(cdd.gmp.polyhedron_from_matrix(Vmat))
check("H0", len(Hrows.lin_set) == 0, "cdd: no equations in the H-representation (conv(S) is full-dimensional in coordinates m0..m6)")
facets = []                                   # list of (n, h) meaning n . x <= h, n primitive integer
for row in Hrows.array:                       # cdd row [b, a] means b + a.x >= 0  <=>  (-a).x <= b
    v = primitive([-Fr(x) for x in row[1:]] + [Fr(row[0])]); facets.append((tuple(v[:7]), v[7]))
facets = sorted(set(facets))
on = {f: frozenset(i for i, p in enumerate(cand) if sum(a * b for a, b in zip(f[0], p)) == f[1]) for f in facets}
check("H1", len(facets) == len(Hrows.array), "cdd (exact) facet count: %d" % len(facets))
check("H2", all(int((S[:, :7] @ np.array(n, dtype=np.int64)).max()) <= h for n, h in facets),
      "every point of S (all %d) satisfies every facet inequality (exact int64)" % len(S))
check("H3", all(affine_dim(cand[i] for i in on[f]) == 6 for f in facets),
      "every inequality is tight on 7 affinely independent points of S: each is a facet, none redundant (exact rank)")

# ===== 4. METHOD B (float, independent): Qhull, then exact rebuild of each hyperplane; compare with method A =====
Hq = ConvexHull(np.array(cand, dtype=float))
q_facets, degenerate = set(), 0
cen = [Fr(sum(p[k] for p in cand), len(cand)) for k in range(7)]
for simp in Hq.simplices:
    pts = [cand[i] for i in simp]
    M6 = [[a - b for a, b in zip(p, pts[0])] for p in pts[1:]]
    if rank_exact(M6) < 6: degenerate += 1; continue          # counted and reported, not silently dropped
    n = primitive([(-1) ** k * det_exact([r[:k] + r[k + 1:] for r in M6]) for k in range(7)])   # exact normal by cofactors
    h = sum(a * b for a, b in zip(n, pts[0]))
    if sum(a * b for a, b in zip(n, cen)) > h: n = tuple(-a for a in n); h = -h
    q_facets.add((n, h))
log("     Qhull: %d triangulated boundary simplices, of which %d are degenerate (rank < 6) and carry no hyperplane"
    % (len(Hq.simplices), degenerate))
check("H4", q_facets == set(facets), "Qhull (float search + exact rebuild) gives exactly the same %d facets as cdd (exact)" % len(q_facets))

# ===== 5. independent geometric lattice-point count of conv(S) =====
A = np.array([n for n, h in facets], dtype=np.int32).T; hv = np.array([h for n, h in facets], dtype=np.int32)
inside = np.zeros(len(Q), dtype=bool)
for s in range(0, len(Q), 1_000_000):
    inside[s:s + 1_000_000] = ((Q[s:s + 1_000_000, :7].astype(np.int32) @ A) <= hv).all(1)
check("L1", int(inside.sum()) == len(S) and bool((inside == S_mask).all()),
      "lattice points of 36*Delta_7 satisfying all %d facet inequalities: %d ; this set equals S point by point (conv(S) ∩ Z^8 = S, counted geometrically)"
      % (len(facets), int(inside.sum())))
del inside, Q, S_mask

# ===== 6. vertices: two exact methods =====
Hmat = cdd.gmp.matrix_from_array([[h] + [-a for a in n] for n, h in facets], rep_type=cdd.RepType.INEQUALITY)
G = cdd.gmp.copy_generators(cdd.gmp.polyhedron_from_matrix(Hmat))
cdd_verts = sorted(tuple(int(Fr(x)) for x in row[1:]) for row in G.array)
check("V0", all(Fr(row[0]) == 1 for row in G.array) and all(Fr(x).denominator == 1 for row in G.array for x in row[1:]),
      "cdd H -> V: %d generators, all points (no rays), all integral" % len(G.array))
rank_verts = sorted(cand[i] for i in range(len(cand)) if rank_exact([n for (n, h) in facets if i in on[(n, h)]]) == 7)
check("V1", cdd_verts == rank_verts, "vertices by cdd (H -> V) = vertices by exact rank of tight normals: %d" % len(cdd_verts))
Sset = set(map(tuple, S[:, :7].tolist()))
check("V2", all(v in Sset for v in cdd_verts), "every vertex is a point of S")
vid = {p: i for i, p in enumerate(cand)}; verts = frozenset(vid[v] for v in cdd_verts)

# ===== 7. face lattice (exact): every face of a polytope is the intersection of the facets containing it =====
fac_sets = [on[f] & verts for f in facets]
faces = set(fac_sets); frontier = set(fac_sets)
while frontier:
    new = {a & b for a in frontier for b in fac_sets} - faces - {frozenset()}
    faces |= new; frontier = new
dimf = {F: affine_dim(cand[i] for i in F) for F in faces}
ok_dim = all(dimf[F] == 7 - rank_exact([n for (n, h), fs in zip(facets, fac_sets) if F <= fs]) for F in faces)
check("F1", ok_dim, "for each of the %d faces: affine dimension of its vertices = 7 - rank of the normals of the facets containing it (exact)" % len(faces))
top, bottom = frozenset(verts), frozenset()
dimf[top] = 7; dimf[bottom] = -1
by_dim = collections.defaultdict(list)
for F, d in dimf.items(): by_dim[d].append(F)
up = {F: [H for H in by_dim[dimf[F] + 1] if F < H] for F in dimf if dimf[F] < 7}
diamond_bad = 0
for F in up:
    if dimf[F] > 5: continue
    cnt = collections.Counter(H for Kf in up[F] for H in up[Kf])
    diamond_bad += sum(1 for H, c in cnt.items() if c != 2)
check("F2", diamond_bad == 0, "diamond property: every interval [G, H] with dim H = dim G + 2 (including the empty face and conv(S)) contains exactly 2 faces")
fvec = [len(by_dim[d]) for d in range(7)]
chi = sum((-1) ** d * v for d, v in enumerate(fvec))
check("F3", chi == 2 and fvec[0] == len(verts) and fvec[6] == len(facets),
      "f-vector (f0..f6) = %s ; Euler-Poincare f0 - f1 + ... + f6 = %d (= 2 for a 7-polytope)" % (fvec, chi))
log("     simplicial: %s ; simple: %s" % (all(len(F) == 7 for F in fac_sets), all(len(up[frozenset([v])]) == 7 for v in verts)))

# ===== 8. exact volume: two triangulations =====
memo = {}
def pull(F):                                   # pulling triangulation of face F, built only from the exact face lattice
    if dimf[F] == 0: return [tuple(F)]
    if F in memo: return memo[F]
    v = min(F); res = [T + (v,) for H in by_dim[dimf[F] - 1] if H < F and v not in H for T in pull(H)]
    memo[F] = res; return res
tri = pull(top)
vol_pull = sum(abs(det_exact([[cand[i][k] - cand[s[0]][k] for k in range(7)] for i in s[1:]])) for s in tri)
vc = [Fr(sum(cand[i][k] for i in verts), len(verts)) for k in range(7)]
vol_cone = sum(abs(det_exact([[Fr(cand[i][k]) - vc[k] for k in range(7)] for i in simp])) for simp in Hq.simplices)
check("W1", vol_pull == vol_cone, "normalized volume 7!*vol: pulling triangulation (exact lattice, %d simplices) = %s ; cone over Qhull boundary triangulation (exact dets) = %s"
      % (len(tri), vol_pull, vol_cone))
log("     vol(conv S) = %s/7! ; vol(36*Delta_7) = 36^7/7! = %d/7! ; ratio = %s = %.6f ; Qhull float vol*7! = %.3f"
    % (vol_pull, 36 ** 7, Fr(vol_pull, 36 ** 7), float(Fr(vol_pull, 36 ** 7)), Hq.volume * 5040))

# ===== 9. P versus conv(S), both directions, exact =====
Prows = [[0] + [int(t == i) for t in range(7)] for i in range(7)]                      # m_i >= 0, i = 0..6
Prows.append([36] + [-1] * 7)                                                         # m_7 >= 0
Prows.append([6] + [-int(t == 0) for t in range(7)])                                  # m_0 <= 6
for a, b in itertools.combinations(range(1, 7), 2): Prows.append([-1] + [int(t in (a, b)) for t in range(7)])   # m_a + m_b >= 1
for k in range(1, 7): Prows.append([6] + [-1 if t < k else (30 if t == k else 0) for t in range(7)])           # prefix - 30 m_k <= 6
def inP(x): return all(r[0] + sum(Fr(c) * Fr(v) for c, v in zip(r[1:], x)) >= 0 for r in Prows)
check("P1", all(inP(v) for v in cdd_verts), "every vertex of conv(S) satisfies every inequality of P (exact): conv(S) ⊆ P")
PG = cdd.gmp.copy_generators(cdd.gmp.polyhedron_from_matrix(cdd.gmp.matrix_from_array(Prows, rep_type=cdd.RepType.INEQUALITY)))
Pverts = [tuple(Fr(x) for x in row[1:]) for row in PG.array]
outside = [x for x in Pverts if any(sum(Fr(a) * b for a, b in zip(n, x)) > h for n, h in facets)]
nonint = [x for x in Pverts if any(v.denominator != 1 for v in x)]
check("P2", all(Fr(row[0]) == 1 for row in PG.array) and len(outside) > 0,
      "vertices of P (cdd, exact): %d ; non-integral: %d ; outside conv(S): %d -> P ≠ conv(S)" % (len(Pverts), len(nonint), len(outside)))
w = outside[0]
log("     example vertex of P outside conv(S): m = %s" % ([str(v) for v in w] + [str(36 - sum(w))]))

# ===== 10. automatic classification of vertices and facets =====
def m8(p): return list(p) + [36 - sum(p)]
def y_of(p): m = m8(p); return [1 + sum(m[:k]) for k in range(1, 8)]
vtype = collections.Counter()
for v in cdd_verts:
    y = y_of(v); dup = [a for a in set(y) if y.count(a) == 2]
    vtype["distinct values (C not in x)" if not dup else "C in x, doubled value v = %d" % dup[0]] += 1
log("[K1] vertex types: %s" % dict(sorted(vtype.items())))
def pretty(n, h):                               # 8-coordinate form with fewest nonzero coefficients (add lam*(sum m - 36))
    best = None
    for lam in set([0] + [-a for a in n]):
        c8 = [a + lam for a in n] + [lam]; r = h + 36 * lam; g = math.gcd(*[abs(v) for v in c8 + [r]]) or 1
        c8 = [v // g for v in c8]; r //= g; key = (sum(v != 0 for v in c8), sum(abs(v) for v in c8))
        if best is None or key < best[0]: best = (key, c8, r)
    return best[1], best[2]
def family(c8, r):
    nz = {i: c for i, c in enumerate(c8) if c}
    if len(nz) == 1 and list(nz.values())[0] == -1 and r == 0: return "F1: m_i >= 0"
    if nz == {0: 1} and r == 6: return "F2: m0 <= 6"
    if all(c == -1 for c in nz.values()) and set(nz) <= set(range(1, 7)) and r == -(len(nz) - 1): return "F3: sum_{i in I} m_i >= |I|-1, I in {1..6}, |I|=%d" % len(nz)
    if nz.get(0) == 1 and 1 not in nz and 7 not in nz and all(nz[i] == -(i - 1) for i in nz if i > 0) and r == 6 - sum(i - 1 for i in nz if i > 0): return "F4: m0 - sum_{i in J}(i-1) m_i <= 6 - sum_J (i-1), J in {2..6}"
    if nz.get(0) == 1 and nz.get(7) == 1 and all(c == 1 for c in nz.values()): return "F5: m0 [+ m_k] + m7 <= 31 [32]"
    if nz.get(0) == 1 and nz.get(1) == 1: return "F6: prefix family (m0 + m1 [+ m2] - ...)"
    if nz.get(7) == -1: return "F7: suffix family (... - m7)"
    return "OTHER"
fam = collections.Counter(); lines = []
for n, h in facets:
    c8, r = pretty(n, h); f = family(c8, r); fam[f] += 1
    lines.append((f, " + ".join("%d*m%d" % (v, i) for i, v in enumerate(c8) if v) + " <= %d" % r, len(on[(n, h)] & verts)))
check("K2", fam.get("OTHER", 0) == 0 and sum(fam.values()) == len(facets), "facet families (automatic classifier, no unclassified facet): %s" % dict(sorted(fam.items())))
log("[V3] vertex list (m = m0..m7 ; y = the 7 merged values):")
for v in cdd_verts: log("       m = %s   y = %s" % (m8(v), y_of(v)))
log("[F4] facet list (exact, coordinates m0..m7 with sum 36) with family and number of vertices on the facet:")
for f, s, c in sorted(lines): log("       %-4s %-60s vertices: %d" % (f[:3], s, c))
log("total time %.0fs" % (time.time() - T0))

# ===== 11. export the exact certificate (integers only) for the standalone verifier =====
import json, hashlib, os
vlist = [list(m8(v)) for v in cdd_verts]                                  # 79 vertices in Z^8 (sum 36), sorted
vindex = {tuple(v[:7]): i for i, v in enumerate(vlist)}
def full_ineq(n, h):                                                       # n.(m0..m6) <= h  ->  8-coordinate form, m7 coefficient 0
    return {"a": list(n) + [0], "b": h}
cert = {
    "object": "conv(S), S = state set in 36*Delta_7 (Corollary 2.1); coordinates m0..m7 with m0+...+m7 = 36",
    "vertices": vlist,
    "inequalities_a_dot_m_le_b": [full_ineq(n, h) for n, h in facets],
    "edges": sorted([sorted(vindex[cand[i]] for i in F) for F in by_dim[1]]),
    "triangulation_simplices": sorted(sorted(vindex[cand[i]] for i in s) for s in tri),
    "claimed": {"n_vertices": len(vlist), "n_facets": len(facets), "n_edges": len(by_dim[1]), "f_vector": fvec,
                "normalized_volume": int(vol_pull), "lattice_points": len(S)},
}
log("[X1] certificate: %d vertices, %d inequalities, %d edges, %d simplices ; written to geometric_study/1_hull_certificate.json" % (len(vlist), len(facets), len(by_dim[1]), len(tri)))
cert["log"] = LOG
open("geometric_study/1_hull_certificate.json", "w").write(json.dumps(cert, sort_keys=True, separators=(",", ":")))

# ===== 11. export the exact certificate (integers only) for the standalone verifier =====
import json, hashlib, os
vlist = [list(m8(v)) for v in cdd_verts]                                  # 79 vertices in Z^8 (sum 36), sorted
vindex = {tuple(v[:7]): i for i, v in enumerate(vlist)}
def full_ineq(n, h):                                                       # n.(m0..m6) <= h  ->  8-coordinate form, m7 coefficient 0
    return {"a": list(n) + [0], "b": h}
cert = {
    "object": "conv(S), S = state set in 36*Delta_7 (Corollary 2.1); coordinates m0..m7 with m0+...+m7 = 36",
    "vertices": vlist,
    "inequalities_a_dot_m_le_b": [full_ineq(n, h) for n, h in facets],
    "edges": sorted([sorted(vindex[cand[i]] for i in F) for F in by_dim[1]]),
    "triangulation_simplices": sorted(sorted(vindex[cand[i]] for i in s) for s in tri),
    "claimed": {"n_vertices": len(vlist), "n_facets": len(facets), "n_edges": len(by_dim[1]), "f_vector": fvec,
                "normalized_volume": int(vol_pull), "lattice_points": len(S)},
}
os.makedirs("simplex_identity/certificates", exist_ok=True)
blob = json.dumps(cert, sort_keys=True, separators=(",", ":")).encode()
open("simplex_identity/certificates/convS_certificate.json", "wb").write(blob)
digest = hashlib.sha256(blob).hexdigest()
open("simplex_identity/certificates/convS_certificate.json.sha256", "w").write(digest + "  convS_certificate.json\n")
log("[X1] certificate written: certificates/convS_certificate.json (%d vertices, %d inequalities, %d edges, %d simplices) sha256 %s"
    % (len(vlist), len(facets), len(by_dim[1]), len(tri), digest))
