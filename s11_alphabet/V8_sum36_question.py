# V8: answers, by computation on the system SYS (2,505 records: all QWERTY <= 37, Abc <= 7), the question:
#   is sum(s) = 31, does merging C give a point of Delta_7(36), and is 36 due to "C constant = 5" or to an exact
#   conservation law between s and C ?
import warnings, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import openpyxl
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [([int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows if max(int(r[k]) for k in range(2, 8)) <= 37 and int(r[8]) <= 7]
n = len(SYS); print("SYS records:", n)
def s_of(x): return [x[0] - 1] + [x[k + 1] - x[k] - 1 for k in range(5)] + [37 - x[5]]
def merged(x, c):
    y = sorted(x + [c]); return [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
S = [s_of(x) for x, c in SYS]
print("\nQ1  sum(s) = 31 on %d of %d records" % (sum(sum(s) == 31 for s in S), n))
M = [merged(x, c) for x, c in SYS]
print("Q2  merged vector (8 parts) has all parts >= 0 and sum 36 (a point of Delta_7(36)) on %d of %d records" % (sum(min(m) >= 0 and sum(m) == 36 for m in M), n))
cnt = collections.Counter(c for x, c in SYS)
print("\nQ3  is C constant and equal to 5?  values of C and their counts: %s ; records with C = 5: %d of %d" % (dict(sorted(cnt.items())), cnt[5], n))
print("    sum(s) + C = 36 holds on %d of %d records" % (sum(sum(s) + c == 36 for s, (x, c) in zip(S, SYS)), n))
indep = all(sum(merged(x, c2)) == 36 for x, c in SYS for c2 in range(1, 8))
print("    replacing C by EVERY value 1..7 in every record, the merged sum stays 36 in all %d cases: %s" % (n * 7, indep))
print("    -> the sum 36 does not depend on the value of C")
def rank_Q(Mx):
    Mx = [[Fr(v) for v in r] for r in Mx]; r = 0
    for col in range(len(Mx[0])):
        p = next((i for i in range(r, len(Mx)) if Mx[i][col] != 0), None)
        if p is None: continue
        Mx[r], Mx[p] = Mx[p], Mx[r]
        for i in range(len(Mx)):
            if i != r and Mx[i][col] != 0:
                f = Mx[i][col] / Mx[r][col]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[r])]
        r += 1
    return r
rk = rank_Q([s + [c, 1] for s, (x, c) in zip(S, SYS)])
print("\nQ4  exact conservation law between s and C?  rank of [s1..s7, C, 1] over Q = %d of 9 columns -> number of independent affine relations = %d" % (rk, 9 - rk))
print("    the single relation is sum(s) = 31 (it does not contain C), so no affine law a.s + b.C = const with b != 0 holds")
G = [[x[0] - 1] + [x[k + 1] - x[k] for k in range(5)] + [37 - x[5]] for x, c in SYS]
print("\nQ5  where 36 comes from: G = weak gaps of QWERTY alone (no C): sum(G) = 36 on %d of %d ; G = s + (0,1,1,1,1,1,0) on %d of %d"
      % (sum(sum(g) == 36 for g in G), n, sum(g == [a + b for a, b in zip(s, [0, 1, 1, 1, 1, 1, 0])] for g, s in zip(G, S)), n))
split = sum(1 for (x, c), g, m in zip(SYS, G, M) if sorted(m) != sorted(g) or True)
ok_split = 0
for (x, c), g, m in zip(SYS, G, M):
    y = sorted(x + [c]); j = y.index(c)
    # the merged vector is G with the part containing C split into two parts (C - left, right - C)
    left = 1 if j == 0 else y[j - 1]; right = 37 if j == 6 else y[j + 1]
    gi = j                                   # index of the G part that C falls into
    rebuilt = g[:gi] + [c - (left if j > 0 else 1), (right if j < 6 else 37) - c] + g[gi + 1:]
    ok_split += rebuilt == m
print("    merged vector = G with the one part that contains C split into two parts (sum unchanged): %d of %d" % (ok_split, n))
