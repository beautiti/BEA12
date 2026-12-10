# 
# timestamp: 2026-11-13T18:23:01.709Z
cat > /home/user/Mor/investigation3/i3_metrics.py <<'EOF'
#!/usr/bin/env python3
"""Step 2 (U1): candidate metrics on the space, with computational verification.
Usage: python3 -I i3_metrics.py <out_dir>   (reads <out_dir>/s11.json)"""
import sys, os, json, itertools
from math import comb, isqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
od = sys.argv[1]; s = json.load(open(os.path.join(od, "s11.json"))); X = s["x"]; A = s["Abc"]; n = len(X)
out = {}
def put(k, v): out[k] = v; sv = str(v); print(f"{k} = {sv if len(sv) < 300 else sv[:300] + ' ...'}")

# ---------- M1: Johnson distance identity on every pair of S11 records ----------
mm = 0
for i in range(n):
    si = set(X[i])
    for j in range(n):
        sj = set(X[j])
        if K - len(si & sj) * 1 != len(si ^ sj) // 2 or len(si ^ sj) % 2: mm += 1
put("M1_pairs_checked", n * n); put("M1_johnson_identity_mismatches", mm)

# ---------- M2: covering graph of the whole lattice Delta, BFS distance vs L1 on sorted coordinates ----------
it = itertools.chain.from_iterable(itertools.combinations(range(1, N_MAX + 1), K))
ALL = np.fromiter(it, dtype=np.int64).reshape(-1, K)
TAB = [np.array([comb(c, k + 1) for c in range(0, 64)], dtype=np.int64) for k in range(K)]
def rank_np(Y): return sum(TAB[k][Y[:, k] - 1] for k in range(K))
R = rank_np(ALL); order = np.argsort(R); ALL = ALL[order]; R = R[order]
put("M2_delta_size", int(len(ALL))); put("M2_colex_ranks_are_0_to_size_minus_1", bool(np.array_equal(R, np.arange(len(ALL)))))
def valid(Y): return (Y[:, 0] >= 1) & (Y[:, K - 1] <= N_MAX) & (np.diff(Y, axis=1) >= 1).all(1)
nbr = []; n_up = 0
for k in range(K):
    for step in (1, -1):
        Y = ALL.copy(); Y[:, k] += step; ok = valid(Y)
        idx = np.full(len(ALL), -1, dtype=np.int64); idx[ok] = rank_np(Y[ok]); nbr.append(idx)
        if step == 1: n_up += int(ok.sum())
put("M2_covering_pairs", n_up)
# colex jump across a single covering step
up_jumps = []
for k in range(K):
    Y = ALL.copy(); Y[:, k] += 1; ok = valid(Y); up_jumps.append(rank_np(Y[ok]) - np.arange(len(ALL))[ok])
J_all = np.concatenate(up_jumps)
put("M2_colex_jump_over_one_covering_step_min_max", [int(J_all.min()), int(J_all.max())])
def bfs(src):
    dist = np.full(len(ALL), -1, dtype=np.int64); dist[src] = 0; front = np.array([src]); d = 0
    while len(front):
        d += 1; cand = np.concatenate([a[front] for a in nbr]); cand = cand[cand >= 0]; cand = np.unique(cand)
        cand = cand[dist[cand] < 0]; dist[cand] = d; front = cand
    return dist
def rank1(x): return colex(x)
sources = {"bottom": [1, 2, 3, 4, 5, 6], "top": [32, 33, 34, 35, 36, 37], "s11_first": X[0], "s11_last": X[-1]}
bres = {}
for nm, x in sources.items():
    dist = bfs(rank1(x)); l1 = np.abs(ALL - np.array(x)).sum(1)
    bres[nm] = dict(source=list(x), reached=int((dist >= 0).sum()), max_distance=int(dist.max()), mismatches_vs_L1=int((dist != l1).sum()))
