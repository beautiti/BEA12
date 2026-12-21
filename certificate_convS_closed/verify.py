#!/usr/bin/env python3
# verify.py - checks every claim of certificate.json from scratch.
# It reads only certificate.json. It needs Python 3 and numpy and uses no polytope library.
# The definitions it uses for D, Phi and S are the ones written in certificate.json ("definitions").
# Every geometric computation uses exact integers or Fractions. numpy is used only for counting lattice
# points, where all values are small integers (|values| < 2^24, so float32 sums are exact).
# Every check prints PASS or FAIL. Nothing is skipped. The exit code is 1 if any check fails.
# Usage: python3 -I verify.py [path/to/certificate.json]
import sys, os, json, hashlib, itertools, math, time, platform
from fractions import Fraction as Fr
from collections import Counter, deque
import numpy as np

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "certificate.json")
RAW = open(PATH, "rb").read()
cert = json.loads(RAW)
CL = cert["claimed"]
RESULTS = []
CHECKED_CLAIMS = {}

def out(cid, ok, msg):
    RESULTS.append((cid, bool(ok)))
    print("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg), flush=True)

def claim(key, value, cid):
    CHECKED_CLAIMS.setdefault(key, []).append(cid)
    return CL[key] == value

print("verify.py  certificate: %s" % os.path.basename(PATH))
print("certificate sha256: %s" % hashlib.sha256(RAW).hexdigest())
print("python %s  numpy %s  %s" % (platform.python_version(), np.__version__, platform.machine()))
print()

# ---------------------------------------------------------------- helpers (exact)
def dot(a, m):
    return sum(x * y for x, y in zip(a, m))

def rank(rows):
    M = [[Fr(x) for x in r] for r in rows]
    if not M:
        return 0
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r

def det(M):  # Bareiss, exact integer determinant
    M = [list(r) for r in M]
    n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            p = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if p is None:
                return 0
            M[k], M[p] = M[p], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def solve(A, b):  # exact solution of a square nonsingular system
    n = len(A)
    M = [[Fr(x) for x in A[i]] + [Fr(b[i])] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def primitive(v):
    g = 0
    for x in v:
        g = math.gcd(g, x)
    return tuple(x // g for x in v) if g else tuple(v)

# ================================================================ C: structure of the file
print("== C: structure of certificate.json")
V = cert["vertices"]; H = cert["inequalities_a_dot_m_le_b"]; E = cert["edges"]; TS = cert["triangulation_simplices"]
EQ = cert["equations_a_dot_m_eq_b"]
isint = lambda x: isinstance(x, int) and not isinstance(x, bool)
ok = (len(V) == 79 and all(len(v) == 8 and all(isint(x) for x in v) for v in V)
      and len(set(map(tuple, V))) == len(V))
out("C1", ok and claim("n_vertices", len(V), "C1"), "vertices: %d distinct points, 8 integer coordinates each (claimed n_vertices %d)" % (len(V), CL["n_vertices"]))
ok = all(len(h["a"]) == 8 and all(isint(x) for x in h["a"]) and isint(h["b"]) for h in H)
out("C2", ok and claim("n_facets", len(H), "C2"), "inequalities: %d rows a.m <= b, 8 integer coefficients each (claimed n_facets %d)" % (len(H), CL["n_facets"]))
out("C3", EQ == [{"a": [1] * 8, "b": 36}], "equations: exactly one, m0 + ... + m7 = 36")
a7 = [h["a"][7] for h in H]
out("C4", all(x == 0 for x in a7) and len(H) == 128 and H[127] == {"a": [1] * 7 + [0], "b": 36},
    "coefficient of m7 is 0 in all %d inequalities; inequality #128 is m0+...+m6 <= 36, which with the equation is m7 >= 0" % sum(x == 0 for x in a7))
ok = all(len(e) == 2 and all(isint(i) and 0 <= i < 79 for i in e) and e[0] != e[1] for e in E)
ES = {frozenset(e) for e in E}
out("C5", ok and len(ES) == len(E) and claim("n_edges", len(E), "C5"), "edges: %d distinct pairs of vertex indices (claimed n_edges %d)" % (len(E), CL["n_edges"]))
ok = all(len(s) == 8 and len(set(s)) == 8 and all(isint(i) and 0 <= i < 79 for i in s) for s in TS)
out("C6", ok and len({frozenset(s) for s in TS}) == len(TS) and claim("n_simplices", len(TS), "C6"),
    "triangulation: %d distinct sets of 8 vertex indices (claimed n_simplices %d)" % (len(TS), CL["n_simplices"]))
print()

# ================================================================ S: the set S, from its definition
print("== S: the set S = Phi(D), built from the definition of Phi")
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)
nD = len(X) * 7
out("S1", nD == math.comb(37, 6) * 7 and claim("size_D", nD, "S1"),
    "|D| = (number of x) * 7 = %d * 7 = %d = C(37,6)*7" % (len(X), nD))
W = np.array([37 ** i for i in range(7)], dtype=np.int64)
keys = []; mins_ok = True
for C in range(1, 8):
    Y = np.sort(np.concatenate([X, np.full((len(X), 1), C, np.int16)], axis=1), axis=1)
    M = np.concatenate([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:]], axis=1)
    mins_ok &= bool((M >= 0).all() and (M.sum(1) == 36).all())
    keys.append(M[:, :7].astype(np.int64) @ W)
keys = np.concatenate(keys)
SK = np.unique(keys)
del keys
out("S2", mins_ok, "every Phi(x,C) has 8 coordinates >= 0 with sum 36, so Phi(D) lies in the lattice points of 36*Delta_7")
out("S3", claim("size_S", len(SK), "S3"), "|S| = |Phi(D)| = %d distinct values (claimed size_S %d)" % (len(SK), CL["size_S"]))

# all lattice points of 36*Delta_7: (m0..m6) with m_i >= 0 and sum <= 36; m7 = 36 - sum
T = np.arange(37, dtype=np.int8)[:, None]; s = np.arange(37, dtype=np.int16)
for _ in range(6):
    cnt = (37 - s).astype(np.int64)
    rep = np.repeat(np.arange(len(T)), cnt)
    t = (np.arange(int(cnt.sum())) - np.repeat(np.cumsum(cnt) - cnt, cnt)).astype(np.int8)
    T = np.concatenate([T[rep], t[:, None]], axis=1); s = s[rep] + t
    del rep, t
m7 = (36 - s).astype(np.int8)
NL = len(T)
out("S4", NL == math.comb(43, 7) and claim("lattice_points_of_36_Delta_7", NL, "S4"),
    "lattice points of 36*Delta_7 enumerated one by one: %d = C(43,7)" % NL)

Z = T[:, 1:7] == 0
pref = np.cumsum(T[:, :6], axis=1, dtype=np.int16)          # pref[:, k-1] = m0 + ... + m_(k-1)
inS = (T[:, 0] <= 6) & (Z.sum(1) <= 1) & ~(Z & (pref > 6)).any(1)
EK = T[inS].astype(np.int64) @ W
EK.sort()
out("S5", len(EK) == len(SK) and np.array_equal(EK, SK),
    "characterization (k = 1..6) selects %d lattice points, and they are exactly the values of Phi (equal sorted key lists)" % len(EK))
fS = math.comb(37, 7) - math.comb(30, 7) + 7 * math.comb(36, 5)
out("S6", fS == len(SK), "formula C(37,7) - C(30,7) + 7*C(36,5) = %d - %d + %d = %d" % (math.comb(37, 7), math.comb(30, 7), 7 * math.comb(36, 5), fS))
n70 = int((inS & (m7 == 0)).sum())
f70 = (math.comb(36, 6) - math.comb(29, 6)) + 7 * math.comb(35, 4)
out("S7", n70 == f70 and claim("size_S_with_m7_equal_0", n70, "S7"),
    "points of S with m7 = 0 (y7 = 37): counted %d; formula (C(36,6)-C(29,6)) + 7*C(35,4) = %d + %d = %d" % (n70, math.comb(36, 6) - math.comb(29, 6), 7 * math.comb(35, 4), f70))
Z7 = np.concatenate([Z, (m7 == 0)[:, None]], axis=1)
pref7 = np.concatenate([pref, s[:, None]], axis=1)
inS7 = (T[:, 0] <= 6) & (Z7.sum(1) <= 1) & ~(Z7 & (pref7 > 6)).any(1)
n7 = int(inS7.sum())
out("S8", n7 == len(SK) - n70 and claim("size_if_condition_iii_also_applied_to_k_equal_7", n7, "S8"),
    "if (ii),(iii) also covered k = 7, the set would have %d points = |S| - %d: the k = 7 condition removes every point with m7 = 0, because then m0+...+m6 = 36 > 6" % (n7, n70))
del Z7, pref7, inS7

def phi(x, C):
    y = sorted(list(x) + [C])
    return tuple([y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]])
