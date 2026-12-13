"""Structure tests on the real data only. No simulation, no random numbers, no model.
Perturbations are deterministic deletions of real rows. Representations are bijective re-encodings."""
import csv, json, math, sys, itertools
from collections import Counter
import numpy as np, pandas as pd, openpyxl

UP, OUT = sys.argv[1], sys.argv[2]
C = ['Q','W','E','R','T','Y']; ALL = C + ['ABC']
df = pd.read_csv(f'{UP}/d20451ca-table7_sorted.csv')
M = df[ALL].to_numpy().astype(int); n = len(M)
A6 = M[:, :6]; c = M[:, 6]
R = {}

# ---------- structure items as functions of a row-subset index ----------
def corr(X):  # pearson
    return np.corrcoef(X, rowvar=False)
def items(idx):
    X = M[idx]; a = X[:, :6]; cc = X[:, 6]
    P = corr(X)
    P6 = P[:6, :6]
    adj = [P6[i, i+1] for i in range(5)]
    decay = all(P6[i, j] > P6[i, j+1] for i in range(6) for j in range(i+1, 5)) and \
            all(P6[i, j] > P6[i, j-1] for i in range(6) for j in range(1, i))
    means = X.mean(0)
    cdf_ok = all(((a[:, k] <= t).sum() >= (a[:, k+1] <= t).sum()) for k in range(5) for t in range(1, 38))
    return dict(
        chain=int((np.diff(a, axis=1) >= 1).all(1).sum()), n=len(idx),
        pos_domain=int(((a >= np.arange(1, 7)) & (a <= np.arange(32, 38))).all(1).sum()),
        gap36=int((((a[:, 0]-1) + (a[:, 5]-a[:, 0]) + (37-a[:, 5])) == 36).sum()),
        abc_dom=int(((cc >= 1) & (cc <= 7)).sum()),
        abc_gt_Y=int((cc > a[:, 5]).sum()),
        abc_multi_tie=int(((a == cc[:, None]).sum(1) > 1).sum()),
        cdf_chain=bool(cdf_ok),
        mean_chain=bool(all(means[k] < means[k+1] for k in range(5))),
        min_mean_gap=float(min(np.diff(means[:6]))),
        qy_pos=int((P6[np.triu_indices(6, 1)] > 0).sum()),
        decay=bool(decay),
        adj_min=float(min(adj)), adj_max=float(max(adj)),
        far=float(P6[0, 5]),
        abc_absmax=float(np.abs(P[6, :6]).max()),
        dup=int(len(idx) - len(np.unique(X, axis=0))),
    )

full = items(np.arange(n)); R['full'] = full

