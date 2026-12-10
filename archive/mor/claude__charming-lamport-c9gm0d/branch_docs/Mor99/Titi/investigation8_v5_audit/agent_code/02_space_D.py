"""02: full enumeration of D = X x [7] (N_A=37, K=7): Psi bijective, Psi^{-1}∘Psi = id, [C in x] <=> some interior m_k = 0,
|S| = |Phi(D)|, fiber sizes f over S. Output: 02_space_D.json"""
import itertools, json, os
import numpy as np
OUT = os.environ["OUT"]; NA, K = 37, 7
combs = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
codes = []
for c in range(1, K + 1):
    Cc = np.full(len(combs), c)
    j = (combs < c).sum(1); Y = np.sort(np.c_[combs, Cc], axis=1)
    m = np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), NA - Y[:, 6]]
    Yb = 1 + np.cumsum(m[:, :7], axis=1)
    assert np.all(Yb[np.arange(len(j)), j] == c)
    keep = np.ones_like(Yb, bool); keep[np.arange(len(j)), j] = False
    assert np.array_equal(Yb[keep].reshape(-1, 6), combs)
    assert np.array_equal((combs == c).any(1), (m[:, 1:7] == 0).any(1))
    codes.append((m[:, :7] * (37 ** np.arange(7))).sum(1) * 7 + j)
codes = np.concatenate(codes)
assert len(np.unique(codes)) == len(codes)
_, fcnt = np.unique(codes // 7, return_counts=True)
fd = {int(a): int(b) for a, b in zip(*np.unique(fcnt, return_counts=True))}
json.dump({"N_D": int(len(codes)), "Psi_injective": True, "Psi_inverse_identity": True,
           "inner_iff_interior_zero_on_all_D": True, "N_S": int(len(fcnt)), "fiber_size_distribution_over_S": fd,
           "f_max": int(fcnt.max())}, open(os.path.join(OUT, "02_space_D.json"), "w"), indent=1)
print("02 done")
