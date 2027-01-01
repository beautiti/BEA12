# verify_certificate.py - standalone exact verifier of certificates/convS_certificate.json.
# Uses no floating point anywhere: Python int / Fraction, fraction-free Bareiss determinants and ranks, numpy only with
# integer dtypes (asserted). Does not import hull_convS.py. External exact engines are used as independent second
# opinions when installed (lrs from lrslib, normaliz); a missing engine is reported as SKIPPED, never as PASS.
# Every failed check stops the run with exit status 1.
# Usage (repository root):  python3 -I simplex_identity/verify_certificate.py
import json, hashlib, sys, itertools, math, subprocess, shutil, tempfile, os, time, re, collections
from fractions import Fraction as Fr
import numpy as np
T0 = time.time()
D = "simplex_identity/certificates/"
def ok(tag, cond, msg):
    print("[%s] %s %s" % (tag, "PASS" if cond else "FAIL", msg)); sys.stdout.flush()
    if not cond: sys.exit(1)
def skipped(tag, msg): print("[%s] SKIPPED %s" % (tag, msg)); sys.stdout.flush()

# ---------- 0. integrity of the input ----------
blob = open(D + "convS_certificate.json", "rb").read()
want = open(D + "convS_certificate.json.sha256").read().split()[0]
ok("Z0", hashlib.sha256(blob).hexdigest() == want, "certificate sha256 matches the recorded digest %s" % want)
cert = json.loads(blob)
V = [tuple(v) for v in cert["vertices"]]; H = [(tuple(h["a"]), h["b"]) for h in cert["inequalities_a_dot_m_le_b"]]
E = [tuple(e) for e in cert["edges"]]; TRI = [tuple(s) for s in cert["triangulation_simplices"]]; CL = cert["claimed"]
isint = lambda x: type(x) is int
ok("Z1", all(isint(x) for v in V for x in v) and all(isint(x) for a, b in H for x in a + (b,)) and all(isint(x) for s in TRI + E for x in s),
   "all certificate entries are integers (no floats in the input)")
ok("Z2", (len(V), len(H), len(E)) == (CL["n_vertices"], CL["n_facets"], CL["n_edges"]) and len(set(V)) == len(V) and len(set(H)) == len(H),
   "parsed %d vertices, %d inequalities, %d edges, %d simplices = claimed counts, no duplicates" % (len(V), len(H), len(E), len(TRI)))
ok("Z3", all(len(v) == 8 and sum(v) == 36 and min(v) >= 0 for v in V), "every vertex is a lattice point of 36*Delta_7")

