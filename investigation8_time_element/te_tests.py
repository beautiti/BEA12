"""Unit tests for te_lib: brute-force comparisons on small cases."""
import datetime as dt
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import te_lib as L

fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails += 1


# 1. Rata Die against known values and round trip
check('rd 0001-01-01 = 1', L.rata_die(dt.date(1, 1, 1)) == 1)
check('rd 1970-01-01 = 719163', L.rata_die(dt.date(1970, 1, 1)) == 719163)
check('rd 2000-03-01 - 2000-02-28 = 2 (leap)',
      L.rata_die(dt.date(2000, 3, 1)) - L.rata_die(dt.date(2000, 2, 28)) == 2)
check('rd 1900-03-01 - 1900-02-28 = 1 (no leap)',
      L.rata_die(dt.date(1900, 3, 1)) - L.rata_die(dt.date(1900, 2, 28)) == 1)
ok = all(L.weekday_rd(L.rata_die(dt.date(2026, 11, k))) == dt.date(2026, 11, k).isoweekday()
         for k in range(1, 31))
check('weekday from day number = isoweekday', ok)
check('round trip', all(L.from_rata_die(L.rata_die(dt.date(1968, 9, 3)) + j)
                        == dt.date(1968, 9, 3) + dt.timedelta(days=j) for j in range(0, 22000, 37)))

# 2. enumerative code = log2 (number of count vectors) + log2 (number of orders), by brute force
for A, n in [(2, 5), (3, 4), (4, 3)]:
    seqs = list(itertools.product(range(A), repeat=n))
    nvec = len({tuple(s.count(a) for a in range(A)) for s in seqs})
    s0 = seqs[len(seqs) // 3]
    norders = sum(1 for s in seqs if sorted(s) == sorted(s0))
    want = math.log2(nvec) + math.log2(norders)
    check('enum code brute force A=%d n=%d' % (A, n), abs(L.code_plain(list(s0), A) - want) < 1e-9)

# 3. conditional code equals sum of per-class codes
seq = [0, 1, 1, 0, 2, 2, 1, 0]
cls = ['a', 'b', 'b', 'a', 'c', 'c', 'b', 'a']
want = L.code_plain([0, 0, 0], 3) + L.code_plain([1, 1, 1], 3) + L.code_plain([2, 2], 3)
check('conditional = sum of class codes', abs(L.code_conditional(seq, cls, 3) - want) < 1e-9)

# 4. log2 of big integers
big = 3 ** 2000
check('log2 big int', abs(L.log2_int(big) - 2000 * math.log2(3)) < 1e-6)

# 5. optimal segmentation against brute force over all cut sets
word = [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 1, 1]
kmax = 3
tot, k, cuts, _ = L.optimal_segmentation(word, 2, kmax)
bf = []
n = len(word)
for kk in range(1, kmax + 1):
    for cs in itertools.combinations(range(1, n), kk - 1):
        bounds = [0, *cs, n]
        c = sum(L.code_plain(word[a:b], 2) for a, b in zip(bounds, bounds[1:]))
        c += math.log2(kmax) + math.log2(math.comb(n - 1, kk - 1))
        bf.append((c, kk, list(cs)))
bf.sort()
check('segmentation optimum = brute force', abs(bf[0][0] - tot) < 1e-9 and bf[0][2] == cuts)
check('segmentation finds the two cuts', cuts == [6, 13])

# 6. vectorised segmentation equals exact segmentation
# fixed deterministic test words (no random generator anywhere)
for t in range(6):
    w = [(j * j + t) % 3 for j in range(12)] + [3] * (3 + t) + [(j * (t + 1)) % 2 for j in range(10)]
    e = L.optimal_segmentation(w, 4, 4)
    v = L.optimal_segmentation_np(w, 4, 4)
    check('vectorised segmentation test %d' % t, abs(e[0] - v[0]) < 1e-7 and e[2] == v[2])

print('failures:', fails)
sys.exit(1 if fails else 0)
