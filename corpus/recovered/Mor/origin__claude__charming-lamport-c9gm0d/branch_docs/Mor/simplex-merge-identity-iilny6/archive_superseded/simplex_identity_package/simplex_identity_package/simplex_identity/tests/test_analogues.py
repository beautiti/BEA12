# Unit tests on small analogues (N values, K values of C, k regular values): every space is enumerated completely.
# Run:  python3 -m pytest -q simplex_identity/tests   or   python3 -I simplex_identity/tests/test_analogues.py
import itertools, math, collections
CASES = [(8, 2, 3), (10, 3, 4), (12, 4, 5), (14, 5, 6), (16, 5, 6)]
def merge(x, c, N):
    y = sorted(list(x) + [c]); return tuple([y[0] - 1] + [y[t + 1] - y[t] for t in range(len(y) - 1)] + [N - y[-1]]), y.index(c)
def in_S(m, K):                                     # Corollary 2.1, general (N, K, k)
    if m[0] > K - 1: return False
    inner = m[1:-1]; z = [t for t, v in enumerate(inner, 1) if v == 0]
    return len(z) <= 1 and (not z or sum(m[:z[0]]) <= K - 1)
def run(N, K, k):
    pairs = [(x, c) for x in itertools.combinations(range(1, N + 1), k) for c in range(1, K + 1)]
    img = collections.Counter(); mj = set()
    for x, c in pairs:
        m, j = merge(x, c, N); img[m] += 1; mj.add((m, j))
        assert j == sum(v < c for v in x)                                          # piecewise index
    S = {m for m in img}
    allm = {tuple([y[0] - 1] + [y[t + 1] - y[t] for t in range(k)] + [N - y[-1]]) for y in itertools.combinations_with_replacement(range(1, N + 1), k + 1)}
    return pairs, img, mj, S, allm
def test_image_formula_and_characterisation():
    for N, K, k in CASES:
        pairs, img, mj, S, allm = run(N, K, k)
        assert len(S) == math.comb(N, k + 1) - math.comb(N - K, k + 1) + K * math.comb(N - 1, k - 1)       # Prop. 2.2
        assert S == {m for m in allm if in_S(m, K)}                                                        # Cor. 2.1
        assert len(allm) == math.comb(N + k, k + 1)                                                        # lattice points of (N-1)*Delta_{k+1}
def test_injectivity_and_fibres():
    for N, K, k in CASES:
        pairs, img, mj, S, allm = run(N, K, k)
        assert len(mj) == len(pairs) == K * math.comb(N, k)                                                # Theorem 3 (ii)
        assert sum(img.values()) == len(pairs)
        for m, cnt in img.items():                                                                         # Theorem 3 (i)
            y = [1 + sum(m[:t]) for t in range(1, k + 2)]
            assert cnt == (1 if len(set(y)) < len(y) else sum(v <= K for v in y))
if __name__ == "__main__":
    test_image_formula_and_characterisation(); test_injectivity_and_fibres()
    print("analogue tests passed for (N, K, k) in", CASES)
