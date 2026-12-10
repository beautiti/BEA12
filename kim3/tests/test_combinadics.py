import random
from itertools import combinations
from math import comb

from kim3.combinadics import MixedRadix, rank_colex, table, unrank_colex
from kim3 import data


def colex_key(x):
    return tuple(reversed(x))


def test_bijection_exhaustive_small():
    for N, k in [(8, 3), (10, 4), (9, 6)]:
        xs = sorted(combinations(range(1, N + 1), k), key=colex_key)   # colex order (test oracle only)
        assert [rank_colex(x, N) for x in xs] == list(range(comb(N, k)))
        assert [unrank_colex(r, N, k) for r in range(comb(N, k))] == xs


def test_roundtrip_random_S11():
    rnd = random.Random(1)
    mr = MixedRadix(37, 6, 7)
    assert mr.size == 16_273_488
    for _ in range(20000):
        z = rnd.randrange(mr.size)
        x, C = mr.decode(z)
        assert mr.encode(x, C) == z


def test_delta_z_congruent_delta_C_by_construction():
    rnd = random.Random(2)
    mr = MixedRadix(37, 6, 7)
    for _ in range(20000):
        z1, z2 = rnd.randrange(mr.size), rnd.randrange(mr.size)
        (_, C1), (_, C2) = mr.decode(z1), mr.decode(z2)
        assert (z2 - z1 - (C2 - C1)) % 7 == 0
        assert mr.C_of(z1) == C1


def test_domain_checked():
    import pytest
    with pytest.raises(ValueError):
        rank_colex((3, 3, 4, 5, 6, 7), 37)
    with pytest.raises(ValueError):
        MixedRadix(37, 6, 7).encode((1, 2, 3, 4, 5, 6), 8)


def test_raw_data_columns_reproduced():
    """Every row of the raw CSV: rank and z recomputed here equal the file's own columns."""
    import csv
    n = 0
    with open(data.CSV_PATH, newline="") as f:
        for row in csv.DictReader(f):
            N, K = int(row["N_A"]), int(row["K"])
            x = tuple(sorted(int(row[c]) for c in data.COLS))   # obs map: 6-set -> chain
            C = int(row["Abc"])
            mr = MixedRadix(N, 6, K)
            assert rank_colex(x, N) == int(row["rank"])
            assert mr.encode(x, C) == int(row["z=K*rank+d"])
            assert mr.decode(int(row["z=K*rank+d"])) == (x, C)
            n += 1
    assert n == 4558


def test_no_combination_table_built():
    t = table(37, 6)
    assert len(t._t) == 38 and len(t._t[0]) == 7     # only (N+1)×(k+1) binomials are stored


def test_raw_order_anomaly_is_exactly_one_row():
    data.load()
    assert data.ANOMALIES == [("S4", 8316, (6, 12, 13, 31, 34, 33), (6, 12, 13, 31, 33, 34))]