p1 = phi((1, 2, 3, 4, 5, 6), 7); p2 = phi((1, 2, 3, 4, 5, 7), 6)
out("S9", p1 == p2 and nD > len(SK),
    "Phi is not one-to-one: Phi((1,2,3,4,5,6),7) = Phi((1,2,3,4,5,7),6) = %s; also |D| = %d > |S| = %d" % (p1, nD, len(SK)))
print()

# ================================================================ G: the polytope
print("== G: the polytope P_H and conv(S)")
V7 = [tuple(v[:7]) for v in V]
H7 = [(tuple(h["a"][k] - h["a"][7] for k in range(7)), h["b"] - 36 * h["a"][7]) for h in H]   # m7 = 36 - (m0+...+m6)
VI = {v: i for i, v in enumerate(V7)}

def inS_point(m):
    if m[0] > 6:
        return False
    z = [k for k in range(1, 7) if m[k] == 0]
    return len(z) <= 1 and (not z or sum(m[:z[0]]) <= 6)
vk = np.array(V7, dtype=np.int64) @ W
ok = all(sum(v) == 36 and min(v) >= 0 and inS_point(v) for v in V) and bool(np.isin(vk, SK).all())
out("G1", ok, "all 79 vertices are points of S (lattice points of 36*Delta_7, satisfy the characterization, and are values of Phi)")
ok = all(dot(a, v) <= b for a, b in H7 for v in V7)
out("G2", ok, "all 79 vertices satisfy all 128 inequalities")
TIGHT = [[j for j, (a, b) in enumerate(H7) if dot(a, v) == b] for v in V7]
ok = all(rank([H7[j][0] for j in TJ]) == 7 for TJ in TIGHT)
out("G3", ok, "at every vertex the tight inequalities have rank 7, so each of the 79 points is a vertex of P_H")
out("G4", rank([[x - y for x, y in zip(v, V7[0])] for v in V7[1:]]) == 7, "the 79 vertices span a 7-dimensional affine space (conv(V) is full-dimensional inside m0+...+m7 = 36)")
FS = [frozenset(i for i, v in enumerate(V7) if dot(a, v) == b) for a, b in H7]
fr = [rank([[x - y for x, y in zip(V7[i], V7[min(F)])] for i in F if i != min(F)]) if F else -1 for F in FS]
out("G5", all(r == 6 for r in fr) and len(set(FS)) == 128,
    "each inequality is tight on a vertex set of affine dimension 6, and the 128 sets are distinct: 128 distinct facets of conv(V), none redundant")
