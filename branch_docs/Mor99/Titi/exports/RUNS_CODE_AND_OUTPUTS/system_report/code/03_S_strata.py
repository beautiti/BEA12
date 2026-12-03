# 03_S_strata.py - stratification of all 10,898,616 points of S by the face lattice of P_128: for every m in S the set T(m) of
# tight facets, |T(m)|, the dimension of the minimal face (7 - rank of the tight normals, exact integer rank per distinct
# pattern), the number of S-points on every facet, the number of faces carrying S-points in their relative interior, and the
# cross-tabulation with the strata S_dup / S_r. Integer arithmetic only. Output: system_report/out/03_S_strata.json
import itertools, json, collections, numpy as np
P = json.load(open("investigation8_v4/out/03_P128.json")); F = np.array(P["facets"], dtype=np.int64); A, b = F[:, :7], F[:, 7]
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64)
keys = []
for c in range(1, 8):
    Y = np.sort(np.c_[X, np.full(len(X), c)], axis=1); m = np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), 37 - Y[:, 6]]
    keys.append((m[:, :7] * (37 ** np.arange(7))).sum(1))
uk = np.unique(np.concatenate(keys)); del keys
M7 = np.stack([(uk // 37 ** i) % 37 for i in range(7)], axis=1).astype(np.int64); NS = len(M7)
Yv = 1 + np.cumsum(M7, axis=1); dup = (M7[:, 1:7] == 0).any(1); r = (Yv <= 7).sum(1)
stratum = np.where(dup, 0, r)                                   # 0 = S_dup, r = S_r
nT = np.zeros(NS, np.int16); perfacet = np.zeros(len(F), np.int64); packed = np.zeros((NS, 16), np.uint8); viol = 0
for s in range(0, NS, 1_000_000):
    V = M7[s:s + 1_000_000] @ A.T; viol = max(viol, int((V - b).max())); Tt = V == b
    nT[s:s + 1_000_000] = Tt.sum(1); perfacet += Tt.sum(0); packed[s:s + 1_000_000] = np.packbits(Tt, axis=1)
assert viol <= 0
pv = np.ascontiguousarray(packed).view(np.dtype((np.void, 16))).ravel()
upat, pinv, pcnt = np.unique(pv, return_inverse=True, return_counts=True)
def irank(R):
    R = [list(map(int, x)) for x in R]
    if not R: return 0
    rk, pvt, nc = 0, 1, len(R[0])
    for c_ in range(nc):
        p = next((i for i in range(rk, len(R)) if R[i][c_] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(rk + 1, len(R)): R[i] = [(R[rk][c_] * R[i][j] - R[i][c_] * R[rk][j]) // pvt for j in range(nc)]
        pvt = R[rk][c_]; rk += 1
    return rk
pat_bool = np.unpackbits(np.frombuffer(upat.tobytes(), np.uint8).reshape(-1, 16), axis=1)[:, :len(F)].astype(bool)
pdim = np.array([7 - irank(A[pb]) for pb in pat_bool])
dim = pdim[pinv]
faces_by_dim = collections.Counter(pdim.tolist())
cross = collections.Counter(zip(dim.tolist(), stratum.tolist()))
out = dict(
    N_S=int(NS), max_violation=viol,
    nT_distribution_over_S=dict(sorted((int(k), int(v)) for k, v in zip(*np.unique(nT, return_counts=True)))),
    min_face_dim_distribution_over_S=dict(sorted((int(k), int(v)) for k, v in zip(*np.unique(dim, return_counts=True)))),
    interior_points=int((nT == 0).sum()), interior_equals_ehrhart_h7=int((nT == 0).sum()) == 4688720,
    vertices_found=int((dim == 0).sum()),
    S_points_per_facet=perfacet.tolist(), S_points_per_facet_sum=int(perfacet.sum()), sum_nT=int(nT.astype(np.int64).sum()),
    double_counting_points_facets=int(perfacet.sum()) == int(nT.astype(np.int64).sum()),
    distinct_tight_patterns=int(len(upat)), faces_with_S_points_in_relative_interior_by_dim=dict(sorted((int(k), int(v)) for k, v in faces_by_dim.items())),
    dim_by_stratum={"dim=%d,stratum=%s" % (d, "dup" if s_ == 0 else "r=%d" % s_): int(c) for (d, s_), c in sorted(cross.items())},
)
json.dump(out, open("system_report/out/03_S_strata.json", "w"), indent=1)
print("03 done", out["min_face_dim_distribution_over_S"], out["interior_equals_ehrhart_h7"], out["distinct_tight_patterns"], out["faces_with_S_points_in_relative_interior_by_dim"])
