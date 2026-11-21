# Time dimension of SYS, deterministic only: which periods does the value filter (max x <= 37, C <= 7) select,
# and how do the data-dependent facts (active kinks, rank, j counts) change between SYS and its sub-period.
import openpyxl, warnings, datetime, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
def d(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
R = sorted(((d(r[1]), int(r[0]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows), key=lambda t: (t[0], t[1]))
ok = lambda x, c: max(x) <= 37 and c <= 7
last_bad = max(i for i, (dt, _, x, c) in enumerate(R) if not ok(x, c)); t0 = R[last_bad + 1][0]
late = [(dt, x, c) for dt, _, x, c in R[last_bad + 1:]]
early = [(dt, x, c) for dt, _, x, c in R[:last_bad + 1] if ok(x, c)]
print("all records: %d, dates %s .. %s" % (len(R), R[0][0], R[-1][0]))
print("last record failing the filter: %s (id %d, max x = %d, C = %d)" % (R[last_bad][0], R[last_bad][1], max(R[last_bad][2]), R[last_bad][3]))
print("SYS = %d = %d contiguous records from %s + %d earlier records whose values pass the filter" % (len(late) + len(early), len(late), t0, len(early)))
print("\nvalue ranges by period (measured):")
for a, b in [("1968-01-01", "2004-03-31"), ("2004-04-01", "2008-12-31"), ("2009-01-01", "2011-03-04"), (str(t0), "2100-01-01")]:
    a, b = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)
    E_ = [(x, c) for dt, _, x, c in R if a <= dt <= b]; K_ = [r for r in E_ if ok(*r)]
    print("  %s..%s: n=%d, max x=%d, C %d..%d, C in x: %d ; passing filter: %d (C in x: %d)"
          % (a, min(b, R[-1][0]), len(E_), max(max(x) for x, _ in E_), min(c for _, c in E_), max(c for _, c in E_),
             sum(c in x for x, c in E_), len(K_), sum(c in x for x, c in K_)))
def rank_Q(M):
    M = [[Fr(v) for v in r] for r in M]; r = 0
    for col in range(len(M[0])):
        q = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def mm(x, c):
    y = sorted(x + [c]); return [y[0] - 1] + [y[t + 1] - y[t] for t in range(6)] + [37 - y[6]]
def facts(name, S):
    Z = [[x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [37 - x[5]] + [c, 1] for _, x, c in S]
    Rr = [[max(c - v, 0) for v in x] for _, x, c in S]; M = [mm(x, c) for _, x, c in S]
    js = collections.Counter(sum(v < c for v in x) for _, x, c in S)
    print("\n%s (n=%d):" % (name, len(S)))
    print("  records with r_i > 0, i=1..6:", [sum(r[i] > 0 for r in Rr) for i in range(6)])
    print("  exact ranks over Q: rank[Z] = %d ; rank[Z,r] = %d ; rank[Z,m] = %d" % (rank_Q(Z), rank_Q([a + b for a, b in zip(Z, Rr)]), rank_Q([a + b for a, b in zip(Z, M)])))
    print("  j counts:", dict(sorted(js.items())))
facts("SYS", late + early); facts("from %s" % t0, late)
print("\nrecords with j = 4:", [(str(dt), x, c) for dt, x, c in late + early if sum(v < c for v in x) == 4])
