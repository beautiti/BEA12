"""Facts needed to apply finite-dynamical-system criteria to D (no data used, pure enumeration).
(1) sizes of candidate ambient spaces F_q^n; (2) the map x -> coefficients of prod_{v in x}(z - v) over F_37
    (labels 1..37 -> F_37 with 37 -> 0) is injective on all 6-subsets: an order-free embedding Delta -> F_37^6;
(3) incidence embedding Delta -> F_2^37 (weight-6 vectors).
Usage: python3 -I facts_fds_embedding.py"""
import itertools, numpy as np
from math import comb
P = 37
N = comb(37, 6)
print(f"|Delta| = {N}; |D| = {7*N}")
print(f"|F_2^37| = {2**37}; share of weight-6 vectors = {N/2**37:.3e}")
print(f"|F_37^6| = {P**6}; |F_37^6 x F_7| = {P**6*7}; share occupied by D = {7*N/(P**6*7):.5f}")
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64) % P   # 37 -> 0
C = np.ones((len(X), 1), dtype=np.int64)                                          # coefficients of prod (z - v)
for k in range(6):
    v = X[:, k:k+1]
    C = np.concatenate([C, np.zeros((len(X), 1), dtype=np.int64)], axis=1)
    C[:, 1:] = (C[:, 1:] - v * C[:, :-1]) % P
key = (C[:, 1:] * (P ** np.arange(6))).sum(1)
print(f"elementary-symmetric embedding: distinct images = {len(np.unique(key))} of {len(X)} -> injective = {len(np.unique(key)) == len(X)}")
