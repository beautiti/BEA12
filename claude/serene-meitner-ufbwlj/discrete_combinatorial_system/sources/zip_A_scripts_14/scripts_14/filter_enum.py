"""Test of the hypothesis: 'row i of the data = the i-th point that passes the constraints when the
whole space is enumerated one by one from the start'. Deterministic, full enumeration, no sampling."""
import csv, sys, itertools, hashlib
DATA = sys.argv[1]
C = ['Q','W','E','R','T','Y']
rows = [tuple(int(r[c]) for c in C + ['ABC']) for r in csv.DictReader(open(DATA))]
n = len(rows); idx_of = {r: i+1 for i, r in enumerate(rows)}
print('test log - filter_enum.py'); print('sha256 data', hashlib.sha256(open(DATA, 'rb').read()).hexdigest()); print()

# constraint systems
def F0(a, c):   # axioms P1-P3 (the structure D)
    return 1 <= a[0] and a[5] <= 37 and all(a[k] < a[k+1] for k in range(5)) and 1 <= c <= 7
lo = [min(r[k] for r in rows) for k in range(7)]; hi = [max(r[k] for r in rows) for k in range(7)]
def maxrun(a):
    m = cur = 1
    for k in range(5):
        cur = cur + 1 if a[k+1] == a[k] + 1 else 1; m = max(m, cur)
    return m
def F1(a, c):   # axioms + every constraint observed in all 328 rows (E1..E7 + observed column windows)
    if not F0(a, c): return False
    if any(not (lo[k] <= a[k] <= hi[k]) for k in range(6)): return False
    s = sum(a)
    if not (41 <= s <= 182): return False
    if c in a[3:]: return False
    if 1 + sum(v < c for v in a) > 4: return False
    if maxrun(a) > 4: return False
    return True
print('F1 = axioms + observed windows', list(zip(C, lo[:6], hi[:6])), '+ sum 41..182 + ABC not in {R,T,Y} + pos(ABC)<=4 + run<=4')
print('all 328 data rows pass F0:', all(F0(r[:6], r[6]) for r in rows), '| pass F1:', all(F1(r[:6], r[6]) for r in rows))
print()

# full enumeration in lexicographic order of (Q,W,E,R,T,Y,ABC); points failing P2/P1 never pass, so the
# enumeration below visits exactly the points of {1..37}^6 x {1..7} that can pass, in the same order
for name, F in [('F0', F0), ('F1', F1)]:
    count = 0; first = []; pos = {}
    for a in itertools.combinations(range(1, 38), 6):
        for c in range(1, 8):
            if F(a, c):
                count += 1
                if count <= 350: first.append(a + (c,))
                if a + (c,) in idx_of: pos[idx_of[a + (c,)]] = count
    match = sum(first[i] == rows[i] for i in range(n))
    print(f'[{name}] points passing the filter: {count:,}')
    print(f'[{name}] passing point #1..#3  : {first[:3]}')
    print(f'[{name}] passing point #329    : {first[328]}')
    print(f'[{name}] data row i == passing point #i : {match} of {n}')
    print(f'[{name}] position of data rows 1,2,3 in the passing sequence: {pos[1]:,}, {pos[2]:,}, {pos[3]:,}')
    print(f'[{name}] position of data rows 327,328 : {pos[327]:,}, {pos[328]:,}')
    inc = sum(pos[i+1] > pos[i] for i in range(1, n))
    print(f'[{name}] transitions where position increases: {inc} of {n-1}  (a filtered enumeration requires {n-1} of {n-1})')
    print()

# general theorem check: for ANY filter, the passing points appear in increasing enumeration order.
orders = {
  'lex (Q..Y,ABC)'      : lambda r: r,
  'lex (ABC,Q..Y)'      : lambda r: (r[6],) + r[:6],
  'colex (Y..Q,ABC)'    : lambda r: r[5::-1] + (r[6],),
  'z = 7*rank+ABC-1'    : lambda r: (sum(__import__('math').comb(r[k]-1, k+1) for k in range(6)), r[6]),
  'reverse lex'         : lambda r: tuple(-x for x in r),
  'sum, then lex'       : lambda r: (sum(r[:6]),) + r,
}
print('Necessary condition for ANY filter: data must be strictly increasing in the enumeration order.')
for k, key in orders.items():
    inc = sum(key(rows[i+1]) > key(rows[i]) for i in range(n-1))
    print(f'  order {k:22s}: increasing transitions {inc:3d} of {n-1}')
