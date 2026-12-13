"""Independent re-verification log (pure Python, no numpy/pandas). Reads raw CSV + the JSON outputs
of the three analysis scripts and re-derives every claim from the raw rows. Prints PASS/FAIL lines."""
import csv, json, math, sys, itertools, hashlib
UP, SP = sys.argv[1], sys.argv[2]
DATA = f'{UP}/d20451ca-table7_sorted.csv'
C = ['Q','W','E','R','T','Y']; ALL = C + ['ABC']
rows = [[int(r[c]) for c in ALL] for r in csv.DictReader(open(DATA))]
n = len(rows); A = [r[:6] for r in rows]; c = [r[6] for r in rows]
F = json.load(open(f'{SP}/facts.json')); T = json.load(open(f'{SP}/tests.json')); K = json.load(open(f'{SP}/constraints.json'))
res = []
def check(sec, name, cond):
    res.append(bool(cond)); print(f"[{'PASS' if cond else 'FAIL'}] {sec} | {name}")

print('Verification log - structure_log.py (pure Python, independent of numpy/pandas)')
for f in [DATA, f'{UP}/966b16f7-table_____________.csv', f'{UP}/edc8af2e-C1.xlsx', f'{UP}/61d7427c-order_statistics_7.xlsx']:
    print(f"sha256 {f.split('/')[-1]} = {hashlib.sha256(open(f,'rb').read()).hexdigest()}")
for f in ['verify_structure.py', 'structure_tests.py', 'constraints.py', 'structure_log.py']:
    print(f"sha256 {f} = {hashlib.sha256(open(f'{SP}/{f}','rb').read()).hexdigest()}")
print()
# ---------- PART 1: STRUCTURE ----------
S1 = '1-STRUCTURE'
check(S1, f'n = 328 rows', n == 328)
check(S1, 'every row has 7 integer fields', all(len(r) == 7 for r in rows))
r2 = [[int(r[c_]) for c_ in ALL] for r in csv.DictReader(open(f'{UP}/966b16f7-table_____________.csv'))]
check(S1, 'second CSV identical value-by-value after column reorder', r2 == rows)
check(S1, 'every row lies in D = Delta x {1..7}', all(1 <= a[0] and a[5] <= 37 and all(a[k] < a[k+1] for k in range(5)) and 1 <= x <= 7 for a, x in zip(A, c)))
check(S1, f'|Delta| = C(37,6) = {math.comb(37,6):,}', F['size_D6'] == math.comb(37, 6) == 2324784)
check(S1, f'|D| = 7*C(37,6) = {7*math.comb(37,6):,}', F['size_D'] == 7*math.comb(37, 6))
check(S1, 'all 328 points distinct (7 columns)', len({tuple(r) for r in rows}) == 328)
check(S1, 'all 328 six-sets distinct', len({tuple(a) for a in A}) == 328)
check(S1, 'block A has exactly 6 distinct values per row', all(len(set(a)) == 6 for a in A))
check(S1, 'number of distinct values per row in {6,7}: 6->57 rows, 7->271 rows', sum(len(set(r)) == 6 for r in rows) == 57 and sum(len(set(r)) == 7 for r in rows) == 271)
check(S1, 'all 37 values 1..37 occur in block A', set(x for a in A for x in a) == set(range(1, 38)))
check(S1, 'all 7 values 1..7 occur in ABC', set(c) == set(range(1, 8)))
check(S1, 'C1.xlsx Data sheet identical (from facts.json)', F['C1_Data_identical'] is True)
check(S1, 'order_statistics_7.xlsx sheet identical (from facts.json)', F['order_stats_xlsx_identical'] is True)
check(S1, 'two implementations agreed in verify_structure.py', F['all_agree'] is True)
check(S1, f"Excel formula checks in C1.xlsx = {T['rep']['excel_checks_true']}", T['rep']['excel_checks_true'] == '173/173')
print()
# ---------- PART 2: FACTS / CONSTRAINTS ----------
S2 = '2-CONSTRAINTS'
check(S2, 'P1: 1 <= Q..Y <= 37 in 328/328 rows', all(1 <= x <= 37 for a in A for x in a))
check(S2, 'P2: Q<W<E<R<T<Y in 328/328 rows', all(all(a[k] < a[k+1] for k in range(5)) for a in A))
check(S2, 'P3: 1 <= ABC <= 7 in 328/328 rows', all(1 <= x <= 7 for x in c))
for k in range(6):
    col = [a[k] for a in A]
    check(S2, f'D1.{k+1}: {k+1} <= {C[k]} <= {32+k}; observed {min(col)}..{max(col)}', all(k+1 <= x <= 32+k for x in col) and min(col) == F['marginals'][C[k]]['min'] and max(col) == F['marginals'][C[k]]['max'])
