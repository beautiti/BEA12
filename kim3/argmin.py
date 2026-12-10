"""Spec §8: total-order argmin.  Makes an optimisation a single-valued FUNCTION.

argmin_total(items, key) returns the unique item minimising (key(item), tiebreak(item)) where the
tiebreak is a total order on the item set (default: the item itself, which must be totally ordered and
pairwise distinct).  If two distinct items share the full key the function raises — it never returns an
arbitrary representative.
"""
from __future__ import annotations

from typing import Callable, Iterable, Optional, TypeVar

T = TypeVar("T")


class TieError(ValueError):
    pass


def argmin_total(items: Iterable[T], key: Callable[[T], object],
                 tiebreak: Optional[Callable[[T], object]] = None) -> T:
    tb = tiebreak if tiebreak is not None else (lambda t: t)
    best = None
    best_k = None
    for it in items:
        k = (key(it), tb(it))
        if best_k is None or k < best_k:
            best, best_k = it, k
        elif k == best_k and it != best:
            raise TieError(f"tiebreak is not a total order on the items: {best!r} and {it!r} share key {k!r}")
    if best_k is None:
        raise ValueError("argmin over an empty set is undefined")
    return best


def argmin_relation(items: Iterable[T], key: Callable[[T], object]) -> list:
    """The (possibly multi-element) set of minimisers WITHOUT tie-breaking — a relation, not a function."""
    items = list(items)
    if not items:
        return []
    m = min(key(i) for i in items)
    return [i for i in items if key(i) == m]
