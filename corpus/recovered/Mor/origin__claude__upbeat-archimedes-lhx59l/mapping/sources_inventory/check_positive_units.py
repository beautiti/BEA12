"""Raw checks of 01_POSITIVE_UNITS_v2 part ב (NP5, NP6, NP8, NP11). Input S-partition raw input, S11.
NP11 reading (mine): pairs i<j (time order) with x_i ≤ x_j componentwise = comparable pairs; height = longest such chain;
LIS/LDS of z = 7·colex(x)+C−1 over time."""
import csv, datetime as dt, collections as co, math, itertools as it, bisect
from pyluach import dates
R = [r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment'] == 'S11']
X = [[int(r[c]) for c in 'Q W E R T y'.split()] for r in R]; C = [int(r['Abc']) for r in R]; D = [dt.date.fromisoformat(r['date']) for r in R]
thu = co.Counter(d.year for d in D if d.weekday() == 3); print('Thursday records by year', dict(sorted(thu.items())))
print('records not Tue/Sat/Thu:', sum(d.weekday() not in (1, 5, 3) for d in D))
h = dates.HebrewDate.from_pydate(D[-1] + dt.timedelta(days=1)); print('last record', D[-1], 'variant B Hebrew date', h.hebrew_date_string(), '| festival:', h.festival(israel=True, include_working_days=True))
lo = [min(x[k] for x in X) for k in range(6)]; hi = [max(x[k] for x in X) for k in range(6)]
box = sum(1 for x in it.combinations(range(1, 38), 6) if all(lo[k] <= x[k] <= hi[k] for k in range(6)))
print('observed box', list(zip(lo, hi)), 'combos', box, 'states', box * 7)
z = [7 * sum(math.comb(x[k] - 1, k + 1) for k in range(6)) + c - 1 for x, c in zip(X, C)]
def lis(s):
    t = []
    for v in s:
        i = bisect.bisect_left(t, v); t[i:i + 1] = [v]
    return len(t)
print('LIS z', lis(z), 'LDS z', lis([-v for v in z]))
n = len(X); le = lambda a, b: all(p <= q for p, q in zip(a, b))
pairs = 0; best = [1] * n
for j in range(n):
    for i in range(j):
        if le(X[i], X[j]): pairs += 1; best[j] = max(best[j], best[i] + 1)
print('comparable pairs (i<j, x_i<=x_j)', pairs, 'height (longest chain, elements)', max(best))
back = sum(1 for j in range(n) for i in range(j) if le(X[j], X[i]) and X[i] != X[j])
print('comparable pairs time-forward', pairs, 'backward', back, 'fraction forward %.6f' % (pairs / (pairs + back)))
for off in range(7): print('Σx mod 7 + %d == C:' % off, sum((sum(x) + off) % 7 == c % 7 for x, c in zip(X, C)), end='; ')
print()
