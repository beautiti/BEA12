# Recompute of the section 7.7 checks in zip_B build_constraints.py:70-88 (same expressions, data from zip_A uploads)
import csv, sys
C = ['Q','W','E','R','T','Y']
M = [[int(r[c]) for c in C + ['ABC']] for r in csv.DictReader(open(sys.argv[1]))]
col = lambda j: [r[j] for r in M]
att = lambda j, v: [i+1 for i, r in enumerate(M) if r[j] == v]
med = lambda j: (sorted(col(j))[163] + sorted(col(j))[164]) / 2
q = lambda j, k: sorted(col(j))[k-1]
gaps = [(min(r[k+1]-r[k] for r in M), max(r[k+1]-r[k] for r in M)) for k in range(5)]
chk = [
 ('Q max 23 @119', att(0, 23) == [119]), ('W max 28 @119', att(1, 28) == [119]), ('E max 33 @127', att(2, 33) == [127]),
 ('R max 35 @127,151', att(3, 35) == [127, 151]), ('T max 36 @104,127,151,177,216', att(4, 36) == [104, 127, 151, 177, 216]),
 ('Y 37 first @1,7,11,32,33', att(5, 37)[:5] == [1, 7, 11, 32, 33]), ('ABC 7 first @1,24,27,32,38', att(6, 7)[:5] == [1, 24, 27, 32, 38]),
 ('medians 4,10,17,22,28,34', [med(j) for j in range(6)] == [4, 10, 17, 22, 28, 34]),
 ('x(33) 1,4,8,14,20,27', [q(j, 33) for j in range(6)] == [1, 4, 8, 14, 20, 27]),
 ('x(296) 13,21,25,29,34,37', [q(j, 296) for j in range(6)] == [13, 21, 25, 29, 34, 37]),
 ('adjacent gap ranges', gaps == [(1, 21), (1, 22), (1, 23), (1, 25), (1, 21)])]
for a, b in chk: print(a, b)
print('ALL', all(b for _, b in chk), '| gaps', gaps)
