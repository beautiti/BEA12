#!/usr/bin/env python3
# verify_independent.py - stand-alone exact verifier. Reads ONLY certificate.json. Uses no engine and imports no other file of this folder.
# Arithmetic: Python integers and fractions.Fraction; numpy only for the integer enumeration of 36*Delta_7 (int64, with an explicit bound
# showing no overflow is possible). No floating point anywhere.
# Each check is printed with PASS/FAIL whether it passes or fails (no silent checks).
# Usage: python3 -I verify_independent.py [certificate.json]   -> writes verify_independent.txt ; exit 1 on any FAIL
import sys, json, math, itertools, hashlib
from fractions import Fraction as Fr
import numpy as np

path = sys.argv[1] if len(sys.argv) > 1 else "certificate.json"
C = json.load(open(path))
LINES = []; RES = []; R = {}
def out(cid, ok, msg):
    RES.append(bool(ok)); R[cid] = bool(ok); LINES.append("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg)); print(LINES[-1], flush=True)
def dot(a, m): return sum(x * y for x, y in zip(a, m))
def rank(rows):
    M = [[Fr(x) for x in r] for r in rows]; r = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r
def arank(P): return rank([[x - y for x, y in zip(p, P[0])] for p in P[1:]]) if len(P) > 1 else (0 if P else -1)
def det(M):
    M = [[Fr(x) for x in r] for r in M]; n = len(M); d = Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f: M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return d
def solve(M, b):   # exact solution of M x = b (square, nonsingular)
    n = len(M); A = [[Fr(x) for x in r] + [Fr(bb)] for r, bb in zip(M, b)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c] / A[c][c]; A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]

V8 = [tuple(v) for v in C["vertices"]]; H8 = [(tuple(h["a"]), h["b"]) for h in C["inequalities_a_dot_m_le_b"]]
E = [tuple(e) for e in C["edges"]]; T = [tuple(s) for s in C["triangulation_simplices"]]; CL = C["claimed"]
V = [v[:7] for v in V8]                                     # projection pi (checked in Q01)
H = [(tuple(a[k] - a[7] for k in range(7)), b - 36 * a[7]) for a, b in H8]   # substitute m7 = 36 - (m0+...+m6)
LINES.append("verify_independent.py ; input %s sha256 %s" % (path, hashlib.sha256(open(path, "rb").read()).hexdigest())); print(LINES[-1])

# Q01 structure, conventions, dimensions
isint = lambda x: type(x) is int
okq = (all(isint(x) for v in V8 for x in v) and all(isint(x) for a, b in H8 for x in a + (b,)) and all(isint(x) for e in E + T for x in e)
       and len(set(V8)) == 79 and len(set(H8)) == 128 and len(set(map(lambda e: tuple(sorted(e)), E))) == 465 and len(T) == CL["n_simplices"]
       and all(len(set(s)) == 8 and all(0 <= i < 79 for i in s) for s in T) and all(len(v) == 8 and min(v) >= 0 and sum(v) == 36 for v in V8)
       and C["equalities"] == [{"a": [1] * 8, "b": 36}] and all(a[7] == 0 for a, b in H8)
       and C["dimensions"]["ambient_dim"] == 8 and C["dimensions"]["intrinsic_dim"] == 7)
P = C["dimensions"]["projection_matrix"]
dirs = [[1 if j == i else 0 for j in range(7)] + [-1] for i in range(7)]      # basis e_i - e_7 of {sum m = 0}
img = [[dot(P[r], d) for r in range(7)] for d in dirs]
okq &= det(img) in (1, -1) and all(dot(P[r], [0] * 7 + [1]) == 0 for r in range(7))
out("Q01", okq, "structure: 79 distinct integer vertices in 36*Delta_7, 128 distinct integer rows (a7 = 0 in all), equality m0+...+m7 = 36, 465 edges, %d simplices of 8 distinct vertices; "
    "projection matrix maps the direction lattice basis e_i - e_7 to a 7x7 matrix of det %s (unimodular)" % (len(T), det(img)))

# Q02 family labels rebuilt from the rules
def rule(lab):
    a = [0] * 8
    if lab == "F0": a[0] = -1; return tuple(a), 0
    if lab == "FSUM": return tuple([1] * 7 + [0]), 36
    if lab.startswith("FI"):
        I = [int(c) for c in lab[2:]]
        for i in I: a[i] = -1
        return tuple(a), -(len(I) - 1)
    if lab.startswith("FJ"):
        Jj = [] if lab[2:] == "-" else [int(c) for c in lab[2:]]; a[0] = 1
        for i in Jj: a[i] = -(i - 1)
        return tuple(a), 6 - sum(i - 1 for i in Jj)
    if lab.startswith("FK"):
        k, js = lab[2:].split("_"); k = int(k); Jj = [] if js == "-" else [int(c) for c in js]
        for i in range(k): a[i] = 1
        a[k] = -(23 + k)
        for i in Jj: a[i] = -(23 + i)
        return tuple(a), 6 - sum(23 + i for i in Jj)
