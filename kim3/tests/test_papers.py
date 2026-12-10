import random
from fractions import Fraction

from kim3 import cmvf, paperB


# ---------------- source [B]
def test_observation_1_1_components_equal_cycles():
    rnd = random.Random(7)
    for _ in range(3000):
        n = rnd.randint(1, 30)
        f = [rnd.randrange(n) for _ in range(n)]
        assert paperB.components(f) == len(paperB.cycles(f))


def test_lemma_2_1_bruteforce():
    for p in (2, 3, 5):
        for d in range(0, 4 if p < 5 else 3):
            for k in range(1, d + 2):
                assert paperB.brute_sum_kcycles(p, d, k) == paperB.lemma21_rhs(p, d, k), (p, d, k)


def test_corollary_2_2_bruteforce():
    for p in (2, 3, 5):
        for d in range(0, 4 if p < 5 else 3):
            ks = list(range(1, d + 1)) + ([1] if d == 0 else [])
            for k in ks:
                assert paperB.P_qdk_brute(p, d, k) == paperB.cor22_rhs(p, k), (p, d, k)


# ---------------- source [A], Example 4.7
def _example_4_7():
    T, cells, bd = cmvf.simplicial_complex(["ACD", "BCE", "AB", "DE"])
    assert sum(1 for c in cells.values() if c == 0) == 5
    assert sum(1 for c in cells.values() if c == 1) == 8
    assert sum(1 for c in cells.values() if c == 2) == 2
    V = {1: {"A", "AB", "AD"}, 2: {"B", "BC"}, 3: {"C", "AC", "CE"}, 4: {"ACD"},
         5: {"D", "CD"}, 6: {"BCE"}, 7: {"E", "BE", "DE"}}
    F = cmvf.MultivectorField(T, [V[i] for i in sorted(V)], cells=cells, boundary=bd)
    return T, F, V


def test_example_4_7_critical_regular():
    T, F, V = _example_4_7()
    crit = {i + 1: F.critical[i] for i in range(7)}
    assert crit == {1: True, 2: False, 3: True, 4: True, 5: False, 6: True, 7: True}


def test_example_4_7_morse_decomposition():
    T, F, V = _example_4_7()
    K = set(T.X)
    M = {1: V[4], 2: V[6], 3: K - V[4] - V[6]}
    rep = cmvf.check_morse(F, M)
    assert rep["pre_morse"] and all(rep["saturated"].values()) and rep["admissible_partial_order_exists"]
    assert rep["morse"]
    print("Example 4.7 Morse link digraph:", rep["link_digraph"])


def test_example_4_7_pre_morse_five_sets():
    T, F, V = _example_4_7()
    M = {"1": V[4], "2": V[6], "3A": V[1], "3C": V[3], "3E": V[7]}
    rep = cmvf.check_pre_morse(F, M)
    assert rep["pre_morse"], rep
    print("Example 4.7 pre-Morse link digraph:", sorted(cmvf.link_digraph(F, M)))
    print("Example 4.7 pre-Morse saturated:", cmvf.saturated(F, M))


def test_alexandrov_locally_closed_iff_convex():
    T, F, V = _example_4_7()
    rnd = random.Random(8)
    for _ in range(500):
        A = {x for x in T.X if rnd.random() < 0.3}
        assert T.is_locally_closed(A) == T.is_convex(A)


def test_isolated_invariant_theorem_3_6_consistency():
    T, F, V = _example_4_7()
    for i, P in enumerate(F.parts):
        if F.critical[i]:
            assert F.is_isolated_invariant(P)       # a critical multivector is an isolated invariant set
        else:
            assert F.Inv(P) == frozenset()          # a regular one carries no essential solution
    assert F.is_isolated_invariant(set(T.X))        # X itself is invariant (paper's standing assumption)
