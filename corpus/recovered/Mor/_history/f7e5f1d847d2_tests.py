"""Unit tests + full enumeration of D (all 16,273,488 states) for Phi / Psi / pi.
Writes outputs/space_enumeration.json. Any failure raises (stops the run)."""
import json, itertools, os
import numpy as np
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import lib

cfg = lib.load_cfg()
NA, K = cfg["space"]["N_A"], cfg["space"]["K"]
os.makedirs("outputs", exist_ok=True)


def brute_phi_psi(x, c):
    j = sum(1 for v in x if v < c)
    y = list(x[:j]) + [c] + list(x[j:])
    m = [y[0] - 1] + [y[i] - y[i - 1] for i in range(1, 7)] + [NA - y[6]]
    return m, j


# 1. vectorised Phi/Psi == brute force on a structured sample
X, C, t, ids, dates = lib.load_data(cfg)
m, j = lib.Phi_Psi(X, C, NA)
for i in range(len(C)):
    mb, jb = brute_phi_psi(list(X[i]), int(C[i]))
    assert list(m[i]) == mb and j[i] == jb, i
assert np.all(m.sum(1) == cfg["space"]["lattice_sum"]) and np.all(m >= 0)
print("T1 Phi/Psi vectorised == brute force on all S11 rows: PASS")

# 2. inner-boundary identity on data: C in x  <=>  exists k in 1..6 with m_k == 0
inx = (X == C[:, None]).any(1)
assert np.array_equal(inx, (m[:, 1:7] == 0).any(1))
print("T2 C in x <=> some interior m_k = 0 (S11 rows): PASS")

# 3. Full enumeration of D: Psi injective, Psi^{-1} o Psi = id, |S|, fiber distribution
combs = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
allm = []; allf_check = 0; nD = 0
seen_psi = set()
for c in range(1, K + 1):
    Cc = np.full(len(combs), c, dtype=np.int64)
    mm, jj = lib.Phi_Psi(combs, Cc, NA)
    Xb, Cb = lib.Psi_inv(mm, jj)
    assert np.array_equal(Xb, combs) and np.all(Cb == c)
    assert np.all(mm.sum(1) == NA - 1) and np.all(mm >= 0)
    # identity checked on all of D
    assert np.array_equal((combs == c).any(1), (mm[:, 1:7] == 0).any(1))
    code = (mm[:, :7] * (37 ** np.arange(7))).sum(1) * 7 + jj      # m determined by m_0..m_6
    allm.append(code)
    nD += len(combs)
codes = np.concatenate(allm)
assert len(np.unique(codes)) == nD
print(f"T3 Psi injective on all of D (|D| = {nD:,}), Psi^-1 o Psi = id: PASS")
mcodes = codes // 7
uniq_m, fcount = np.unique(mcodes, return_counts=True)
# fiber via lib.fiber_size must equal the enumeration count
digits = np.stack([(uniq_m // 37 ** k) % 37 for k in range(7)], 1)
M_S = np.concatenate([digits, (NA - 1 - digits.sum(1))[:, None]], 1)
f_lib = lib.fiber_size(M_S, NA, K)
assert np.array_equal(f_lib, fcount)
fd = {int(k): int(v) for k, v in zip(*np.unique(fcount, return_counts=True))}
print(f"T4 |S| = |Phi(D)| = {len(uniq_m):,}; fiber_size == enumeration count on all of S: PASS; "
      f"distribution of f over S: {fd}")
assert sum(k * v for k, v in fd.items()) == nD

# 5. face dimension on Q = 36 Delta_7 equals 7 - |F|
A, b = lib.Q_H()
T, dim = lib.face_dim(m, A, b)
assert np.array_equal(dim, 7 - T.sum(1))
print("T5 face_dim on Q == 7 - |F(m)|: PASS")

# 6. information-statistics sanity
a = np.array([0, 0, 1, 1]); bb = np.array([0, 0, 1, 1]); cc = np.array([0, 1, 0, 1])
assert abs(lib.MI(a, bb) - 1) < 1e-12 and abs(lib.MI(a, cc)) < 1e-12
assert abs(lib.CMI(a, bb, cc) - 1) < 1e-12 and abs(lib.eta2([1, 1, 3, 3], [0, 0, 1, 1]) - 1) < 1e-12
print("T6 H / MI / CMI / eta2 sanity: PASS")

# 7. graph APSP on a 4-cycle
D4 = lib.graph_apsp(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
assert D4[0, 2] == 2 and D4[0, 3] == 1
print("T7 BFS all-pairs on C4: PASS")

json.dump({"N_D": nD, "N_S": int(len(uniq_m)), "fiber_distribution_over_S": fd,
           "f_max_theoretical": int(fcount.max())},
          open("outputs/space_enumeration.json", "w"), indent=1)
print("ALL TESTS PASS")
