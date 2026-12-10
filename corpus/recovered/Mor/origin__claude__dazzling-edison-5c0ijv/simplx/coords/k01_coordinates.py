"""k01 - build the coordinates of every S11 state directly from the raw file, and prove each one exists (is well defined).
  S = the set of the 6 values in columns Q,W,E,R,T,y            (sorted: S1<...<S6)
  C = column Abc
  w = number of days since the PREVIOUS draw in the full raw file (w_t = date_t - date_{t-1})
  phase = weekday of the draw (time stays an index: t = 1..1749 in date order; it is NOT a coordinate)
  Tuesday-anchored week: for every week [Tue, next Tue) the draw days, and the composition of 7 they define.
Existence = for every S11 row: 6 integers, pairwise distinct, in 1..N (N = max value in S11), Abc integer, and a predecessor
draw exists with a strictly earlier date. Self-contained: reads ../data/jspreadsheet.xlsx and ../data/stage2_colex_formal.csv."""
import os, csv, datetime, warnings
from collections import Counter
warnings.filterwarnings('ignore')
import openpyxl
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0:
        print('header:', r[:9]); continue
    if r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), [int(v) for v in r[2:8]], int(r[8]), int(r[0])))
rows.sort()
seg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
print('raw rows:', len(rows), '; dates distinct:', len({r[0] for r in rows}) == len(rows))
idx = [i for i, r in enumerate(rows) if seg[r[0].isoformat()] == 'S11']
print('S11 rows:', len(idx), '; contiguous block in date order:', idx == list(range(idx[0], idx[-1] + 1)),
      '; first', rows[idx[0]][0], '; last', rows[idx[-1]][0])
N = max(max(rows[i][1]) for i in idx)
print('N = max value of Q..y in S11:', N, '; min value:', min(min(rows[i][1]) for i in idx))
DAY = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
ok_S = ok_C = ok_w = 0
table = []
for i in idx:
    d, q, a, rid = rows[i]
    S = sorted(q)
    eS = len(set(q)) == 6 and all(1 <= v <= N for v in q)
    eC = isinstance(a, int)
    w = (d - rows[i - 1][0]).days if i > 0 else None
    ew = w is not None and w > 0
    ok_S += eS; ok_C += eC; ok_w += ew
    table.append((d, S, a, w, DAY[d.weekday()], rows[i - 1][0]))
n = len(idx)
print(f'EXISTENCE: S well defined (6 distinct integers in 1..{N}) on {ok_S}/{n}; C integer on {ok_C}/{n}; w>0 defined on {ok_w}/{n}')
print('predecessor of the first S11 state:', table[0][5], '(last draw before S11) -> w_1 =', table[0][3])
print('C values:', dict(sorted(Counter(t[2] for t in table).items())))
print('w values (days since previous draw):', dict(sorted(Counter(t[3] for t in table).items())))
print('phase (weekday) counts:', dict(Counter(t[4] for t in table)))
print('w x phase:', dict(sorted(Counter((t[3], t[4]) for t in table).items())))
ts = sum(1 for t in table if t[4] in ('Tue', 'Sat'))
print(f'states on Tue or Sat: {ts}; on other days: {n - ts}')
print('Tue with w=3 (Sat->Tue):', sum(1 for t in table if t[4] == 'Tue' and t[3] == 3),
      '; Sat with w=4 (Tue->Sat):', sum(1 for t in table if t[4] == 'Sat' and t[3] == 4))
# Tuesday-anchored weeks
dates = [t[0] for t in table]
start = dates[0] - datetime.timedelta(days=(dates[0].weekday() - 1) % 7)
weeks = {}
for d in dates:
    k = (d - start).days // 7
    weeks.setdefault(k, []).append((d - start).days % 7)
nW = (dates[-1] - start).days // 7 + 1
comp = Counter()
for k in range(nW):
    o = sorted(weeks.get(k, []))
    if not o: comp['(no draw)'] += 1; continue
    parts = tuple(o[j + 1] - o[j] for j in range(len(o) - 1)) + (7 + o[0] - o[-1],)
    comp[('Tue' if o[0] == 0 else 'starts+' + str(o[0])) + ' ' + str(parts)] += 1
print('Tuesday-anchored weeks spanned by S11:', nW, '; first week starts', start, DAY[start.weekday()])
print('week pattern -> count (composition of 7 by the gaps, anchored at the first draw of the week):')
for kk, v in sorted(comp.items(), key=lambda z: -z[1]):
    print('   ', kk, v)
print('FULL TABLE  t | date | weekday | S1..S6 | C | w')
for t, (d, S, a, w, wd, _) in enumerate(table, 1):
    print(f'{t} | {d} | {wd} | {S} | {a} | {w}')
