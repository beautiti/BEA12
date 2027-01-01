import random

from kim3 import sat


def _machine(n, I, O, seed):
    rnd = random.Random(seed)
    d = {(q, a): rnd.randrange(n) for q in range(n) for a in I}
    l = {(q, a): rnd.choice(O) for q in range(n) for a in I}
    return d, l


def _traces(d, l, I, m, T, seed):
    rnd = random.Random(seed)
    out = []
    for _ in range(m):
        w = [rnd.choice(I) for _ in range(T)]
        out.append((w, sat.run(d, l, w)))
    return out


def test_planted_positive_control_and_replay():
    I, O = ["a", "b"], [0, 1]
    for seed in range(5):
        d, l = _machine(3, I, O, seed)
        tr = _traces(d, l, I, 6, 8, seed)
        rep = sat.identify(tr, 3, I, O)
        assert rep["verdict"] == "SAT" and rep["replay"]


def test_unsat_is_cross_checked():
    I, O = ["a"], [0, 1]
    tr = [(["a", "a"], [0, 0]), (["a", "a"], [0, 1])]          # same input word, different outputs
    for n in (1, 2, 3):
        rep = sat.identify(tr, n, I, O)
        assert rep["verdict"] == "UNSAT" and rep["pysat"] is False and rep["dpll"] is False
        assert rep["brute_checked"] is True


def test_minimal_states_unsat_then_sat():
    I, O = ["a"], [0, 1]
    tr = [(["a"] * 4, [0, 1, 0, 1])]                           # needs 2 states
    r1 = sat.identify(tr, 1, I, O)
    r2 = sat.identify(tr, 2, I, O)
    assert r1["verdict"] == "UNSAT" and r1["brute_checked"]
    assert r2["verdict"] == "SAT" and r2["replay"]


def test_forced_output():
    I, O = ["a", "b"], [0, 1]
    tr = [(["a"] * 4, [0, 1, 0, 1])]
    po = sat.possible_outputs(tr, 2, I, O, ["a", "a", "a", "a", "a"])
    assert po[:4] == [{0}, {1}, {0}, {1}] and po[4] == {0}     # 5th output forced by 2-state period
    po_b = sat.possible_outputs(tr, 2, I, O, ["b"])
    assert po_b[0] == {0, 1}                                    # never observed → not forced
