"""Dataset-level structure facts, computed twice (pure Python = A, numpy/pandas = B)."""
import csv, json, math, sys, itertools
from collections import Counter
import numpy as np
import pandas as pd
import openpyxl

UP = sys.argv[1]
F1 = f"{UP}/d20451ca-table7_sorted.csv"
F2 = f"{UP}/966b16f7-table_____________.csv"
X1 = f"{UP}/edc8af2e-C1.xlsx"
X2 = f"{UP}/61d7427c-order_statistics_7.xlsx"
C = ['Q', 'W', 'E', 'R', 'T', 'Y']
ALL = C + ['ABC']
out = {}
agree = []

def chk(name, a, b):
    ok = (a == b) if not isinstance(a, float) else abs(a - b) < 1e-9
    agree.append((name, ok))
    if not ok:
        print("DISAGREE", name, a, b)
    return a

# ---------- load ----------
rowsA = [[int(r[c]) for c in ALL] for r in csv.DictReader(open(F1))]
df = pd.read_csv(F1)[ALL].astype(int)
M = df.to_numpy()
n = chk('n', len(rowsA), M.shape[0])
out['n'] = n; out['p'] = 7

# sources identical
r2 = [[int(r[c]) for c in ALL] for r in csv.DictReader(open(F2))]
out['csv2_identical'] = chk('csv2', r2 == rowsA, bool((pd.read_csv(F2)[ALL].to_numpy() == M).all()))
wb = openpyxl.load_workbook(X1, read_only=True, data_only=True)
xd = [list(r[1:8]) for r in list(wb['Data'].iter_rows(values_only=True))[1:]]
out['C1_Data_identical'] = xd == rowsA
wb2 = openpyxl.load_workbook(X2, read_only=True, data_only=True)
xs = [list(r[1:8]) for r in list(wb2.worksheets[0].iter_rows(values_only=True))[1:]]
out['order_stats_xlsx_identical'] = xs == rowsA
out['missing'] = int(df.isna().sum().sum())
out['distinct_rows'] = chk('distinct', len({tuple(r) for r in rowsA}), len(np.unique(M, axis=0)))
out['distinct_6sets'] = chk('distinct6', len({tuple(r[:6]) for r in rowsA}), len(np.unique(M[:, :6], axis=0)))

# ---------- support region ----------
inD_A = sum(all(1 <= r[0] and r[5] <= 37 and r[k] < r[k+1] for k in range(5)) and 1 <= r[6] <= 7 for r in rowsA)
inD_B = int(((M[:, 0] >= 1) & (M[:, 5] <= 37) & (np.diff(M[:, :6], axis=1) >= 1).all(1) & (M[:, 6] >= 1) & (M[:, 6] <= 7)).sum())
out['in_D'] = chk('inD', inD_A, inD_B)
out['size_D'] = math.comb(37, 6) * 7
out['size_D6'] = math.comb(37, 6)