need = [((-1 if k == i else 0 for k in range(7)), 0) for i in range(7)]
need = [(tuple(a), b) for a, b in need] + [((1,) * 7, 36)]
out("G6", all(n in H7 for n in need),
    "the system contains m0>=0, ..., m6>=0 and m0+...+m6<=36 (= m7>=0): P_H lies in 36*Delta_7, so P_H is bounded")

# G7: tangent cones by double description; one step along each extreme ray (edge walk)
def extreme_rays(rows):
    basis = []
    for r in rows:
        if rank(basis + [r]) > len(basis):
            basis.append(r)
        if len(basis) == 7:
            break
    rays = []
    for j in range(7):
        e = [0] * 7; e[j] = -1
        x = solve(basis, e)
        L = 1
        for q in x:
            L = L * q.denominator // math.gcd(L, q.denominator)
        rays.append(primitive([int(q * L) for q in x]))
    done = list(basis)
    zs = [frozenset(k for k, r in enumerate(done) if dot(r, d) == 0) for d in rays]
    for a in rows:
        if a in done:
            continue
        idx = len(done); done.append(a)
        val = [dot(a, d) for d in rays]
        P = [i for i, x in enumerate(val) if x > 0]; N = [i for i, x in enumerate(val) if x < 0]
        newr = []; newz = []
        for i, x in enumerate(val):
            if x <= 0:
                newr.append(rays[i]); newz.append(zs[i] | ({idx} if x == 0 else set()))
        for p in P:
            for n in N:
                c = zs[p] & zs[n]
                if any(k != p and k != n and c <= zs[k] for k in range(len(rays))):
                    continue
                d = primitive([val[p] * y - val[n] * x for x, y in zip(rays[p], rays[n])])
                newr.append(d); newz.append(c | {idx})
        rays, zs = newr, newz
    return rays

