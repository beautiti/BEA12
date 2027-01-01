"""d08 - sparse polynomial: k = 20, k = 50, or both?
Criterion (law vs memorisation, counted in symbols of F_37, no measure): a k-term law of degree <= d for one target coordinate
is described by its k coefficients plus the name of its support among the M_d = C(8+d,d) monomials, i.e.
  L(k) = k + ceil(log_37 C(M_d, k))  symbols,
while the data it reproduces are n = 1748 symbols. The law compresses (is not a memorisation) iff L(k) < n.
k_max(d) = the largest k with L(k) < n. Every class "at most k terms" contains every class with fewer terms."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
import math

S = load_s11(); n = len(S) - 1
print('transitions n =', n)
def symbols(N):            # smallest t with 37^t >= N (exact integer arithmetic)
    t, q = 0, 1
    while q < N:
        q *= 37; t += 1
    return t
for d in range(2, 8):
    M = comb(8 + d, d)
    L = lambda k: min(k, M) + symbols(comb(M, min(k, M)))
    kmax = max(k for k in range(1, min(M, n) + 1) if L(k) < n)
    note = ' (k=50 > M: "at most 50 terms" = all M monomials = the dense class)' if M < 50 else ''
    print(f'd={d}: monomials M={M:5d}; L(20)={L(20):4d}; L(50)={L(50):4d}; both < n: {L(20) < n and L(50) < n}; '
          f'k_max(d) = {kmax} (L(k_max)={L(kmax)}, L(k_max+1)={L(kmax + 1) if kmax < M else "-"}){note}')
print()
print('DECISION: the criterion itself fixes the class: a k-term law is a law (not a memorisation) for every k <= k_max(d)')
print('computed above. 20 and 50 are both inside it, and "at most 50 terms" contains "at most 20 terms". Restricting the search')
print('to k <= 50 would make the class narrower than the criterion allows, so the sparse class is k <= k_max(d) for each degree')
print('(for d <= 5 that is the dense class itself). Every law found is reported with its actual k and L(k).')