labs = [l["label"] for l in C["inequality_labels"]]
fams = {}
for l in labs:
    f = "FSUM" if l == "FSUM" else l[:2]; fams[f] = fams.get(f, 0) + 1
out("Q02", len(set(labs)) == 128 and all(rule(l) == h for l, h in zip(labs, H8)) and fams == {"F0": 1, "FI": 63, "FJ": 32, "FK": 31, "FSUM": 1},
    "every row is rebuilt exactly from its family label (inequality_family_rules); family sizes %s" % fams)

# Q03 V subset of S (characterization with k in 1..6)
kr = C["state_set_definition"]["characterization"]["k_range"]
def inS(m):
    z = [k for k in range(1, 7) if m[k] == 0]
    return m[0] <= 6 and len(z) <= 1 and all(sum(m[:k]) <= 6 for k in z)
out("Q03", kr == [1, 6] and all(inS(v) for v in V8), "claim 13: every vertex satisfies Corollary 2.1 (m0 <= 6; at most one zero among m1..m6; prefix condition for k in 1..6): V ⊆ S")

# Q04 every vertex satisfies every row; Q05 vertex test; Q06 facet test
out("Q04", all(dot(a, v) <= b for v in V8 for a, b in H8), "every vertex satisfies all 128 rows: V ⊆ P_H, hence conv(V) ⊆ P_H")
tight = [frozenset(j for j, (a, b) in enumerate(H) if dot(a, p) == b) for p in V]
rk = [rank([H[j][0] for j in t]) for t in tight]
out("Q05", all(r == 7 for r in rk), "claim 14: at every listed point the tight rows have rank 7, so each is a vertex of P_H (and of conv(V) ⊆ P_H)")
facets = [frozenset(i for i, p in enumerate(V) if dot(a, p) == b) for a, b in H]
fr = [arank([V[i] for i in sorted(F)]) for F in facets]
canon = set()
for a, b in H:
    g = 0
    for x in a + (b,): g = math.gcd(g, x)
    canon.add((tuple(x // g for x in a), b // g))
out("Q06", all(r == 6 for r in fr) and len(canon) == 128 and len(set(facets)) == 128,
    "claim 19: every row is tight on vertices spanning an affine 6-space -> each row defines a facet of conv(V); the 128 facets are pairwise different, so no row is redundant")
inc = C["vertex_facet_incidence"]
out("Q07", [sorted(F) for F in facets] == [sorted(x) for x in inc], "the vertex_facet_incidence field equals the recomputed incidence (128 rows)")

# Q08 triangulation: determinants, volume
dets = [det([[x - y for x, y in zip(V[s[k]], V[s[0]])] for k in range(1, 8)]) for s in T]
out("Q08", all(d != 0 for d in dets), "claim 21: all %d simplices have a nonzero 7x7 determinant (7-dimensional)" % len(T))
vol = sum(abs(d) for d in dets)
out("Q09", vol == CL["normalized_volume"] == 33693524850, "claim 12 (part): sum |det| = %s = claimed normalized volume" % vol)

# Q10 ridge pairing and Q11 covering degree
ridges = {}
for t, s in enumerate(T):
    for k in range(8):
        r = tuple(sorted(s[:k] + s[k + 1:])); ridges.setdefault(r, []).append((t, s[k]))
okb = oki = True; nb = ni = 0
def side(r, x):   # sign of the oriented volume of (ridge, x)
    return det([[a - b for a, b in zip(V[r[k]], V[r[0]])] for k in range(1, 7)] + [[a - b for a, b in zip(V[x], V[r[0]])]])
for r, occ in ridges.items():
    if len(occ) == 1:
        nb += 1; okb &= any(set(r) <= F for F in facets)
    elif len(occ) == 2:
        ni += 1; s1, s2 = side(r, occ[0][1]), side(r, occ[1][1])
        oki &= s1 * s2 < 0 and not any(set(r) <= F for F in facets)
    else:
        okb = False
out("Q10", okb and oki and nb + 2 * ni == 8 * len(T),
    "claims 22-23 (part): %d ridge occurrences = %d boundary ridges (each inside a facet of P_H) + 2 x %d interior ridges (the two simplices on opposite sides)" % (8 * len(T), nb, ni))
pts = [[Fr(p, q) for p, q in C["strict_interior_point"]["point"]][:7]]
pts.append([x + Fr(1, 10 ** (3 + k)) * (k + 1) for k, x in enumerate(pts[0])])
pts.append([x - Fr(k * k + 1, 7 ** 9) for k, x in enumerate(pts[0])])
degs = []; okg = True
for x in pts:
    inside = 0
    for s in T:
        M = [[V[s[k]][c] - V[s[0]][c] for k in range(1, 8)] for c in range(7)]
        lam = solve(M, [x[c] - V[s[0]][c] for c in range(7)]); l0 = 1 - sum(lam); bc = [l0] + lam
        if all(t > 0 for t in bc): inside += 1
        okg &= all(t != 0 for t in bc)            # generic: on no ridge of any simplex
    degs.append(inside)
out("Q11", degs == [1, 1, 1] and okg and all(all(dot(a, x) < b for a, b in H) for x in pts),
    "claims 22-23 (part): 3 generic points of the interior of P_H (on no ridge) each lie in exactly one simplex: covering degree %s" % degs)
# conclusion: crossing an interior ridge (opposite sides, Q10) swaps one simplex for another, and boundary ridges lie in facets of P_H (Q10),
# so the covering degree is constant on generic points of int(P_H); it is 1 (Q11). Hence: the simplices have disjoint interiors and their union U is closed with boundary
# inside the facets of P_H; a segment from int(U) to a point of P_H outside U would leave U through a boundary ridge, i.e. cross a facet hyperplane
# of P_H, impossible inside the convex P_H. So U = P_H; with U ⊆ conv(V) ⊆ P_H (Q04): conv(V) = P_H.
out("Q12", R["Q04"] and R["Q08"] and R["Q10"] and R["Q11"], "conv(V) = P_H: union of the simplices = P_H (Q10 + Q11) and conv(V) ⊆ P_H (Q04). "
    "Claim 15: vertices of P_H = vertices of conv(V) ⊆ V. Claim 20: every facet of P_H is induced by one of its 128 rows. Claim 23: the simplices cover P_H")

# Q13 edges, all pairs
edges = set()
for u in range(79):
    for w in range(u + 1, 79):
        com = tight[u] & tight[w]
        if com and rank([H[j][0] for j in com]) == 6:
            edges.add((u, w))
out("Q13", edges == {tuple(sorted(e)) for e in E} and len(edges) == CL["n_edges"],
    "claims 16-17: all 3,081 pairs tested; the pairs whose common tight rows have rank 6 (smallest common face of dimension 1) are exactly the %d listed edges" % len(edges))

# Q14 f-vector by exact face closure
faces = set(facets); fr_ = set(facets)
while fr_:
    new = {g & f for g in fr_ for f in facets if g & f and (g & f) not in faces}; faces |= new; fr_ = new
fv = [0] * 7
for F in faces: fv[arank([V[i] for i in sorted(F)])] += 1
out("Q14", fv == CL["f_vector"] and len(faces) == CL["n_nonempty_proper_faces"] and fv[0] == 79 and fv[1] == 465 and fv[6] == 128,
    "claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = %s; %d nonempty proper faces" % (fv, len(faces)))

# Q15 simple / simplicial
nfv = [len(t) for t in tight]; nvf = [len(F) for F in facets]
ws, wp = CL["is_simple_witness"], CL["is_simplicial_witness"]
out("Q15", CL["is_simple"] is False and CL["is_simplicial"] is False and min(nfv) > 7 and [min(nfv), max(nfv)] == [ws["min_facets_per_vertex"], ws["max_facets_per_vertex"]]
    and [sum(1 for n in nvf if n > 7), max(nvf)] == [wp["n_facets_with_more_than_7_vertices"], wp["max_vertices_per_facet"]],
    "not simple: every vertex lies on %d..%d facets (> 7); not simplicial: %d facets have more than 7 vertices (max %d)"
    % (min(nfv), max(nfv), sum(1 for n in nvf if n > 7), max(nvf)))

# Q16-Q18 lattice points: exact enumeration of the 32,224,114 lattice points of 36*Delta_7
A = np.array([list(a) for a, b in H8], dtype=np.int64).T; B = np.array([b for a, b in H8], dtype=np.int64)
bound = max(sum(abs(x) for x in a) for a, b in H8) * 36
assert bound < 2 ** 62
X = np.zeros((1, 0), dtype=np.int64); s = np.zeros(1, dtype=np.int64)
for _ in range(7):
    cnt = 37 - s; rep = np.repeat(np.arange(len(X)), cnt)
    t = np.arange(int(cnt.sum())) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    X = np.concatenate([X[rep], t[:, None]], axis=1); s = s[rep] + t
X = np.concatenate([X, (36 - s)[:, None]], axis=1); del s
nL = len(X)
inP = np.empty(nL, dtype=bool); strict = np.empty(nL, dtype=bool)
for lo in range(0, nL, 500000):
    r = X[lo:lo + 500000] @ A; inP[lo:lo + 500000] = (r <= B).all(1); strict[lo:lo + 500000] = (r < B).all(1)
Z = X[:, 1:7] == 0; pref = np.cumsum(X[:, :6], axis=1)
inSm = (X[:, 0] <= 6) & (Z.sum(1) <= 1) & ~(Z & (pref > 6)).any(1)
sizeS = math.comb(37, 7) - math.comb(30, 7) + 7 * math.comb(36, 5)
out("Q16", nL == math.comb(43, 7) and int(inSm.sum()) == sizeS == 10898616 and not bool((inSm & ~inP).any()),
    "claim 18: all %d lattice points of 36*Delta_7 enumerated (|row|*36 <= %d < 2^62, no overflow); |S| = %d = C(37,7)-C(30,7)+7C(36,5); every point of S satisfies all rows: S ⊆ P_H"
    % (nL, bound, int(inSm.sum())))
out("Q17", int(inP.sum()) == CL["lattice_points"] == 10898616 and bool((inP == inSm).all()),
    "claims 11, 25: |P_H ∩ Z^8| = %d = claimed, and P_H ∩ Z^8 = S point by point (P_H ∩ Z^8 lies in 36*Delta_7: the rows m_i >= 0 and FSUM are present, Q02)" % int(inP.sum()))
out("Q18", int(strict.sum()) == CL["n_interior_lattice_points"] == 4688720, "interior lattice points (all rows strict): %d = claimed" % int(strict.sum()))
out("Q19", R["Q03"] and R["Q16"] and R["Q12"], "claim 24: V ⊆ S (Q03), S ⊆ P_H (Q16), P_H = conv(V) (Q12) give conv(V) ⊆ conv(S) ⊆ P_H = conv(V): "
    "conv(S) = P_H = conv(V); the vertices, rows, edges, f-vector, volume and triangulation all describe conv(S)")

# Q20 claimed Ehrhart data consistency (values come from Normaliz; here only exact identities and agreement with Q17/Q18/Q09)
h = CL.get("h_star"); ep = CL.get("ehrhart_polynomial")
if h and ep:
    poly = [Fr(int(c), ep["common_denominator"]) for c in ep["coefficients_t0_to_t7_times_5040"]]
    L = lambda t: sum(c * Fr(t) ** k for k, c in enumerate(poly))
    Lh = lambda t: sum(Fr(h[i]) * Fr(math.prod(t + 7 - i - j for j in range(7)), 5040) for i in range(8))
    ok = (len(h) == 8 and h[0] == 1 and min(h) >= 0 and sum(h) == vol and h[1] + 8 == int(inP.sum()) and h[7] == int(strict.sum())
          and all(L(t) == Lh(t) for t in range(-8, 9)) and L(1) == int(inP.sum()) and -L(-1) == int(strict.sum()) and poly[7] * 5040 == vol)
    out("Q20", ok, "claimed h* = %s: h*_0 = 1, sum = normalized volume, h*_1 + 8 = lattice points, h*_7 = interior points; claimed L(t) = sum h*_i C(t+7-i,7); "
        "L(1) = %s, -L(-1) = %s" % (h, L(1), -L(-1)))
else:
    out("Q20", False, "claimed h* / Ehrhart polynomial missing")
g = math.gcd(vol.numerator, 36 ** 7)
out("Q21", CL["vol_ratio_vs_36Delta7"] == "%d/%d" % (vol.numerator // g, 36 ** 7 // g) and CL["n_simplices"] == len(T) == 2915,
    "claimed vol ratio %s = normalized volume / 36^7 reduced; n_simplices = %d" % (CL["vol_ratio_vs_36Delta7"], len(T)))
ms = [Fr(p, q) for p, q in C["strict_interior_point"]["point"]]
out("Q22", sum(ms) == 36 and all(dot(a, ms) < b for a, b in H8), "strict interior point m*: sum = 36 and a . m* < b for all 128 rows")

nf = RES.count(False)
LINES.append("TOTAL: %d checks, %d PASS, %d FAIL" % (len(RES), len(RES) - nf, nf)); print(LINES[-1])
open("verify_independent.txt", "w").write("\n".join(LINES) + "\n")
sys.exit(1 if nf else 0)
