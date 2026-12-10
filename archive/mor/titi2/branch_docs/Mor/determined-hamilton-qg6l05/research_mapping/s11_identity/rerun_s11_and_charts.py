#!/usr/bin/env python3
"""Recommendations 1-3.
 R1  Re-run of the festive-brown SYS computations (V7, V8, V9, V10, H16) on S11 ONLY (1,749 records),
     side by side with the SYS values recorded in that branch.
 R2  Chart criterion, declared in advance: a chart of segment s must be (a) defined on EVERY state of
     D_s = C([N],6) x [K] (not only on the observed ones) and (b) injective.
     Charts tested per segment:  M = merge chart (x,C) -> (y = sort(x (+) {C}), j)  in (N-1)Delta_7 x [7]
                                 S = strict 7-set chart (x,C) -> (strict gaps of x u {C}, mark) in (N-7)Delta_7 x [7]
                                 P = product chart (x,C) -> (s, C) in (N-6)Delta_6 x [K]
     Domain coverage is computed by exact counting (closed formulas), injectivity by the deductive proof
     below plus a mechanical round trip on every observed row and an exhaustive check on small analogues.
 R3  Deductive proof of injectivity of M for every N, K (explicit inverse):  y_j = C and deleting the j-th
     entry of y returns x, where j = first index with y_j = C. Hence M has a left inverse => injective.
Deterministic only. Source: R1/data/stage2_colex_formal.csv on main.
"""
import io, json, os, subprocess, itertools
from math import comb
import numpy as np, pandas as pd

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
OUT = os.path.join(ROOT, "research_mapping", "s11_identity")
raw = subprocess.check_output(["git", "-C", ROOT, "show", "origin/claude/fervent-knuth-gd0wpk:R1/data/stage2_colex_formal.csv"])
d = pd.read_csv(io.BytesIO(raw))
X = np.sort(d[["Q", "W", "E", "R", "T", "y"]].values, 1); d["xset"] = list(map(tuple, X)); d["c"] = d.Abc.astype(int)
res = {}

def merge(x, c, N):
    y = sorted(list(x) + [c]); j = y.index(c)
    m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [N - y[6]]
    return tuple(y), j, tuple(m)
def unmerge(y, j): return tuple(y[:j] + y[j + 1:]), y[j]
def strict7(x, c, N):
    y = sorted(list(x) + [c])
    if len(set(y)) < 7: return None
    return tuple([y[0] - 1] + [y[k + 1] - y[k] - 1 for k in range(6)] + [N - y[6]]), y.index(c)
def rank_ms(y): return sum(comb(y[k] + k - 1, k + 1) for k in range(7))   # colex rank of the multiset (V10 formula)
def rank_Q(M):
    from fractions import Fraction as Fr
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

# ---------------- R1: S11 only
g = d[d.segment == "S11"]; N = 37
recs = list(zip(g["xset"], g.c))
S = [[x[0] - 1] + [x[k + 1] - x[k] - 1 for k in range(5)] + [N - x[5]] for x, c in recs]
MG = [merge(x, c, N) for x, c in recs]
V = [s + [c] for s, (x, c) in zip(S, recs)]
r1 = {
 "records": len(recs),
 "sum_s_eq_31": sum(sum(s) == 31 for s in S),
 "merged_m_in_36Delta7": sum(min(m) >= 0 and sum(m) == 36 for _, _, m in MG),
 "sum36_independent_of_C(all 7 values x all records)": all(sum(merge(x, cc, N)[2]) == 36 for x, c in recs for cc in range(1, 8)),
 "C_equal_to_an_element_of_x": sum(c in x for x, c in recs),
 "distinct_m_alone": len({m for _, _, m in MG}),
 "m_alone_identifies_record_on_S11": len({m for _, _, m in MG}) == len(set(recs)),
 "distinct_(m,j)": len({(m, j) for _, j, m in MG}),
 "exact_round_trip_(m,j)->(x,C)": sum(unmerge(list(y), j) == (x, c) for (y, j, m), (x, c) in zip(MG, recs)),
 "distinct_colex_ranks_in_[0,C(43,7))": len({rank_ms(y) for y, _, _ in MG}),
 "appended_v_in_Delta7(36)": sum(sum(v) == 36 for v in V),
 "appended_v_sum_values": dict(sorted(pd.Series([sum(v) for v in V]).value_counts().items())),
 "rank_Q[s,C,1]_of_9": rank_Q([s + [c, 1] for s, (x, c) in zip(S, recs)]),
 "distinct_x": len({x for x, c in recs}), "distinct_states": len(set(recs)),
}
sys_vals = {"records": 2505, "sum_s_eq_31": 2505, "merged_m_in_36Delta7": 2505, "C_equal_to_an_element_of_x": 405,
            "distinct_m_alone": 2505, "exact_round_trip_(m,j)->(x,C)": 2505, "distinct_colex_ranks_in_[0,C(43,7))": 2505,
            "appended_v_in_Delta7(36)": 368, "rank_Q[s,C,1]_of_9": 8, "distinct_x": 2503}
