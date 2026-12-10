# V11: does merging C into QWERTY change the space?  Compares the space of (x, C) = (s, C), i.e. 31*Delta_6 x [7],
# with 36*Delta_7 and with the image of the merge map (x, C) -> m (and (x, C) -> (m, j)).
# Exact counting by formula, verified by brute force on smaller analogues (N, K) with the same construction.
import math, itertools
def formula(N, K, k=6):
    # image of (x, C) -> multiset y = x + {C}: (a) k+1 distinct values with at least one value <= K ; (b) one value v <= K doubled + k-1 others
    distinct = math.comb(N, k + 1) - math.comb(N - K, k + 1)
    doubled = K * math.comb(N - 1, k - 1)
    return distinct + doubled
for N, K, k in [(10, 3, 4), (12, 4, 5), (14, 5, 6)]:
    NN = N; pairs = set(); ms = set(); mj = set()
    for x in itertools.combinations(range(1, N + 1), k):
        for c in range(1, K + 1):
            y = sorted(list(x) + [c]); m = tuple([y[0] - 1] + [y[t + 1] - y[t] for t in range(k)] + [N - y[-1]])
            ms.add(m); mj.add((m, y.index(c))); pairs.add((x, c))
    print("analogue N=%d K=%d k=%d: |(x,C)| = %d ; |image of (m,j)| = %d ; |image of m| = %d ; formula = %d ; points of %d*Delta_%d = %d"
          % (N, K, k, len(pairs), len(mj), len(ms), formula(N, K, k), N - 1, k + 1, math.comb(N - 1 + k + 1, k + 1)))
N, K = 37, 7
print("\nSYSTEM SPACE (N=37, K=7):")
print("  |31*Delta_6 x [7]| = C(37,6) x 7 = %d  (affine dimension 6 + 1 = 7)" % (math.comb(37, 6) * 7))
print("  |36*Delta_7| = C(43,7) = %d  (affine dimension 7)" % math.comb(43, 7))
img = formula(37, 7)
print("  image of the merge (x, C) -> m inside 36*Delta_7: C(37,7) - C(30,7) + 7*C(36,5) = %d - %d + %d = %d  (%.4f of 36*Delta_7)"
      % (math.comb(37, 7), math.comb(30, 7), 7 * math.comb(36, 5), img, img / math.comb(43, 7)))
print("  (x, C) -> (m, j) is one-to-one: %d pairs map to %d distinct (m, j) (proved by the inverse: remove the j-th value of y)" % (math.comb(37, 6) * 7, math.comb(37, 6) * 7))
print("  (x, C) -> m alone is NOT one-to-one on the whole space: %d pairs -> %d points" % (math.comb(37, 6) * 7, img))