# ---------- exact linear algebra ----------
def irank(rows):
    M = [list(r) for r in rows]
    if not M: return 0
    rk, prev, nc = 0, 1, len(M[0])
    for c in range(nc):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(rk + 1, len(M)): M[i] = [(M[rk][c] * M[i][j] - M[i][c] * M[rk][j]) // prev for j in range(nc)]
        prev = M[rk][c]; rk += 1
    return rk
def idet(rows):                                       # Bareiss, exact integer determinant
    M = [list(r) for r in rows]; n = len(M); sign, prev = 1, 1
    for c in range(n - 1):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; sign = -sign
        for i in range(c + 1, n):
            for j in range(c + 1, n): M[i][j] = (M[c][c] * M[i][j] - M[i][c] * M[c][j]) // prev
        prev = M[c][c]
    return sign * M[n - 1][n - 1]
dot = lambda a, m: sum(x * y for x, y in zip(a, m))
def inS(m):
    if m[0] > 6: return False
    z = [k for k in range(1, 7) if m[k] == 0]
    return len(z) <= 1 and (not z or sum(m[:z[0]]) <= 6)
P7 = [v[:7] for v in V]                                # lattice isomorphism (m0..m6), m7 = 36 - sum (Prop. 8)
H7 = [(tuple(a[k] - a[7] for k in range(7)), b - 36 * a[7]) for a, b in H]

# ---------- 1. V-H consistency ----------
ok("A1", all(inS(v) for v in V), "every vertex is a point of S (Corollary 2.1)")
ok("A2", all(dot(a, v) <= b for v in V for a, b in H), "every vertex satisfies every inequality")
ok("A3", all(irank([[x - y for x, y in zip(p, T[0])] for p in T[1:]]) == 6 for a, b in H7 for T in [[p for p in P7 if dot(a, p) == b]]),
   "every inequality is tight on vertices spanning an affine 6-space: each is a facet of conv(V)")
ok("A4", all(irank([a for a, b in H7 if dot(a, p) == b]) == 7 for p in P7), "at every vertex the tight normals have rank 7: each listed point is a vertex")

# ---------- 2. P_H := {m : all inequalities} has exactly the vertices V (completeness), by two external exact engines ----------
def run_lrs():
    exe = shutil.which("lrs")
    if not exe: return None
    with tempfile.TemporaryDirectory() as td:
        f = os.path.join(td, "p.ine")
        with open(f, "w") as fh:
            fh.write("convS\nH-representation\nbegin\n%d 8 integer\n" % len(H7))
            for a, b in H7: fh.write(" ".join(map(str, [b] + [-x for x in a])) + "\n")
            fh.write("end\n")
        out = subprocess.run([exe, f], capture_output=True, text=True, timeout=3000).stdout
    pts = []; inV = False
    for line in out.splitlines():
        if line.strip() == "begin": inV = True; continue
        if line.strip() == "end": inV = False; continue
        if inV and line.strip() and not line.startswith("*") and not line.strip().startswith("V-rep"):
            tok = line.split()
            if len(tok) == 8 and tok[0] == "1": pts.append(tuple(Fr(t) for t in tok[1:]))
            elif len(tok) == 8: pts.append(("ray",) + tuple(tok))
    return pts
t = time.time(); L = run_lrs()
if L is None: skipped("B1", "lrs not installed")
else:
    ok("B1", all(p[0] != "ray" for p in L) and set(tuple(int(x) for x in p) for p in L) == set(P7) and len(L) == len(P7),
       "lrs (reverse search, exact) from the %d inequalities alone: %d vertices, no rays, equal to the certificate vertex set (%.0fs)" % (len(H7), len(L), time.time() - t))
try:
    import cdd, cdd.gmp
    t = time.time()
    poly = cdd.gmp.polyhedron_from_matrix(cdd.gmp.matrix_from_array([[b] + [-x for x in a] for a, b in H7], rep_type=cdd.RepType.INEQUALITY))
    G = cdd.gmp.copy_generators(poly); adj = cdd.gmp.copy_adjacency(poly)
    gv = [tuple(Fr(x) for x in row[1:]) for row in G.array]
    gvi = [tuple(int(x) for x in p) for p in gv]
    ok("B2", all(Fr(row[0]) == 1 for row in G.array) and set(gvi) == set(P7) and len(gvi) == len(P7),
       "cddlib (double description, GMP) from the inequalities alone: %d vertices = certificate vertex set (%.0fs)" % (len(gvi), time.time() - t))
    cdd_edges = {tuple(sorted((P7.index(gvi[i]), P7.index(gvi[j])))) for i in range(len(gvi)) for j in adj[i]}
    ok("B3", cdd_edges == set(E), "cddlib vertex adjacency of P_H: %d edges = certificate edge list" % len(cdd_edges))
except ImportError:
    cdd = None; skipped("B2", "pycddlib not installed"); skipped("B3", "pycddlib not installed")

# ---------- 3. edges: own exact DD on every tangent cone, ray-by-ray comparison with cddlib, explicit edge walks ----------
def prim(v):
    den = math.lcm(*[Fr(x).denominator for x in v]); w = [int(Fr(x) * den) for x in v]; g = math.gcd(*w)
    return tuple(x // g for x in w)
def dd_rays(cons):
    base = []
    for a in cons:
        if irank(base + [a]) > len(base): base.append(a)
        if len(base) == 7: break
    ok("C0", len(base) == 7, "tangent cone pointed") if len(base) != 7 else None
    n = 7; Aug = [[Fr(x) for x in base[i]] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if Aug[i][c] != 0); Aug[c], Aug[p] = Aug[p], Aug[c]
        Aug[c] = [x / Aug[c][c] for x in Aug[c]]
        for i in range(n):
            if i != c and Aug[i][c] != 0: Aug[i] = [x - Aug[i][c] * y for x, y in zip(Aug[i], Aug[c])]
    rays = [prim([-Aug[i][n + j] for i in range(n)]) for j in range(n)]; done = list(base)
    for a in cons:
        if a in base: continue
        val = [dot(a, r) for r in rays]; keep = [r for r, x in zip(rays, val) if x <= 0]
        for i in [i for i, x in enumerate(val) if x > 0]:
            zi = [c for c in done if dot(c, rays[i]) == 0]
            for j in [j for j, x in enumerate(val) if x < 0]:
                com = [c for c in zi if dot(c, rays[j]) == 0]
                if len(com) >= n - 2 and irank(com) == n - 2: keep.append(prim([val[i] * y - val[j] * x for x, y in zip(rays[i], rays[j])]))
        done.append(a); rays = keep
    return rays
walk_edges = set(); nrays = 0; ndup = 0; ncdd = 0; tdd = tcdd = 0.0
for vi, p in enumerate(P7):
    cons = sorted({a for a, b in H7 if dot(a, p) == b})
    t = time.time(); R = dd_rays([list(c) for c in cons]); tdd += time.time() - t
    ndup += len(R) - len(set(R)); R = set(R); nrays += len(R)
    for r in R:
        if any(dot(c, r) > 0 for c in cons) or irank([c for c in cons if dot(c, r) == 0]) != 6:
            ok("C1", False, "ray %s at vertex %d is not a feasible extreme ray of the tangent cone" % (r, vi))
    if cdd is not None:                                # direct ray comparison with an independent DD implementation
        t = time.time()
        cone = cdd.gmp.polyhedron_from_matrix(cdd.gmp.matrix_from_array([[0] + [-x for x in c] for c in cons], rep_type=cdd.RepType.INEQUALITY))
        CR = {prim([Fr(x) for x in row[1:]]) for row in cdd.gmp.copy_generators(cone).array if Fr(row[0]) == 0}
        tcdd += time.time() - t
        if CR != R: ok("C2", False, "vertex %d: own DD rays %d != cddlib rays %d ; differences %s" % (vi, len(R), len(CR), (R ^ CR)))
        ncdd += 1
    for r in R:
        ts = [Fr(b - dot(a, p), dot(a, r)) for a, b in H7 if dot(a, r) > 0]
        ok("C3", bool(ts), "edge direction bounded") if not ts else None
        tm = min(ts)
        ok("C3", tm > 0, "positive step") if tm <= 0 else None
        w = tuple(p[k] + tm * r[k] for k in range(7))
        if not all(dot(a, w) <= b for a, b in H7): ok("C4", False, "edge endpoint %s violates an inequality" % (w,))
        if not (all(x.denominator == 1 for x in w) and tuple(int(x) for x in w) in set(P7)): ok("C5", False, "edge endpoint %s is not a certificate vertex" % (w,))
        walk_edges.add(tuple(sorted((vi, P7.index(tuple(int(x) for x in w))))))
ok("C1", ndup == 0, "own DD: %d rays at %d tangent cones, canonical, 0 duplicates, each feasible and extreme (checked ray by ray) [%.0fs]" % (nrays, len(P7), tdd))
if cdd is not None: ok("C2", ncdd == len(P7), "ray sets identical to cddlib at all %d vertices, ray by ray (0 differences) [%.0fs]" % (ncdd, tcdd))
else: skipped("C2", "pycddlib not installed")
ok("C4", True, "every edge walk: step t > 0, endpoint satisfies all %d inequalities explicitly" % len(H7))
ok("C5", walk_edges == set(E) and nrays == 2 * len(E), "edges found by walking = certificate edges (%d) ; every edge ends at a certificate vertex -> by Balinski's theorem V is the full vertex set" % len(walk_edges))

# ---------- 4. triangulation certificate and exact volume ----------
ok("T0", all(len(s) == 8 and len(set(s)) == 8 for s in TRI), "%d simplices, each with 8 distinct vertex indices" % len(TRI))
dets = [idet([[P7[i][k] - P7[s[0]][k] for k in range(7)] for i in s[1:]]) for s in TRI]
ok("T1", all(d != 0 for d in dets), "every simplex is full-dimensional (exact determinant != 0)")
ridges = collections.defaultdict(list)
for si, s in enumerate(TRI):
    for k in range(8): ridges[tuple(sorted(s[:k] + s[k + 1:]))].append((si, s[k]))
def side(ridge, q):                                    # sign of q relative to the hyperplane through the 7 ridge vertices
    base = P7[ridge[0]]
    return idet([[P7[i][k] - base[k] for k in range(7)] for i in ridge[1:]] + [[q[k] - base[k] for k in range(7)]])
bad_int = bad_bd = bad_many = 0
for rg, lst in ridges.items():
    if len(lst) > 2: bad_many += 1
    elif len(lst) == 2:
        s1, s2 = side(rg, P7[lst[0][1]]), side(rg, P7[lst[1][1]])
        if not (s1 * s2 < 0): bad_int += 1
    else:
        if not any(all(dot(a, P7[i]) == b for i in rg) for a, b in H7): bad_bd += 1
ok("T2", bad_many == 0 and bad_int == 0 and bad_bd == 0,
   "pseudomanifold check: %d ridges ; none in >2 simplices ; every interior ridge separates its two simplices ; every free ridge lies in a facet of conv(V)" % len(ridges))
cen = [Fr(sum(P7[i][k] for i in TRI[0]), 8) for k in range(7)]          # interior point of simplex 0
def contains(s, q):
    base = P7[s[0]]; M = [[P7[i][k] - base[k] for i in s[1:]] for k in range(7)]
    rhs = [q[k] - base[k] for k in range(7)]
    A = [[Fr(x) for x in M[r]] + [Fr(rhs[r])] for r in range(7)]
    for c in range(7):
        p = next(i for i in range(c, 7) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for i in range(7):
            if i != c and A[i][c] != 0: A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[c])]
    lam = [A[r][7] for r in range(7)]
    return all(l >= 0 for l in lam) and sum(lam) <= 1
deg = sum(contains(s, cen) for s in TRI)
ok("T3", deg == 1, "covering degree at an interior point of simplex 0: %d (pseudomanifold + degree 1 -> the simplices triangulate conv(V))" % deg)
vol = sum(abs(d) for d in dets)
ok("T4", vol == CL["normalized_volume"], "exact normalized volume (7! vol, lattice Z^7) = sum |det| = %d = claimed ; ratio to 36*Delta_7 = %s" % (vol, Fr(vol, 36 ** 7)))

# ---------- 5. lattice points: exhaustive integer count, and Normaliz ----------
Y = np.array(list(itertools.combinations_with_replacement(range(1, 38), 7)), dtype=np.int64)
Q = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:7]]); del Y
assert Q.dtype.kind == "i"
Zr = Q[:, 1:7] == 0; pref = np.cumsum(Q[:, :6], axis=1)
Smask = (Q[:, 0] <= 6) & (Zr.sum(1) <= 1) & ~(Zr & (pref > 6)).any(1)
A = np.array([a for a, b in H], dtype=np.int64).T; bv = np.array([b for a, b in H], dtype=np.int64)
inside = np.concatenate([((Q[s:s + 1000000] @ A) <= bv).all(1) for s in range(0, len(Q), 1000000)])
ok("L1", len(Q) == 32224114 and int(inside.sum()) == CL["lattice_points"] and bool((inside == Smask).all()),
   "exhaustive count over all 32,224,114 lattice points of 36*Delta_7: %d satisfy all inequalities, and that set is S exactly" % int(inside.sum()))
