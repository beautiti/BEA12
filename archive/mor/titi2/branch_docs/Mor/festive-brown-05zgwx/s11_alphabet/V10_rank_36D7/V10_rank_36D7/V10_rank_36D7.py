# V10: the merged point m in 36*Delta_7 for every element of SYS (2,505 records: QWERTY <= 37, Abc <= 7) and its
# combinatorial rank among all lattice points of 36*Delta_7 (ranking of weak compositions of 36 into 8 parts).
#   merge: y = sorted(QWERTY + [C]) (weakly increasing, 7 values in 1..37) ; j = position of C in y (first occurrence)
#   m = (y1-1, y2-y1, ..., y7-y6, 37-y7)  -> 8 parts >= 0, sum 36
#   rank: stars and bars b_k = y_k + (k-1), k = 1..7, is strictly increasing in 1..43 ; rank(m) = sum_k C(b_k - 1, k)
#   (colexicographic rank, Knuth TAOCP 4A 7.2.1.3), a bijection from 36*Delta_7 onto {0, ..., C(43,7) - 1}.
# Columns are taken as given (no sorting of QWERTY; the script stops if a row is not increasing). No row index is used:
# the date is only carried along in the output file.
import os, sys, csv, math, datetime, hashlib, itertools, warnings
warnings.filterwarnings("ignore")
import openpyxl
SRC = "R1/data/jspreadsheet.xlsx"; HERE = os.path.dirname(os.path.abspath(__file__))
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook(SRC, read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [(int(r[0]), str(as_date(r[1])), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows
       if max(int(r[k]) for k in range(2, 8)) <= 37 and int(r[8]) <= 7]
print("input sha256", hashlib.sha256(open(SRC, "rb").read()).hexdigest(), "; SYS records", len(SYS))
if any(not all(x[k] < x[k + 1] for k in range(5)) for _, _, x, _ in SYS): print("STOP: non-increasing QWERTY"); sys.exit(1)
N = math.comb(43, 7)
print("lattice points of 36*Delta_7 (8 non-negative parts, sum 36): C(43,7) = %d" % N)
def rank(y):  return sum(math.comb(y[k] + k - 1, k + 1) for k in range(7))          # b_k - 1 = y_k + k - 2 with 1-based k
def unrank(r):
    b = []
    for k in range(7, 0, -1):
        c = k - 1
        while math.comb(c + 1, k) <= r: c += 1
        b.append(c + 1); r -= math.comb(c, k)
    b = b[::-1]; return [b[k] - k for k in range(7)]                                  # y_k = b_k - (k-1)
# check that rank is a bijection on a full small analogue: weak compositions of 6 into 8 parts (values 1..7)
small = [y for y in itertools.combinations_with_replacement(range(1, 8), 7)]
rs = sorted(sum(math.comb(y[k] + k - 1, k + 1) for k in range(7)) for y in small)
print("bijection check on the full analogue 6*Delta_7 (%d points): ranks are exactly 0..%d: %s" % (len(small), len(small) - 1, rs == list(range(len(small)))))
out = []; ok_sum = ok_inv = ok_back = 0
for rid, d, x, c in SYS:
    y = sorted(x + [c]); j = y.index(c)
    m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
    r = rank(y)
    ok_sum += min(m) >= 0 and sum(m) == 36
    ok_inv += unrank(r) == y
    ok_back += (y[:j] + y[j + 1:], y[j]) == (x, c)
    out.append((rid, d, x, c, m, j, r))
n = len(out)
print("m has 8 parts >= 0 with sum 36: %d of %d" % (ok_sum, n))
print("unrank(rank(m)) = m: %d of %d" % (ok_inv, n))
print("(QWERTY, C) recovered from (m, j): %d of %d" % (ok_back, n))
R = [o[6] for o in out]
print("distinct ranks: %d of %d ; distinct (rank, j): %d ; rank range [%d, %d] inside [0, %d]" % (len(set(R)), n, len({(o[6], o[5]) for o in out}), min(R), max(R), N - 1))
print("distinct dates: %d of %d" % (len({o[1] for o in out}), n))
print("records with C equal to an element of QWERTY (two equal values in y): %d" % sum(c in x for _, _, x, c, _, _, _ in out))
with open(os.path.join(HERE, "rank_36D7_2505.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "date", "Q", "W", "E", "R", "T", "y", "C", "m0", "m1", "m2", "m3", "m4", "m5", "m6", "m7", "j", "rank_36D7"])
    for rid, d, x, c, m, j, r in sorted(out, key=lambda o: o[6]): w.writerow([rid, d] + x + [c] + m + [j, r])
print("written rank_36D7_2505.csv (rows ordered by rank), sha256", hashlib.sha256(open(os.path.join(HERE, "rank_36D7_2505.csv"), "rb").read()).hexdigest())
for rid, d, x, c, m, j, r in out:
    if rid in (3982, 6805): print("example id %d: QWERTY %s C %d -> y %s -> m %s (sum %d) ; j %d ; rank %d" % (rid, x, c, sorted(x + [c]), m, sum(m), j, r))
