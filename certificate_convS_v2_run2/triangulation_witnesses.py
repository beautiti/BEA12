#!/usr/bin/env python3
# triangulation_witnesses.py - proves that the 2,915 simplices form a triangulation of conv(V), with exact integers only.
# Two separate levels, as required:
#   level 1 (volume): every simplex has an integer determinant != 0; the sum of |det| equals the normalized volume.
#           This alone does NOT exclude overlaps or holes (they could cancel).
#   level 2 (tiling): (a) containment: every simplex has its vertices among the 79 vertices, so it lies in conv(V);
#           (b) ridge pairing: each of the 23,320 ridge occurrences is either an interior ridge shared by exactly two simplices
#               lying on opposite sides, or a boundary ridge in exactly one simplex lying in a facet of conv(V);
#           (c) the dual graph (simplices joined through interior ridges) is connected;
#           (d) covering degree 1 at generic points;
#           (e) regularity certificate: the list is compared with the lexicographic pulling triangulation, and integer lifting
#               weights w are given; every simplex is then checked to be a lower facet of the lifted point set
#               (equality on its 8 vertices, strict inequality on the other 71). With (a) and level 1 this proves
#               non-overlap (distinct lower facets meet only in common faces) and full covering (volumes add up).
# Writes triangulation_witnesses.json and triangulation_witnesses.txt. Exit 1 on any FAIL.
import sys, os, json
from fractions import Fraction as Fr
from collections import Counter, deque
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engines"))
from common import *

