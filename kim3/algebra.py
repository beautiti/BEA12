"""Spec §8: CRT, rank over F_p, exact spectral data.  No floating point anywhere.

  crt(residues, moduli)        x mod Π m_i, pairwise coprime moduli (raises otherwise)
  crt_split(z, moduli)         ℤ_N → Π ℤ_{m_i}  (ring isomorphism on ℤ_N — NOT a structure on D_r; spec P-L0.4)
  rank_mod_p(M, p)             Gaussian elimination over F_p (p prime)
  rank_Q(M)                    exact rank over ℚ (Fractions)
  charpoly(M)                  Berkowitz division-free algorithm over ℤ: coefficients of det(tI − M)
"""
from __future__ import annotations

from fractions import Fraction
from math import gcd
from typing import List, Sequence, Tuple


def is_prime(p: int) -> bool:
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def factorize(n: int) -> List[Tuple[int, int]]:
    out, p = [], 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def crt(residues: Sequence[int], moduli: Sequence[int]) -> Tuple[int, int]:
    x, M = 0, 1
    for r, m in zip(residues, moduli):
        if gcd(M, m) != 1:
            raise ValueError(f"moduli not pairwise coprime: {M}, {m}")
        # x ≡ current mod M,  x ≡ r mod m
        t = ((r - x) * pow(M, -1, m)) % m
        x, M = x + M * t, M * m
    return x % M, M


def crt_split(z: int, moduli: Sequence[int]) -> Tuple[int, ...]:
    return tuple(z % m for m in moduli)


def rank_mod_p(M: Sequence[Sequence[int]], p: int) -> int:
    if not is_prime(p):
        raise ValueError(f"{p} is not prime; F_p requires a prime")
    A = [[int(v) % p for v in row] for row in M]
    if not A:
        return 0
    rows, cols, r = len(A), len(A[0]), 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [(v * inv) % p for v in A[r]]
        for i in range(rows):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
        if r == rows:
            break
    return r


def rank_Q(M: Sequence[Sequence[int]]) -> int:
    A = [[Fraction(v) for v in row] for row in M]
    if not A:
        return 0
    rows, cols, r = len(A), len(A[0]), 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c] / A[r][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
        if r == rows:
            break
    return r


def charpoly(M: Sequence[Sequence[int]]) -> List[int]:
    """Berkowitz: returns [c_0=1, c_1, …, c_n] with det(tI − M) = Σ c_i t^{n−i}.  Integer-exact."""
    n = len(M)
    A = [[int(v) for v in row] for row in M]
    if n == 0:
        return [1]
    # vector of coefficients for the leading 1×1 block
    C = [1, -A[0][0]]
    for k in range(1, n):
        R = A[k][:k]                     # row k, cols 0..k-1
        S = [A[i][k] for i in range(k)]  # col k, rows 0..k-1
        a = A[k][k]
        Ak = [row[:k] for row in A[:k]]
        # Toeplitz column: [1, -a, -R S, -R A S, -R A^2 S, ...] (length k+2)
        col = [1, -a]
        v = S[:]
        for _ in range(k):
            col.append(-sum(r * x for r, x in zip(R, v)))
            v = [sum(Ak[i][j] * v[j] for j in range(k)) for i in range(k)]
        # new C = T * C, T lower-triangular Toeplitz of size (k+2)×(k+1)
        newC = [0] * (k + 2)
        for i in range(k + 2):
            s = 0
            for j in range(k + 1):
                if 0 <= i - j < len(col):
                    s += col[i - j] * C[j]
            newC[i] = s
        C = newC
    return C


def det_from_charpoly(M) -> int:
    c = charpoly(M)
    n = len(M)
    return (-1) ** n * c[-1]
