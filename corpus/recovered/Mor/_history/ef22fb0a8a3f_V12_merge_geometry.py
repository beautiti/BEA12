# V12: is the merge (s, C) -> m an affine map (which would preserve the geometry) or not?  SYS = 2,505 records.
#   (1) rank test: if m were an affine function of (s, C), adding the 8 columns of m to [s, C, 1] would not raise the rank.
#   (2) pieces: which gap of QWERTY C falls into (j) - the formula for m changes with j.
#   (3) a concrete pair: same s, C changed by 1 across a QWERTY value -> how m moves.
import warnings, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import openpyxl
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [([int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows if max(int(r[k]) for k in range(2, 8)) <= 37 and int(r[8]) <= 7]
def s_of(x): return [x[0] - 1] + [x[k + 1] - x[k] - 1 for k in range(5)] + [37 - x[5]]
def m_of(x, c):
    y = sorted(x + [c]); return [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]], y.index(c)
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
A = [s_of(x) + [c, 1] for x, c in SYS]; B = [a + m_of(x, c)[0] for a, (x, c) in zip(A, SYS)]
r1, r2 = rank_Q(A), rank_Q(B)
print("(1) rank[s, C, 1] = %d ; rank[s, C, 1, m] = %d -> m is an affine function of (s, C): %s" % (r1, r2, r1 == r2))
print("(2) position j of C among the 7 merged values (the piece of the piecewise formula): %s" % dict(sorted(collections.Counter(m_of(x, c)[1] for x, c in SYS).items())))
x = [2, 27, 28, 32, 35, 36]
for c in (1, 2, 3):
    m, j = m_of(x, c); print("(3) QWERTY %s, C = %d -> m = %s, j = %d" % (x, c, m, j))
print("    C 1 -> 2 and C 2 -> 3 are both steps of size 1 in (s, C) ; in m they move different coordinates (C crosses the value 2 of QWERTY)")
