"""Raw checks of SYSTEM_MAP.md (angel33/system_map, blob 7e3c4edca9). Input: S-partition raw input (Q..y as stored in xlsx)."""
import csv, datetime as dt, collections as co
R = list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
WD = 'Mon Tue Wed Thu Fri Sat Sun'.split()
for r in R: r['d'] = dt.date.fromisoformat(r['date']); r['xl'] = [int(r[c]) for c in 'Q W E R T y'.split()]; r['x'] = set(r['xl']); r['C'] = int(r['Abc'])
print('not ascending as stored:', [(r['date'], r['xl']) for r in R if r['xl'] != sorted(r['xl']) or len(r['x']) < 6])
T = [(a, b) for a, b in zip(R, R[1:]) if a['segment'] == b['segment']]
ov = co.defaultdict(co.Counter)
for a, b in T: ov[a['segment']][len(a['x'] & b['x'])] += 1
for k in sorted(ov, key=lambda s: int(s[1:])): print('overlap', k, dict(sorted(ov[k].items())))
for k, K in (('S9', 10), ('S10', 8), ('S11', 7)):
    tt = [(a, b) for a, b in T if a['segment'] == k]
    print(k, 'C same', sum(a['C'] == b['C'] for a, b in tt), 'C_{n+1} in x_n', sum(b['C'] in a['x'] for a, b in tt), 'dC mod K', dict(sorted(co.Counter((b['C'] - a['C']) % K for a, b in tt).items())))
s11 = [r for r in R if r['segment'] == 'S11']
for w in (1, 5, 3): print('S11 C on', WD[w], dict(sorted(co.Counter(r['C'] for r in s11 if r['d'].weekday() == w).items())))
print('S11 weekdays', co.Counter(WD[r['d'].weekday()] for r in s11).most_common())
yr = co.Counter(r['d'].year for r in R); print('per year 1969-1999 range', min(yr[y] for y in range(1969, 2000)), max(yr[y] for y in range(1969, 2000)), '| 2000', yr[2000], '| 2001-05', min(yr[y] for y in range(2001, 2006)), max(yr[y] for y in range(2001, 2006)), '| 2006-26', min(yr[y] for y in range(2006, 2027)), max(yr[y] for y in range(2006, 2027)))
hov = co.defaultdict(co.Counter)
for a, b in zip(R, R[1:]): hov[(b['d'] - a['d']).days][len(a['x'] & b['x'])] += 1
for h in (2, 3, 4, 7): print('h', h, dict(sorted(hov[h].items())))
print('type I C in x:', sum(r['C'] in r['x'] for r in R if int(r['segment'][1:]) not in (2, 9, 10, 11)), 'of', sum(1 for r in R if int(r['segment'][1:]) not in (2, 9, 10, 11)))
hov = co.defaultdict(co.Counter)
for a, b in T: hov[(b['d'] - a['d']).days][len(a['x'] & b['x'])] += 1
for h in (2, 3, 4, 7): print('in-regime h', h, dict(sorted(hov[h].items())))
