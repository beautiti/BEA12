# independent_check.py - checks the published RESULT (79 vertices, 128 facets in hull_convS_output.txt) without using
# hull_convS.py, cddlib or Qhull. Requires only Python 3 and numpy. Exact integer / Fraction arithmetic throughout.
# What it proves, from the published lists alone:
#   (1) every listed vertex is a point of S (definition, Corollary 2.1) and satisfies all 128 inequalities
#   (2) every inequality is tight on >= 7 affinely independent listed vertices  -> each inequality is a facet of conv(V)
#   (3) at every listed vertex the tight normals have full rank                 -> each listed point is a vertex
#   (4) the integer points of 36*Delta_7 satisfying all 128 inequalities are exactly S (exhaustive, 32,224,114 points)
#   (5) completeness: the polytope P128 defined by the 128 inequalities has no vertex outside the 79, by walking every
#       edge of P128 at every listed vertex (edges = extreme rays of the tangent cone, own exact double description).
# Usage (repository root):  python3 -I simplex_identity/independent_check.py simplex_identity/hull_convS_output.txt
import sys, re, itertools, math
from fractions import Fraction as Fr
import numpy as np
txt = open(sys.argv[1], encoding="utf-8").read()
V = [tuple(map(int, re.findall(r"-?\d+", m))) for m in re.findall(r"m = \[([^\]]*)\]\s+y =", txt)]
F = []
for line in txt.splitlines():
    if "<=" in line and "vertices:" in line:
        lhs, rhs = line.split("vertices:")[0].split("<=")
        c = [0] * 8
        for coef, i in re.findall(r"(-?\d+)\*m(\d)", lhs): c[int(i)] = int(coef)
        F.append((tuple(c), int(rhs)))
print("parsed: %d vertices, %d inequalities" % (len(V), len(F)))
def ok(tag, cond, msg):
    print("[%s] %s %s" % (tag, "PASS" if cond else "FAIL", msg))
    if not cond: sys.exit(1)
def rank(rows):
    A = [[Fr(x) for x in r] for r in rows]; rk = 0
    for col in range(len(A[0]) if A else 0):
        p = next((i for i in range(rk, len(A)) if A[i][col] != 0), None)
        if p is None: continue
        A[rk], A[p] = A[p], A[rk]
        for i in range(rk + 1, len(A)):
            f = A[i][col] / A[rk][col]; A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk
def inS(m):
    if m[0] > 6: return False
    z = [k for k in range(1, 7) if m[k] == 0]
    return len(z) <= 1 and (not z or sum(m[:z[0]]) <= 6)
dot = lambda c, m: sum(a * b for a, b in zip(c, m))
ok("I0", len(V) == 79 and len(F) == 128 and all(len(v) == 8 and sum(v) == 36 and min(v) >= 0 for v in V), "79 points of 36*Delta_7 and 128 inequalities parsed")
ok("I1", all(inS(v) for v in V) and all(dot(c, v) <= r for v in V for c, r in F), "every vertex is in S and satisfies all 128 inequalities")
ok("I2", all(rank([[a - b for a, b in zip(v, T[0])] for v in T[1:]]) == 6 for c, r in F for T in [[v for v in V if dot(c, v) == r]]),
   "every inequality is tight on listed vertices spanning an affine 6-space (it is a facet of conv(V))")
ok("I3", all(rank([c for c, r in F if dot(c, v) == r] + [[1] * 8]) == 8 for v in V), "at every listed point the tight normals (+ the sum constraint) have rank 8: each is a vertex")
# (4) exhaustive lattice check
Y = np.array(list(itertools.combinations_with_replacement(range(1, 38), 7)), dtype=np.int16)
Q = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:7]]).astype(np.int32); del Y
Z = Q[:, 1:7] == 0; pref = np.cumsum(Q[:, :6], axis=1)
Smask = (Q[:, 0] <= 6) & (Z.sum(1) <= 1) & ~(Z & (pref > 6)).any(1)
A = np.array([c for c, r in F], dtype=np.int32).T; b = np.array([r for c, r in F], dtype=np.int32)
inside = np.concatenate([((Q[s:s + 1000000] @ A) <= b).all(1) for s in range(0, len(Q), 1000000)])
ok("I4", len(Q) == 32224114 and int(Smask.sum()) == 10898616 and bool((inside == Smask).all()),
   "integer points of 36*Delta_7 satisfying all 128 inequalities = S exactly (%d points)" % int(inside.sum()))
