# V9: "merging" = appending C as the 8th coordinate: v = (s1..s7, C). On SYS (2,505 records: QWERTY <= 37, Abc <= 7):
#   is v a point of Delta_7(36) (8 non-negative coordinates with sum 36)?  Option A: C constant = 5.
#   Option B: conservation law C = 36 - sum(s).  Plus: the exact relation between s and C, and which maps are one-to-one.
import warnings, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import openpyxl
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [([int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows if max(int(r[k]) for k in range(2, 8)) <= 37 and int(r[8]) <= 7]
n = len(SYS)
S = [[x[0] - 1] + [x[k + 1] - x[k] - 1 for k in range(5)] + [37 - x[5]] for x, c in SYS]
V = [s + [c] for s, (x, c) in zip(S, SYS)]
print("SYS records:", n)
print("1  sum(s): distinct values %s ; sum(s) = 31 on %d of %d" % (sorted({sum(s) for s in S}), sum(sum(s) == 31 for s in S), n))
print("2  appended v = (s1..s7, C): all coordinates >= 0 on %d of %d ; sum(v) values and counts: %s" % (sum(min(v) >= 0 for v in V), n, dict(sorted(collections.Counter(sum(v) for v in V).items()))))
print("   v in Delta_7(36) (sum = 36): %d of %d" % (sum(sum(v) == 36 for v in V), n))
print("3  option A, C constant = 5: values of C %s ; C = 5 on %d of %d" % (dict(sorted(collections.Counter(c for x, c in SYS).items())), sum(c == 5 for x, c in SYS), n))
print("4  option B, C = 36 - sum(s): holds on %d of %d ; sum(s) takes %d value(s), so a compensating C would have to be constant"
      % (sum(c == 36 - sum(s) for s, (x, c) in zip(S, SYS)), n, len({sum(s) for s in S})))
def rank_Q(M):
    M = [[Fr(v) for v in r] for r in M]; r = 0
    for col in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
rk = rank_Q([v + [1] for v in V])
print("5  affine relations of v = (s, C): rank[s, C, 1] = %d of 9 -> %d relation(s): sum(s) = 31 (C absent) ; affine dimension of the v-cloud = %d (6 from s + 1 from C)" % (rk, 9 - rk, rk - 1))
for c in range(1, 8):
    Sc = [s for s, (x, cc) in zip(S, SYS) if cc == c]
    print("   slice C = %d: %d points, sum(v) = %d, affine dimension of s in the slice = %d" % (c, len(Sc), 31 + c, rank_Q([s + [1] for s in Sc]) - 1))
print("6  one-to-one maps:")
print("   x (6 increasing values in 1..37) -> s in 31*Delta_6 : injective on SYS %s (distinct x %d, distinct s %d)" % (len({tuple(x) for x, c in SYS}) == len({tuple(s) for s in S}), len({tuple(x) for x, c in SYS}), len({tuple(s) for s in S})))
print("   (s, C) -> v = (s, C) : identity, distinct v %d of %d" % (len({tuple(v) for v in V}), n))
M = []
for x, c in SYS:
    y = sorted(x + [c]); j = y.index(c)
    m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
    back = (y[:j] + y[j + 1:], y[j]); M.append((tuple(m), j, back == (x, c)))
print("   (s, C) -> (m, j) with m = gaps of sorted(QWERTY + [C]) in Delta_7(36) and j = position of C : sum(m) = 36 on %d of %d ; exact inverse on %d of %d ; distinct (m, j) %d"
      % (sum(sum(m) == 36 for m, j, b in M), n, sum(b for m, j, b in M), n, len({(m, j) for m, j, b in M})))