check(S2, 'D2: (Q-1)+sum inner gaps+(37-Y) = 36 in 328/328 rows', all((a[0]-1) + sum(a[k+1]-a[k] for k in range(5)) + (37-a[5]) == 36 for a in A))
for i, j in itertools.combinations(range(6), 2):
    d = [a[j]-a[i] for a in A]; tight = sum(x == j-i for x in d)
    rk = K['rows'][[r['code'] for r in K['rows']].index(f'D3.{C[i]}{C[j]}')]
    check(S2, f'D3.{C[i]}{C[j]}: {C[j]}-{C[i]} >= {j-i}; min {min(d)}, max {max(d)}, tight rows {tight}', min(d) >= j-i and tight == rk['binding']['count'])
check(S2, 'D4: 6 distinct values in block A, 328/328', all(len(set(a)) == 6 for a in A))
check(S2, f'D5: ABC <= Y in 328/328; min(Y-ABC) = {min(a[5]-x for a, x in zip(A, c))}', all(x <= a[5] for a, x in zip(A, c)))
ties = [sum(v == x for v in a) for a, x in zip(A, c)]
check(S2, f'D6: ABC equals at most one of Q..Y; ties in {sum(t == 1 for t in ties)} rows', max(ties) <= 1 and sum(t == 1 for t in ties) == 57)
pos = [1 + sum(v < x for v in a) for a, x in zip(A, c)]
check(S2, f'D7: pos(ABC) <= ABC in 328/328; equality in {sum(p == x for p, x in zip(pos, c))} rows', all(p <= x for p, x in zip(pos, c)))
q7 = [i for i, a in enumerate(A) if a[0] > 7]
check(S2, f'D8: Q>7 => ABC<Q; active in {len(q7)} rows', all(c[i] < A[i][0] for i in q7) and len(q7) == 92)
check(S2, 'D9: S1 = min(Q,ABC) <= 7 in 328/328', all(min(a[0], x) <= 7 for a, x in zip(A, c)))
sums = [sum(a) for a in A]
check(S2, f'D11: 21 <= row sum <= 207; observed {min(sums)}..{max(sums)}', all(21 <= s <= 207 for s in sums))
for k in range(5):
    a_s = sorted(a[k] for a in A); b_s = sorted(a[k+1] for a in A)
    check(S2, f'G1.{k+1} (Theorem A): {C[k]}_(r) < {C[k+1]}_(r) for r=1..328', all(x < y for x, y in zip(a_s, b_s)))
    check(S2, f'G2.{k+1}: #({C[k]}<=t) >= #({C[k+1]}<=t) for t=1..37', all(sum(a[k] <= t for a in A) >= sum(a[k+1] <= t for a in A) for t in range(1, 38)))
    md = sum(a[k+1]-a[k] for a in A) / n
    check(S2, f'G3.{k+1}: mean({C[k+1]})-mean({C[k]}) = {md:.4f} >= 1', md >= 1)
