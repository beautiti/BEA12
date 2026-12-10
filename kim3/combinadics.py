"""L0 / spec §2: colex combinadics and mixed-radix coding.

Objects (spec D-L0.1 … D-L0.4):
  𝒳(N,k) = { x ∈ ℤ^k : 1 ≤ x_1 < … < x_k ≤ N }            (k-chains)
  rank_colex : 𝒳(N,k) → {0, …, C(N,k)−1},  rank(x) = Σ_i C(x_i − 1, i)
  unrank_colex : inverse, greedy in the binomial number system, O(k) table lookups
                 per coordinate after a memoized binomial table (binary search per digit).
  z : 𝒳(N,k) × [K] → {0, …, K·C(N,k) − 1},  z(x, C) = K·rank(x) + C − 1   (mixed radix)

No table of combinations is ever built.  Only the binomial table C(n, i), n ≤ N, i ≤ k.
"""
from __future__ import annotations

from bisect import bisect_right
from functools import lru_cache
from typing import Sequence, Tuple


class BinomialTable:
    """Memoized Pascal table C(n, i) for 0 ≤ n ≤ nmax, 0 ≤ i ≤ kmax (exact Python ints)."""

    def __init__(self, nmax: int, kmax: int):
        if nmax < 0 or kmax < 0:
            raise ValueError("nmax, kmax must be ≥ 0")
        self.nmax, self.kmax = nmax, kmax
        t = [[0] * (kmax + 1) for _ in range(nmax + 1)]
        for n in range(nmax + 1):
            t[n][0] = 1
            for i in range(1, min(n, kmax) + 1):
                t[n][i] = t[n - 1][i - 1] + (t[n - 1][i] if i <= n - 1 else 0)
        self._t = t
        # column i as a sorted list over n — used for greedy search in unrank
        self._col = [[t[n][i] for n in range(nmax + 1)] for i in range(kmax + 1)]

    def __call__(self, n: int, i: int) -> int:
        if i < 0 or n < 0 or i > n:
            return 0
        return self._t[n][i]

    def column(self, i: int):
        return self._col[i]


@lru_cache(maxsize=None)
def table(nmax: int, kmax: int) -> BinomialTable:
    return BinomialTable(nmax, kmax)


def rank_colex(x: Sequence[int], N: int) -> int:
    """rank(x) = Σ_{i=1..k} C(x_i − 1, i).  Raises on x ∉ 𝒳(N,k) (domain is checked, never assumed)."""
    k = len(x)
    if k == 0:
        return 0
    if not (1 <= x[0] and all(x[i] < x[i + 1] for i in range(k - 1)) and x[-1] <= N):
        raise ValueError(f"{tuple(x)} is not a strictly increasing chain in [1,{N}]")
    B = table(N, k)
    return sum(B(x[i] - 1, i + 1) for i in range(k))


def unrank_colex(r: int, N: int, k: int) -> Tuple[int, ...]:
    """Inverse of rank_colex.  Greedy: for i = k..1 pick the largest c with C(c, i) ≤ r."""
    B = table(N, k)
    if not (0 <= r < B(N, k)):
        raise ValueError(f"rank {r} outside [0, C({N},{k}))")
    x = [0] * k
    hi = N  # c ≤ N − 1 for the top digit; the column is monotone non-decreasing in n
    for i in range(k, 0, -1):
        col = B.column(i)
        c = bisect_right(col, r, 0, hi) - 1  # largest c < hi with C(c,i) ≤ r
        x[i - 1] = c + 1
        r -= col[c]
        hi = c
    assert r == 0
    return tuple(x)


class MixedRadix:
    """z = K·rank(x) + C − 1 on D = 𝒳(N,k) × [K].  Bijection D ↔ {0,…,K·C(N,k)−1} (spec Prop. P-L0.2)."""

    def __init__(self, N: int, k: int, K: int):
        self.N, self.k, self.K = N, k, K
        self.size = table(N, k)(N, k) * K

    def encode(self, x: Sequence[int], C: int) -> int:
        if not (1 <= C <= self.K):
            raise ValueError(f"C={C} outside [1,{self.K}]")
        return self.K * rank_colex(x, self.N) + (C - 1)

    def decode(self, z: int) -> Tuple[Tuple[int, ...], int]:
        if not (0 <= z < self.size):
            raise ValueError(f"z={z} outside [0,{self.size})")
        r, d = divmod(z, self.K)
        return unrank_colex(r, self.N, self.k), d + 1

    def C_of(self, z: int) -> int:
        """C is recovered from z alone: C = (z mod K) + 1.  Hence Δz ≡ ΔC (mod K) by construction."""
        return z % self.K + 1