put("M2_bfs_vs_L1", bres)
# lattice formula on S11 pairs: L1(x,y) = r(x v y) - r(x ^ y) = r(x) + r(y) - 2 r(x ^ y), with componentwise max/min
r = lambda x: sum(v - (k + 1) for k, v in enumerate(x))
mm2 = 0; mm3 = 0; notin = 0
for i in range(n):
    for j in range(n):
        jo = [max(a, b) for a, b in zip(X[i], X[j])]; me = [min(a, b) for a, b in zip(X[i], X[j])]
        if not (all(jo[k] < jo[k + 1] for k in range(5)) and all(me[k] < me[k + 1] for k in range(5))): notin += 1
        l1 = d_L1x(X[i], X[j])
        if l1 != r(jo) - r(me): mm2 += 1
        if l1 != r(X[i]) + r(X[j]) - 2 * r(me): mm3 += 1
put("M2_join_meet_leave_delta", notin); put("M2_L1_eq_rjoin_minus_rmeet_mismatches", mm2); put("M2_L1_eq_modular_formula_mismatches", mm3)

# ---------- M3: invariance under the order-reversing involution mu, on every pair of S11 records ----------
MU = [mu(x) for x in X]
inv = {nm: sum(1 for i in range(n) for j in range(n) if f(X[i], X[j]) != f(MU[i], MU[j])) for nm, f in [("d_J", d_J), ("d_L1x", d_L1x), ("d_L1S", d_L1S)]}
put("M3_mu_invariance_mismatches", inv)

# ---------- M4: distributions over all unordered pairs of distinct S11 records ----------
Ms = matrices(X, A); iu = np.triu_indices(n, 1); npairs = len(iu[0])
put("M4_unordered_distinct_pairs", npairs)
dist = {}
for nm, M in Ms.items():
    v = M[iu]; vals, cnt = np.unique(v, return_counts=True)
    dist[nm] = dict(min=int(v.min()), max=int(v.max()), sum=int(v.sum()), mean_exact=fstr(Fr(int(v.sum()), npairs)),
                    mean_6dp=dec(Fr(int(v.sum()), npairs)), histogram={str(int(a)): int(c) for a, c in zip(vals, cnt)})
put("M4_pair_distributions", dist)
put("M4_metric_axioms_on_matrices", {nm: dict(zero_diagonal=bool((np.diag(M) == 0).all()), symmetric=bool((M == M.T).all()),
     positive_off_diagonal_for_distinct=bool((M[iu] > 0).all()) if nm != "d_eq_Abc" else "not applicable (Abc values repeat)") for nm, M in Ms.items()})

# ---------- M5: Pearson correlation between metrics across all unordered pairs (exact integer sums) ----------
def corr_exact(a, b):
    a = [int(t) for t in a]; b = [int(t) for t in b]; m = len(a)
    sa, sb = sum(a), sum(b); saa = sum(t * t for t in a); sbb = sum(t * t for t in b); sab = sum(x * y for x, y in zip(a, b))
    cov = m * sab - sa * sb; va = m * saa - sa * sa; vb = m * sbb - sb * sb
    c2 = Fr(cov * cov, va * vb); sg = 1 if cov > 0 else (-1 if cov < 0 else 0)
    # 6-decimal value of sign*sqrt(c2) computed exactly with integer square root
    sc = 10 ** 12; q = isqrt(c2.numerator * sc * sc // c2.denominator)       # floor(sqrt(c2) * 10^12)
    return dec(Fr(sg * q, sc))
names = list(Ms); cm = {}
for a_, b_ in itertools.combinations(names, 2): cm[f"{a_}~{b_}"] = corr_exact(Ms[a_][iu], Ms[b_][iu])
put("M5_pearson_between_metrics_over_pairs", cm)
save(os.path.join(od, "metrics.json"), out)
EOF
cd /home/user/Mor && time python3 -I investigation3/i3_data.py analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx investigation3/results /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/np/examiner_recomputation/inv2/results/seq.json && time python3 -I investigation3/i3_metrics.py investigation3/results
