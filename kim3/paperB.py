"""Source [B] (functional graphs over F_q), executable.  Only for q = p prime (F_p arithmetic is ℤ/p).

  D-B1  discrete dynamical system (S, f),  f : S → S single-valued and total
  D-B2  functional graph Γ(S,f): vertices S, edges α → f(α)
  D-B3  connected component = component of the underlying undirected graph
  D-B4  k-cycle: α_1 → … → α_k → α_1, α_i distinct
  Obs 1.1   #components(Γ_f) = #cycles(f)
  Lemma 2.1 Σ_{deg f ≤ d} #k-cycles = [q(q−1)…(q−k+1)/k]·q^{d−k+1}   for 1 ≤ k ≤ d+1
  Cor 2.2   𝒫(q,d,k) = q(q−1)…(q−k+1)/(k·q^k)  for 1 ≤ k ≤ d, or 0 = d = k − 1
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Dict, List, Sequence


def components(f: Sequence[int]) -> int:
    n = len(f)
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for a in range(n):
        ra, rb = find(a), find(f[a])
        if ra != rb:
            parent[ra] = rb
    return len({find(a) for a in range(n)})


def cycles(f: Sequence[int]) -> List[tuple]:
    n = len(f)
    color = [0] * n
    out = []
    for s in range(n):
        path, a = [], s
        while color[a] == 0:
            color[a] = 1
            path.append(a)
            a = f[a]
        if color[a] == 1:                 # found a new cycle
            i = path.index(a)
            out.append(tuple(path[i:]))
        for b in path:
            color[b] = 2
    return out


def cycle_length_counts(f: Sequence[int]) -> Dict[int, int]:
    c: Dict[int, int] = {}
    for cyc in cycles(f):
        c[len(cyc)] = c.get(len(cyc), 0) + 1
    return c


def poly_map(coeffs: Sequence[int], p: int) -> List[int]:
    return [sum(c * pow(a, i, p) for i, c in enumerate(coeffs)) % p for a in range(p)]


def falling(q: int, k: int) -> int:
    r = 1
    for j in range(k):
        r *= q - j
    return r


def lemma21_rhs(q: int, d: int, k: int) -> Fraction:
    return Fraction(falling(q, k), k) * Fraction(q) ** (d - k + 1)


def brute_sum_kcycles(p: int, d: int, k: int, exact_degree: bool = False) -> int:
    tot = 0
    for coeffs in product(range(p), repeat=d + 1):
        if exact_degree and coeffs[d] == 0:
            continue
        tot += cycle_length_counts(poly_map(coeffs, p)).get(k, 0)
    return tot


def P_qdk_brute(p: int, d: int, k: int) -> Fraction:
    num = brute_sum_kcycles(p, d, k, exact_degree=True)
    den = (p - 1) * p ** d   # #{f : deg f = d} = q^{d+1} − q^d  (as in the proof of Cor 2.2; d = 0 → nonzero constants)
    return Fraction(num, den)


def cor22_rhs(q: int, k: int) -> Fraction:
    return Fraction(falling(q, k), k * q ** k)
