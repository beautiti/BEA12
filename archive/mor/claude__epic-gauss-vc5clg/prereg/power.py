"""Exact power for the two generic confirmatory tests (prereg section 5).
Under H0 (independent, uniform draws over D) the consecutive-pair statistics are i.i.d.:
  overlap k=|x_t & x_t+1| ~ Hypergeometric(37,6,6); equality Abc_t+1==Abc_t ~ Bernoulli(1/7).
Exact arithmetic (fractions) for H0; power computed exactly under stated alternatives."""
from fractions import Fraction as F
from math import comb, log2
import sys
N, M, K = 37, 6, 7
alpha = F(5, 100); holm_first = alpha / 2          # Holm, 2 tests: smallest p compared to alpha/2
def pmf_overlap():
    return [F(comb(M, k) * comb(N - M, M - k), comb(N, M)) for k in range(M + 1)]
def convolve(p, n):
    out = [F(1)]
    for _ in range(n):
        new = [F(0)] * (len(out) + len(p) - 1)
        for i, a in enumerate(out):
            if a:
                for j, b in enumerate(p): new[i + j] += a * b
        out = new
    return out
def two_sided_region(dist, a):
    """Reject set: equal-tail, each tail <= a/2 (exact, conservative)."""
    lo, s = -1, F(0)
    while s + dist[lo + 1] <= a / 2: lo += 1; s += dist[lo]
    hi, s = len(dist), F(0)
    while s + dist[hi - 1] <= a / 2: hi -= 1; s += dist[hi]
    return lo, hi           # reject if T <= lo or T >= hi
def main(n_records):
    n = n_records - 1
    p0 = pmf_overlap()
    print(f"n_records={n_records} pairs={n} level per test (Holm worst case)={float(holm_first)}")
    print("H0 overlap pmf:", [str(x) for x in p0], " mean =", float(sum(k * p for k, p in enumerate(p0))))
    # C2: Abc repeats ~ Binomial(n,1/7)
    b0 = [F(comb(n, k)) * F(1, K) ** k * F(K - 1, K) ** (n - k) for k in range(n + 1)]
    lo, hi = two_sided_region(b0, holm_first)
    print(f"C2 reject if repeats <= {lo} or >= {hi}; exact size = {float(sum(b0[:lo+1]) + sum(b0[hi:])):.5f}")
    for q in [0.17, 0.20, 0.22, 0.25, 0.10, 0.08]:
        pw = sum(comb(n, k) * q ** k * (1 - q) ** (n - k) for k in range(n + 1) if k <= lo or k >= hi)
        print(f"  power if P(repeat)={q:.2f}: {pw:.3f}")
    # C1: sum of overlaps
    d0 = convolve(p0, n)
    lo, hi = two_sided_region(d0, holm_first)
    print(f"C1 reject if total overlap <= {lo} or >= {hi}; exact size = {float(sum(d0[:lo+1]) + sum(d0[hi:])):.5f}")
    # alternative: overlap pmf tilted exponentially, p_theta(k) ∝ p0(k) e^{theta k}
    import math
    for th in [0.1, 0.2, 0.3, -0.2, -0.3]:
        w = [float(p) * math.exp(th * k) for k, p in enumerate(p0)]; z = sum(w); pa = [x / z for x in w]
        da = [1.0]
        for _ in range(n):
            nd = [0.0] * (len(da) + 6)
            for i, a in enumerate(da):
                for j, b in enumerate(pa): nd[i + j] += a * b
            da = nd
        pw = sum(da[:lo + 1]) + sum(da[hi:])
        print(f"  power if mean overlap={sum(k*x for k,x in enumerate(pa)):.3f} (theta={th}): {pw:.3f}")
    print("MDL track: bits per record of the reference code = log2|D| =", log2(comb(N, M) * K))
if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 222)
