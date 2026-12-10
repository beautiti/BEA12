"""Spec §8: H-polytope with its dual (vertex) representation, vectorised filtering, active-face strata.

    P = { m ∈ ℚ^d : A m ≤ b }      (H-representation, exact integers)
    V(P)                            vertices (exact Fractions), computed from the H-rep
    T(m) = { i : ⟨a_i, m⟩ = b_i }   active (tight) constraints at m ∈ P
    stratum of m = T(m)             points with equal T(m) lie in the relative interior of the same face

Vertex enumeration is by d-subsets of constraints (fine for the small d used here and in tests; it is
exact, not floating-point).
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from typing import Dict, FrozenSet, List, Sequence, Tuple

import numpy as np


def _solve(M: List[List[Fraction]], v: List[Fraction]):
    n = len(M)
    A = [row[:] + [v[i]] for i, row in enumerate(M)]
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return None
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return tuple(A[i][n] / A[i][i] for i in range(n))


class HPolytope:
    def __init__(self, A: Sequence[Sequence[int]], b: Sequence[int]):
        self.A = np.asarray(A, dtype=np.int64)
        self.b = np.asarray(b, dtype=np.int64)
        if self.A.ndim != 2 or self.A.shape[0] != self.b.shape[0]:
            raise ValueError("shape mismatch")
        self.d = self.A.shape[1]

    # ---- vectorised filtering
    def contains(self, M: np.ndarray) -> np.ndarray:
        """M: (n, d) integer points → boolean mask of P-membership (exact integer arithmetic)."""
        M = np.atleast_2d(np.asarray(M, dtype=np.int64))
        return np.all(M @ self.A.T <= self.b, axis=1)

    def slack(self, M: np.ndarray) -> np.ndarray:
        M = np.atleast_2d(np.asarray(M, dtype=np.int64))
        return self.b - M @ self.A.T

    def active(self, m: Sequence) -> FrozenSet[int]:
        Af = [[Fraction(int(a)) for a in row] for row in self.A]
        return frozenset(i for i, row in enumerate(Af)
                         if sum(a * Fraction(x) for a, x in zip(row, m)) == int(self.b[i]))

    def stratify(self, M: np.ndarray) -> Dict[FrozenSet[int], np.ndarray]:
        """Group integer points of P by active set T(m).  Points outside P are dropped."""
        M = np.atleast_2d(np.asarray(M, dtype=np.int64))
        S = self.slack(M)
        inside = np.all(S >= 0, axis=1)
        out: Dict[FrozenSet[int], list] = {}
        for idx in np.nonzero(inside)[0]:
            key = frozenset(np.nonzero(S[idx] == 0)[0].tolist())
            out.setdefault(key, []).append(idx)
        return {k: np.asarray(v) for k, v in out.items()}

    # ---- dual representation
    def vertices(self) -> List[Tuple[Fraction, ...]]:
        Af = [[Fraction(int(a)) for a in row] for row in self.A]
        bf = [Fraction(int(x)) for x in self.b]
        V = set()
        for S in combinations(range(len(Af)), self.d):
            sol = _solve([Af[i] for i in S], [bf[i] for i in S])
            if sol is None:
                continue
            if all(sum(a * x for a, x in zip(Af[i], sol)) <= bf[i] for i in range(len(Af))):
                V.add(sol)
        return sorted(V)

    def incidence(self) -> Dict[Tuple[Fraction, ...], FrozenSet[int]]:
        """vertex → set of tight constraints (vertex–facet incidence; the dual data)."""
        return {v: self.active(v) for v in self.vertices()}
