"""L1 / spec §7: skew-product architecture.  The driving base and the state fiber live in separate types.

    base   : (B, σ)       σ : B → B single-valued, given from outside (the calendar); never reads the fiber
    fiber  : Ω            states
    rule   : Π : B × Ω ⊸ Ω          (multivalued, as allowed by source [A] §3.5 "combinatorial dynamical system")
    skew   : Π̂ : B × Ω ⊸ B × Ω,   Π̂(b, s) = {(σ(b), s') : s' ∈ Π(b, s)}

Π̂ is a multivalued map on ONE set X̂ = B × Ω, which is the form [A] §3.5 requires.  Π alone, with b
dropped, is not a map Ω ⊸ Ω (spec P-L1.2).  This module defines the interface and its laws; it does not
invent the corpus Π (spec open item O-1).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, FrozenSet, Generic, Hashable, Iterable, Tuple, TypeVar

Bt = TypeVar("Bt", bound=Hashable)
St = TypeVar("St", bound=Hashable)


@dataclass(frozen=True)
class Base(Generic[Bt]):
    sigma: Callable[[Bt], Bt]


@dataclass(frozen=True)
class FiberRule(Generic[Bt, St]):
    pi: Callable[[Bt, St], FrozenSet[St]]   # Π(b, s) ⊂ Ω — a SET, possibly with more than one element


@dataclass(frozen=True)
class SkewProduct(Generic[Bt, St]):
    base: Base[Bt]
    rule: FiberRule[Bt, St]

    def step(self, b: Bt, s: St) -> FrozenSet[Tuple[Bt, St]]:
        b1 = self.base.sigma(b)                       # base moves first and independently of s
        return frozenset((b1, s1) for s1 in self.rule.pi(b, s))

    def is_solution(self, seq: Iterable[Tuple[Bt, St]]) -> bool:
        """[A] §3.5: γ(t+1) ∈ Π̂(γ(t)) for consecutive t (a path when finite)."""
        seq = list(seq)
        return all(seq[i + 1] in self.step(*seq[i]) for i in range(len(seq) - 1))

    def is_single_valued_on(self, points: Iterable[Tuple[Bt, St]]) -> bool:
        return all(len(self.step(b, s)) == 1 for b, s in points)


def path_is_functional(path: Iterable[Hashable]) -> Tuple[bool, list]:
    """Is the observed successor relation {(s_n, s_{n+1})} a partial function on the fiber alone?
    Returns (verdict, witnesses) where witnesses are states with ≥ 2 distinct observed successors."""
    succ = {}
    path = list(path)
    for a, b in zip(path, path[1:]):
        succ.setdefault(a, set()).add(b)
    bad = [(a, sorted(map(repr, s))) for a, s in succ.items() if len(s) > 1]
    return (not bad), bad
