#!/usr/bin/env python3
"""Facts about Q = 36*Delta_7 computed ONLY in its own coordinates m = (m0..m7), m >= 0, sum m = 36.
No x, no C, no 31*Delta_6 is used. S is taken by its intrinsic description inside Q (as in hull_convS.py lines 16-17):
   S = { m in Q cap Z^8 : m0 <= 6 ; at most one of m1..m6 is 0 ; if m_t = 0 (1<=t<=6) then m0+...+m_{t-1} <= 6 }.
Exact integer arithmetic, full enumeration of Q cap Z^8."""
import itertools, json, os
from math import comb, factorial
import numpy as np
from fractions import Fraction as Fr
T = 36
ys = np.array(list(itertools.combinations_with_replacement(range(T + 1), 7)), dtype=np.int64)   # cut points 0..36
M = np.hstack([ys[:, :1], np.diff(ys, axis=1), T - ys[:, 6:7]]); del ys                         # weak compositions of 36 into 8
out = {}
out["lattice_points"] = int(len(M)); out["formula_C(43,7)"] = comb(43, 7)
assert (M >= 0).all() and (M.sum(1) == T).all()
supp = (M > 0).sum(1)                                     # a point lies in the relative interior of the face of dimension supp-1
out["points_by_face_dimension"] = {int(k - 1): int(v) for k, v in zip(*np.unique(supp, return_counts=True))}
out["interior_points(all m_i>=1)"] = int((supp == 8).sum()); out["formula_C(35,7)"] = comb(35, 7)
out["f_vector(dim0..7)"] = [comb(8, k + 1) for k in range(8)]
V = [tuple(T if i == j else 0 for i in range(8)) for j in range(8)]
# affine rank of the 8 vertices (exact)
D = [[Fr(a - b) for a, b in zip(v, V[0])] for v in V[1:]]
r = 0
for c in range(8):
    p = next((i for i in range(r, len(D)) if D[i][c] != 0), None)
    if p is None: continue
    D[r], D[p] = D[p], D[r]
    for i in range(r + 1, len(D)):
        f = D[i][c] / D[r][c]; D[i] = [a - f * b for a, b in zip(D[i], D[r])]
    r += 1
out["affine_rank_of_vertices"] = r
out["normalized_volume_7!vol"] = T ** 7
Z = M[:, 1:7] == 0; pref = np.cumsum(M[:, :6], axis=1)
inS = (M[:, 0] <= 6) & (Z.sum(1) <= 1) & ~(Z & (pref > 6)).any(1)
out["S_size"] = int(inS.sum())
out["S_share_of_Q"] = round(float(inS.mean()), 6)
out["vertices_of_Q_in_S"] = int(sum(inS[np.all(M == np.array(v), axis=1)].any() for v in V))
out["S_points_by_face_dimension_of_Q"] = {int(k - 1): int(v) for k, v in zip(*np.unique(supp[inS], return_counts=True))}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "facts_36D7_intrinsic.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
