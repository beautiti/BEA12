"""Space-level facts on D only (all 2,324,784 simplex points x 7). No observed data is read.
Usage: python3 -I space_level_facts.py"""
import itertools, numpy as np
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64)
def slack(A): return np.column_stack([A[:, 0] - 1] + [A[:, k+1] - A[:, k] - 1 for k in range(5)] + [37 - A[:, 5]])
S = slack(X); M = 38 - X[:, ::-1]; SM = slack(M); rank = lambda A: (A - np.arange(1, 7)).sum(1)
key = set(map(tuple, X))
print("points:", len(X), "| D:", 7 * len(X))
print("[closure] mu maps the simplex into itself:", set(map(tuple, M)) <= key)
agl = all(set(tuple(sorted(((a * (v % 37) + b) % 37) or 37 for v in x)) for x in X[:20000]) <= key for a, b in [(2, 5), (6, 0), (1, 1)])
print("[closure] AGL(1,37) elements (2x+5, 6x, x+1 mod 37) keep 6-subsets inside the simplex (first 20000 points):", agl)
print("[closure] plain shift v -> v+1 (no mod) leaves the simplex for some points:", int((X[:, 5] == 37).sum()), "points")
print("[identity] sum s = 31 on all points:", bool((S.sum(1) == 31).all()))
q2 = (S ** 2).sum(1)
print("[conservation under S7] sum s_i^2 is NOT constant on D: values", int(q2.min()), "to", int(q2.max()), "| unchanged by every coordinate permutation (theorem)")
print("[conservation under mu] multiset of s unchanged on all points:", bool((np.sort(S, 1) == np.sort(SM, 1)).all()))
print("[conservation under mu] |rank - 93| unchanged on all points:", bool((np.abs(rank(X) - 93) == np.abs(rank(M) - 93)).all()),
      "| rank itself changes:", bool((rank(X) != rank(M)).any()))