del Q, Zr, pref, Smask, inside
exe = shutil.which("normaliz")
if not exe: skipped("N1", "normaliz not installed")
else:
    def nmz(text):
        with tempfile.TemporaryDirectory() as td:
            f = os.path.join(td, "p.in"); open(f, "w").write(text)
            subprocess.run([exe, "-x=4", f], capture_output=True, text=True, timeout=3000)
            return open(os.path.join(td, "p.out")).read()
    t = time.time()
    outV = nmz("amb_space 7\nvertices %d\n%s\nVolume\nNumberLatticePoints\nEhrhartSeries\nSupportHyperplanes\n" % (len(P7), "\n".join(" ".join(map(str, p)) + " 1" for p in P7)))
    outH = nmz("amb_space 7\ninhom_inequalities %d\n%s\nVolume\nNumberLatticePoints\nVerticesOfPolyhedron\n" % (len(H7), "\n".join(" ".join(map(str, [-x for x in a] + [b])) for a, b in H7)))
    gi = lambda pat, s: int(re.search(pat, s).group(1))
    lpV, lpH = gi(r"(\d+) lattice points in polytope", outV), gi(r"(\d+) lattice points in polytope", outH)
    vV, vH = gi(r"volume \(lattice normalized\) = (\d+)", outV), gi(r"volume \(lattice normalized\) = (\d+)", outH)
    shV, nvH = gi(r"(\d+) support hyperplanes", outV), gi(r"(\d+) vertices of polyhedron", outH)
    ok("N1", (lpV, lpH, vV, vH, shV, nvH) == (CL["lattice_points"], CL["lattice_points"], vol, vol, len(H), len(V)),
       "Normaliz from V: %d lattice points, volume %d, %d facets ; from H: %d lattice points, volume %d, %d vertices (%.0fs)" % (lpV, vV, shV, lpH, vH, nvH, time.time() - t))
    blk = outV.split("Ehrhart series:")[1].split("\n")
    hstar = [int(x) for x in blk[1].split()]
    pblk = outV.split("Ehrhart polynomial:")[1].split("\n")
    coef = [int(x) for x in pblk[1].split()]; den = gi(r"with common denominator = (\d+)", outV.split("Ehrhart polynomial:")[1])
    Lt = lambda t_: Fr(sum(c * t_ ** k for k, c in enumerate(coef)), den)
    ok("N2", sum(hstar) == vol and hstar[0] == 1 and hstar[1] == CL["lattice_points"] - 8 and Lt(1) == CL["lattice_points"] and Fr(coef[-1], den) == Fr(vol, 5040),
       "Ehrhart: h* = %s ; sum h* = normalized volume ; h*_1 = L(1) - 8 ; L(1) = %d ; leading coefficient = vol" % (hstar, Lt(1)))
    print("     Ehrhart polynomial L(t) = (%s) / %d" % (" + ".join("%d t^%d" % (c, k) for k, c in enumerate(coef)), den))
    print("     L(2) = %s lattice points in 2*conv(S) ; interior points L(-1)*(-1)^7 = %s" % (Lt(2), -Lt(-1)))
print("all checks passed ; total time %.0fs" % (time.time() - T0))
