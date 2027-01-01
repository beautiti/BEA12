# Unit tests for the definitions used in V22 (run: python3 -m pytest -q s11_alphabet/tests).
# The exact fibre count and the inversion of Phi are checked against brute force over a whole small domain D(N_A, K).
import itertools, collections, importlib.util, pathlib, pytest

def m_of(y, N_A): return (y[0] - 1,) + tuple(y[k + 1] - y[k] for k in range(6)) + (N_A - y[6],)
def fibre_enum(y, N_A, K):   # same rule as V22.fibre, with N_A, K as parameters
    out = set()
    for c in set(y):
        if c > K: continue
        x = list(y); x.remove(c)
        if len(set(x)) == 6 and all(1 <= v <= N_A for v in x): out.add((tuple(x), c))
    return out

@pytest.mark.parametrize("N_A,K", [(9, 3), (10, 4), (11, 7)])
def test_fibre_size_equals_brute_force(N_A, K):
    pre = collections.defaultdict(set)
    for x in itertools.combinations(range(1, N_A + 1), 6):
        for c in range(1, K + 1): pre[m_of(sorted(list(x) + [c]), N_A)].add((x, c))
    for m, P in pre.items():
        y = [m[0] + 1]
        for k in range(1, 7): y.append(y[-1] + m[k])
        assert fibre_enum(y, N_A, K) == P
        assert 1 <= len(P) <= 7 and sum(m) == N_A - 1

@pytest.mark.parametrize("N_A,K", [(9, 3), (11, 7)])
def test_phi_is_a_bijection(N_A, K):
    seen = {}
    for x in itertools.combinations(range(1, N_A + 1), 6):
        for c in range(1, K + 1):
            y = sorted(list(x) + [c]); key = (m_of(y, N_A), y.index(c))
            assert key not in seen; seen[key] = (x, c)
            yb = [key[0][0] + 1]
            for k in range(1, 7): yb.append(yb[-1] + key[0][k])
            xb = list(yb); cb = xb.pop(key[1])
            assert (tuple(xb), cb) == (x, c)
