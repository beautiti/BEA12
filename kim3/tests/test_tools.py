import random
from fractions import Fraction

import numpy as np
import pytest

from kim3 import algebra as al
from kim3.argmin import TieError, argmin_relation, argmin_total
from kim3.polytope import HPolytope
from kim3.skew import Base, FiberRule, SkewProduct, path_is_functional
from kim3 import data


# ---------------- argmin
def test_argmin_total_is_a_function():
    items = [(3, "b"), (1, "z"), (1, "a"), (2, "c")]
    assert argmin_relation(items, key=lambda t: t[0]) == [(1, "z"), (1, "a")]   # relation: 2 minimisers
    assert argmin_total(items, key=lambda t: t[0]) == (1, "a")                   # lexicographic tiebreak
    assert argmin_total(list(reversed(items)), key=lambda t: t[0]) == (1, "a")   # order-independent
    with pytest.raises(TieError):
        argmin_total([1, 2], key=lambda t: 0, tiebreak=lambda t: 0)


# ---------------- polytope
def test_cube_dual_representation_and_strata():
    A = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]
    b = [1, 0, 1, 0, 1, 0]
    P = HPolytope(A, b)
    V = P.vertices()
    assert len(V) == 8 and all(all(c in (0, 1) for c in v) for v in V)
    assert all(len(T) == 3 for T in P.incidence().values())
    pts = np.array([[a, b_, c] for a in range(-1, 3) for b_ in range(-1, 3) for c in range(-1, 3)])
    assert P.contains(pts).sum() == 8
    strata = P.stratify(pts)
    assert sum(len(v) for v in strata.values()) == 8 and all(len(k) == 3 for k in strata)
    assert P.active((Fraction(1, 2), 0, 1)) == frozenset({3, 4})


# ---------------- algebra
def test_crt_on_N_S11():
    N = 16_273_488
    f = al.factorize(N)
    assert f == [(2, 4), (3, 1), (7, 2), (11, 1), (17, 1), (37, 1)]
    mods = [p ** e for p, e in f]
    rnd = random.Random(4)
    for _ in range(2000):
        z = rnd.randrange(N)
        assert al.crt(al.crt_split(z, mods), mods) == (z, N)
    with pytest.raises(ValueError):
        al.crt([1, 1], [4, 6])


def _bareiss(M):
    M = [r[:] for r in M]; n = len(M); sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k]), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[-1][-1]


def test_charpoly_exact_vs_bareiss():
    rnd = random.Random(5)
    for n in range(1, 7):
        for _ in range(10):
            M = [[rnd.randint(-5, 5) for _ in range(n)] for _ in range(n)]
            c = al.charpoly(M)
            for t in range(-3, 4):
                tI = [[(t if i == j else 0) - M[i][j] for j in range(n)] for i in range(n)]
                assert sum(ci * t ** (n - i) for i, ci in enumerate(c)) == _bareiss(tI)


def test_rank_Fp_vs_Q():
    rnd = random.Random(6)
    for _ in range(50):
        M = [[rnd.randint(-3, 3) for _ in range(5)] for _ in range(4)]
        rq = al.rank_Q(M)
        for p in (2, 3, 5, 7, 101):
            assert al.rank_mod_p(M, p) <= rq
        assert al.rank_mod_p(M, 1_000_003) == rq
    assert al.rank_mod_p([[2, 0], [0, 2]], 2) == 0 and al.rank_Q([[2, 0], [0, 2]]) == 2
    with pytest.raises(ValueError):
        al.rank_mod_p([[1]], 4)


# ---------------- skew product
def test_skew_product_laws():
    base = Base(sigma=lambda b: (b + 1) % 7)
    rule = FiberRule(pi=lambda b, s: frozenset({s, s + 1}) if b == 0 else frozenset({s}))
    P = SkewProduct(base, rule)
    assert P.step(0, 5) == frozenset({(1, 5), (1, 6)})
    assert all(b1 == 1 for b1, _ in P.step(0, 5))            # base never depends on the fiber
    assert P.is_solution([(0, 5), (1, 6), (2, 6)])
    assert not P.is_single_valued_on([(0, 5)])


def test_observed_successor_relation_per_regime():
    """Fiber-only successor relation on (x, C), per regime (never pooled across regimes)."""
    res = {}
    for r, d in data.load().items():
        ok, bad = path_is_functional([(p[2], p[3]) for p in d["path"]])
        res[r] = (ok, len(bad))
    print(res)
    assert res["S11"] == (True, 0)        # no state repeats in GMR11: functional on im γ trivially
    assert res["S3"][0] is False          # GMR3: one state with two observed successors
