"""Where the system acts: P = (s, C)-part x h-part, with h = (phase, interval).
  (s, C) -> point of 36*Delta_7 with the mark of C (injective, structure_Ch P5): |Delta x [7]| points.
  h -> (phi, Delta) in Z/7 x [1, Delta_max] (cylinder), Delta_max = the largest observed interval.
Computed: |P|, the observed orbit segment inside P, and the bound it gives for any deterministic map f on P:
a map on a finite set has an eventually periodic orbit (transient + period <= |P|); the observed segment visits
1748 distinct points of one orbit, so transient + period >= 1748."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'structure_Ch'))
from dlib import *
S = load_s11(); X, C, W, G = arrays(S); n = len(S)
dates = [d for d, _, _ in S]
Dl = [(dates[t] - dates[t - 1]).days for t in range(1, n)]
phi = [(d.weekday() - 1) % 7 for d in dates]
J = {tuple(G[t].tolist()) + (int(C[t]), phi[t], Dl[t - 1]) for t in range(1, n)}
sc = comb(37, 6) * 7
dmax = max(Dl)
P = sc * 7 * dmax
print('(s, C)-part: points of 36*Delta_7 x [7] that are images of Delta x [7]:', sc)
print('h-part: Z/7 x [1,', dmax, '] :', 7 * dmax, 'points')
print('|P| =', sc, 'x', 7 * dmax, '=', P)
print('observed: one orbit segment of', len(J), 'distinct points of P (all distinct:', len(J) == n - 1, ')')
print('any deterministic f: P -> P has every orbit eventually periodic with transient + period <= |P| =', P,
      '; the observed segment forces transient + period >=', len(J))
