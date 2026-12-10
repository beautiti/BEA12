"""Spec §3–§6: the per-regime spaces, with DISTINCT symbols and explicit inclusions.

    E^θ_r  ⊂  Ω_r  ⊂  D_r  =  𝒳_r × [K_r]           (θ ∈ {θ_R1, θ_own}, only defined for r = GMR11)
    ι_E : E^θ_r ↪ Ω_r ,  ι_Ω : Ω_r ↪ D_r                (inclusion maps; injective, not onto)

  D_r      (L0, axiom)       phase space: all chains x and all control values C.
  Ω_r      (L2, constraint)  D_r restricted by the regime law M4_r (stated per regime, never across regimes).
  E^θ_r    (L3, SAMPLE)      empirical envelope: thresholds θ are extremes OBSERVED in the GMR11 rows.
                             It is a property of the sample im γ_r, not an axiom of the space.
                             (corpus name: D_eff; renamed because "D" collides with D_r.)

All cardinalities are computed by dynamic programming over coordinates (L4).  No space is enumerated.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np

K_CHAIN = 6  # chain length k (axiom of the corpus: 6 coordinates Q,W,E,R,T,y)

# ---------------------------------------------------------------- regime parameters (read from raw data)
# N_A and K per regime as declared in the raw CSV columns (verified by data.regime_params()).
REGIME_PARAMS: Dict[str, Tuple[int, int]] = {
    "S1": (39, 39), "S2": (36, 8), "S3": (39, 39), "S4": (40, 40), "S5": (42, 42), "S6": (45, 45),
    "S7": (49, 49), "S8": (45, 45), "S9": (34, 10), "S10": (37, 8), "S11": (37, 7),
}

# ---------------------------------------------------------------- C-relations (atoms of constraints)
# Each atom is a relation between C and one coordinate x_j (1-based j), so for fixed C it becomes a
# per-coordinate allowed-value set.  This is what makes the DP exact.


@dataclass(frozen=True)
class CLe:           # C ≤ x_j
    j: int


@dataclass(frozen=True)
class CNe:           # C ≠ x_j
    j: int


@dataclass(frozen=True)
class CNotIn:        # C ∉ {x_1,…,x_k}
    pass


# M4_r — the regime law (L2).  Stated per regime; source: corpus (Kim2 §10.2 table, re-verified on raw
# data by data.check_M4()).
M4: Dict[str, Tuple] = {
    **{r: (CNotIn(),) for r in ("S1", "S3", "S4", "S5", "S6", "S7", "S8")},
    "S2": (CLe(2),), "S9": (CLe(5),), "S10": (CLe(4),), "S11": (CLe(4),),
}


@dataclass(frozen=True)
class Envelope:
    """A threshold set θ for the empirical filters E2–E7 (L3, SAMPLE)."""
    name: str
    source: str
    E2: Tuple            # C-relations
    E3: Tuple            # C-relations (E3 ≡ M4 for GMR11)
    x1_max: int          # E4
    x6_min: int          # E5
    run_max: int         # E6 (longest run of consecutive integers in x)
    sum_lo: int          # E7
    sum_hi: int


THETA_R1 = Envelope(
    name="θ_R1", source="archive/deleted_files/mor/R1/tests/03.10.py (envelope(); max/min over GMR11 rows)",
    E2=(CNe(5), CNe(6)), E3=(CLe(4),), x1_max=24, x6_min=11, run_max=5, sum_lo=39, sum_hi=187)

THETA_OWN = Envelope(
    name="θ_own", source="archive/deleted_files/mor/agent2_examiner_package/final_pipeline/REPORT_corrected_research.md §03"
                         " (column 'אצלך' of archive/deleted_files/mor/R1_COMPARISON.md)",
    E2=(CNe(4), CNe(5), CNe(6)), E3=(CLe(4),), x1_max=23, x6_min=11, run_max=4, sum_lo=41, sum_hi=182)


# ---------------------------------------------------------------- the DP
def _allowed_sets(N: int, k: int, C: Optional[int], atoms: Sequence,
                  lo: Sequence[int], hi: Sequence[int]) -> List[np.ndarray]:
    """allowed[i][v] for coordinate i (0-based), value v ∈ [0..N] (index 0 unused)."""
    A = []
    for i in range(k):
        a = np.zeros(N + 1, dtype=bool)
        a[max(1, lo[i]):min(N, hi[i]) + 1] = True
        A.append(a)
    if C is not None:
        for at in atoms:
            if isinstance(at, CLe):
                A[at.j - 1][:C] = False                      # x_j ≥ C
            elif isinstance(at, CNe):
                if 1 <= C <= N:
                    A[at.j - 1][C] = False
            elif isinstance(at, CNotIn):
                if 1 <= C <= N:
                    for i in range(k):
                        A[i][C] = False
            else:
                raise TypeError(at)
    return A


def count_chains(N: int, k: int, allowed: List[np.ndarray], run_max: Optional[int] = None,
                 sum_lo: Optional[int] = None, sum_hi: Optional[int] = None) -> int:
    """#{x ∈ 𝒳(N,k) : x_i ∈ allowed_i, maxrun(x) ≤ run_max, sum_lo ≤ Σx ≤ sum_hi} by DP.

    State after coordinate i: (last value v, current run length ρ, partial sum s).  O(k·N·R·S)."""
    R = k if run_max is None else run_max
    S = N * k + 1
    dp = np.zeros((N + 1, R + 1, S), dtype=np.int64)
    for w in range(1, N + 1):
        if allowed[0][w]:
            dp[w, 1, w] = 1
    for i in range(1, k):
        new = np.zeros_like(dp)
        tot_v = dp.sum(axis=1)                  # (N+1, S): sum over run lengths
        pref = np.cumsum(tot_v, axis=0)         # pref[v] = Σ_{u ≤ v}
        for w in range(1, N + 1):
            if not allowed[i][w]:
                continue
            if w - 2 >= 0:                      # previous value ≤ w−2 → run restarts at 1
                new[w, 1, w:] += pref[w - 2, :S - w]
            if w - 1 >= 1 and R >= 2:           # previous value = w−1 → run grows
                new[w, 2:R + 1, w:] += dp[w - 1, 1:R, :S - w]
        dp = new
    sums = dp.sum(axis=(0, 1))
    lo = 0 if sum_lo is None else max(0, sum_lo)
    hi = S - 1 if sum_hi is None else min(S - 1, sum_hi)
    return int(sums[lo:hi + 1].sum()) if lo <= hi else 0


def count_states(N: int, K: int, atoms: Sequence = (), k: int = K_CHAIN,
                 lo: Optional[Sequence[int]] = None, hi: Optional[Sequence[int]] = None,
                 run_max: Optional[int] = None, sum_lo: Optional[int] = None,
                 sum_hi: Optional[int] = None) -> int:
    """#{(x,C) ∈ 𝒳(N,k)×[K] : all constraints}.  Summed over C ∈ [K]; for each C the C-atoms
    become per-coordinate allowed sets (exact, no enumeration)."""
    lo = lo or [1] * k
    hi = hi or [N] * k
    return sum(count_chains(N, k, _allowed_sets(N, k, C, atoms, lo, hi), run_max, sum_lo, sum_hi)
               for C in range(1, K + 1))


# ---------------------------------------------------------------- named spaces
def size_X(r: str) -> int:
    N, _ = REGIME_PARAMS[r]
    return count_chains(N, K_CHAIN, _allowed_sets(N, K_CHAIN, None, (), [1] * K_CHAIN, [N] * K_CHAIN))


def size_D(r: str) -> int:
    N, K = REGIME_PARAMS[r]
    return count_states(N, K)


def size_Omega(r: str) -> int:
    N, K = REGIME_PARAMS[r]
    return count_states(N, K, M4[r])


def envelope_kwargs(theta: Envelope, k: int = K_CHAIN) -> dict:
    lo = [1] * k
    hi = [10 ** 6] * k
    hi[0] = theta.x1_max
    lo[k - 1] = theta.x6_min
    return dict(atoms=tuple(theta.E2) + tuple(theta.E3), lo=lo, hi=hi,
                run_max=theta.run_max, sum_lo=theta.sum_lo, sum_hi=theta.sum_hi)


def size_E(theta: Envelope, r: str = "S11") -> int:
    if r != "S11":
        raise ValueError("E^θ is only defined (by its source) for GMR11; extending it is not licensed")
    N, K = REGIME_PARAMS[r]
    kw = envelope_kwargs(theta)
    kw["hi"] = [min(h, N) for h in kw["hi"]]
    return count_states(N, K, **kw)


def size_E_meet(t1: Envelope, t2: Envelope, r: str = "S11") -> int:
    """|E^{t1} ∩ E^{t2}| — the conjunction of both threshold sets (used to test inclusion)."""
    N, K = REGIME_PARAMS[r]
    a, b = envelope_kwargs(t1), envelope_kwargs(t2)
    k = K_CHAIN
    return count_states(N, K, atoms=a["atoms"] + b["atoms"],
                        lo=[max(x, y) for x, y in zip(a["lo"], b["lo"])],
                        hi=[min(x, y, N) for x, y in zip(a["hi"], b["hi"])],
                        run_max=min(a["run_max"], b["run_max"]),
                        sum_lo=max(a["sum_lo"], b["sum_lo"]), sum_hi=min(a["sum_hi"], b["sum_hi"]))


# ---------------------------------------------------------------- pointwise predicates (for data / tests)
def maxrun(x: Sequence[int]) -> int:
    best = cur = 1
    for a, b in zip(x, x[1:]):
        cur = cur + 1 if b == a + 1 else 1
        best = max(best, cur)
    return best


def holds(atoms: Sequence, x: Sequence[int], C: int) -> bool:
    for at in atoms:
        if isinstance(at, CLe) and not (C <= x[at.j - 1]):
            return False
        if isinstance(at, CNe) and C == x[at.j - 1]:
            return False
        if isinstance(at, CNotIn) and C in x:
            return False
    return True


def in_Omega(r: str, x: Sequence[int], C: int) -> bool:
    return holds(M4[r], x, C)


def in_E(theta: Envelope, x: Sequence[int], C: int) -> bool:
    return (holds(theta.E2 + theta.E3, x, C) and x[0] <= theta.x1_max and x[-1] >= theta.x6_min
            and maxrun(x) <= theta.run_max and theta.sum_lo <= sum(x) <= theta.sum_hi)


# ---------------------------------------------------------------- M2: the per-coordinate observed-value envelope (L3, SAMPLE)
def observed_values(path) -> List[List[int]]:
    """For each coordinate i, the sorted set of values x_i observed on the path (a property of im γ)."""
    return [sorted({p[2][i] for p in path}) for i in range(K_CHAIN)]


def size_M2_envelope(r: str, path, fill_holes_in: Sequence[int] = ()) -> int:
    """|Ω_r ∩ M2_r|, M2_r = {x : x_i ∈ observed values of coordinate i}.  fill_holes_in: coordinates
    (1-based) whose unobserved values inside [min,max] are re-admitted (corpus variant 'without holes')."""
    N, K = REGIME_PARAMS[r]
    obs = observed_values(path)
    masks = []
    for i in range(K_CHAIN):
        a = np.zeros(N + 1, dtype=bool)
        if (i + 1) in fill_holes_in:
            a[obs[i][0]:obs[i][-1] + 1] = True
        else:
            a[obs[i]] = True
        masks.append(a)
    tot = 0
    for C in range(1, K + 1):
        A = _allowed_sets(N, K_CHAIN, C, M4[r], [1] * K_CHAIN, [N] * K_CHAIN)
        tot += count_chains(N, K_CHAIN, [a & m for a, m in zip(A, masks)])
    return tot
