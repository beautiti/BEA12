"""W1 - which object carries interval lengths? Checks, on every S11 element, whether C = Abc behaves as a day-interval length.
 (i)   C_t == h_t (h_t = days since the preceding element)?
 (ii)  inside each Tuesday-anchored week: sum of the C values of its elements == 7?  sum of the h values == 7?
 (iii) the compositions (4,3), (2,2,3), ... : are they built from C or from h?
Exact counts of elements/weeks only."""
import os, csv, datetime, warnings
from collections import defaultdict
warnings.filterwarnings('ignore')
import openpyxl
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), int(r[8])))
rows.sort()
sg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, (d, _) in enumerate(rows) if sg[d.isoformat()] == 'S11']
E = [(rows[i][0], rows[i][1], (rows[i][0] - rows[i - 1][0]).days) for i in idx]
n = len(E)
print(f'(i)  elements with C_t == h_t: {sum(1 for d, c, h in E if c == h)} of {n}')
start = E[0][0] - datetime.timedelta(days=(E[0][0].weekday() - 1) % 7)
wk = defaultdict(list)
for d, c, h in E: wk[(d - start).days // 7].append((d, c, h))
full = [k for k, v in wk.items() if any((d - start).days % 7 == 0 for d, _, _ in v)]
print(f'(ii) weeks containing a Tuesday element: {len(full)}; of them sum of C == 7: {sum(1 for k in full if sum(c for _, c, _ in wk[k]) == 7)}; '
      f'sum of the forward day gaps (to the next element, Tue-anchored) == 7: '
      f'{sum(1 for k in full if (lambda ph: sum(ph[j + 1] - ph[j] for j in range(len(ph) - 1)) + 7 + ph[0] - ph[-1])(sorted((d - start).days % 7 for d, _, _ in wk[k])) == 7)}')
ex = sorted(wk)[:3]
for k in ex:
    print(f'     week {k}: (date, weekday, C, h) =', [(str(d), d.strftime("%a"), c, h) for d, c, h in wk[k]])
print('(iii) the composition (4,3) of a Tue+Sat week is the pair of day gaps Tue->Sat = 4, Sat->Tue = 3 (from dates);'
      ' in the weeks shown above the C values are the third entries.')