res["R1_S11_rerun"] = r1; res["R1_SYS_values_recorded_in_festive_brown"] = sys_vals

# ---------------- R2: chart criterion per segment (exact counts)
seg_rows = []
for s_, gg in d.groupby("segment", sort=False):
    N, K = int(gg.N_A.iloc[0]), int(gg.K.iloc[0])
    D = comb(N, 6) * K
    # states (x,c) with c in x: c in [K] and c in x  -> sum over c<=min(K,N) of C(N-1,5)
    coinc = min(K, N) * comb(N - 1, 5)
    rows = list(zip(gg["xset"], gg.c))
    ok_M = sum(unmerge(list(merge(x, c, N)[0]), merge(x, c, N)[1]) == (x, c) for x, c in rows)
    ok_S = sum(strict7(x, c, N) is not None for x, c in rows)
    seg_rows.append(dict(segment=s_, N=N, K=K, D_size=D, states_with_c_in_x=coinc,
        chart_M_defined_on=D, chart_M_injective="yes (deductive proof R3)", chart_M_image_space=f"(N-1)Delta_7 x [7], {comb(N + 6, 7) * 7:,} points",
        chart_S_defined_on=D - coinc, chart_S_defined_on_all_D=(coinc == 0),
        chart_P_defined_on=D, chart_P_is_one_simplex=False,
        observed_rows=len(rows), M_round_trip_on_rows=ok_M, S_defined_on_rows=ok_S))
seg = pd.DataFrame(seg_rows)
order = [f"S{i}" for i in range(1, 12)]
seg = seg.set_index("segment").loc[order].reset_index()
seg.to_csv(os.path.join(OUT, "chart_criterion_per_segment.csv"), index=False)
res["R2_chart_criterion"] = seg.to_dict("records")

# ---------------- R3: exhaustive sanity check of the deductive proof on small analogues
small = []
for N, K in [(9, 9), (10, 4), (12, 7), (13, 13)]:
    states = [(x, c) for x in itertools.combinations(range(1, N + 1), 6) for c in range(1, K + 1)]
    imgs = {(merge(x, c, N)[0], merge(x, c, N)[1]) for x, c in states}
    no_mark = {merge(x, c, N)[0] for x, c in states}
    small.append(dict(N=N, K=K, states=len(states), distinct_images_with_mark=len(imgs), injective_with_mark=len(imgs) == len(states),
                      distinct_images_without_mark=len(no_mark), injective_without_mark=len(no_mark) == len(states)))
res["R3_exhaustive_small_analogues"] = small
json.dump(res, open(os.path.join(OUT, "results_R1_R3.json"), "w"), indent=1, default=str)
print(json.dumps(res["R1_S11_rerun"], indent=1, default=str))
print(seg[["segment", "N", "K", "D_size", "states_with_c_in_x", "chart_S_defined_on_all_D", "observed_rows", "M_round_trip_on_rows", "S_defined_on_rows"]].to_string())
print(pd.DataFrame(small).to_string())