# ---------- marginals ----------
marg = {}
for j, c in enumerate(ALL):
    col = [r[j] for r in rowsA]
    s = sorted(col)
    a = dict(min=s[0], max=s[-1], distinct=len(set(col)), sum=sum(col))
    b = dict(min=int(M[:, j].min()), max=int(M[:, j].max()), distinct=int(len(np.unique(M[:, j]))), sum=int(M[:, j].sum()))
    for k in a: chk(f'{c}.{k}', a[k], b[k])
    a['mean'] = round(a['sum'] / n, 4)
    a['median'] = (s[n//2 - 1] + s[n//2]) / 2
    chk(f'{c}.median', a['median'], float(np.median(M[:, j])))
    if j < 6:
        k = j + 1
        a['allowed'] = [k, 31 + k]
        a['allowed_size'] = 32
    else:
        a['allowed'] = [1, 7]; a['allowed_size'] = 7
    marg[c] = a
out['marginals'] = marg

# empirical CDF chain: #(X_k<=t) >= #(X_{k+1}<=t) for all t
cdfA = {c: [sum(r[j] <= t for r in rowsA) for t in range(0, 38)] for j, c in enumerate(C)}
cdfB = {c: [int((M[:, j] <= t).sum()) for t in range(0, 38)] for j, c in enumerate(C)}
chk('cdf', cdfA, cdfB)
dom = []
for a, b in zip(C, C[1:]):
    ge = all(cdfA[a][t] >= cdfA[b][t] for t in range(38))
    strict_t = [t for t in range(38) if cdfA[a][t] > cdfA[b][t]]
    dom.append(dict(pair=f'{a}>{b}', all_t_ge=ge, strict_count=len(strict_t), t_equal=[t for t in range(1, 37) if cdfA[a][t] == cdfA[b][t]]))
out['cdf_chain'] = dom
# quantile chain at every order statistic rank r=1..n
qA = {c: sorted(r[j] for r in rowsA) for j, c in enumerate(C)}
out['rank_chain_strict'] = all(qA[C[i]][r] < qA[C[i+1]][r] for i in range(5) for r in range(n))
out['rank_chain_strict_B'] = bool((np.diff(np.sort(M[:, :6], axis=0), axis=1) >= 1).all())
chk('rankchain', out['rank_chain_strict'], out['rank_chain_strict_B'])
# mean identity
gm = (marg['Q']['sum'] - n) + (marg['Y']['sum'] - marg['Q']['sum']) + (37*n - marg['Y']['sum'])
out['mean_gap_identity'] = gm / n

# ---------- column x value occupancy (37x6) ----------
occ = [[sum(r[j] == v for r in rowsA) for j in range(6)] for v in range(1, 38)]
occB = [[int((M[:, j] == v).sum()) for j in range(6)] for v in range(1, 38)]
chk('occ', occ, occB)
struct_zero = [(v, j+1) for v in range(1, 38) for j in range(6) if not (j+1 <= v <= 32 + j)]
out['colval_cells_total'] = 37*6
out['colval_struct_zero'] = len(struct_zero)
out['colval_struct_zero_nonzero'] = sum(occ[v-1][k-1] > 0 for v, k in struct_zero)
allowed_cells = [(v, j+1) for v in range(1, 38) for j in range(6) if j+1 <= v <= 32 + j]
out['colval_allowed'] = len(allowed_cells)
out['colval_allowed_occupied'] = sum(occ[v-1][k-1] > 0 for v, k in allowed_cells)
out['colval_allowed_empty'] = [(v, k) for v, k in allowed_cells if occ[v-1][k-1] == 0]
tot = [sum(x) for x in occ]
out['value_totals'] = tot
out['value_total_sum'] = sum(tot)
out['abc_counts'] = [sum(r[6] == v for r in rowsA) for v in range(1, 8)]
chk('abc_counts', out['abc_counts'], [int((M[:, 6] == v).sum()) for v in range(1, 8)])

# ---------- pairwise joint support ----------
pairs = []
for i, j in itertools.combinations(range(6), 2):
    d = [r[j] - r[i] for r in rowsA]
    dB = M[:, j] - M[:, i]
    chk(f'd{i}{j}', (min(d), max(d)), (int(dB.min()), int(dB.max())))
    allowed = [(a, b) for a in range(i+1, 33+i) for b in range(j+1, 33+j) if b - a >= j - i]
    cells = {(r[i], r[j]) for r in rowsA}
    viol = sum(1 for (a, b) in cells if b - a < j - i)
    pairs.append(dict(pair=f'{C[i]}-{C[j]}', min_diff_allowed=j-i, max_diff_allowed=36-(5-(j-i)) - (j-i) + (j-i) if False else 31 + (j - i) - (j - i) + (j-i),
                      obs_min_diff=min(d), obs_max_diff=max(d),
                      rows_at_min=sum(x == j - i for x in d),
                      cells_allowed=len(allowed), cells_occupied=len(cells), cells_forbidden_occupied=viol))
# correct max diff: X_j - X_i <= (31+j+1) - (i+1) ... recompute plainly
for p, (i, j) in zip(pairs, itertools.combinations(range(6), 2)):
    p['max_diff_allowed'] = 31 + (j - i) if False else (32 + j) - (i + 1)
    # max X_j=32+j (0-based j -> position j+1 -> 31+j+1), min X_i=i+1
out['pairs'] = pairs
# ABC vs columns
abcp = []
for j, c in enumerate(C):
    gt = sum(r[6] > r[j] for r in rowsA); eq = sum(r[6] == r[j] for r in rowsA); lt = sum(r[6] < r[j] for r in rowsA)
    chk(f'abc{c}', (gt, eq, lt), (int((M[:, 6] > M[:, j]).sum()), int((M[:, 6] == M[:, j]).sum()), int((M[:, 6] < M[:, j]).sum())))
    cells = {(r[j], r[6]) for r in rowsA}
    allowed = 32 * 7 if c != 'Y' else 32 * 7  # all (value,ABC) combos allowed except ABC>Y with Y<6 impossible anyway
    abcp.append(dict(col=c, abc_gt=gt, abc_eq=eq, abc_lt=lt, cells_occupied=len(cells), cells_allowed=32*7))
out['abc_vs_cols'] = abcp
out['abc_in_set'] = sum(r[6] in r[:6] for r in rowsA)

# ---------- correlation ----------
def pearson(x, y):
    mx, my = sum(x)/len(x), sum(y)/len(y)
    sxy = sum((a-mx)*(b-my) for a, b in zip(x, y)); sx = math.sqrt(sum((a-mx)**2 for a in x)); sy = math.sqrt(sum((b-my)**2 for b in y))
    return sxy/(sx*sy)
def ranks(x):
    s = sorted(range(len(x)), key=lambda i: x[i]); r = [0]*len(x); i = 0
    while i < len(x):
        k = i
        while k+1 < len(x) and x[s[k+1]] == x[s[i]]: k += 1
        for t in range(i, k+1): r[s[t]] = (i+k)/2 + 1
        i = k+1
    return r
cols = [[r[j] for r in rowsA] for j in range(7)]
P_A = [[pearson(cols[a], cols[b]) for b in range(7)] for a in range(7)]
S_A = [[pearson(ranks(cols[a]), ranks(cols[b])) for b in range(7)] for a in range(7)]
P_B = df.corr(method='pearson').to_numpy(); S_B = df.corr(method='spearman').to_numpy()
assert np.allclose(P_A, P_B, atol=1e-12) and np.allclose(S_A, S_B, atol=1e-12)
agree.append(('corr', True))
out['pearson'] = [[round(x, 3) for x in r] for r in P_A]
out['spearman'] = [[round(x, 3) for x in r] for r in S_A]
P6 = np.array(P_A)[:6, :6]
out['QY_corr_positive'] = int((P6[np.triu_indices(6, 1)] > 0).sum())
out['QY_spear_positive'] = int((np.array(S_A)[:6, :6][np.triu_indices(6, 1)] > 0).sum())
def decay(Mx):
    Mx = np.array(Mx)[:6, :6]; ok = True
    for a in range(6):
        right = [Mx[a, b] for b in range(a+1, 6)]; left = [Mx[a, b] for b in range(a-1, -1, -1)]
        ok &= all(x > y for x, y in zip(right, right[1:])) and all(x > y for x, y in zip(left, left[1:]))
    return bool(ok)
out['QY_pearson_decay'] = decay(P_A); out['QY_spearman_decay'] = decay(S_A)
out['abc_pearson_range'] = [round(min(P_A[6][:6]), 3), round(max(P_A[6][:6]), 3)]
ev7 = np.sort(np.linalg.eigvalsh(np.array(P_A)))[::-1]; ev6 = np.sort(np.linalg.eigvalsh(P6))[::-1]
out['eig7'] = [round(float(x), 3) for x in ev7]; out['eig6'] = [round(float(x), 3) for x in ev6]
out['rank_M'] = int(np.linalg.matrix_rank(M)); out['rank_M_centered'] = int(np.linalg.matrix_rank(M - M.mean(0)))

# ---------- partitions ----------
pos = [1 + sum(x < r[6] for x in r[:6]) for r in rowsA]
out['abc_pos'] = dict(sorted(Counter(pos).items()))
out['abc_pos_le_abc'] = all(p <= r[6] for p, r in zip(pos, rowsA))
out['n_distinct_per_row'] = dict(sorted(Counter(len(set(r)) for r in rowsA).items()))

# ---------- between rows ----------
ov = Counter(len(set(a[:6]) & set(b[:6])) for a, b in itertools.combinations(rowsA, 2))
out['overlap'] = dict(sorted(ov.items())); out['n_pairs'] = math.comb(n, 2)
ovB = Counter()
S = np.zeros((n, 38), bool)
for i, r in enumerate(M[:, :6]): S[i, r] = True
G = S.astype(int) @ S.astype(int).T
iu = np.triu_indices(n, 1)
ovB = dict(sorted(Counter(G[iu].tolist()).items()))
chk('overlap', out['overlap'], ovB)

out['all_agree'] = all(ok for _, ok in agree); out['n_checks'] = len(agree)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1, default=int)
print(json.dumps({k: out[k] for k in out if k not in ('pearson', 'spearman', 'value_totals')}, ensure_ascii=False, default=int))