b_raw = 7*math.log2(37); b_con = math.log2(math.comb(37, 6)) + math.log2(7)
check(S2, f'bits removed per row by P1-P3 = {b_raw-b_con:.3f}', abs((b_raw-b_con) - K['total_saved']) < 1e-9)
check(S2, f'log2(6!) = {math.log2(720):.3f} bits removed by ordering', abs(math.log2(720) - K['bits'][3]['saved']) < 1e-9)
for j, cn in enumerate(ALL):
    from collections import Counter
    cnt = Counter(r[j] for r in rows); H = -sum(v/n*math.log2(v/n) for v in cnt.values())
    bound = math.log2(32) if j < 6 else math.log2(7)
    check(S2, f'entropy {cn} = {H:.4f} bits < bound {bound:.3f}', abs(H - T['kol']['H_marg'][cn]) < 1e-4 and H < bound)
# perturbation re-derived (pure python) for P1-P3 hereditary + G1 on blocks
bs, start = [], 0
for i in range(10):
    size = n//10 + (1 if i < n % 10 else 0); bs.append(range(start, start+size)); start += size
subsets = [[k for k in range(n) if k != i] for i in range(n)] + [[k for k in range(n) if k not in b] for b in bs] + \
          [list(range(n//2)), list(range(n//2, n)), list(range(0, n, 2)), list(range(1, n, 2))]
def rules_ok(idx):
    ok = all(all(A[i][k] < A[i][k+1] for k in range(5)) and 1 <= A[i][0] and A[i][5] <= 37 and 1 <= c[i] <= 7 for i in idx)
    for k in range(5):
        a_s = sorted(A[i][k] for i in idx); b_s = sorted(A[i][k+1] for i in idx)
        ok &= all(x < y for x, y in zip(a_s, b_s))
    return ok
check(S2, f'P1-P3 and G1 hold in every one of {len(subsets)} deletion subsets', all(rules_ok(s) for s in subsets))
print()
# ---------- PART 3: RULES ----------
S3 = '3-RULES'
def mean(x): return sum(x)/len(x)
def pear(x, y):
    mx, my = mean(x), mean(y); sx = math.sqrt(sum((a-mx)**2 for a in x)); sy = math.sqrt(sum((b-my)**2 for b in y))
    return sum((a-mx)*(b-my) for a, b in zip(x, y))/(sx*sy)
cols = [[r[j] for r in rows] for j in range(7)]
P = [[pear(cols[a], cols[b]) for b in range(7)] for a in range(7)]
check(S3, 'A3: 15/15 Pearson correlations within Q..Y positive', all(P[a][b] > 0 for a, b in itertools.combinations(range(6), 2)))
check(S3, 'A3: correlations decrease with column distance (each row of matrix)', all(P[i][j] > P[i][j+1] for i in range(6) for j in range(i+1, 5)) and all(P[i][j] > P[i][j-1] for i in range(6) for j in range(1, i)))
check(S3, f"A3 survives 342 deletions (from tests.json): decay LOO {T['loo']['decay']}, blocks {T['blocks']['decay']}", T['loo']['decay'] == '328/328' and T['blocks']['decay'] == '10/10')
mx = max(abs(P[6][k]) for k in range(6))
check(S3, f'A4: max |r(ABC, Q..Y)| = {mx:.4f}', abs(mx - T['full']['abc_absmax']) < 1e-9)
flips = sum(1 for k, v in T['sn'].items() if 'ABC' in k and (v['zero_inside'] or T['sn_blocks'][k][0] <= 0 <= T['sn_blocks'][k][1]))
check(S3, f'A4 NOT structure: sign flips under deletion in {flips}/6 ABC pairs', flips == 4)
for code, cond, msg in [
    ('E1', len({tuple(r) for r in rows}) == n, 'no duplicate rows'),
    ('E2', all(x not in a[3:] for a, x in zip(A, c)), 'ABC never equals R, T or Y'),
    ('E3', max(pos) <= 4, 'pos(ABC) <= 4'),
    ('E4', max(a[0] for a in A) <= 23, 'Q <= 23'),
    ('E5', min(a[5] for a in A) >= 11, 'Y >= 11'),
    ('E7', 41 <= min(sums) and max(sums) <= 182, 'row sum within 41..182')]:
    check(S3, f'{code} (observed, not derivable): {msg}', cond)
print()
print(f'TOTAL: {len(res)} checks, {sum(res)} PASS, {len(res)-sum(res)} FAIL.')
