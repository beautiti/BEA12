"""s00 - load all 4,558 rows, cross-check raw workbook against the regime file,
fix the time order, compute the weekday coordinate w for every row."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from collections import Counter

rows = load_rows()
print('rows read from raw workbook:', len(rows))
print('rows whose (x, Abc) equal the regime file row of the same date:',
      sum(r['csv_match'] for r in rows))
print('first date:', rows[0]['date'], ' last date:', rows[-1]['date'])
dates = [r['date'] for r in rows]
print('duplicate dates:', len(dates) - len(set(dates)))
ids = [r['id'] for r in rows]
drops = [(rows[i - 1]['id'], rows[i]['id'], rows[i]['date'].isoformat())
         for i in range(1, len(rows)) if ids[i] <= ids[i - 1]]
print('places where the id counter does not increase in date order:', drops)
print('time order used everywhere: calendar date (the id counter is reset once).')
print()
print('weekday coordinate w (Sun=1 .. Sat=7), counts per regime:')
tab = {}
for s in REGIMES:
    c = Counter(r['w'] for r in rows if r['segment'] == s)
    tab[s] = {DAY_NAMES[k]: c.get(k, 0) for k in range(1, 8)}
    print(' ', s.ljust(4), ' '.join(f"{DAY_NAMES[k]}={c.get(k,0):4d}" for k in range(1, 8)),
          ' total', sum(c.values()))
tot = Counter(r['w'] for r in rows)
print('  ALL ', ' '.join(f"{DAY_NAMES[k]}={tot.get(k,0):4d}" for k in range(1, 8)), ' total', len(rows))
s11 = tab['S11']
non_tue_sat = sum(v for k, v in s11.items() if k not in ('Tue', 'Sat'))
print()
print('S11 rows on Tue or Sat:', s11['Tue'] + s11['Sat'], '; S11 rows on the other five days:', non_tue_sat)
print('=> the 232 rows previously excluded from S11 are exactly the rows whose weekday is not Tue/Sat:',
      non_tue_sat == 232)
unsorted = [(r['id'], r['date'].isoformat(), r['x_raw']) for r in rows if list(r['x_raw']) != sorted(r['x_raw'])]
print('raw rows whose six numbers are not in ascending order (state is a set, so they are sorted):', unsorted)
for r in rows:
    assert 1 <= r['w'] <= 7
    assert list(r['x']) == sorted(r['x']) and len(set(r['x'])) == 6
save('s00', dict(n_rows=len(rows), csv_match=sum(r['csv_match'] for r in rows),
                 first=rows[0]['date'], last=rows[-1]['date'], id_drops=drops,
                 weekday_table=tab, s11_non_tue_sat=non_tue_sat, unsorted_raw=unsorted))
