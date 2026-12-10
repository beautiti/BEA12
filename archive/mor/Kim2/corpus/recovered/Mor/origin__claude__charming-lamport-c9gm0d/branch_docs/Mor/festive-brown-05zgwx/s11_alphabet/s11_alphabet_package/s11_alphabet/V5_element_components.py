# V5: shows, on real records of SYS, how the element X = (s, C, phi, h) is built from the file columns:
# 10 integer coordinates = 7 (s) + 1 (C) + 1 (phi) + 1 (h). Prints the first 3 SYS records (by date) and the latest one.
import warnings, datetime
warnings.filterwarnings("ignore")
import openpyxl
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = sorted((as_date(r[1]), int(r[0]), tuple(int(r[k]) for k in range(2, 8)), int(r[8]))
              for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:])
T0 = datetime.date(2011, 3, 1); prev = {rows[i][0]: rows[i - 1][0] for i in range(1, len(rows))}
SYS = [r for r in rows if max(r[2]) <= 37 and r[3] <= 7]
print("columns of the file: id, date, Q, W, E, R, T, y, Abc")
print("s0 = Q-1 ; s1 = W-Q-1 ; s2 = E-W-1 ; s3 = R-E-1 ; s4 = T-R-1 ; s5 = y-T-1 ; s6 = 37-y   (7 components, sum 31)")
print("C = Abc (1 component) ; phi = (date - Tuesday 2011-03-01) mod 7 (1 component) ; h = date - date of previous record in the file (1 component)")
for d, i, x, c in SYS[:3] + SYS[-1:]:
    q = sorted(x); s = (q[0] - 1,) + tuple(q[k + 1] - q[k] - 1 for k in range(5)) + (37 - q[5],)
    h = (d - prev[d]).days if d in prev else None
    print("id %s date %s QWERTY %s Abc %d -> s = %s (sum %d) ; C = %d ; phi = %d ; h = %s -> X has %d coordinates"
          % (i, d, list(x), c, s, sum(s), c, (d - T0).days % 7, h, len(s) + 3))