walk = []; ok_rays = True; ok_bound = True; ok_inV = True
for i, v in enumerate(V7):
    rows = [H7[j][0] for j in TIGHT[i]]
    rays = extreme_rays(rows)
    for d in rays:
        if not (all(dot(a, d) <= 0 for a in rows) and rank([a for a in rows if dot(a, d) == 0]) == 6):
            ok_rays = False
        steps = [Fr(b - dot(a, v), dot(a, d)) for a, b in H7 if dot(a, d) > 0]
        if not steps:
            ok_bound = False; continue
        t = min(steps)
        w = tuple(x + t * y for x, y in zip(v, d))
        if all(q.denominator == 1 for q in w) and tuple(int(q) for q in w) in VI:
            walk.append((i, VI[tuple(int(q) for q in w)]))
        else:
            ok_inV = False
out("G7", ok_rays and claim("n_tangent_cone_rays", len(walk), "G7"),
    "double description at each vertex: %d extreme rays in total; each is checked (inside the cone, 6 independent tight rows)" % len(walk))
out("G8", ok_bound and ok_inV, "the step along every extreme ray stops (bounded) at a point that is one of the 79 vertices")
WE = {frozenset(p) for p in walk}
sym = all((j, i) in set(walk) for i, j in walk)
out("G9", WE == ES and sym and len(walk) == 2 * len(WE),
    "the walk finds %d edges, each from both ends; this set equals the certificate's 'edges'" % len(WE))
adj = {i: set() for i in range(79)}
for i, j in walk:
    adj[i].add(j)
seen = {0}; q = deque([0])
while q:
    u = q.popleft()
    for w in adj[u]:
        if w not in seen:
            seen.add(w); q.append(w)
out("G10", len(seen) == 79 and min(len(adj[i]) for i in adj) >= 7,
    "starting from vertex 0, the walk reaches all 79 vertices and no other point; every vertex has >= 7 neighbours (min %d, max %d)" % (min(len(adj[i]) for i in adj), max(len(adj[i]) for i in adj)))
print("     (G3+G8+G10 with the connectivity of the graph of a polytope: the vertices of P_H are exactly the 79 points)")

# G11: lattice points of P_H = S, on all lattice points of 36*Delta_7
A = np.array([h["a"] for h in H], dtype=np.float32).T; B = np.array([h["b"] for h in H], dtype=np.float32)
inP = np.empty(NL, dtype=bool)
for lo in range(0, NL, 400000):
    hi = min(NL, lo + 400000)
    blk = np.concatenate([T[lo:hi], m7[lo:hi, None]], axis=1).astype(np.float32)
    inP[lo:hi] = ((blk @ A) <= B).all(1)
nP = int(inP.sum())
out("G11", np.array_equal(inP, inS) and claim("lattice_points", nP, "G11"),
    "on all %d lattice points of 36*Delta_7: in P_H <=> in S. So S is in P_H and P_H has exactly %d lattice points = |S|" % (NL, nP))
del T, m7, s, Z, pref, inP, inS
gok = all(ok for cid, ok in RESULTS if cid in ("G1", "G2", "G3", "G6", "G8", "G10", "G11"))
out("G12", gok, "conv(S) = conv(V) = P_H: V in S (G1) gives conv(V) in conv(S); S in P_H (G11) gives conv(S) in P_H; "
               "P_H bounded (G6) with vertex set V (G3, G8, G10) gives P_H = conv(V) (Minkowski-Weyl)")
print()

# ================================================================ F: face lattice
print("== F: all faces of conv(V) (intersections of facets)")
faces = set(FS); frontier = set(FS)
while frontier:
    new = set()
    for g in frontier:
        for f in FS:
            h = g & f
            if h and h not in faces:
                new.add(h)
    faces |= new; frontier = new
fv = [0] * 7; byd = {}
for F in faces:
    L = sorted(F)
    k = rank([[x - y for x, y in zip(V7[i], V7[L[0]])] for i in L[1:]]) if len(L) > 1 else 0
    fv[k] += 1; byd.setdefault(k, []).append(F)
out("F1", claim("n_faces_dim_0_to_6", len(faces), "F1"), "%d nonempty proper faces found (claimed %d)" % (len(faces), CL["n_faces_dim_0_to_6"]))
out("F2", claim("f_vector", fv, "F2"), "f_vector computed %s, claimed %s" % (fv, CL["f_vector"]))
out("F3", {frozenset([i]) for i in range(79)} == set(byd[0]) and set(byd[1]) == ES,
    "the 0-dimensional faces are the 79 single vertices; the 1-dimensional faces are exactly the 465 certificate edges")
