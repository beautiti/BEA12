# 04_cones.py - lattice cones of the step vectors v_n = m_{n+1} - m_n (in V_0; first 7 coordinates determine v) on the time-induced
# transition parts only (owner's decisions of 2026-11-21): the 4 main classes, floor(h/7) >= 1 isolated, the other floor(h/7) = 0 transitions.
# Threshold: M >= 8 vectors spanning V_0 (dim 7). A cone constraint v_n in K is universal over the class, hence hereditary: if K is proper on
# the class it is proper on every sub-segment; the converse direction (K = V_0 on the whole) is still checked on the valid sub-segments.
# The 22-class cones are kept only as description (out/04_cones_22classes_descriptive.json). Output: out/04_cones.json
from common import *
def Vs(idx): return [V[n, :7].tolist() for n in idx]
res = []
for p in PARTS:
    idx = [n for n in range(N - 1) if PART[n] == p]; X = Vs(idx); rk = irank(X); meets = len(X) >= TH_VECTORS and rk == 7
    proper = cone_proper(X) if X else None
    H = None
    if proper:
        mat = cdd.gmp.matrix_from_array([[0] + v for v in X], rep_type=cdd.RepType.GENERATOR)
        H = [[str(x) for x in row] for row in cdd.gmp.copy_inequalities(cdd.gmp.polyhedron_from_matrix(mat)).array]
    segs = []
    for k, i, seg in segments(N - 1):
        S_ = set(seg); Y = Vs([n for n in idx if n in S_])
        if len(Y) >= TH_VECTORS and irank(Y) == 7: segs.append(dict(k=k, i=i, n=len(Y), proper=cone_proper(Y)))
    res.append(dict(part=p, n=len(X), rank=rk, meets_threshold=meets, proper=proper, H_rep=H, segments=segs,
                    consistent=bool(segs) and all(s["proper"] == proper for s in segs)))
    print(p, len(X), rk, meets, proper, [s["proper"] for s in segs])
dump("04_cones.json", dict(parts=res, entering_decision=[r["part"] for r in res if r["meets_threshold"] and r["proper"] and r["consistent"]]))
