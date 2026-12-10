"""dp_count.py - counting without enumeration (directive 8.1).

Replaces every `itertools.combinations` / `np.array(list(...))` materialization.
No space is ever listed: all counts are dynamic programming over the coordinate
positions, with state (last value, current run of consecutive integers, partial
sum). Cost is polynomial in N_A, k, maxrun and the sum bound - never C(N_A,k).

count_weighted(...) counts strictly ascending k-tuples x with
    x_j in A[j-1]                      per-coordinate allowed sets (M1, M2, E4, E5)
    longest run of consecutive <= R    (E6)
    lo <= sum(x) <= hi                 (E7)
weighting each tuple by the product of w[j](x_j) over the positions that carry a
weight. The weight is how the C coordinate is counted, so M3/M4/E2/E3 are folded
in exactly, with no product space built.
"""
from functools import lru_cache

__all__ = ['binom', 'count_weighted']


@lru_cache(maxsize=None)
def binom(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    r = 1
    for i in range(min(k, n - k)):
        r = r * (n - i) // (i + 1)
    return r


def count_weighted(N_A, A, k=6, maxrun=None, lo=None, hi=None, w=None):
    """A: list of k allowed-value sets. w: dict {position (1-based): callable(v)->int}.
    Returns the weighted count. Pure integer arithmetic, exact."""
    if maxrun is None:
        maxrun = k
    if lo is None:
        lo = 0
    if hi is None:
        hi = N_A * k
    w = w or {}
    # state: (last, run, partial_sum) -> weighted count
    cur = {(0, 0, 0): 1}
    for pos in range(1, k + 1):
        allowed = A[pos - 1]
        wf = w.get(pos)
        # the remaining k-pos coordinates are each > v, so a prune on the sum is exact
        nxt = {}
        for (last, run, ssum), cnt in cur.items():
            for v in range(last + 1, N_A + 1):
                if v not in allowed:
                    continue
                r2 = run + 1 if v == last + 1 else 1
                if r2 > maxrun:
                    continue
                s2 = ssum + v
                # smallest possible completion: v+1, v+2, ... for the rest
                rest = k - pos
                lowest = s2 + sum(range(v + 1, v + 1 + rest))
                if lowest > hi:
                    break
                c2 = cnt * wf(v) if wf else cnt
                if c2 == 0:
                    continue
                key = (v, r2, s2)
                nxt[key] = nxt.get(key, 0) + c2
        cur = nxt
    return sum(c for (last, run, ssum), c in cur.items() if lo <= ssum <= hi)
