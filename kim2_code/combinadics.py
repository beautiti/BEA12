"""combinadics.py - Layer L0/L4: combinadics + mixed radix.

Directive 8.1. The only module permitted to convert between a state (x, C) and
an integer. Nothing here enumerates a space: every map is O(k) with a memoized
binomial table, so no table of C(N_A, 6) rows is ever materialized.

Guarantees, by construction and not by test:
  rank_colex : {x in Z^k : 1 <= x_1 < ... < x_k <= N} -> {0, ..., C(N,k)-1}  bijective
  unrank_colex = rank_colex^{-1}                                            exact
  z(x, C) = K * rank_colex(x) + (C - 1)                                     mixed radix
  z mod K = C - 1                 for every (x, C)      [law S4, identity]
  dz = K * drank + dC  ==>  dz = dC  (mod K)            [identity, not a finding]

Scope rules carried over from DEFINITIONS_KIM2.md:
  - rule 6.3: z is ONTO only on D_r = X_r x [K]. On Omega_r it is injective only.
  - L0': the domain of rank_colex is the ascending chain space. A record stored
    unsorted (record 8316) is NOT in the domain; the caller must not sort it away.
"""
from functools import lru_cache

__all__ = ['binom', 'rank_colex', 'unrank_colex', 'z_encode', 'z_decode',
           'card_D', 'j_index', 'MixedRadix']


@lru_cache(maxsize=None)
def binom(n: int, k: int) -> int:
    """Exact binomial coefficient, memoized. binom(n,k) = 0 for k<0 or k>n."""
    if k < 0 or n < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    k = min(k, n - k)
    num = 1
    for i in range(k):
        num = num * (n - i) // (i + 1)
    return num


def rank_colex(x) -> int:
    """Colexicographic rank of a strictly ascending tuple. O(k).

    rank(x) = sum_{i=1..k} binom(x_i - 1, i)
    Raises ValueError if x is not strictly ascending with x_1 >= 1.
    """
    prev = 0
    r = 0
    for i, xi in enumerate(x, start=1):
        if xi <= prev:
            raise ValueError(f'not strictly ascending at position {i}: {x!r}')
        prev = xi
        r += binom(xi - 1, i)
    return r


def unrank_colex(r: int, k: int) -> tuple:
    """Inverse of rank_colex. O(k) in the number of coordinates, with a
    descending greedy choice per coordinate. No enumeration."""
    if r < 0:
        raise ValueError(f'negative rank {r}')
    out = [0] * k
    for i in range(k, 0, -1):
        # largest v with binom(v, i) <= r, then x_i = v + 1
        v = i - 1
        while binom(v + 1, i) <= r:
            v += 1
        out[i - 1] = v + 1
        r -= binom(v, i)
    if r != 0:
        raise ValueError('rank out of range for k coordinates')
    return tuple(out)


def z_encode(x, C: int, K: int) -> int:
    """Mixed radix: z = K * rank_colex(x) + (C - 1). Law S4 holds by construction."""
    if not 1 <= C <= K:
        raise ValueError(f'M3 violated: C={C} not in [1,{K}]')
    return K * rank_colex(x) + (C - 1)


def z_decode(z: int, k: int, K: int) -> tuple:
    """Inverse of z_encode on D_r. Returns (x, C)."""
    if z < 0:
        raise ValueError(f'negative z {z}')
    q, rem = divmod(z, K)
    return unrank_colex(q, k), rem + 1


def card_D(N_A: int, k: int, K: int) -> int:
    """|D_r| = binom(N_A, k) * K. The DOMAIN layer, not Omega_r. Rule 6.1."""
    return binom(N_A, k) * K


def j_index(x, C: int) -> int:
    """j(x,C) = #{ x_i < C }. Position of C among the sorted values, 0-based."""
    return sum(1 for xi in x if xi < C)


class MixedRadix:
    """A regime's encoder. Carries (N_A, K, k) so that no caller has to repeat
    them and no regime's radix can leak into another's. Regime mixing is a
    naming error at this layer and is made impossible by construction."""

    __slots__ = ('regime', 'N_A', 'K', 'k')

    def __init__(self, regime: str, N_A: int, K: int, k: int = 6):
        self.regime, self.N_A, self.K, self.k = regime, N_A, K, k

    def __repr__(self):
        return (f'MixedRadix({self.regime!r}, N_A={self.N_A}, K={self.K}, '
                f'k={self.k}, |D|={self.card_D()})')

    def card_X(self) -> int:
        """|X_r| = binom(N_A, k). The chain space, before any of M1..M4."""
        return binom(self.N_A, self.k)

    def card_D(self) -> int:
        return card_D(self.N_A, self.k, self.K)

    def rank(self, x) -> int:
        if x[-1] > self.N_A:
            raise ValueError(f'{self.regime}: x_k={x[-1]} exceeds N_A={self.N_A}')
        return rank_colex(x)

    def unrank(self, r: int) -> tuple:
        if not 0 <= r < self.card_X():
            raise ValueError(f'{self.regime}: rank {r} outside [0,{self.card_X()})')
        return unrank_colex(r, self.k)

    def encode(self, x, C: int) -> int:
        if x[-1] > self.N_A:
            raise ValueError(f'{self.regime}: x_k={x[-1]} exceeds N_A={self.N_A}')
        return z_encode(x, C, self.K)

    def decode(self, z: int) -> tuple:
        if not 0 <= z < self.card_D():
            raise ValueError(f'{self.regime}: z {z} outside [0,{self.card_D()})')
        return z_decode(z, self.k, self.K)
