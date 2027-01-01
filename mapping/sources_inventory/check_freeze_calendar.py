"""Owner-side question G2/G3/G4 (05_UNIT_MAP א.6–א.7, reviewer text recorded as system fact): are the 232 calendar events
(144 added + 88 replaced) the same records as the 232 freezes (C_{n+1} = C_n)? Computed side by side, all three relations
G4.1 (equality), G4.2 (partial inclusion), G4.3 (independence) are just reported as counts — no decision taken.
Class rule = SMF def. 2.6 (week starts civil Saturday; regular = on a nominal slot Tue/Sat; non-nominal records by date:
first `missing` are replaced, rest added). Also B5: dof distribution on all S11 (same dof reading as check_w328.py)."""
import csv, datetime as dt, collections as co
R = [r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment'] == 'S11']
for r in R: r['d'] = dt.date.fromisoformat(r['date']); r['C'] = int(r['Abc'])
wk = co.defaultdict(list)
for i, r in enumerate(R): wk[r['d'].toordinal() - ((r['d'].weekday() + 2) % 7)].append(i)
cls = {}
for w, idx in wk.items():
    nom = [i for i in idx if R[i]['d'].weekday() in (1, 5)]; other = sorted((i for i in idx if i not in nom), key=lambda i: R[i]['d'])
    missing = 2 - len({R[i]['d'].weekday() for i in nom})
    for i in nom: cls[i] = 'regular'
    for k, i in enumerate(other): cls[i] = 'replaced' if k < missing else 'added'
print('classes', co.Counter(cls.values()))
frz = {i for i in range(1, len(R)) if R[i]['C'] == R[i - 1]['C']}
cal = {i for i in cls if cls[i] != 'regular'}
add = {i for i in cls if cls[i] == 'added'}; rep = {i for i in cls if cls[i] == 'replaced'}
print('freezes (target record n+1):', len(frz), '| calendar events:', len(cal), '| intersection:', len(frz & cal), '| freezes on regular records:', len(frz - cal))
print('freeze ∩ added:', len(frz & add), 'of', len(add), '| freeze ∩ replaced:', len(frz & rep), 'of', len(rep))
print('expected intersection if independent: %.1f' % (len(frz) * len(cal) / len(R)))
X = lambda r: [int(r[c]) for c in 'Q W E R T y'.split()]
def dof(r):
    x = [0] + X(r) + [38]; return sum((x[k] - 1 > x[k - 1]) + (x[k] + 1 < x[k + 1]) for k in range(1, 7)) + (r['C'] > 1) + (r['C'] < 7)
print('B5 dof S11', dict(sorted(co.Counter(dof(r) for r in R).items())))
