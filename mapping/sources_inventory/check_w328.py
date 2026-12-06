"""Raw checks of owner units U5, U6, U11, U12 (05_UNIT_MAP part ב, 'המידע שמסרת') and B12b. Window W328 is NOT defined in
that document; tried here as the LAST 328 records of S11 (my assumption, labelled) — owner sentence O19: 'יצרתי חלון של 328'.
dof (U9): number of ±1 moves of a single coordinate that stay inside the local bound x(k-1)+1 ≤ x(k) ≤ x(k+1)-1 (x0=0, x7=38)
plus ABC ±1 inside 1..7 (U10: ABC at most 2)."""
import csv, datetime as dt, collections as co
R = [r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment'] == 'S11']
W = R[-328:]; print('W328 from', W[0]['date'], W[0]['id'], 'to', W[-1]['date'])
X = lambda r: [int(r[c]) for c in 'Q W E R T y'.split()]
for k, c in enumerate('Q W E R T y Abc'.split()): print(c, min(int(r[c]) for r in W), max(int(r[c]) for r in W), end=' | ')
print()
A = [int(r['Abc']) for r in W]; print('ABC=1:', A.count(1), 'ABC=7:', A.count(7), '-> can go down', len(A) - A.count(1), 'can go up', len(A) - A.count(7))
def dof(r):
    x = [0] + X(r) + [38]; d = sum((x[k] - 1 > x[k - 1]) + (x[k] + 1 < x[k + 1]) for k in range(1, 7)); a = int(r['Abc'])
    return d + (a > 1) + (a < 7), d
print('dof incl ABC', dict(sorted(co.Counter(dof(r)[0] for r in W).items())))
print('dof x only  ', dict(sorted(co.Counter(dof(r)[1] for r in W).items())))
def nominal(a, b):
    h = (dt.date.fromisoformat(b['date']) - dt.date.fromisoformat(a['date'])).days; wa, wb = dt.date.fromisoformat(a['date']).weekday(), dt.date.fromisoformat(b['date']).weekday()
    return (wa == 1 and wb == 5 and h == 4) or (wa == 5 and wb == 1 and h == 3)
print('W328 transitions nominal/shifted:', sum(nominal(a, b) for a, b in zip(W, W[1:])), sum(not nominal(a, b) for a, b in zip(W, W[1:])))
def m(r):
    y = sorted(X(r) + [int(r['Abc'])]); return [y[0] - 1] + [b - a for a, b in zip(y, y[1:])] + [37 - y[-1]]
def g(r):
    x = X(r); return [x[0] - 1] + [b - a - 1 for a, b in zip(x, x[1:])] + [37 - x[-1]]
print('S11 min slack s=0 (gap vector g of x):', sum(min(g(r)) == 0 for r in R), '| m has a 0:', sum(min(m(r)) == 0 for r in R), 'of', len(R))