# ---------- 1. perturbation: deterministic deletions ----------
pert = {}
loo = [items(np.delete(np.arange(n), i)) for i in range(n)]
blocks = np.array_split(np.arange(n), 10)
blk = [items(np.setdiff1d(np.arange(n), b)) for b in blocks]
halves = {'first_half': items(np.arange(n//2)), 'second_half': items(np.arange(n//2, n)),
          'odd_rows': items(np.arange(0, n, 2)), 'even_rows': items(np.arange(1, n, 2))}
def summarize(lst):
    keys = lst[0].keys(); s = {}
    for k in keys:
        v = [d[k] for d in lst]
        if isinstance(v[0], bool): s[k] = f"{sum(v)}/{len(v)}"
        elif k in ('chain','pos_domain','gap36','abc_dom','n'): s[k] = f"{min(d[k]==d['n'] for d in lst)}"
        else: s[k] = [round(min(v), 4), round(max(v), 4)]
    return s
R['loo'] = summarize(loo); R['loo_count'] = len(loo)
R['blocks'] = summarize(blk); R['block_sizes'] = [len(b) for b in blocks]
R['halves'] = {k: {kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in v.items()} for k, v in halves.items()}
# hard rules in every perturbation: count subsets where rule holds on all rows
def hard_ok(lst):
    return dict(chain=sum(d['chain']==d['n'] for d in lst), pos=sum(d['pos_domain']==d['n'] for d in lst),
                gap=sum(d['gap36']==d['n'] for d in lst), abc=sum(d['abc_dom']==d['n'] for d in lst),
                gtY=sum(d['abc_gt_Y']==0 for d in lst), tie=sum(d['abc_multi_tie']==0 for d in lst),
                dup=sum(d['dup']==0 for d in lst), total=len(lst))
R['hard_loo'] = hard_ok(loo); R['hard_blocks'] = hard_ok(blk); R['hard_halves'] = hard_ok(list(halves.values()))

# ---------- 2. representation independence ----------
rep = {}
# R2: second CSV (column order permuted)
d2 = pd.read_csv(f'{UP}/966b16f7-table_____________.csv')[ALL].to_numpy()
rep['csv_permuted_identical'] = bool((d2 == M).all())
# R3: Excel formulas vs python (C1 checks sheet)
wb = openpyxl.load_workbook(f'{UP}/edc8af2e-C1.xlsx', read_only=True, data_only=True)
chk = [r[2] for r in list(wb['Checks'].iter_rows(values_only=True))[1:] if r[2] is not None]
rep['excel_checks_true'] = f"{sum(1 for x in chk if x is True)}/{len(chk)}"
# R4: S1..S7 (merge-sort) ; R5: distinct X(k)
S = np.sort(M, axis=1)
rep['S_matches_file'] = bool((S == df[[f'S{i}' for i in range(1, 8)]].to_numpy()).all())
rep['S_nondecreasing'] = int((np.diff(S, axis=1) >= 0).all(1).sum())
rep['S7_eq_Y'] = int((S[:, 6] == A6[:, 5]).sum())
# R6: ranks (Spearman), Kendall
Ps = df[ALL].corr('spearman').to_numpy()
_I, _J = np.triu_indices(n, 1)
def _taub(x, y):
    sx = np.sign(x[_I]-x[_J]); sy = np.sign(y[_I]-y[_J])
    return (sx*sy).sum() / np.sqrt((sx != 0).sum() * (sy != 0).sum())
Pk = np.array([[_taub(M[:, a], M[:, b]) for b in range(7)] for a in range(7)])
def pat(P):
    P6 = P[:6, :6]
    return dict(pos=int((P6[np.triu_indices(6, 1)] > 0).sum()),
                decay=bool(all(P6[i, j] > P6[i, j+1] for i in range(6) for j in range(i+1, 5)) and all(P6[i, j] > P6[i, j-1] for i in range(6) for j in range(1, i))),
                abc_absmax=round(float(np.abs(P[6, :6]).max()), 4), adj=[round(float(P6[i, i+1]), 3) for i in range(5)])
rep['pearson'] = pat(corr(M)); rep['spearman'] = pat(Ps); rep['kendall'] = pat(Pk)
# R7: mirror x -> 38-x (bijection of 1..37), columns re-ordered so chain is increasing
Mir = 38 - A6[:, ::-1]
rep['mirror_chain'] = int((np.diff(Mir, axis=1) >= 1).all(1).sum())
rep['mirror_pos_domain'] = int(((Mir >= np.arange(1, 7)) & (Mir <= np.arange(32, 38))).all(1).sum())
Pm = corr(Mir); rep['mirror_corr_equal_reversed'] = bool(np.allclose(Pm, corr(A6)[::-1, ::-1]))
# R8: gaps (7 spacings) ; R9: binary incidence 328x37
G = np.column_stack([A6[:, 0]-1, np.diff(A6, axis=1), 37-A6[:, 5]])
rep['gaps_sum36'] = int((G.sum(1) == 36).sum()); rep['gaps_inner_ge1'] = int((G[:, 1:6] >= 1).all(1).sum())
rep['gaps_outer_ge0'] = int(((G[:, 0] >= 0) & (G[:, 6] >= 0)).all() and n)
rep['gaps_means'] = [round(float(x), 3) for x in G.mean(0)]
B = np.zeros((n, 37), int)
for i, r in enumerate(A6): B[i, r-1] = 1
rep['incidence_rowsum6'] = int((B.sum(1) == 6).sum())
rep['incidence_colsum_total'] = int(B.sum())
# bijection check: incidence -> sorted set recovers A6
rep['incidence_roundtrip'] = bool(all((np.flatnonzero(B[i])+1 == A6[i]).all() for i in range(n)))
rep['gaps_roundtrip'] = bool((np.cumsum(G[:, :6], axis=1) + 1 == A6).all())
R['rep'] = rep

# ---------- 3. decomposition to the individual ----------
dec = {}
D = np.diff(A6, axis=1)
dec['row_diffs_min'] = [int(x) for x in D.min(0)]
dec['rows_all_diffs_ge1'] = int((D >= 1).all(1).sum())
dec['mean_diff_equals_mean_of_row_diffs'] = [round(float(x), 4) for x in D.mean(0)]
dec['mean_gap_check'] = bool(np.allclose(D.mean(0), np.diff(M[:, :6].mean(0))))
# CDF chain: count per t of rows responsible: #(X_k<=t) - #(X_{k+1}<=t) = #rows with X_k<=t<X_{k+1}
dec['cdf_decomp_ok'] = bool(all(((A6[:, k] <= t).sum() - (A6[:, k+1] <= t).sum()) == ((A6[:, k] <= t) & (A6[:, k+1] > t)).sum() for k in range(5) for t in range(1, 38)))
# Kendall at level of row-pairs: concordant / discordant / tied counts for each column pair
pairs = list(itertools.combinations(range(n), 2))
I = np.array([p[0] for p in pairs]); J = np.array([p[1] for p in pairs])
kc = {}
for a, b in itertools.combinations(range(7), 2):
    sa = np.sign(M[I, a] - M[J, a]); sb = np.sign(M[I, b] - M[J, b]); pr = sa * sb
    kc[f'{ALL[a]}-{ALL[b]}'] = dict(conc=int((pr > 0).sum()), disc=int((pr < 0).sum()), tied=int((pr == 0).sum()))
dec['pairs_total'] = len(pairs); dec['kendall_counts'] = kc
# Pearson contribution per row: z_a*z_b ; share of rows with positive contribution
Z = (M - M.mean(0)) / M.std(0)
pc = {}
for a, b in itertools.combinations(range(7), 2):
    prod = Z[:, a] * Z[:, b]
    pc[f'{ALL[a]}-{ALL[b]}'] = dict(pos=int((prod > 0).sum()), neg=int((prod < 0).sum()), zero=int((prod == 0).sum()), r=round(float(prod.mean()), 4))
dec['pearson_row_contrib'] = pc
R['dec'] = dec

# ---------- 4. Kolmogorov / description length (exact counting) ----------
kol = {}
kol['bits_raw_row'] = 6*math.log2(37) + math.log2(7)          # 7 free fields, no rule
kol['bits_constrained_row'] = math.log2(math.comb(37, 6)) + math.log2(7)  # rules applied
kol['bits_saved_row'] = kol['bits_raw_row'] - kol['bits_constrained_row']
kol['bits_saved_total'] = n * kol['bits_saved_row']
kol['space_raw'] = 37**6 * 7; kol['space_constrained'] = math.comb(37, 6) * 7
kol['fraction_space_allowed'] = kol['space_constrained'] / kol['space_raw']
kol['log2_6fact'] = math.log2(720)
def H(x):
    p = np.array(list(Counter(x).values()), float) / len(x); return float(-(p*np.log2(p)).sum())
kol['H_marg'] = {ALL[j]: round(H(M[:, j].tolist()), 4) for j in range(7)}
kol['H_bound'] = {**{k: math.log2(32) for k in C}, 'ABC': math.log2(7)}
kol['H_any_column_bound_unsorted'] = math.log2(37)
kol['H_gaps'] = [round(H(G[:, j].tolist()), 4) for j in range(7)]
# conditional structure: given Q=q, number of allowed completions C(37-q,5) -> bits
kol['completions_given_Q'] = {int(q): math.comb(37-q, 5) for q in sorted(set(A6[:, 0]))}
kol['bits_given_Q_mean'] = float(np.mean([math.log2(math.comb(37-q, 5)) for q in A6[:, 0]]))
kol['bits_A_unconditional'] = math.log2(math.comb(37, 6))
R['kol'] = kol

# ---------- 5. signal vs noise inside the data ----------
P = corr(M); Pl = np.array([corr(np.delete(M, i, 0)) for i in range(n)])
sn = {}
for a, b in itertools.combinations(range(7), 2):
    v = Pl[:, a, b]
    sn[f'{ALL[a]}-{ALL[b]}'] = dict(r=round(float(P[a, b]), 4), loo_min=round(float(v.min()), 4), loo_max=round(float(v.max()), 4),
                                    sign_stable=bool((np.sign(v) == np.sign(P[a, b])).all()), zero_inside=bool(v.min() <= 0 <= v.max()))
R['sn'] = sn
Pb = np.array([corr(np.delete(M, b, 0)) for b in blocks])
R['sn_blocks'] = {f'{ALL[a]}-{ALL[b]}': [round(float(Pb[:, a, b].min()), 4), round(float(Pb[:, a, b].max()), 4)] for a, b in itertools.combinations(range(7), 2)}
json.dump(R, open(OUT, 'w'), ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
print(json.dumps({k: R[k] for k in ['full', 'loo', 'blocks', 'hard_loo', 'hard_blocks', 'hard_halves', 'rep', 'kol']}, default=str, ensure_ascii=False)[:6000])
