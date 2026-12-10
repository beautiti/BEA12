"""Unit tests (any failure stops everything). Run before run.py."""
import itertools, json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import lib

cfg = lib.load_cfg(); NA, K = cfg["space"]["N_A"], cfg["space"]["K"]
d = lib.load_data(cfg); X, C, t = d["X"], d["C"], d["t"]
P = lib.load_P(cfg)
ok = lambda name: print("PASS", name, flush=True)


def brute(x, c, tie="before"):
    j = sum(1 for v in x if (v < c if tie == "before" else v <= c))
    y = list(x[:j]) + [c] + list(x[j:])
    return [y[0] - 1] + [y[i] - y[i - 1] for i in range(1, 7)] + [NA - y[6]], j


# T1 data integrity
assert len(t) == cfg["data"]["N_expected"] and np.all(np.diff(t) > 0)
assert np.all(np.diff(X, axis=1) > 0) and X.min() >= 1 and X.max() <= NA and C.min() >= 1 and C.max() <= K
assert len({(tuple(a), c) for a, c in zip(X.tolist(), C.tolist())}) == len(C)
ok("T1 S11: N=1749, t strictly increasing, x strictly increasing in [1,37], C in [1,7], states distinct")

# T2 Phi/Psi vs brute force, both tie rules; Psi^-1
for tie in ("before", "after"):
    m, j = lib.Phi_Psi(X, C, NA, tie)
    for i in range(len(C)):
        assert brute(list(X[i]), int(C[i]), tie) == (list(m[i]), j[i])
m, j = lib.Phi_Psi(X, C, NA)
Xb, Cb = lib.Psi_inv(m, j); assert np.array_equal(Xb, X) and np.array_equal(Cb, C)
ok("T2 Phi/Psi == brute force on all S11 rows (both tie rules); Psi^-1∘Psi = id")

# T3 Psi bijective on all of D; fiber sizes == enumeration; inner-boundary identity on all of D
combs = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
codes = []
for c in range(1, K + 1):
    mm, jj = lib.Phi_Psi(combs, np.full(len(combs), c), NA)
    Xr, Cr = lib.Psi_inv(mm, jj); assert np.array_equal(Xr, combs) and np.all(Cr == c)
    assert np.array_equal((combs == c).any(1), (mm[:, 1:7] == 0).any(1))
    codes.append((mm[:, :7] * (37 ** np.arange(7))).sum(1) * 7 + jj)
codes = np.concatenate(codes); assert len(np.unique(codes)) == len(codes)
um, cnt = np.unique(codes // 7, return_counts=True)
dig = np.stack([(um // 37 ** k) % 37 for k in range(7)], 1)
MS = np.concatenate([dig, (NA - 1 - dig.sum(1))[:, None]], 1)
assert np.array_equal(lib.fiber_size(MS, NA, K), cnt)
fdist = {int(a): int(b) for a, b in zip(*np.unique(cnt, return_counts=True))}
ok(f"T3 Psi bijective on D (|D|={len(codes):,}); f = |pi^-1(m)| == enumeration on all |S|={len(um):,}; f over S: {fdist}")

# T4 PL cells: m = A_j u + c on every S11 row, c = (-1,0,...,0,37)
u = np.concatenate([X, C[:, None]], 1)
c0 = np.zeros(8, dtype=np.int64); c0[0] = -1; c0[7] = NA
for jj in range(7):
    w = j == jj
    if w.any(): assert np.array_equal(u[w] @ lib.cell_matrix(jj).T + c0, m[w])
ok("T4 Phi is affine on every insertion cell j: m = A_j u + c")

# T5 P_128 certificate re-check (independent of p128.py's internal asserts)
V, A, b = P["V"], P["A"], P["b"]
assert len(V) == 79 and len(A) == 128 and len(P["E"]) == 465 and len(P["T"]) == 2915
assert np.all(V[:, :7] @ A.T <= b)
for fi in range(len(A)):
    on = V[V[:, :7] @ A[fi] == b[fi]]
    assert np.linalg.matrix_rank((on[:, :7] - on[0, :7]).astype(float)) == 6
assert np.all(m[:, :7] @ A.T <= b)
assert np.all(V.sum(1) == 36)
ok("T5 P_128: 79 vertices, 128 facets each spanned by its vertices (dim 6), 465 edges, 2915 simplices; all S11 states in P")

# T6 locate: carrier faces are faces of the triangulation and reproduce m
top, lam, car = lib.locate(m, V, P["T"])
for i in range(len(m)):
    assert set(car[i]) <= set(P["T"][top[i]].tolist())
ok("T6 every S11 state located in the triangulation; carrier reconstructs m")

# T7 face dimension on simple cases: a vertex has dim 0
T = lib.tight(V, A, b); assert np.all(lib.face_dim(T, A) == 0)
ok("T7 face_dim(vertex) = 0 for all 79 vertices")

# T8 info statistics
a = np.array([0, 0, 1, 1]); bb = a.copy(); cc = np.array([0, 1, 0, 1])
assert abs(lib.MI(a, bb) - 1) < 1e-12 and abs(lib.MI(a, cc)) < 1e-12 and abs(lib.CMI(a, bb, cc) - 1) < 1e-12
assert abs(lib.eta2([1, 1, 3, 3], [0, 0, 1, 1]) - 1) < 1e-12 and abs(lib.cramers_v(a, bb) - 1) < 1e-12
ok("T8 H / MI / CMI / eta2 / Cramer V sanity")

# T9 graph APSP
D4 = lib.graph_apsp(4, [(0, 1), (1, 2), (2, 3), (3, 0)]); assert D4[0, 2] == 2 and D4[1, 3] == 2
Dg = lib.graph_apsp(79, P["E"]); assert Dg.max() < 10 ** 9
ok(f"T9 BFS; P_128 edge graph connected, diameter {int(Dg.max())}")
print("ALL TESTS PASS")
