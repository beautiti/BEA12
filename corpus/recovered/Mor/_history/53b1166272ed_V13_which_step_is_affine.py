# V13: the merge (s, C) -> m is a composition of three steps. Which step is affine?  SYS = 2,505 records.
#   step 1: s -> x  (x_k = k + s_1 + ... + s_k) and C -> C
#   step 2: (x, C) -> y = sorted(x + [C])   (insertion of C into the list)
#   step 3: y -> m = A y + b   (A: 8x7 differences, b = (-1, 0, 0, 0, 0, 0, 0, 37))
# Test for each step: the output is an affine function of the input iff rank[input, 1] == rank[input, 1, output].
import warnings
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import openpyxl
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [([int(r[k]) for k in range(2, 8)], int(r[8])) for r in rows if max(int(r[k]) for k in range(2, 8)) <= 37 and int(r[8]) <= 7]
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
S, X, Y, Mv = [], [], [], []
A = [[1 if j == i else (-1 if j == i - 1 else 0) for j in range(7)] for i in range(8)]; b = [-1, 0, 0, 0, 0, 0, 0, 37]
for x, c in SYS:
    s = [x[0] - 1] + [x[k + 1] - x[k] - 1 for k in range(5)] + [37 - x[5]]
    y = sorted(x + [c]); m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
    assert m == [sum(A[i][j] * y[j] for j in range(7)) + b[i] for i in range(8)]
    S.append(s + [c]); X.append(x + [c]); Y.append(y); Mv.append(m)
def test(name, I, O):
    r1, r2 = rank_Q([i + [1] for i in I]), rank_Q([i + [1] + o for i, o in zip(I, O)])
    print("%-46s rank[in,1] = %2d ; rank[in,1,out] = %2d -> affine: %s" % (name, r1, r2, r1 == r2))
print("m = A y + b with A = 8x7 consecutive differences, b = (-1,0,...,0,37): checked on all %d records" % len(SYS))
print("column sums of A:", [sum(A[i][j] for i in range(8)) for j in range(7)], "; sum of b:", sum(b), "-> sum(m) = 36 for every y")
test("step 1: (s, C) -> (x, C)", S, X)
test("step 2: (x, C) -> y = sorted(x + [C])", X, Y)
test("step 3: y -> m", Y, Mv)
test("whole merge: (s, C) -> m", S, Mv)