core = load_core()
V = [tuple(v[:7]) for v in core["vertices"]]
H7 = cert_H7(core)
T = [sorted(s) for s in core["triangulation_simplices"]]
FS = [frozenset(i for i, v in enumerate(V) if dot(a, v) == b) for a, b in H7]
NV = 33693524850
LINES = []; RES = []
def out(cid, ok, msg):
    RES.append(bool(ok)); LINES.append("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg)); print(LINES[-1], flush=True)

def sdet(idx):
    o = V[idx[0]]
    return det([[x - y for x, y in zip(V[i], o)] for i in idx[1:]])
D = [sdet(s) for s in T]
out("T1", len(T) == 2915 and len({tuple(s) for s in T}) == 2915 and all(0 <= i < 79 and len(set(s)) == 8 for s in T for i in s),
    "2915 distinct simplices, 8 distinct vertex indices each, all among the 79 vertices (containment in conv(V))")
out("T2", all(d != 0 for d in D), "level 1: all 2915 integer determinants are nonzero (no degenerate simplex); min |det| %d, max |det| %d" % (min(abs(d) for d in D), max(abs(d) for d in D)))
out("T3", sum(abs(d) for d in D) == NV, "level 1: sum of |det| = %d = normalized volume (this alone does not exclude overlap or holes)" % sum(abs(d) for d in D))
unimod = sum(1 for d in D if abs(d) == 1)
print("     simplices with |det| = 1 (unimodular): %d of 2915 -> this triangulation is not unimodular" % unimod)

ridges = {}
for k, s in enumerate(T):
    for j in range(8):
        ridges.setdefault(tuple(s[:j] + s[j + 1:]), []).append((k, s[j]))
cnt = Counter(len(x) for x in ridges.values())
bd_ok = True; bd_facets = []
for R, x in ridges.items():
    if len(x) == 1:
        f = [j for j, F in enumerate(FS) if set(R) <= F]
        bd_ok &= len(f) >= 1; bd_facets.append(f[:1])
in_ok = True
for R, x in ridges.items():
    if len(x) == 2:
        if any(set(R) <= F for F in FS):
            in_ok = False
        s1 = sdet(list(R) + [x[0][1]]); s2 = sdet(list(R) + [x[1][1]])
        in_ok &= s1 * s2 < 0
out("T4", set(cnt) <= {1, 2} and cnt[1] + 2 * cnt[2] == 2915 * 8 and bd_ok and in_ok,
    "level 2 ridge pairing: 23,320 occurrences = %d boundary ridges (1 simplex, each inside a facet) + 2 x %d interior ridges (2 simplices, opposite sides, not inside a facet)" % (cnt[1], cnt[2]))
adj = {k: [] for k in range(len(T))}
for R, x in ridges.items():
    if len(x) == 2:
        adj[x[0][0]].append(x[1][0]); adj[x[1][0]].append(x[0][0])
seen = {0}; q = deque([0])
while q:
    u = q.popleft()
    for w in adj[u]:
        if w not in seen:
            seen.add(w); q.append(w)
out("T5", len(seen) == 2915, "level 2: dual graph connected (%d of 2915 simplices reached through interior ridges)" % len(seen))
cen = [Fr(sum(v[k] for v in V), 79) for k in range(7)]
offs = [[Fr(1, p) for p in (1009, 1013, 1019, 1021, 1031, 1033, 1039)],
        [Fr(-1, p) for p in (2003, 2011, 2017, 2027, 2029, 2039, 2053)],
        [Fr((-1) ** k, p) for k, p in enumerate((3001, 3011, 3019, 3023, 3037, 3041, 3049))]]
def solve(A, b):
    n = len(A); M = [[Fr(x) for x in A[i]] + [Fr(b[i])] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]
degs = []; okd = True
for off in offs:
    pt = [c + o for c, o in zip(cen, off)]; hits = 0; zero = 0
    for s in T:
        o = V[s[0]]
        lam = solve([[V[i][r] - o[r] for i in s[1:]] for r in range(7)], [pt[r] - o[r] for r in range(7)])
        bary = [1 - sum(lam)] + lam
        if min(bary) > 0: hits += 1
        elif min(bary) == 0: zero += 1
    degs.append(hits); okd &= hits == 1 and zero == 0
out("T6", okd, "level 2: covering degree at 3 generic interior points = %s (each inside exactly one simplex, on no ridge)" % degs)

# ---- (e) pulling triangulation and lifting weights
faces = face_closure(FS) | {frozenset(range(79))}
dim = {F: affine_rank([V[i] for i in sorted(F)]) for F in faces}
bydim = {}
for F in faces:
    bydim.setdefault(dim[F], []).append(F)
sub = {}
for F in faces:
    d = dim[F]
    sub[F] = [G for G in bydim.get(d - 1, []) if G < F] if d > 0 else []
memo = {}
def pull(F):
    if F in memo: return memo[F]
    if dim[F] == 0:
        r = [F]
    else:
        v = min(F)
        r = [G2 | {v} for G in sub[F] if v not in G for G2 in pull(G)]
    memo[F] = r; return r
P = {frozenset(s) for s in pull(frozenset(range(79)))}
same = P == {frozenset(s) for s in T}
out("T7", same, "the list equals the lexicographic pulling triangulation (pull vertex 0 first, then recursively the lowest index of each face): %d simplices computed, identical set: %s" % (len(P), same))
# lifting: pulling in order 0,1,2,... is regular with heights w_i = -N^(78-i) for N large enough; find N and check exactly
def lower_facet_check(w):
    worst = None
    for s in T:
        # affine function f(x) = c.x + d with f(v) = w(v) on the 8 vertices
        A = [list(V[i]) + [1] for i in s]
        sol = solve(A, [w[i] for i in s])
        c, dd = sol[:7], sol[7]
        for j in range(79):
            if j in s: continue
            if not (dot(c, V[j]) + dd < w[j]):
                return False
    return True
found = None
for e in (2, 4, 8, 16, 32, 64):
    N = 10 ** e
    w = [-(N ** (78 - i)) for i in range(79)]
    if lower_facet_check(w):
        found = (N, w); break
out("T8", found is not None,
    "regularity certificate: integer lifting weights w_i = -N^(78-i) with N = %s; for every simplex the lifted affine function equals w on its 8 vertices and is strictly below w on the other 71" % (found[0] if found else "none found"))
out("T9", all(RES[:-1]) and found is not None and RES[2],
    "conclusion: the 2915 simplices are distinct lower facets of the lifted point set (no overlap) whose volumes add up to the normalized volume of conv(V) (no hole): a triangulation of conv(V)")
W = {"n_simplices": len(T), "determinants": D, "abs_det_sum": sum(abs(d) for d in D), "n_unimodular_simplices": unimod,
     "ridges": {"occurrences": 2915 * 8, "boundary": cnt[1], "interior": cnt[2]}, "dual_graph_connected": len(seen) == 2915,
     "covering_degree_at_generic_points": degs, "is_lexicographic_pulling": same,
     "lifting_weights": {"formula": "w_i = -N^(78-i), i = vertex index", "N": found[0] if found else None},
     "type": "lexicographic pulling triangulation (regular)" if same and found else "see checks"}
json.dump(W, open("triangulation_witnesses.json", "w"))
nf = RES.count(False)
LINES.append("TOTAL: %d checks, %d PASS, %d FAIL" % (len(RES), len(RES) - nf, nf)); print(LINES[-1])
open("triangulation_witnesses.txt", "w").write("\n".join(LINES) + "\n")
sys.exit(1 if nf else 0)
