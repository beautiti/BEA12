# V7: checks, on the system SYS (2,505 records: all QWERTY <= 37, Abc <= 7), every statement made about s, G and the
# merge of C: sum s = 31 ; G = s + (0,1,1,1,1,1,0) and sum G = 36 ; merged 8-part vector sum 36 ; how often C equals an
# element of QWERTY ; whether the merged point ALONE (without the position label) already identifies (QWERTY, C) on the data.
import warnings, collections
warnings.filterwarnings("ignore")
import openpyxl
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [(int(r[0]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows if max(int(r[k]) for k in range(2, 8)) <= 37 and int(r[8]) <= 7]
print("SYS records:", len(SYS))
ok_s = ok_G = ok_rel = ok_m = 0; inx = 0; merged = collections.defaultdict(set)
for rid, x, c in SYS:
    s = [x[0] - 1] + [x[k + 1] - x[k] - 1 for k in range(5)] + [37 - x[5]]
    G = [x[0] - 1] + [x[k + 1] - x[k] for k in range(5)] + [37 - x[5]]
    y = sorted(x + [c]); m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
    ok_s += sum(s) == 31; ok_G += sum(G) == 36; ok_rel += G == [a + b for a, b in zip(s, [0, 1, 1, 1, 1, 1, 0])]; ok_m += sum(m) == 36 and min(m) >= 0
    inx += c in x; merged[tuple(m)].add((tuple(x), c))
    if rid == 3982: print("example id 3982: x", x, "C", c, "s", s, "G", G, "merged", m)
n = len(SYS)
print("sum s = 31: %d/%d ; sum G = 36: %d/%d ; G = s + (0,1,1,1,1,1,0): %d/%d ; merged vector >= 0 with sum 36: %d/%d" % (ok_s, n, ok_G, n, ok_rel, n, ok_m, n))
print("records with C equal to an element of QWERTY (SYS): %d of %d" % (inx, n))
coll = {k: v for k, v in merged.items() if len(v) > 1}
print("distinct merged points: %d ; merged points shared by different (QWERTY, C): %d -> merged point alone identifies (QWERTY, C) on SYS: %s" % (len(merged), len(coll), not coll))
print("general fact (not data): the merged point alone does not always identify C, e.g. x = (2,4,6,8,10,12) with C = 3 and x = (3,4,6,8,10,12) with C = 2 give the same merged point:",
      sorted([2, 4, 6, 8, 10, 12] + [3]) == sorted([3, 4, 6, 8, 10, 12] + [2]))
