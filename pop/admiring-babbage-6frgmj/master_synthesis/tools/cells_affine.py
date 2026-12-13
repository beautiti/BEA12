# -*- coding: utf-8 -*-
"""Layer II: the map u = (x, C) -> m restricted to each cell D_j is affine, m = A_j u + b_j ; singular values of A_j ;
L1 isometry inside a cell ; global behaviour across cells (L2 expansion ratio, non-affinity).
Inputs: none (pure mathematics) and R1/data/jspreadsheet.xlsx only for the S11 pair maximum.
Output: master_synthesis/outputs/cells_affine_output.txt
"""
import itertools, os, math, datetime, collections
import numpy as np, openpyxl
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L = []
def out(s): L.append(s); print(s, flush=True)
Dm = np.zeros((8, 7), dtype=np.int64)                     # m = Dm y + e, y in Z^7 sorted, m0 = y1 - 1, mk = yk+1 - yk, m7 = 37 - y7
for k in range(8):
    if k < 7: Dm[k, k] += 1
    if k > 0: Dm[k, k - 1] -= 1
e = np.zeros(8, dtype=np.int64); e[0] = -1; e[7] = 37
def Pj(j):                                                 # y = Pj u, u = (x1..x6, C): C inserted at position j
    P = np.zeros((7, 7), dtype=np.int64); order = list(range(j)) + [6] + list(range(j, 6))
    for r, c in enumerate(order): P[r, c] = 1
    return P
svals = {}
for j in range(7):
    Aj = Dm @ Pj(j); svals[j] = np.linalg.svd(Aj.astype(float), compute_uv=False)
    out(f"[A{j}] cell j={j}: A_j = Dm P_j (8x7 integer), b_j = {e.tolist()} ; singular values {np.round(svals[j], 6).tolist()}")
same = all(np.allclose(svals[0], svals[j]) for j in range(7))
k = np.arange(1, 8); exact = np.sort(2 * np.sin(k * np.pi / 16))[::-1]
out(f"[A7] singular values identical for all 7 cells: {same} ; they equal 2 sin(k pi / 16), k = 1..7: {np.allclose(np.sort(svals[0])[::-1], exact)} ; largest = 2 sin(7 pi/16) = {2 * math.sin(7 * math.pi / 16):.6f}")
# L1 isometry inside a cell, on all pairs of a cell sample is unnecessary: y = P_j u is a coordinate permutation, so ||y - y'||_1 = ||u - u'||_1 exactly.
out("[A8] inside a cell j, y = P_j u is a fixed coordinate permutation, hence ||y - y'||_1 = ||x - x'||_1 + |C - C'| exactly (L1 isometry on y; Theorem 7 equality case)")
# global: the map on D is not affine (different A_j on different cells; witness E8 in 3_space_identity.txt) ; L2 ratio on m
def todate(v):
    if isinstance(v, datetime.datetime): return v.date()
    d, mo, y = str(v).strip().split("/"); return datetime.date(int(y), int(mo), int(d))
recs = []
for i, r in enumerate(openpyxl.load_workbook(os.path.join(R, "R1/data/jspreadsheet.xlsx"), read_only=True).active.iter_rows(values_only=True)):
    if i == 0 or r[1] is None: continue
    recs.append((todate(r[1]), [int(v) for v in r[2:8]], int(r[8])))
recs.sort(key=lambda r: r[0]); O = [r for r in recs if r[0] >= datetime.date(2011, 3, 5)]
U = np.array([x + [C] for _, x, C in O], dtype=np.int64)
Y = np.sort(U, axis=1); M = Y @ Dm.T + e
jn = (U[:, :6] < U[:, 6:7]).sum(1)
best = (0, None); bestsame = 0; bestcross = 0
for i in range(len(U) - 1):
    du = np.sqrt(((U[i + 1:] - U[i]) ** 2).sum(1)); dm = np.sqrt(((M[i + 1:] - M[i]) ** 2).sum(1)); r = dm / du
    sm = jn[i + 1:] == jn[i]
    if r[sm].size: bestsame = max(bestsame, r[sm].max())
    if r[~sm].size: bestcross = max(bestcross, r[~sm].max())
out(f"[A9] S11, all 1,528,626 pairs: max ||m - m'||_2 / ||u - u'||_2 within the same cell = {bestsame:.6f} ; across different cells = {bestcross:.6f}")
out(f"[A10] in L2 the map is not non-expansive (ratios > 1 occur); in L1 on y it is non-expansive on all of D x D (Theorem 7) ; 'contraction / expansion' is therefore norm-dependent")
open(os.path.join(R, "master_synthesis/outputs/cells_affine_output.txt"), "w").write("\n".join(L) + "\n")
