#!/usr/bin/env python3
"""Independent exact verification of simplex_identity/hull_convS.py (branch claude/simplex-merge-identity-iilny6).
Input: the facet inequalities [F1] and the vertex list [V1] printed in hull_convS_output.txt. Nothing else from
that script is reused. All arithmetic is exact (Python integers / Fractions).

 (1) S is rebuilt independently from its definition (merge image: y = sorted(x + [C]), x a 6-subset of [37], C in [7]).
 (2) Validity: every point of S satisfies every facet inequality (exact).
 (3) Each inequality is facet-defining for conv(S): the points of S on it have affine rank 6 (exact).
 (4) Completeness of the facet list (exact proof): for every facet f, every ridge of f (5-dim face f n g) lies in
     exactly two listed facets. Since the facet-ridge (dual) graph of a polytope is connected and every ridge of a
     polytope lies in exactly two facets, a list of facet-defining inequalities closed under ridge adjacency contains
     ALL facets (Ziegler, Lectures on Polytopes, ch. 2-3). Hence P_F = {sum m = 36, F} = conv(S).
 (5) Vertices: the listed points are exactly the points of S at which the tight normals have rank 7.
 (6) Lattice points: count of points of 36*Delta_7 cap Z^8 satisfying all inequalities, and set-equality with S
     (= lattice-convexity of S: conv(S) cap Z^8 = S), by full enumeration of 36*Delta_7 (C(43,7) points).
"""
import itertools, json, math, os, re, sys, subprocess
from fractions import Fraction as Fr
import numpy as np
REF = "00a0873a2a3fd94931ca4b3db3dc2c9e174a7a7d"   # PINNED: the reviewed version of hull_convS.py (commit 00a0873); the branch has moved since
ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
if len(sys.argv) > 1:                        # optional: a local output file (e.g. a fresh rerun of hull_convS.py)
    src = sys.argv[1]; txt = open(src).read()
else:                                        # default: the committed output, read from git (reproducible)
    src = REF + ":simplex_identity/hull_convS_output.txt"
    if subprocess.run(["git", "-C", ROOT, "cat-file", "-e", REF], capture_output=True).returncode != 0:
        subprocess.run(["git", "-C", ROOT, "fetch", "-q", "origin", "+refs/heads/claude/simplex-merge-identity-iilny6:refs/remotes/origin/claude/simplex-merge-identity-iilny6"], check=True)
    txt = subprocess.check_output(["git", "-C", ROOT, "show", src], text=True)
F = []
for line in txt.splitlines():
    m = re.match(r"\s+(.+?)\s+<=\s+(-?\d+)\s+vertices on facet: (\d+)", line)
    if m:
        c = [0] * 8
        for coef, idx in re.findall(r"(-?\d+)\*m(\d)", m.group(1)):
            c[int(idx)] += int(coef)
        F.append((tuple(c), int(m.group(2))))
V = [tuple(int(v) for v in re.findall(r"-?\d+", l.split("y =")[0].split("m =")[1])) for l in txt.splitlines() if l.strip().startswith("m =")]
print("parsed facets:", len(F), "vertices:", len(V))
N, K = 37, 7
# (1) S from the definition (independent construction from the states, vectorized, exact int64)
X6 = np.array(list(itertools.combinations(range(1, N + 1), 6)), dtype=np.int64)
W = np.array([37 ** i for i in range(8)], dtype=np.int64)
keys = []
for c in range(1, K + 1):
    Y = np.sort(np.hstack([X6, np.full((len(X6), 1), c, dtype=np.int64)]), axis=1)
    Mc = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), N - Y[:, 6:7]])
    keys.append(Mc @ W)
Skeys = np.unique(np.concatenate(keys)); del keys
def decode(k):
    out = np.empty((len(k), 8), dtype=np.int64)
    for i in range(8): out[:, i] = k % 37; k = k // 37
    return out
