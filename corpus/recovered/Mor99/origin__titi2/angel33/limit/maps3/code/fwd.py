"""fwd.py -- shared helpers for forward tests (maps3).
count_ball(k, S, p, r, lo=0): exact number of integer vectors m in Z^k with m_i >= lo, sum m = S and ||m - p||_1 <= r (DP).
Type II states (m^x, C): count_ball_II adds the C coordinate in [1, K]."""
from functools import lru_cache
from math import comb


def count_ball(S, p, r):
    import numpy as np
    r = int(min(r, 2 * S + 2))
    if r < 0:
        return 0
    k = len(p)
    dp = np.zeros((S + 1, r + 1), dtype=np.int64); dp[0, 0] = 1
    for i in range(k):
        nd = np.zeros_like(dp)
        for v in range(S + 1):
            dv = abs(v - int(p[i]))
            if dv > r:
                continue
            nd[v:, dv:] += dp[:S + 1 - v, :r + 1 - dv]
        dp = nd
    return int(dp[S].sum())


def count_ball_II(S, p, r, K):
    """p = (m^x (7), C)"""
    tot = 0
    for c in range(1, K + 1):
        rr = r - abs(c - p[-1])
        if rr >= 0:
            tot += count_ball(S, p[:-1], rr)
    return tot


def n_simplex(k, S):
    return comb(S + k - 1, k - 1)


def n_steps(k, S):
    """number of v in Z^k with sum v = 0 and sum|v|/2 <= S (all differences of two points of Delta(k,S)); closed form"""
    tot = 1
    for r in range(1, S + 1):
        for a in range(1, k):
            for b in range(1, k - a + 1):
                tot += comb(k, a) * comb(k - a, b) * comb(r - 1, a - 1) * comb(r - 1, b - 1)
    return tot
