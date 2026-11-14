#!/usr/bin/env python3
"""Protocol stages 6 and 7.
6.1 formal concept analysis: exact implications from time attributes (premises of one or two attributes) to record
    attributes (v in x, v not in x, Abc = a); raw gain = bits saved on the premise's extent
6.2 time direction against the lattice order: Dilworth/Mirsky on same-weekday weekly series; exact enumeration over all
    W! orders of a window of the share of orders with at most / at least as many lattice inversions as time
7.1-7.2 same-week structure (schedule clock): intersections of records in the same week vs all pairs; disjoint weeks;
    pair packing (first repeated pair vs the Johnson bound)
7.3 prefix coverage and shadows: Kruskal-Katona minimum shadow, Schonheim covering bound, greedy covering
Usage: python3 -I t_stage67.py <S11|FULL> <stage01.json> <out.json>"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_lib import *

DS, S01, OUT = sys.argv[1:4]
data = load(DS); C = clocks(data); d = data["d"]; n = data["n"]; X = data["X"]; Abc = data["Abc"]; N = space_N(X)
s01 = json.load(open(S01)); out = {}
P = lambda k, v: put(out, k, v)
P("S67_dataset", DS)
def want(sec):
    s = os.environ.get("T_SECTIONS")
    return (not s) or sec in s.split(",")
Bm = membership(X, N)
slot = C["c3_slot"]; gap = C["gap_before"]; month = C["month"]
reg = np.zeros(n, dtype=np.int64)
if "S1_6_space_regimes" in s01:
    dates_ = [str(x) for x in data["dates"]]
    for r_, sg in enumerate(s01["S1_6_space_regimes"]): reg[dates_.index(sg["first_date"]):] = r_
NREG = int(reg.max()) + 1          # FULL: references are taken inside each space regime

# ================= 6.1 FCA implications =================
if want("6.1"):
    slot = C["c3_slot"]; gap = C["gap_before"]; month = C["month"]
    tattr = {}
    for s in range(7): tattr[f"slot={SLOT_NAMES[s]}"] = slot == s
    for gv in (2, 3, 4, 5): tattr[f"gap={gv}"] = gap == gv
    tattr["gap>5"] = gap > 5
    for m in range(1, 13): tattr[f"month={m}"] = month == m
    for m in range(2, 8):
        for r in range(m): tattr[f"day_mod{m}={r}"] = (C["c1_day"] % m) == r
    rattr = {}
    for v in range(1, N + 1): rattr[f"{v} in x"] = Bm[:, v - 1] == 1; rattr[f"{v} not in x"] = Bm[:, v - 1] == 0
    for a in sorted(set(Abc.tolist())): rattr[f"Abc={a}"] = Abc == a
    rnames = list(rattr); RM = np.array([rattr[k] for k in rnames])               # (R, n)
    freq_r = np.stack([RM[:, reg == r_].mean(1) for r_ in range(NREG)], 1)          # (R, regimes)
    bits_rec = -np.log2(np.where(freq_r > 0, freq_r, 1.0))[:, reg]                   # (R, n): bits of each attribute value per record
    tnames = list(tattr); impl = []; tried61 = 0
    prem = [(a,) for a in tnames] + list(itertools.combinations(tnames, 2))
    for pr in prem:
        ext = np.logical_and.reduce([tattr[a] for a in pr]); m = int(ext.sum())
        if m < 2: continue
        allr = RM[:, ext].all(1); tried61 += len(rnames)
        for ri in np.nonzero(allr)[0]:
            impl.append(dict(premise=list(pr), conclusion=rnames[ri], support=m, raw_gain=float(bits_rec[ri, ext].sum())))
    impl.sort(key=lambda r: -r["raw_gain"])
    for r in impl: r["raw_gain_3dp"] = f3(r["raw_gain"])
    P("S6_1_time_attributes", len(tnames)); P("S6_1_record_attributes", len(rnames)); P("S6_1_rules_tried", tried61)
    P("S6_1_exact_implications", len(impl)); P("S6_1_top_implications", impl[:25])
    P("S6_1_max_raw_gain_3dp", f3(impl[0]["raw_gain"]) if impl else "0.000"); P("S6_1_max_raw_gain", impl[0]["raw_gain"] if impl else 0.0)

# ================= 6.2 time direction vs lattice order =================
if want("6.2"):
    def leq(a, b): return bool(np.all(a <= b))
    def weekly_runs():
        pos = {int(x): i for i, x in enumerate(d.tolist())}; runs = []; used = set()
        for i, x in enumerate(d.tolist()):
            if (x - 7) in pos: continue
            run = []; y = x
            while y in pos: run.append(pos[y]); y += 7
            if len(run) >= 2: runs.append(run)
        return runs
    def chain_stats(idx):
        """longest chain going up in the lattice along time, longest going down"""
        up = [1] * len(idx); dn = [1] * len(idx)
        for j in range(len(idx)):
            for i in range(j):
                if leq(X[idx[i]], X[idx[j]]): up[j] = max(up[j], up[i] + 1)
                if leq(X[idx[j]], X[idx[i]]): dn[j] = max(dn[j], dn[i] + 1)
        return max(up), max(dn)
    runs = weekly_runs(); lr = sorted(runs, key=len, reverse=True)[:6]
    P("S6_2_weekly_series", [dict(start=str(data["dates"][r[0]]), length=len(r), longest_up_chain=chain_stats(r)[0], longest_down_chain=chain_stats(r)[1]) for r in lr])
    Wn = 12; from math import factorial
    def window_enum(idx):
        k = len(idx); comp = np.zeros((k, k), dtype=np.int64)          # comp[i,j]=1: record i strictly below record j in the lattice
        for i in range(k):
            for j in range(k):
                if i != j and leq(X[idx[i]], X[idx[j]]): comp[i, j] = 1
        maxinv = int(comp.sum()); obs = int(sum(comp[j, i] for i in range(k) for j in range(i + 1, k)))   # earlier i above later j
        dp = np.zeros((1 << k, maxinv + 1), dtype=object); dp[0, 0] = 1
        for S in range(1 << k):
            row = dp[S]
            if not any(row): continue
            members = [i for i in range(k) if S >> i & 1]
            for e in range(k):
                if S >> e & 1: continue
                add = sum(comp[e, i] for i in members)          # placed earlier elements above e -> inversions
                T = S | (1 << e)
                if add: dp[T, add:] = dp[T, add:] + row[:maxinv + 1 - add]
                else: dp[T] = dp[T] + row
        full = dp[(1 << k) - 1]; tot = factorial(k); assert sum(full) == tot
        le = sum(full[:obs + 1]); ge = sum(full[obs:])
        return dict(comparable_pairs=maxinv, inversions=obs, log2_share_le=f3(lg(le) - lg(tot)), log2_share_ge=f3(lg(ge) - lg(tot)))
    wins = [window_enum(list(range(s, s + Wn))) for s in range(0, n - Wn + 1, Wn)] if n <= 2000 else []
    P("S6_2_window_size", Wn); P("S6_2_windows", len(wins)); P("S6_2_window_results", wins)
    if wins:
        P("S6_2_min_log2_share_any_tail", f3(min(min(float(w["log2_share_le"]), float(w["log2_share_ge"])) for w in wins)))
        P("S6_2_log2_number_of_tails", f3(lg(2 * len(wins))))

# ================= 7.1-7.2 same-week structure =================
if want("7.1"):
    I, J = np.triu_indices(n, 1)
    inter_all = (Bm[I] * Bm[J]).sum(1)
    pool = np.bincount(inter_all, minlength=7).astype(float)
    rp = np.zeros((NREG, 7)); okp = reg[I] == reg[J]; np.add.at(rp, (reg[I][okp], inter_all[okp]), 1)
    nlr = -np.log2(np.where(rp > 0, rp / np.maximum(rp.sum(1, keepdims=True), 1), 1.0))
    nl_pair = nlr[reg[I], inter_all]                                                  # per-pair code length, regime pooled
    wk = C["c3_week"]; same = wk[I] == wk[J]
    same = same & (reg[I] == reg[J])
    def wk_gain(mask):
        idx = np.nonzero(mask)[0]; vals = inter_all[idx]; rg = reg[I][idx]
        Lp = float(nl_pair[idx].sum()); Le = 0.0
        for r_ in np.unique(rg): Le += L_free_counts(np.bincount(vals[rg == r_], minlength=7), 7)
        return Lp - Le, np.bincount(vals, minlength=7)
    sidx = np.nonzero(same)[0]
    tkey = np.array([f"{SLOT_NAMES[slot[I[q]]]}-{SLOT_NAMES[slot[J[q]]]}" for q in sidx.tolist()])
    r71 = {}
    for k, cntk in collections.Counter(tkey.tolist()).most_common():
        m_ = np.zeros(len(I), dtype=bool); m_[sidx[tkey == k]] = True
        g, c = wk_gain(m_); r71[k] = dict(pairs=int(cntk), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)
    g, c = wk_gain(same); r71["all_same_week_pairs"] = dict(pairs=int(same.sum()), counts=c.tolist(), raw_gain_3dp=f3(g), raw_gain=g)
    P("S7_1_pooled_all_pairs", pool.astype(int).tolist()); P("S7_1_same_week", r71)
    wk_groups = collections.defaultdict(list)
    for i, w_ in enumerate(wk.tolist()): wk_groups[w_].append(i)
    multi = [g_ for g_ in wk_groups.values() if len(g_) >= 2]
    disj = sum(1 for g_ in multi if all((Bm[a] * Bm[b]).sum() == 0 for a, b in itertools.combinations(g_, 2)))
    P("S7_2_weeks_with_two_or_more_records", len(multi)); P("S7_2_weeks_pairwise_disjoint", disj)
    P("S7_2_share_of_all_pairs_disjoint_6dp", f"{pool[0] / pool.sum():.6f}")
    pairs_seen = set(); first_rep = None
    for t, x in enumerate(X.tolist()):
        ps = set(itertools.combinations(x, 2))
        if pairs_seen & ps: first_rep = t + 1; break
        pairs_seen |= ps
    johnson_packing = (N * ((N - 1) // 5)) // 6        # Johnson bound floor(v/k * floor((v-1)/(k-1)))
    chosen = []; used = set()
    for t, x in enumerate(X.tolist()):
        ps = set(itertools.combinations(x, 2))
        if not (used & ps): chosen.append(t); used |= ps
    P("S7_2_first_prefix_with_repeated_pair", first_rep); P("S7_2_johnson_bound_pair_packing", johnson_packing)
    P("S7_2_greedy_packing_from_same_records", len(chosen))

# ================= 7.3 shadows and coverings =================
if want("7.3"):
    def kk_min_shadow(m, k, t):
        """Kruskal-Katona / Lovasz: minimum size of the t-shadow of m k-sets, via the k-cascade of m"""
        res = 0; kk = k; rem = m
        while rem > 0 and kk >= 1:
            a = kk
            while comb(a + 1, kk) <= rem: a += 1
            rem -= comb(a, kk); res += comb(a, kk - (k - t)) if kk - (k - t) >= 0 else 0; kk -= 1
        return res
    def schonheim(v, k, t): return 1 if t == 0 else -(-v * schonheim(v - 1, k - 1, t - 1) // k)
    r73 = {}
    for t in (2, 3, 4, 5):
        seen = set(); first = None; curve = {}
        for m, x in enumerate(X.tolist(), 1):
            seen.update(itertools.combinations(x, t))
            if m in (10, 25, 50, 100, 200, 400, 800, 1600, 3200):
                curve[f"m{m}"] = dict(shadow=len(seen), kruskal_katona_minimum=kk_min_shadow(m, 6, t), maximum=min(comb(N, t), m * comb(6, t)))
            if first is None and len(seen) == comb(N, t): first = m
        r73[f"t{t}"] = dict(t_subsets=comb(N, t), schonheim_lower_bound=schonheim(N, 6, t), first_prefix_covering_all=first, prefix_curve=curve)
    P("S7_3_shadows_coverings", r73)
save(OUT, out)
