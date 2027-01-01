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
# At each listed vertex v, the edges of P128 at v are exactly the extreme rays of the tangent cone
#   T_v = { d : sum(d) = 0, c.d <= 0 for every inequality c tight at v }.
# They are computed here by an own exact double-description routine (Fractions; no cddlib). Each edge is walked
# exactly (ratio test). If every edge from every listed vertex ends at a listed vertex, the listed vertices form a
# union of connected components of the graph of P128; the graph of a polytope is connected (Balinski), so they are
# all of its vertices, i.e. P128 = conv(V).
def extreme_rays(cons):                       # cons: list of 7-vectors a meaning a.d <= 0 in R^7, pointed cone
    base = []
    for a in cons:                            # pick 7 independent constraints
        if rank(base + [a]) > len(base): base.append(a)
        if len(base) == 7: break
    assert len(base) == 7
    # initial rays: columns of -inverse(base)
    n = 7; Aug = [[Fr(x) for x in base[i]] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if Aug[i][c] != 0); Aug[c], Aug[p] = Aug[p], Aug[c]
        Aug[c] = [x / Aug[c][c] for x in Aug[c]]
        for i in range(n):
            if i != c and Aug[i][c] != 0: Aug[i] = [x - Aug[i][c] * y for x, y in zip(Aug[i], Aug[c])]
    inv = [row[n:] for row in Aug]
    rays = [[-inv[i][j] for i in range(n)] for j in range(n)]
    done = list(base)
    for a in cons:
        if a in base: continue
        val = [sum(Fr(x) * y for x, y in zip(a, r)) for r in rays]
        pos = [i for i, v in enumerate(val) if v > 0]; neg = [i for i, v in enumerate(val) if v < 0]
        keep = [rays[i] for i, v in enumerate(val) if v <= 0]
        for i in pos:
            zi = [c for c in done if sum(Fr(x) * y for x, y in zip(c, rays[i])) == 0]
            for j in neg:
                common = [c for c in zi if sum(Fr(x) * y for x, y in zip(c, rays[j])) == 0]
                if len(common) < n - 2 or rank(common) != n - 2: continue           # adjacency test
                keep.append([val[i] * y - val[j] * x for x, y in zip(rays[i], rays[j])])  # val[i]*r_j - val[j]*r_i
        done.append(a); rays = keep
    return rays
Vset = set(V); edges = 0
for v in V:
    cons = [[Fr(c[k] - c[7]) for k in range(7)] for c, r in F if dot(c, v) == r]   # c.d with d7 = -sum(d0..d6)
    uniq = []
    for c in cons:
        if c not in uniq: uniq.append(c)
    for ray in extreme_rays(uniq):
        d = list(ray) + [-sum(ray)]
        ts = [Fr(r - dot(c, v)) / dot(c, d) for c, r in F if dot(c, d) > 0]
        ok("I5", bool(ts), "edge direction is bounded") if not ts else None
        t = min(ts); w = tuple(v[k] + t * d[k] for k in range(8))
        if not (all(x.denominator == 1 for x in w) and tuple(int(x) for x in w) in Vset):
            ok("I5", False, "edge from %s ends at %s, not a listed vertex" % (v, [str(x) for x in w]))
        edges += 1
ok("I5", True, "every edge of P128 at every listed vertex ends at a listed vertex (%d edge walks = 2 x %d edges): P128 = conv(V)" % (edges, edges // 2))
print("independent check complete: the published 79 vertices and 128 facets describe conv(S) exactly, and conv(S) ∩ Z^8 = S")
