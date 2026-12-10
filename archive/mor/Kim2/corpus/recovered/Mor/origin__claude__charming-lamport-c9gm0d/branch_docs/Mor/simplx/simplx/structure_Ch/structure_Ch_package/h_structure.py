"""Geometric and algebraic structure of h = the INTERVAL of days (user's definition: the day gap between Tuesday and Saturday),
together with its PHASE, anchored at Tuesday (Tuesday = phase 0). Computed on all S11 observations.

Definitions (from the user's text):
  phase   phi_t  = day offset of observation t from Tuesday, in Z/7 (Tue=0, Wed=1, Thu=2, Fri=3, Sat=4, Sun=5, Mon=6)
  interval Delta_t = number of days from observation t-1 to observation t (the interval that precedes observation t)
  h_t     = the arc (phi_(t-1), Delta_t): starts at the phase of the previous observation, has length Delta_t
  nominal: from Tuesday the interval is 4 (to Saturday); from Saturday it is 3 (to Tuesday); 4 + 3 = 7

Statements computed:
  G1 (shape)   arcs live on Z/7 x Z>=1: a discrete cylinder (circle of 7 phases x lengths). Bounded by the observed maximum length.
  G2 (law of the cylinder) the end of an arc is phi + Delta (mod 7): phi_t = phi_(t-1) + Delta_t (mod 7) on every observation.
  A1 (algebra) arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7:
               objects = phases, arrows = lengths, composition = addition, the end map Delta -> Delta mod 7 is a homomorphism.
  A2 the nominal cycle: (0,4) then (4,3) = (0,7), a loop at Tuesday of length 7 (one week). (4,3) and (3,4) differ by rotation.
  G3 the nominal week as a lattice point: the composition (4,3) of 7 -> (4-1, 3-1) = (3,2) in 5*Delta_1.
  N1 deviation from the nominal of the PHASE (user's rule): delta_t = Delta_t - nominal(phi_(t-1)), defined where the arc
     starts at a phase that has a nominal (Tuesday or Saturday). Arcs starting at other phases have no nominal in the definition.
  W1 weeks as lattice points (user's note): a Tuesday-to-Tuesday loop of length 7 splits into k arcs = a composition of 7 =
     a lattice point of (7-k)*Delta_(k-1); the sequence of these weeks is a path."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
from collections import Counter
from math import comb

S = load_s11(); n = len(S)
dates = [d for d, _, _ in S]
phi = [(d.weekday() - 1) % 7 for d in dates]           # Monday=0 in Python -> Tuesday = 0
names = ['Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun', 'Mon']
Delta = [None] + [(dates[t] - dates[t - 1]).days for t in range(1, n)]
arcs = [(phi[t - 1], Delta[t]) for t in range(1, n)]
print('observations:', n, '; arcs h_t = (phase of previous observation, interval):', len(arcs))
print('phases that occur:', {names[k]: v for k, v in sorted(Counter(phi).items())})
print('intervals that occur:', dict(sorted(Counter(Delta[1:]).items())))
Dmax = max(Delta[1:])
print(f'G1. shape: arcs lie in Z/7 x [1, {Dmax}] (a discrete cylinder: 7 phases x {Dmax} lengths = {7*Dmax} lattice points);',
      'distinct arcs observed:', len(set(arcs)))
g2 = all((phi[t - 1] + Delta[t]) % 7 == phi[t] for t in range(1, n))
print('G2. end of every arc = phase of the next observation, phi_t = phi_(t-1) + Delta_t (mod 7), on all', n - 1, 'arcs:', g2)
comp_ok = all(((phi[t - 1] + Delta[t] + Delta[t + 1]) % 7 == phi[t + 1]) for t in range(1, n - 1))
print('A1. composition (phi, a) then (phi + a, b) = (phi, a + b) checked on all', n - 2, 'consecutive pairs of arcs:', comp_ok)
hom = all(((a + b) % 7) == ((a % 7 + b % 7) % 7) for a in range(1, Dmax + 1) for b in range(1, Dmax + 1))
print(f'    the end map length -> length mod 7 is additive on all pairs of lengths 1..{Dmax}:', hom)
print('A2. nominal arcs: (Tue,4) ends at', names[(0 + 4) % 7], '; (Sat,3) ends at', names[(4 + 3) % 7],
      '; composed: (Tue, 4+3) = (Tue, 7), a loop of length', 4 + 3)
print('    observed arcs (Tue,4):', arcs.count((0, 4)), '; (Sat,3):', arcs.count((4, 3)))
print('    rotation: the arc partition {(Tue,4),(Sat,3)} rotated by 3 days is', [(names[(p + 3) % 7], l) for p, l in ((0, 4), (4, 3))],
      '-> (3,4) read from Tuesday; anchoring at Tuesday separates (4,3) from (3,4)')
print('G3. nominal week (4,3) -> lattice point', (4 - 1, 3 - 1), 'of 5*Delta_1 = {(a,b): a+b = 5}:', (4 - 1) + (3 - 1) == 5)
# N1: deviation from the nominal of the phase
nominal = {0: 4, 4: 3}
dev = Counter(); outside = Counter()
for p, l in arcs:
    if p in nominal:
        dev[(names[p], l - nominal[p])] += 1
    else:
        outside[names[p]] += 1
print('N1. deviation delta = interval - nominal(start phase), for arcs that start on Tue (nominal 4) or Sat (nominal 3):')
for k in sorted(dev):
    print(f'      start {k[0]}, delta = {k[1]:+d}: {dev[k]}')
print('    arcs starting on a phase without a nominal (not Tue/Sat):', dict(outside), '; total', sum(outside.values()))
# W1: weeks as lattice points: Tuesday observations exactly 7 days apart, split by the observations in between
tue = [t for t in range(n) if phi[t] == 0]
weeks = []
for a, b in zip(tue, tue[1:]):
    if (dates[b] - dates[a]).days == 7:
        weeks.append(tuple(Delta[t] for t in range(a + 1, b + 1)))
wc = Counter(weeks)
print('W1. Tuesday-to-Tuesday loops of exactly 7 days:', len(weeks), 'of', len(tue) - 1, 'consecutive Tuesday pairs')
print('    every loop is a composition of 7:', all(sum(w) == 7 for w in weeks))
for w, c in wc.most_common():
    k = len(w)
    print(f'      composition {w}: {c} weeks -> lattice point {tuple(a - 1 for a in w)} of {7 - k}*Delta_{k - 1}'
          f' ({comb(6, k - 1)} points)')
gap_pairs = len(tue) - 1 - len(weeks)
print('    consecutive Tuesday observations more than 7 days apart (at least one Tuesday has no observation):', gap_pairs)