# (5) completeness: P128 = conv(V).
# Argument: at a vertex v of a polytope, the edges at v correspond one-to-one to the extreme rays of the tangent cone
#   T_v = { d in R^8 : sum(d) = 0, c.d <= 0 for every inequality c tight at v }.
# If every edge at every listed vertex ends at a listed vertex, the listed vertices are closed under adjacency;
# the graph of a polytope is connected (Balinski 1961), so there is no other vertex: P128 = conv(V).
# The extreme rays are computed by an own exact double description routine (DD). Because the argument needs ALL rays,
# the DD output is certified, not trusted:
#   (5a) every ray is canonical (primitive integer vector), no duplicates
#   (5b) every ray is feasible (c.d <= 0 for all tight c) and extreme (tight constraints have rank 6 in the 7-space)
#   (5c) brute-force cross-check of the complete ray set at every vertex with <= 19 tight inequalities:
#        enumerate all 6-subsets of tight constraints, take the 1-dim solution line, keep feasible directions
#   (5d) the edge relation is symmetric (v->w found iff w->v found) and every walk has step t > 0
#   (5e) if pycddlib is installed: the edge set equals the vertex adjacency of P128 computed by cddlib from the 128
#        inequalities alone (independent implementation); otherwise this is reported as SKIPPED, not as PASS
def irank(rows):                                   # exact rank of an integer matrix, fraction-free (Bareiss)
    M = [list(r) for r in rows]; rk = 0; prev = 1
    if not M: return 0
    ncol = len(M[0])
    for col in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(rk + 1, len(M)):
            M[i] = [(M[rk][col] * M[i][j] - M[i][col] * M[rk][j]) // prev for j in range(ncol)]
        prev = M[rk][col]; rk += 1
    return rk
def prim(v):
    den = math.lcm(*[Fr(x).denominator for x in v]); w = [int(Fr(x) * den) for x in v]; g = math.gcd(*w)
    return tuple(x // g for x in w)
def nullline(rows):                                # rows: 6 integer 7-vectors of rank 6 -> primitive generator of kernel
    return prim([(-1) ** k * Fr(det7minor(rows, k)) for k in range(7)])
def det7minor(rows, k):                            # determinant of the 6x6 matrix obtained by deleting column k
    M = [[Fr(x) for j, x in enumerate(r) if j != k] for r in rows]; d = Fr(1)
    for c in range(6):
        p = next((i for i in range(c, 6) if M[i][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, 6):
            f = M[i][c] / M[c][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return d
def extreme_rays(cons):                            # own DD; cons: integer 7-vectors a, meaning a.d <= 0
    base = []
    for a in cons:
        if irank(base + [a]) > len(base): base.append(a)
        if len(base) == 7: break
    if len(base) != 7: ok("I5", False, "tangent cone is not pointed (fewer than 7 independent tight constraints)")
    n = 7; Aug = [[Fr(x) for x in base[i]] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if Aug[i][c] != 0); Aug[c], Aug[p] = Aug[p], Aug[c]
        Aug[c] = [x / Aug[c][c] for x in Aug[c]]
        for i in range(n):
            if i != c and Aug[i][c] != 0: Aug[i] = [x - Aug[i][c] * y for x, y in zip(Aug[i], Aug[c])]
    rays = [prim([-Aug[i][n + j] for i in range(n)]) for j in range(n)]
    done = list(base)
    for a in cons:
        if a in base: continue
        val = [sum(x * y for x, y in zip(a, r)) for r in rays]
        keep = [rays[i] for i, v in enumerate(val) if v <= 0]
        for i in [i for i, v in enumerate(val) if v > 0]:
            zi = [c for c in done if sum(x * y for x, y in zip(c, rays[i])) == 0]
            for j in [j for j, v in enumerate(val) if v < 0]:
                common = [c for c in zi if sum(x * y for x, y in zip(c, rays[j])) == 0]
                if len(common) >= n - 2 and irank(common) == n - 2:
                    keep.append(prim([val[i] * y - val[j] * x for x, y in zip(rays[i], rays[j])]))
        done.append(a); rays = keep
    return rays
Vset = set(V); edge_set = set(); n_dup = 0; n_bf = 0; n_rays = 0
for v in V:
    cons = sorted({tuple(c[k] - c[7] for k in range(7)) for c, r in F if dot(c, v) == r})   # d7 = -(d0+..+d6)
    rays = extreme_rays([list(c) for c in cons])
    n_dup += len(rays) - len(set(rays)); rays = sorted(set(rays)); n_rays += len(rays)
    for d7 in rays:                                                            # (5b)
        tight = [c for c in cons if sum(x * y for x, y in zip(c, d7)) == 0]
        if any(sum(x * y for x, y in zip(c, d7)) > 0 for c in cons) or irank(tight) != 6:
            ok("I5b", False, "ray %s at vertex %s is not a feasible extreme ray" % (d7, v))
    if len(cons) <= 19:                                                        # (5c)
        bf = set()
        for sub in itertools.combinations(cons, 6):
            if irank(list(sub)) != 6: continue
            g = nullline(list(sub))
            for s in (1, -1):
                d7 = tuple(s * x for x in g)
                if all(sum(x * y for x, y in zip(c, d7)) <= 0 for c in cons): bf.add(d7)
        if bf != set(rays): ok("I5c", False, "brute force rays %d != DD rays %d at vertex %s" % (len(bf), len(rays), v))
        n_bf += 1
    for d7 in rays:                                                            # walk the edge
        d = list(d7) + [-sum(d7)]
        ts = [Fr(r - dot(c, v), dot(c, d)) for c, r in F if dot(c, d) > 0]
        if not ts: ok("I5d", False, "unbounded edge direction %s at %s" % (d, v))
        tmin = min(ts)
        if tmin <= 0: ok("I5d", False, "non-positive step t = %s at %s" % (tmin, v))
        w = tuple(v[k] + tmin * d[k] for k in range(8))
        if not (all(x.denominator == 1 for x in w) and tuple(int(x) for x in w) in Vset):
            ok("I5", False, "edge from %s ends at %s, not a listed vertex" % (v, [str(x) for x in w]))
        edge_set.add((v, tuple(int(x) for x in w)))
ok("I5a", n_dup == 0, "rays canonical (primitive integer vectors); duplicates produced by DD: %d ; total rays: %d" % (n_dup, n_rays))
ok("I5b", True, "every one of the %d rays is feasible and extreme (rank of tight constraints = 6), checked one by one" % n_rays)
ok("I5c", n_bf > 0, "DD ray sets equal brute-force ray sets at all %d vertices with <= 19 tight inequalities" % n_bf)
sym = all((w, v) in edge_set for v, w in edge_set)
ok("I5d", sym and len(edge_set) == n_rays, "edge relation symmetric, every step t > 0 ; directed edges %d -> undirected edges %d" % (len(edge_set), len(edge_set) // 2))
try:
    import cdd, cdd.gmp
    Hm = cdd.gmp.matrix_from_array([[r] + [-x for x in c[:7]] for c, r in [((cc[0] - cc[7], cc[1] - cc[7], cc[2] - cc[7], cc[3] - cc[7], cc[4] - cc[7], cc[5] - cc[7], cc[6] - cc[7]), rr - 36 * cc[7]) for cc, rr in F]],
                                   rep_type=cdd.RepType.INEQUALITY)
    poly = cdd.gmp.polyhedron_from_matrix(Hm); G = cdd.gmp.copy_generators(poly); adj = cdd.gmp.copy_adjacency(poly)
    gv = [tuple(int(Fr(x)) for x in row[1:]) for row in G.array]; gv8 = [p + (36 - sum(p),) for p in gv]
    cdd_edges = {(gv8[i], gv8[j]) for i in range(len(gv8)) for j in adj[i]}
    ok("I5e", set(gv8) == Vset and cdd_edges == edge_set, "cddlib (from the 128 inequalities only): %d vertices = listed ; %d undirected edges = edge walks" % (len(gv8), len(cdd_edges) // 2))
except ImportError:
    print("[I5e] SKIPPED pycddlib not installed (this cross-check was not performed)")
all_ok = n_dup == 0 and n_bf > 0 and sym and len(edge_set) == n_rays
ok("I5", all_ok, "every edge of P128 at every listed vertex ends at a listed vertex: P128 = conv(V) (Balinski connectivity)")
print("independent check complete: the published 79 vertices and 128 facets describe conv(S) exactly, and conv(S) ∩ Z^8 = S")
