"""Geometric and algebraic structure of h = the day gaps of the week between Tuesday and Saturday (user's definition),
with the user's anchoring: the week starts on Tuesday. Computed on S11 (dates of all 1749 states).
H1  day gaps between consecutive observations, and the nominal week: Tue -> Sat = 4 days, Sat -> Tue = 3 days, total 7.
H2  geometry: an anchored week with k observations is a composition (a_1..a_k) of 7 with a_i >= 1; (a_i - 1) is a lattice point of
    (7-k)*Delta_(k-1). For k = 2: (a_1 - 1, a_2 - 1) in 5*Delta_1 (6 points). All compositions of 7 <-> cut sets in {1..6}
    <-> vertices of the cube {0,1}^6 (Boolean lattice B_6): 2^6 = 64 compositions.
H3  algebra: B_6 is a lattice under union/intersection of cut sets (= common refinement / coarsening); Z/7 acts on observation-day
    sets by rotation, and (4,3), (3,4) lie in one orbit (rotation), which is why anchoring at Tuesday is needed.
H4  data: each S11 week (Tuesday..Monday) -> its observation-day set S (offsets 0..6 from Tuesday). Counted: weeks, weeks whose
    set contains Tuesday (the anchor), weeks without observations, and every set that occurs.
H5  per observation: the observation is a marked part of its week's composition (week h, phase = index of the part)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
from collections import Counter
from itertools import combinations
import datetime

S = load_s11(); n = len(S)
dates = [d for d, _, _ in S]
gaps = [(dates[t + 1] - dates[t]).days for t in range(n - 1)]
print('H1. day gaps between consecutive S11 observations:', dict(sorted(Counter(gaps).items())))
tue_sat = sum(1 for t in range(n - 1) if dates[t].weekday() == 1 and dates[t + 1].weekday() == 5 and gaps[t] == 4)
sat_tue = sum(1 for t in range(n - 1) if dates[t].weekday() == 5 and dates[t + 1].weekday() == 1 and gaps[t] == 3)
print('    Tue -> Sat with gap 4:', tue_sat, '; Sat -> Tue with gap 3:', sat_tue, '; nominal week (4,3), 4 + 3 =', 4 + 3)
# H2 geometry
comps = []
for k in range(1, 8):
    for cuts in combinations(range(1, 7), k - 1):
        b = (0,) + cuts + (7,)
        comps.append(tuple(b[i + 1] - b[i] for i in range(k)))
print('H2. compositions of 7 (anchored):', len(comps), '= 2^6 =', 2 ** 6)
for k in range(1, 8):
    ck = [c for c in comps if len(c) == k]
    pts = {tuple(a - 1 for a in c) for c in ck}
    print(f'    k={k} parts: {len(ck)} compositions = lattice points of {7-k}*Delta_{k-1}: {len(pts) == comb(7 - 1, k - 1)} (C(6,{k-1}) = {comb(6, k-1)})')
print('    k=2 lattice points (a1-1, a2-1) in 5*Delta_1:', sorted(tuple(a - 1 for a in c) for c in comps if len(c) == 2))
# H3 algebra: cut sets, lattice operations, rotation orbit
cut = lambda c: frozenset(sum(c[:i]) for i in range(1, len(c)))
comp_of = lambda cs: tuple(b - a for a, b in zip((0,) + tuple(sorted(cs)), tuple(sorted(cs)) + (7,)))
allcuts = {cut(c) for c in comps}
closed = all(cut(comp_of(a | b)) in allcuts and cut(comp_of(a & b)) in allcuts for a in allcuts for b in allcuts)
print('H3. cut sets of all 64 compositions = all subsets of {1..6}:', allcuts == {frozenset(s) for k in range(7) for s in combinations(range(1, 7), k)},
      '; closed under union (meet = common refinement) and intersection (join = coarsening):', closed)
rot = lambda Sset, r: frozenset((v + r) % 7 for v in Sset)
S43 = frozenset({0, 4})        # Tue (offset 0) and Sat (offset 4): composition (4,3)
S34 = frozenset({0, 3})        # composition (3,4)
orbit = {rot(S43, r) for r in range(7)}
print('    observation-day set of (4,3) = {0,4}; of (3,4) = {0,3}; same Z/7 orbit:', S34 in orbit, '; orbit size:', len(orbit),
      '; rotation taking {0,4} to {0,3}: r =', [r for r in range(7) if rot(S43, r) == S34])
print('    anchoring (offset 0 = Tuesday must be a observation day) picks one representative per orbit containing 0:',
      sorted(sorted(s) for s in orbit if 0 in s))
# H4 data: weeks anchored at Tuesday
first_tue = dates[0] - datetime.timedelta(days=(dates[0].weekday() - 1) % 7)
weeks = {}
for d in dates:
    wk = (d - first_tue).days // 7
    weeks.setdefault(wk, set()).add((d - first_tue).days % 7)
nweeks = (dates[-1] - first_tue).days // 7 + 1
with_observations = len(weeks)
anchored = sum(1 for s in weeks.values() if 0 in s)
print('H4. Tuesday-anchored weeks spanned by S11:', nweeks, '; weeks with at least one observation:', with_observations,
      '; weeks with no observation:', nweeks - with_observations)
print('    weeks whose observation-day set contains Tuesday (anchor defined):', anchored, '; not containing Tuesday:', with_observations - anchored)
sets = Counter(tuple(sorted(s)) for s in weeks.values())
names = ['Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun', 'Mon']
print('    every observation-day set that occurs (offsets from Tuesday), with the anchored composition when Tuesday is in the set:')
for s, c in sorted(sets.items(), key=lambda kv: -kv[1]):
    compo = comp_of(set(s) - {0}) if 0 in s else None
    print(f'      {[names[v] for v in s]}: {c} weeks; composition {compo}')
# H5 per observation: (week composition, marked part)
phase = Counter()
for d in dates:
    wk = (d - first_tue).days // 7; off = (d - first_tue).days % 7
    s = sorted(weeks[wk])
    phase[(tuple(s), s.index(off))] += 1
print('H5. observations as marked parts of their week: distinct (observation-day set, part index) pairs:', len(phase),
      '; observations in nominal weeks {Tue,Sat}: part 0 (Tue)', phase[((0, 4), 0)], ', part 1 (Sat)', phase[((0, 4), 1)])
print('    observations:', n, '; weeks with observations:', with_observations, '-> h is a function of the week, not of the observation; a observation is (h, phase)')
# H6 the observation-day set without anchor: a subset of Z/7 = a vertex of the cube {0,1}^7 (Boolean lattice B_7), with Z/7 rotating it
allsub = [frozenset(s) for k in range(8) for s in combinations(range(7), k)]
orbits = {min(tuple(sorted(rot(s, r))) for r in range(7)) for s in allsub}
print('H6. subsets of Z/7:', len(allsub), '(= 2^7); containing offset 0 (Tuesday):', sum(0 in s for s in allsub),
      '(= 2^6, the anchored ones = compositions of 7); rotation orbits (necklaces):', len(orbits))
unanch = [s for s in weeks.values() if 0 not in s]
print('    S11 weeks whose set has no Tuesday:', len(unanch), '-> for these the Tuesday anchor gives no composition; their set is a',
      'vertex of {0,1}^7 outside the anchored face {offset 0 = 1}')