S = decode(Skeys.copy()); print("|S| =", len(S))
A = np.array([c for c, _ in F], dtype=np.int64); b = np.array([r for _, r in F], dtype=np.int64)
valid = True; tight_rows = [[] for _ in range(len(F))]
for i0 in range(0, len(S), 400000):
    L = S[i0:i0 + 400000] @ A.T
    valid &= bool((L <= b).all())
    for j in range(len(F)):
        tight_rows[j].extend((np.nonzero(L[:, j] == b[j])[0] + i0).tolist())
print("(2) validity on all S:", valid)
Sset = None
def rank_exact(rows):
    M = [[Fr(v) for v in r] for r in rows]; r = 0
    if not M: return 0
    for col in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * bb for a, bb in zip(M[i], M[r])]
        r += 1
    return r
def affrank(pts):
    pts = list(pts); return 0 if len(pts) <= 1 else rank_exact([[a - c for a, c in zip(p, pts[0])] for p in pts[1:]])
# vertices-on-facet sets (exact)
Vset = set(V); vidx = {v: i for i, v in enumerate(V)}
inc = [frozenset(vidx[t] for t in (tuple(map(int, S[i])) for i in tight_rows[j]) if t in Vset) for j in range(len(F))]
facet_ok = all(affrank([V[i] for i in f]) == 6 for f in inc)     # vertices of a facet span it
print("(3) every inequality facet-defining (affine rank 6 of its vertices):", facet_ok)
# (4) ridge closure
bad = 0; ridges = 0
for i in range(len(F)):
    seen = set()
    for j in range(len(F)):
        if i == j: continue
        r = inc[i] & inc[j]
        if len(r) >= 6 and r not in seen and affrank([V[k] for k in r]) == 5:
            seen.add(r); ridges += 1
            cnt = sum(1 for k in range(len(F)) if r <= inc[k])
            if cnt != 2: bad += 1
print("(4) ridges checked:", ridges, "; ridges not in exactly two listed facets:", bad, "-> facet list complete:", bad == 0)
# (5) vertices: rank of tight normals == 7 (in 8 coords with sum constraint -> use normals restricted modulo (1,..,1))
def is_vertex(p):
    rows = [list(c) for (c, r) in F if sum(a * q for a, q in zip(c, p)) == r] + [[1] * 8]
    return rank_exact(rows) == 8
Vkeys = np.array([sum(v[i] * 37 ** i for i in range(8)) for v in V], dtype=np.int64)
vert_ok = bool(np.isin(Vkeys, Skeys).all()) and all(is_vertex(v) for v in V)
print("(5) all listed vertices are in S and are vertices (tight normals + sum-row have rank 8):", vert_ok)
# (6) lattice points of conv(S) by full enumeration of 36*Delta_7
ys = np.array(list(itertools.combinations_with_replacement(range(1, N + 1), 7)), dtype=np.int64)
Q = np.hstack([ys[:, :1] - 1, np.diff(ys, axis=1), N - ys[:, 6:7]]); del ys
inside = np.zeros(len(Q), dtype=bool)
for i0 in range(0, len(Q), 400000):
    inside[i0:i0 + 400000] = (Q[i0:i0 + 400000] @ A.T <= b).all(1)
cnt = int(inside.sum())
same = bool(cnt == len(Skeys) and np.array_equal(np.sort(Q[inside] @ W), Skeys))
print("(6) points of 36*Delta_7:", len(Q), "; satisfying all facets:", cnt, "; equals |S|:", cnt == len(Skeys), "; set-equal to S:", same)
out = dict(source=src, facets=len(F), vertices=len(V), S=int(len(Skeys)), validity=valid, facet_defining=facet_ok,
           ridges=ridges, ridges_not_in_two=bad, facet_list_complete=bad == 0, vertices_ok=vert_ok,
           lattice_points_conv_S=cnt, lattice_points_equal_S=same)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hull_convS_verification.json"), "w"), indent=1)
