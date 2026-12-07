"""Raw checks: population SYS (FACTS_sC_SPACE, STATIC_IDENTITY_FINAL: 'all QWERTY ≤ 37 and Abc ≤ 7'), and STEP_3 (added records
along id). Class rule for S11 = SMF def. 2.6 (as in check_freeze_calendar.py)."""
import csv, datetime as dt, collections as co
R = list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
X = lambda r: [int(r[c]) for c in 'Q W E R T y'.split()]
SYS = [r for r in R if max(X(r)) <= 37 and int(r['Abc']) <= 7]
print('SYS', len(SYS), '| excluded', len(R) - len(SYS), '| outside 31Δ6 (max>37):', sum(max(X(r)) > 37 for r in R), '| C>7 among the rest:', sum(max(X(r)) <= 37 and int(r['Abc']) > 7 for r in R))
print('by regime', dict(co.Counter(r['segment'] for r in SYS).most_common()))
print('C counts', dict(sorted(co.Counter(int(r['Abc']) for r in SYS).items())), '| C in x', sum(int(r['Abc']) in X(r) for r in SYS))
s = lambda x: tuple([x[0] - 1] + [b - a - 1 for a, b in zip(x, x[1:])] + [37 - x[-1]])
S = [s(sorted(X(r))) for r in SYS]; print('Σs=31 all:', all(sum(v) == 31 for v in S), '| distinct s', len(set(S)), '| min s_i dist', dict(sorted(co.Counter(min(v) for v in S).items())))
print('distinct (s,C)', len({(v, r['Abc']) for v, r in zip(S, SYS)}))
S11 = [r for r in R if r['segment'] == 'S11']
for r in S11: r['d'] = dt.date.fromisoformat(r['date'])
wk = co.defaultdict(list)
for i, r in enumerate(S11): wk[r['d'].toordinal() - ((r['d'].weekday() + 2) % 7)].append(i)
cls = {}
for w, idx in wk.items():
    nom = [i for i in idx if S11[i]['d'].weekday() in (1, 5)]; oth = sorted((i for i in idx if i not in nom), key=lambda i: S11[i]['d'])
    miss = 2 - len({S11[i]['d'].weekday() for i in nom})
    for k, i in enumerate(oth): cls[i] = 'replaced' if k < miss else 'added'
add = sorted(i for i in cls if cls[i] == 'added'); rep = sorted(i for i in cls if cls[i] == 'replaced')
print('added by year', dict(sorted(co.Counter(S11[i]['d'].year for i in add).items())))
print('first added id', S11[add[0]]['id'], '| last', S11[add[-1]]['id'], '| ids of added between 2435 and 2880:', [S11[i]['id'] for i in add if 2435 <= int(S11[i]['id']) <= 2880])
print('replaced by year', dict(sorted(co.Counter(S11[i]['d'].year for i in rep).items())))