eu = sum((-1) ** k * x for k, x in enumerate(fv))
out("F4", eu == 2, "Euler-Poincare: f0 - f1 + f2 - f3 + f4 - f5 + f6 = %d = 1 - (-1)^7" % eu)
print()

# ================================================================ T: triangulation and volume
print("== T: triangulation and normalized volume")
def sdet(idx):
    o = V7[idx[0]]
    return det([[x - y for x, y in zip(V7[i], o)] for i in idx[1:]])
D = [sdet(sm) for sm in TS]
out("T1", all(d != 0 for d in D), "all %d simplices are 7-dimensional (determinant != 0)" % len(TS))
vol = sum(abs(d) for d in D)
out("T2", claim("normalized_volume", vol, "T2"), "sum of |det| over the simplices = %d (claimed normalized_volume %d)" % (vol, CL["normalized_volume"]))
ridges = {}
for k, sm in enumerate(TS):
    for j in range(8):
        ridges.setdefault(tuple(sorted(sm[:j] + sm[j + 1:])), []).append((k, sm[j]))
cnt = Counter(len(x) for x in ridges.values())
ok_cnt = set(cnt) <= {1, 2}
ok_bd = all(any(set(R) <= F for F in FS) for R, x in ridges.items() if len(x) == 1)
ok_int = True
for R, x in ridges.items():
    if len(x) == 2:
        if any(set(R) <= F for F in FS):
            ok_int = False; continue
        s1 = sdet(list(R) + [x[0][1]]); s2 = sdet(list(R) + [x[1][1]])
        if s1 * s2 >= 0:
            ok_int = False
out("T3", ok_cnt and ok_bd and ok_int,
    "ridges: %d in one simplex (each lies in a facet of P), %d in two simplices (inside P; the two opposite vertices on opposite sides)" % (cnt[1], cnt[2]))
cen = [Fr(sum(v[k] for v in V7), 79) for k in range(7)]
offs = [[Fr(1, p) for p in (1009, 1013, 1019, 1021, 1031, 1033, 1039)],
        [Fr(-1, p) for p in (2003, 2011, 2017, 2027, 2029, 2039, 2053)],
        [Fr((-1) ** k, p) for k, p in enumerate((3001, 3011, 3019, 3023, 3037, 3041, 3049))]]
deg_ok = True; degs = []
for off in offs:
    pt = [c + o for c, o in zip(cen, off)]
    hits = 0; boundary = 0
    for sm in TS:
        o = V7[sm[0]]
        Mx = [[V7[i][r] - o[r] for i in sm[1:]] for r in range(7)]
        lam = solve(Mx, [pt[r] - o[r] for r in range(7)])
        bary = [1 - sum(lam)] + lam
        if min(bary) > 0:
            hits += 1
        elif min(bary) == 0 and all(b >= 0 for b in bary):
            boundary += 1
    degs.append(hits)
    deg_ok &= hits == 1 and boundary == 0
out("T4", deg_ok, "3 generic points inside P: each lies in the interior of exactly one simplex (counts %s)" % degs)
out("T5", all(ok for cid, ok in RESULTS if cid in ("T1", "T3", "T4")) and RESULTS[[c for c, _ in RESULTS].index("T2")][1],
    "T1+T3+T4: the simplices form a triangulation of conv(V), so its normalized volume (lattice Z^7 of m0..m6) is %d" % vol)
out("T6", all(ok for cid, ok in RESULTS if cid in ("G2", "G6", "T1", "T3", "T4")),
    "second proof of P_H = conv(V), without the edge walk: the union U of the simplices lies in conv(V) (in P_H by G2); "
    "its boundary is made of the one-simplex ridges, which lie on hyperplanes a.m = b of P_H (T3), so U has no boundary inside P_H; "
    "U is closed with nonempty interior (T1) and P_H is convex, so U = P_H, hence conv(V) = P_H")
print()

# ================================================================ every claimed value was compared
missing = [k for k in CL if k not in CHECKED_CLAIMS]
out("K1", not missing, "all %d values in 'claimed' were compared: %s" % (len(CL), ", ".join("%s(%s)" % (k, "/".join(CHECKED_CLAIMS.get(k, ["NONE"]))) for k in CL)))
print()
nf = sum(1 for _, ok in RESULTS if not ok)
print("TOTAL: %d checks, %d PASS, %d FAIL, 0 SKIPPED   (%.0f s)" % (len(RESULTS), len(RESULTS) - nf, nf, time.time() - T0))
print("RESULT: %s" % ("ALL PASS" if nf == 0 else "FAILED"))
sys.exit(1 if nf else 0)
