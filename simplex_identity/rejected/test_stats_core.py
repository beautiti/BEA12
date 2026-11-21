# Unit tests for stats_core.py with analytically known answers.
# Run:  python3 -m pytest -q simplex_identity/tests   or   python3 -I simplex_identity/tests/test_stats_core.py
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from stats_core import mi, cmi, between, ks, dcenter, dcor, perm_p_two_sided, bh_by

def test_mi_known_values():
    a = np.array([0, 1] * 500)
    assert abs(mi(a, a) - 1.0) < 1e-12                       # I(X;X) = H(X) = 1 bit for a fair binary variable
    assert abs(mi(a, np.array([0, 0, 1, 1] * 250))) < 1e-12  # exactly independent pattern -> 0
    b = np.arange(1000) % 4
    assert abs(mi(b, b) - 2.0) < 1e-12                       # 4 equiprobable values -> 2 bits
def test_cmi_known_values():
    z = np.array([0, 1] * 500); x = np.array([0, 0, 1, 1] * 250)
    assert abs(cmi(x, x, z) - 1.0) < 1e-12                   # I(X;X|Z) = H(X|Z) = 1 here
    assert abs(cmi(x, z, z)) < 1e-12                         # I(X;Z|Z) = 0
def test_between_and_ks():
    assert between([1, 1, 3, 3], [0, 0, 1, 1]) == 4.0        # 2*(1-2)^2 + 2*(3-2)^2
    assert ks(np.array([1, 2, 3]), np.array([1, 2, 3])) == 0.0
    assert ks(np.array([0, 0]), np.array([5, 5])) == 1.0
def test_dcor_known_values():
    rg = np.random.default_rng(0); x = rg.normal(size=(300, 3))
    Dx = np.abs(x[:, None] - x[None]).sum(2)
    assert abs(dcor(dcenter(Dx), dcenter(Dx)) - 1.0) < 1e-12  # dCor(X, X) = 1
    assert abs(dcor(dcenter(Dx), dcenter(2 * Dx)) - 1.0) < 1e-12  # scale invariance
    y = rg.normal(size=(300, 3)); Dy = np.abs(y[:, None] - y[None]).sum(2)
    assert dcor(dcenter(Dx), dcenter(Dy)) < 0.2              # independent samples: small (V-statistic bias only)
def test_perm_p_and_fdr():
    null = np.arange(1, 1000)                                # 999 values
    assert perm_p_two_sided(10**6, null) == 2 / 1000         # beyond every permutation: 2*(1/1000)
    assert perm_p_two_sided(500, null) == 1.0
    q, qby = bh_by([0.01, 0.04, 0.03, 0.2])                # hand computation: sorted 0.01,0.03,0.04,0.2 -> 0.04, 0.06, 0.0533, 0.2 -> step-up minima
    assert np.allclose(q, [0.04, 0.16 / 3, 0.16 / 3, 0.2], atol=1e-12)
    c = 1 + 1 / 2 + 1 / 3 + 1 / 4
    assert np.allclose(qby, np.minimum(1, q * c), atol=1e-12) and np.all(qby >= q)
if __name__ == "__main__":
    for f in [test_mi_known_values, test_cmi_known_values, test_between_and_ks, test_dcor_known_values, test_perm_p_and_fdr]: f()
    print("stats_core tests passed")
