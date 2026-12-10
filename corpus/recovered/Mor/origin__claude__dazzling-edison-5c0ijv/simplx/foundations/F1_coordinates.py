"""F1 - CONSTRUCTION OF THE COORDINATES AND PROOF OF THEIR EXISTENCE (S11; every element; nothing removed).
Definitions (no probability, no statistics; only sets, maps and their verification on every element):
  element t       = one row of the raw file labelled S11; t = 1..n in date order (t is an INDEX, not a coordinate)
  S_t             = (Q, W, E, R, T, y) of the row, as given in the file
  C_t             = Abc of the row
  week circle     = Z/7 anchored at Tuesday: phase(t) = (weekday(t) - Tuesday) mod 7, so Tue = 0, Wed = 1, ..., Mon = 6
  grid            = the two phases {0 (Tue), 4 (Sat)}
  w_t             = number of days from the preceding element to element t
  nominal gap     = w_nom(phi) = (phi - preceding grid phase) mod 7, for phi on the grid
  deviation       = delta_t = w_t - w_nom(phase(t)), defined for elements on the grid
Anchoring theorem (checked): the rotation rho(a,b) = (b,a) of the circle maps the composition read from Saturday onto the one read
from Tuesday, so (4,3) and (3,4) are one rotation orbit; reading always from phase 0 (Tuesday) gives the unique point (4,3)."""
import os, csv, datetime, warnings
warnings.filterwarnings('ignore')
import openpyxl
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0:
        print('columns of the raw file:', r[:9]); continue
    if r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), [int(v) for v in r[2:8]], int(r[8])))
rows.sort()
seg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, r in enumerate(rows) if seg[r[0].isoformat()] == 'S11']
n = len(idx)
print(f'S11 elements: {n}; first {rows[idx[0]][0]}; last {rows[idx[-1]][0]}; one contiguous block of the date order: {idx == list(range(idx[0], idx[-1] + 1))}')
DAY = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
TUE = 1
phase = lambda d: (d.weekday() - TUE) % 7
GRID = (0, 4)
# anchoring theorem
comp_from = lambda start: ((GRID[1] - GRID[0]) % 7, (GRID[0] - GRID[1]) % 7) if start == GRID[0] else ((GRID[0] - GRID[1]) % 7, (GRID[1] - GRID[0]) % 7)
cT, cS = comp_from(0), comp_from(4)
print(f'ANCHORING: composition of the week read from Tue = {cT}; read from Sat = {cS}; rho(read from Sat) = {cS[::-1]} '
      f'equals read from Tue: {cS[::-1] == cT}; distinct as anchored points: {cT != cS}; sum of parts = {sum(cT)}')
w_nom = {g: (g - max([h for h in GRID if h < g] or [max(GRID) - 7])) % 7 for g in GRID}
print('NOMINAL GAP on the grid: w_nom(Tue=0) =', w_nom[0], '; w_nom(Sat=4) =', w_nom[4])
# existence on every element
N = 37
eS = eC = ew = ord_ok = 0
T = []
for t, i in enumerate(idx, 1):
    d, S, a = rows[i]
    okS = len(S) == 6 and all(1 <= v <= N for v in S) and all(S[j] < S[j + 1] for j in range(5))
    ord_ok += all(S[j] < S[j + 1] for j in range(5))
    eS += okS; eC += isinstance(a, int) and 1 <= a <= 7
    w = (d - rows[i - 1][0]).days if i > 0 else None
    ew += (w is not None and w > 0)
    ph = phase(d)
    on = ph in GRID
    T.append((t, d, DAY[d.weekday()], ph, S, a, w, on, (w - w_nom[ph]) if on else None))
print(f'EXISTENCE: S_t is a strictly increasing 6-tuple in 1..{N} AS GIVEN in the file (no reordering needed) on {ord_ok}/{n}; '
      f'S valid on {eS}/{n}; C_t in 1..7 on {eC}/{n}; w_t > 0 defined on {ew}/{n} (w_1 uses the element of {rows[idx[0]-1][0]})')
on = [x for x in T if x[7]]
print(f'elements on the grid (Tue or Sat): {len(on)}; off the grid: {n - len(on)}; on the grid with delta = 0: {sum(1 for x in on if x[8] == 0)}; '
      f'on the grid with delta != 0: {sum(1 for x in on if x[8] != 0)}')
print('off-grid phases present (phase: weekday):', sorted({(x[3], x[2]) for x in T if not x[7]}))
print('NOTE: for off-grid elements the nominal gap is not defined by the (4,3) grid; delta is left undefined (decision of the owner).')
print('TABLE  t | date | weekday | phase | S | C | w | on grid | delta')
for x in T:
    print(' | '.join(str(v) for v in x))
