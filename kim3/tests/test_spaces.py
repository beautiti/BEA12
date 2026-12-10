import random
from itertools import combinations

import numpy as np

from kim3 import spaces as sp
from kim3 import data


def test_four_numbers():
    assert sp.size_X("S11") == 2_324_784
    assert sp.size_D("S11") == 16_273_488
    assert sp.size_Omega("S11") == 16_263_286
    assert sp.size_E(sp.THETA_R1) == 16_242_723
    assert sp.size_E(sp.THETA_OWN) == 16_202_683


def test_inclusions():
    # E^own ⊂ E^R1 ⊂ Ω ⊂ D   (|E^own ∩ E^R1| = |E^own|, and E3 ≡ M4 for GMR11)
    assert sp.size_E_meet(sp.THETA_R1, sp.THETA_OWN) == sp.size_E(sp.THETA_OWN)
    assert sp.THETA_R1.E3 == sp.M4["S11"] == sp.THETA_OWN.E3


def test_E2_redundant_under_E3_for_R1():
    """Hidden double constraint: under E3 (C ≤ x4 < x5 < x6), E2_R1 (C ∉ {x5,x6}) removes nothing."""
    N, K = sp.REGIME_PARAMS["S11"]
    kw = sp.envelope_kwargs(sp.THETA_R1)
    kw["hi"] = [min(h, N) for h in kw["hi"]]
    with_E2 = sp.count_states(N, K, **kw)
    kw["atoms"] = sp.THETA_R1.E3
    assert sp.count_states(N, K, **kw) == with_E2
    # the owner's E2 is NOT redundant: it adds C ≠ x4, i.e. turns C ≤ x4 into C < x4
    kw2 = sp.envelope_kwargs(sp.THETA_OWN)
    kw2["hi"] = [min(h, N) for h in kw2["hi"]]
    a = sp.count_states(N, K, **kw2)
    kw2["atoms"] = sp.THETA_OWN.E3
    assert sp.count_states(N, K, **kw2) > a


def test_dp_matches_bruteforce_small():
    rnd = random.Random(3)
    for _ in range(25):
        N, K = rnd.randint(7, 13), rnd.randint(2, 6)
        atoms = rnd.choice([(), (sp.CLe(4),), (sp.CNotIn(),), (sp.CNe(5), sp.CNe(6)), (sp.CLe(2), sp.CNe(4))])
        lo = [1] * 6; hi = [N] * 6
        hi[0] = rnd.randint(1, N); lo[5] = rnd.randint(1, N)
        rm = rnd.choice([None, 2, 3, 4]); slo = rnd.randint(21, 40); shi = slo + rnd.randint(0, 40)
        got = sp.count_states(N, K, atoms, lo=lo, hi=hi, run_max=rm, sum_lo=slo, sum_hi=shi)
        want = 0
        for x in combinations(range(1, N + 1), 6):
            if not (x[0] <= hi[0] and x[5] >= lo[5] and slo <= sum(x) <= shi):
                continue
            if rm is not None and sp.maxrun(x) > rm:
                continue
            want += sum(1 for C in range(1, K + 1) if sp.holds(atoms, x, C))
        assert got == want


def test_S11_numbers_by_streaming_bruteforce():
    """Independent second method for the four GMR11 numbers: stream all 2,324,784 chains in chunks
    (nothing is stored beyond one chunk).  Test oracle only — the library never enumerates."""
    N, K = 37, 7
    cnt = dict(D=0, Om=0, R1=0, own=0)
    it = combinations(range(1, N + 1), 6)
    while True:
        chunk = np.fromiter((v for x in _take(it, 200_000) for v in x), dtype=np.int64)
        if chunk.size == 0:
            break
        X = chunk.reshape(-1, 6)
        s = X.sum(1)
        run = np.ones(len(X), np.int64); cur = np.ones(len(X), np.int64)
        for j in range(5):
            cur = np.where(X[:, j + 1] == X[:, j] + 1, cur + 1, 1); run = np.maximum(run, cur)
        for C in range(1, K + 1):
            cnt["D"] += len(X)
            m4 = X[:, 3] >= C
            cnt["Om"] += int(m4.sum())
            r1 = m4 & (X[:, 4] != C) & (X[:, 5] != C) & (X[:, 0] <= 24) & (X[:, 5] >= 11) & (run <= 5) & (s >= 39) & (s <= 187)
            ow = m4 & (X[:, 3] != C) & (X[:, 4] != C) & (X[:, 5] != C) & (X[:, 0] <= 23) & (X[:, 5] >= 11) & (run <= 4) & (s >= 41) & (s <= 182)
            cnt["R1"] += int(r1.sum()); cnt["own"] += int(ow.sum())
    assert cnt == dict(D=16_273_488, Om=16_263_286, R1=16_242_723, own=16_202_683)


def _take(it, n):
    for _ in range(n):
        try:
            yield next(it)
        except StopIteration:
            return


def test_M4_holds_on_every_record_per_regime():
    for r, d in data.load().items():
        bad = [p for p in d["path"] if not sp.in_Omega(r, p[2], p[3])]
        assert bad == [], (r, bad[:3])


def test_envelopes_contain_all_GMR11_records_by_construction():
    """E^θ thresholds are the observed extremes, so every record passes: a SAMPLE property, not evidence."""
    path = data.load()["S11"]["path"]
    assert len(path) == 1749
    assert all(sp.in_E(sp.THETA_R1, x, C) for _, _, x, C in path)
    fails_own = [(i, x, C) for i, x, C in ((p[1], p[2], p[3]) for p in path) if not sp.in_E(sp.THETA_OWN, x, C)]
    # recorded (not asserted empty): the owner's thresholds are not all extremes of the same sample
    print("records outside E^own:", len(fails_own), fails_own[:5])


def test_regime_params_from_raw():
    d = data.load()
    assert data.sha256() == data.SHA256
    assert {r: (v["N"], v["K"]) for r, v in d.items()} == sp.REGIME_PARAMS
    assert sum(len(v["path"]) for v in d.values()) == 4558


def test_M2_envelope_variants_of_the_symbol_Omega():
    """The corpus writes |Ω_S11| for 16,211,398 and 16,222,857.  Both are Ω ∩ M2 (sample envelopes)."""
    P = data.load()["S11"]["path"]
    assert sp.size_M2_envelope("S11", P) == 16_211_398
    assert sp.size_M2_envelope("S11", P, fill_holes_in=(6,)) == 16_222_857


def test_phi_domain_gap_and_C_in_x_records():
    """Φ(x,C) = gaps of sort(x ∪ {C}) needs 7 distinct values; on Ω_S11 it fails exactly where C ∈ x."""
    N, K = 37, 7
    om = sp.size_Omega("S11")
    om_I = sp.count_states(N, K, sp.M4["S11"] + (sp.CNotIn(),))
    assert om - om_I == 2_638_300
    P = data.load()["S11"]["path"]
    assert sum(1 for p in P if p[3] in p[2]) == 294
