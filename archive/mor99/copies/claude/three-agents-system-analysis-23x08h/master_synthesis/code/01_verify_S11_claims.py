# 01_verify_S11_claims.py - exact verification, on S11 only (N = 1,749), of every number quoted in the owner's master-synthesis instruction
# (checklist items F.9, I.2, M.1-M.5, O.3, O.4, A.0). Inputs: investigation8_v4/out/01_states.csv, 03_P128.json, 05_state_geometry.json
# (byte-identical across v4 / v5 / rerun, sha 6cdd4f11...). Integer / Fraction arithmetic; floats only for reported cosines and L2 ratios.
import csv, json, os, math, collections, itertools
from fractions import Fraction as Fr
import numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "investigation8_v4", "out")
rows = list(csv.DictReader(open(os.path.join(R, "01_states.csv")))); N = len(rows)
X = np.array([[int(r["x%d" % i]) for i in range(1, 7)] for r in rows]); C = np.array([int(r["C"]) for r in rows])
M = np.array([[int(r["m%d" % i]) for i in range(8)] for r in rows]); J = np.array([int(r["j"]) for r in rows])
F = np.array([int(r["f"]) for r in rows]); INN = np.array([int(r["inner"]) for r in rows]); t = np.array([int(r["t"]) for r in rows])
G = json.load(open(os.path.join(R, "05_state_geometry.json"))); P = json.load(open(os.path.join(R, "03_P128.json")))
Y = np.sort(np.hstack([X, C[:, None]]), axis=1)
out = {}
out["N"] = N; out["distinct_states"] = len({tuple(r) for r in M.tolist()})
# Psi^-1 and fibres
def fibre(m):
    y = [1 + sum(m[:k]) for k in range(1, 8)]; res = []
    for c in range(1, 8):
        if c in y:
            r = list(y); r.remove(c)
            if all(a < b for a, b in zip(r, r[1:])): res.append((tuple(r), c, y.index(c)))
    return res
FIB = [fibre(list(M[n])) for n in range(N)]
out["fibre_size_matches_f"] = all(len(FIB[n]) == F[n] for n in range(N))
out["Psi_inverse_recovers_record"] = sum(1 for n in range(N) if [(x, c) for x, c, j in FIB[n] if j == J[n]] == [(tuple(X[n]), int(C[n]))])
rec = {(tuple(X[n]), int(C[n])): n for n in range(N)}
alt = [(n, rec[(x, c)]) for n in range(N) for x, c, j in FIB[n] if (x, c) != (tuple(X[n]), int(C[n])) and (x, c) in rec]
out["alternate_fibre_member_equal_to_another_record"] = alt          # full (x, C) equality
rx = {tuple(X[n]): n for n in range(N)}
out["alternate_fibre_member_with_x_of_another_record"] = [(n, rx[x], list(x), c) for n in range(N) for x, c, j in FIB[n] if (x, c) != (tuple(X[n]), int(C[n])) and x in rx and rx[x] != n]
out["records_sharing_x"] = len(X) - len(rx)
out["fibre_distribution"] = dict(sorted(collections.Counter(F.tolist()).items()))
out["C_in_x"] = int(INN.sum()); out["f_eq_1_when_C_in_x"] = bool((F[INN == 1] == 1).all()); out["f_ge_j_plus_1_when_C_not_in_x"] = bool((F[INN == 0] >= J[INN == 0] + 1).all())
# geometry
out["dim_minface_distribution"] = dict(sorted(collections.Counter(g["d"] for g in G).items()))
hit = collections.Counter(f for g in G for f in g["T"]); out["facets_hit_by_S11"] = len(hit)
out["distinct_minimal_faces"] = len({tuple(g["face"]) for g in G})
out["interior_states"] = sum(1 for g in G if g["nT"] == 0); out["S_dup_states_all_on_boundary"] = all(G[n]["nT"] >= 1 for n in range(N) if INN[n])
# steps
V = np.diff(M, axis=0); out["steps"] = len(V); out["all_steps_in_A7"] = bool((V.sum(1) == 0).all())
dM = np.abs(V).sum(1) // 2; out["d_M_steps_range"] = [int(dM.min()), int(dM.max())]
out["sum_of_steps"] = V.sum(0).tolist(); out["sum_of_steps_equals_m_last_minus_m_0"] = V.sum(0).tolist() == (M[-1] - M[0]).tolist()
out["sum_of_steps_is_zero"] = bool((V.sum(0) == 0).all())
# all pairs: L2 (non-expansion), d_M max, rho_L2 max
U = np.hstack([X, C[:, None]])
i, k = np.triu_indices(N, 1); out["pairs"] = len(i)
dy = np.abs(Y[i] - Y[k]).sum(1); du = np.abs(X[i] - X[k]).sum(1) + np.abs(C[i] - C[k])
out["L1_nonexpansion_all_pairs"] = bool((dy <= du).all()); out["L1_violations_all_pairs"] = int((dy > du).sum())
out["d_M_all_pairs_max"] = int((np.abs(M[i] - M[k]).sum(1) // 2).max())
# L3 on steps and on pairs
same = J[:-1] == J[1:]; dys = np.abs(np.diff(Y, axis=0)).sum(1); dus = np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(C))
out["steps_with_j_n_eq_j_n1"] = int(same.sum()); out["L3_equality_on_those_steps"] = int((dys[same] == dus[same]).sum())
samep = J[i] == J[k]; out["pairs_same_j"] = int(samep.sum()); out["L3_equality_pairs_same_j"] = int((dy[samep] == du[samep]).sum())
r2 = np.sqrt(((Y[1:] - Y[:-1]) ** 2).sum(1)) / np.sqrt(((U[1:] - U[:-1]) ** 2).sum(1)); out["rho_L2_steps_max"] = float(r2.max())
dm = np.diff(M, axis=0); du2 = np.diff(U, axis=0)
r2m = np.sqrt((dm ** 2).sum(1)) / np.sqrt((du2 ** 2).sum(1)); out["rho_L2_m_over_u_steps_max"] = float(r2m.max())
# lag-1 cosine
cs = (V[:-1] * V[1:]).sum(1) / np.sqrt((V[:-1] ** 2).sum(1) * (V[1:] ** 2).sum(1)); out["mean_cos_lag1"] = float(cs.mean())
# face transition graph
FA = [tuple(g["face"]) for g in G]; out["face_graph_nodes"] = len(set(FA)); out["face_graph_edges_distinct"] = len(set(zip(FA[:-1], FA[1:])))
out["face_graph_source_nodes"] = len(set(FA[:-1]))
# time identity
h = np.diff(t); phi = t % 7; out["h_identity_mod7"] = bool((((phi[1:] - phi[:-1]) % 7 + 7 * (h // 7)) == h).all())
out["h_values"] = dict(sorted(collections.Counter(h.tolist()).items()))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "01_verify_S11_claims.json"), "w"), indent=1, default=int)
print(json.dumps(out, indent=1, default=int))
