#!/usr/bin/env python3
"""Sections 09, 11, 14, 15, 16: bijection, symmetry & Aut, lattice & Mobius, rigidity, perturbation.
Usage: python3 -I c3_structure.py <xlsx> <out.json>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xcommon import *

xlsx, out = sys.argv[1:3]
st = Store(out); P = st.put
rows, chron, s11, w328 = load(xlsx)
X11 = np.array([r["x"] for r in s11], dtype=np.int64); A11 = np.array([r["abc"] for r in s11], dtype=np.int64)
D = enum_delta(); nD = len(D)
LEX = np.arange(nD, dtype=np.int64)

# ---------------- 09 bijection ----------------
dlt = np.diff(D, axis=0)
first_nz = np.argmax(dlt != 0, axis=1)
P("enumeration_is_strictly_lex_increasing", bool(((dlt != 0).any(1)).all() and (dlt[np.arange(len(dlt)), first_nz] > 0).all()), "ENUM")
R = colex_np(D)
P("colex_rank_is_bijection_onto_0..C-1", bool(np.array_equal(np.sort(R), LEX)), "ENUM")
# colex order check: sorting Delta by rank gives strictly colex-increasing sequence
Ds = D[np.argsort(R)]; dd = np.diff(Ds, axis=0)
last_nz = 5 - np.argmax((dd != 0)[:, ::-1], axis=1)
P("rank_order_is_strictly_colex_increasing", bool(((dd != 0).any(1)).all() and (dd[np.arange(len(dd)), last_nz] > 0).all()), "ENUM")
# decode all z in 0..|D|-1 with the greedy unranking, re-encode, compare
ctab = {k: np.array([comb(c, k) for c in range(0, 64)], dtype=np.int64) for k in range(1, 7)}
mism = 0; outside = 0; abc_bad = 0
for a in range(K):
    Z = 7 * LEX + a                       # every z with z mod 7 == a, i.e. all of 0..|D|-1 over a=0..6
    rem = Z // 7; Ab = Z % 7 + 1
    Xd = np.zeros((nD, 6), dtype=np.int64)
    for k in range(6, 0, -1):
        c = np.searchsorted(ctab[k], rem, side="right") - 1      # max c with C(c,k) <= rem
        Xd[:, k - 1] = c + 1; rem = rem - ctab[k][c]
    outside += int((~in_delta_np(Xd)).sum()); abc_bad += int(((Ab < 1) | (Ab > 7)).sum())
    mism += int((7 * colex_np(Xd) + Ab - 1 != Z).sum())
P("decode_then_encode_mismatches_over_all_D", mism, "ENUM"); P("decoded_x_outside_Delta", outside, "ENUM"); P("decoded_Abc_outside_1..7", abc_bad, "ENUM")
z11 = [7 * colex(x) + a - 1 for x, a in zip(X11.tolist(), A11.tolist())]
P("S11_distinct_z", len(set(z11)), "EMP")

# ---------------- 11 symmetry ----------------
def mux(Xa): return 38 - np.asarray(Xa)[:, ::-1]
def muK(a): return 8 - a
M = mux(D)
P("mux_maps_Delta_into_Delta_failures", int((~in_delta_np(M)).sum()), "ENUM")
P("mux_involution_failures", int((mux(M) != D).any(1).sum()), "ENUM")
J7 = np.fliplr(np.eye(7, dtype=np.int64))
P("G(mux x)==J7 G(x)_failures", int((G_np(M) != G_np(D) @ J7.T).any(1).sum()), "ENUM")
P("S(mux x)==J7 S(x)_failures", int((S_np(M) != S_np(D) @ J7.T).any(1).sum()), "ENUM")
P("muK_values", [muK(a) for a in range(1, 8)], "ENUM"); P("muK_involution_failures", sum(1 for a in range(1, 8) if muK(muK(a)) != a), "ENUM")
# literal compositions on D, both orders
def f_mux(Xa, a): return mux(Xa), a
def f_muK(Xa, a): return Xa, muK(a)
fails = 0; distinct = {"mux!=id": 0, "muK!=id": 0, "mux*muK!=id": 0, "mux*muK!=mux": 0, "mux*muK!=muK": 0, "mux!=muK": 0}
for a in range(1, 8):
    x1, a1 = f_muK(*f_mux(D, a)); x2, a2 = f_mux(*f_muK(D, a))
    fails += int(((x1 != x2).any(1) | (a1 != a2)).sum())
    pm = (mux(D) != D).any(1); pk = np.full(nD, muK(a) != a)
    distinct["mux!=id"] += int(pm.sum()); distinct["muK!=id"] += int(pk.sum())
    distinct["mux*muK!=id"] += int((pm | pk).sum()); distinct["mux*muK!=mux"] += int(pk.sum()); distinct["mux*muK!=muK"] += int(pm.sum())
    distinct["mux!=muK"] += int((pm | pk).sum())
P("mux_muK_commute_failures_over_D", fails, "ENUM")
P("group_elements_pairwise_distinct_witness_counts", distinct, "ENUM")
RM = colex_np(M)
P("dual_rank_claimed_holds_count", int((RM == CN - 1 - R).sum()), "ENUM")
P("dual_rank_claimed_holds_tuples", D[RM == CN - 1 - R].tolist(), "ENUM")
P("dual_rank_corrected_colex(mux x)==C-1-lex(x)_holds", int((RM == CN - 1 - LEX).sum()), "ENUM")
keyD = np.zeros(nD, dtype=np.int64)
for k in range(6): keyD = keyD * 64 + D[:, k]
keyM = np.zeros(nD, dtype=np.int64)
for k in range(6): keyM = keyM * 64 + M[:, k]
LM = np.searchsorted(keyD, keyM)
P("dual_rank_symmetric_lex(mux x)==C-1-colex(x)_holds", int((LM == CN - 1 - R).sum()), "ENUM")
zfail = 0
for a in range(1, 8):
    lhs = 7 * RM + muK(a) - 1; rhs = (ND - 1) - (7 * LEX + a - 1); zfail += int((lhs != rhs).sum())
P("z(mux x,muK a)==|D|-1-(7 lex(x)+a-1)_failures_over_D", zfail, "ENUM")
# order reversal on every covering pair
cov_pairs = 0; rev_fail = 0
for k in range(6):
    Y = D.copy(); Y[:, k] += 1; ok = in_delta_np(Y)
    cov_pairs += int(ok.sum()); rev_fail += int((~(mux(Y[ok]) <= M[ok]).all(1)).sum())
P("covering_pairs_in_Delta", cov_pairs, "ENUM"); P("mux_reverses_every_covering_pair_failures", rev_fail, "ENUM")
c39 = int(((39 - D >= 1) & (39 - D <= 37)).all(1).sum())
P("Delta_39-x_stays_in_range", c39, "ENUM"); P("C36_6", comb(36, 6), "DEF")
P("S11_39-x_stays_in_range", int(((39 - X11 >= 1) & (39 - X11 <= 37)).all(1).sum()), "EMP")
v = np.array([2, 17, 19, 21, 26, 31])
P("example_38-x", sorted((38 - v).tolist()), "DEF"); P("example_39-x", sorted((39 - v).tolist()), "DEF")
P("S11_mux_image_in_Delta", int(in_delta_np(mux(X11)).sum()), "EMP")

# ---- Aut(Delta, <=) via join-irreducibles ----
lc = np.zeros(nD, dtype=np.int64)
lc += (D[:, 0] >= 2)
for k in range(1, 6): lc += (D[:, k] - 1 > D[:, k - 1])
P("Delta_lower_cover_count_distribution", {int(c): int((lc == c).sum()) for c in np.unique(lc)}, "ENUM")
JI = D[lc == 1]; nJ = len(JI)
P("Delta_join_irreducibles", nJ, "ENUM")
Mx = np.tile(np.array([1, 2, 3, 4, 5, 6], dtype=np.int64), (nD, 1))
for j in JI:
    msk = (D >= j).all(1); Mx[msk] = np.maximum(Mx[msk], j)
P("every_x_equals_join_of_JIs_below_failures", int((Mx != D).any(1).sum()), "ENUM")
def refine_discrete(leq):
    n = len(leq); down = [frozenset(j for j in range(n) if leq[j][i] and j != i) for i in range(n)]
    up = [frozenset(j for j in range(n) if leq[i][j] and j != i) for i in range(n)]
    col = [(len(down[i]), len(up[i])) for i in range(n)]
    while True:
        sig = [(col[i], tuple(sorted(col[j] for j in down[i])), tuple(sorted(col[j] for j in up[i]))) for i in range(n)]
        m = {s: t for t, s in enumerate(sorted(set(sig)))}; new = [m[s] for s in sig]
        if len(set(new)) == len(set(col)): col = new; break
        col = new
    return len(set(col)), n
def count_auts(leq):
    """exhaustive backtracking: number of order automorphisms (bijections p with leq[i][j] == leq[p i][p j])."""
    n = len(leq); down = [sum(1 for j in range(n) if leq[j][i]) for i in range(n)]; up = [sum(1 for j in range(n) if leq[i][j]) for i in range(n)]
    cand = [[j for j in range(n) if down[j] == down[i] and up[j] == up[i]] for i in range(n)]
    order = sorted(range(n), key=lambda i: len(cand[i])); img = [-1] * n; used = [False] * n; cnt = [0]
    def bt(t):
        if cnt[0] > 1: return
        if t == n: cnt[0] += 1; return
        i = order[t]
        for j in cand[i]:
            if used[j]: continue
            if all(leq[i][order[s]] == leq[j][img[order[s]]] and leq[order[s]][i] == leq[img[order[s]]][j] for s in range(t)):
                img[i] = j; used[j] = True; bt(t + 1); used[j] = False; img[i] = -1
    bt(0); return cnt[0]
leqJ = [[bool((JI[i] <= JI[j]).all()) for j in range(nJ)] for i in range(nJ)]
nc, nn_ = refine_discrete(leqJ)
P("JI_poset_colour_refinement_classes_and_elements", [nc, nn_], "ENUM")
P("Aut(JI(Delta))_count_by_exhaustive_backtracking_(stops_at_2)", count_auts(leqJ), "ENUM")
# product D = Delta x chain{1..7}: lower cover count = lc(x) + [a>=2]
cntJI_D = sum(int(((lc + (1 if a >= 2 else 0)) == 1).sum()) for a in range(1, 8))
P("D_join_irreducibles", cntJI_D, "ENUM")
bot = np.array([1, 2, 3, 4, 5, 6])
JD = [(tuple(j), 1) for j in JI.tolist()] + [(tuple(bot.tolist()), b) for b in range(2, 8)]
leqD = [[all(p <= q for p, q in zip(u[0], w[0])) and u[1] <= w[1] for w in JD] for u in JD]
ncD, nnD = refine_discrete(leqD)
P("JI_poset_of_D_colour_refinement_classes_and_elements", [ncD, nnD], "ENUM")
P("Aut(JI(D))_count_by_exhaustive_backtracking_(stops_at_2)", count_auts(leqD), "ENUM")
# Aut(chain 1..7) and anti-automorphisms of the chain: exhaustive over all 7! permutations
import itertools as it_
autc = antic = 0; anti_list = []
for p in it_.permutations(range(1, 8)):
    if all((p[i] <= p[j]) == (i <= j) for i in range(7) for j in range(7)): autc += 1
    if all((p[i] >= p[j]) == (i <= j) for i in range(7) for j in range(7)): antic += 1; anti_list.append(list(p))
P("chain7_automorphisms", autc, "ENUM"); P("chain7_anti_automorphisms", antic, "ENUM"); P("chain7_anti_automorphism_list", anti_list, "ENUM")

# ---------------- 14 lattice ----------------
fm = fj = 0; pairs = 0
for i in range(len(X11)):
    a_ = np.minimum(X11[i], X11[i:]); b_ = np.maximum(X11[i], X11[i:])
    fm += int((~in_delta_np(a_)).sum()); fj += int((~in_delta_np(b_)).sum()); pairs += len(a_)
P("S11_pairs_checked", pairs, "EMP"); P("S11_meet_not_in_Delta", fm, "EMP"); P("S11_join_not_in_Delta", fj, "EMP")
r = (D - np.arange(1, 7)).sum(1)
P("rank_function_min_max", [int(r.min()), int(r.max())], "ENUM")
P("elements_at_min_max_rank", [int((r == r.min()).sum()), int((r == r.max()).sum())], "ENUM")
P("bottom_top", [D[np.argmin(r)].tolist(), D[np.argmax(r)].tolist()], "ENUM")
P("bottom_top_colex", [int(R[np.argmin(r)]), int(R[np.argmax(r)])], "ENUM")
def ind(w): return w[0] >= 1 and w[5] <= N and all(w[i] < w[i + 1] for i in range(5))
def mob(x, y):
    el = [w for w in itertools.product(*[range(x[k], y[k] + 1) for k in range(6)]) if ind(w)]
    el.sort(key=sum); mu = {}
    for w in el:
        mu[w] = 1 if w == x else -sum(m for u, m in mu.items() if all(u[k] <= w[k] for k in range(6)))
    return mu[y], len(el)
bases = [(1, 2, 3, 4, 5, 6), (5, 6, 7, 8, 9, 10), (3, 4, 10, 11, 20, 21), (1, 4, 7, 10, 13, 16), (2, 17, 19, 21, 26, 31), (10, 11, 12, 20, 25, 30), (30, 31, 32, 33, 34, 35)]
tested = dc = dk = nz = 0; g1 = [0, 0]; g2 = [0, 0]
for x in bases:
    for d in itertools.product((0, 1, 2), repeat=6):
        y = tuple(x[k] + d[k] for k in range(6))
        if not ind(y): continue
        m_, size = mob(x, y); tested += 1
        claim = (-1) ** sum(d) if all(t in (0, 1) for t in d) else 0
        Sset = [k for k in range(6) if d[k] == 1]
        okc = all(t in (0, 1) for t in d) and all(ind(tuple(x[j] + (j == k) for j in range(6))) for k in Sset)
        corr = (-1) ** len(Sset) if okc else 0
        dc += (m_ != claim); dk += (m_ != corr); nz += (m_ != 0)
        prod_ = 1
        for k in range(6): prod_ *= (y[k] - x[k] + 1)
        grp = g1 if all(x[k + 1] > y[k] for k in range(5)) else g2
        grp[0 if size == prod_ else 1] += 1
P("mobius_intervals_tested", tested, "ENUM"); P("mobius_disagree_claimed_formula", dc, "ENUM")
P("mobius_disagree_corrected_formula", dk, "ENUM"); P("mobius_nonzero_intervals", nz, "ENUM")
P("interval_size_nonoverlap_agree_disagree", g1, "ENUM"); P("interval_size_overlap_agree_disagree", g2, "ENUM")

# ---------------- 15 second differences, rigidity, repeats ----------------
D2 = np.array([[1, -2, 1, 0, 0, 0], [0, 1, -2, 1, 0, 0], [0, 0, 1, -2, 1, 0], [0, 0, 0, 1, -2, 1]])
V2 = (X11 @ D2.T).ravel().tolist()
P("D2_values_count", len(V2), "EMP"); P("D2_mean", fstr(mean(V2)), "EMP"); P("D2_mean50", d50(mean(V2)), "EMP")
P("D2_min", min(V2), "EMP"); P("D2_max", max(V2), "EMP")
smd = D.sum(1)
P("five_coords_plus_sum_recovery_failures_all_omissions", int(sum(((smd - np.delete(D, k, axis=1).sum(1)) != D[:, k]).sum() for k in range(6))), "ENUM")
from collections import Counter
cz = Counter(z11); P("S11_repeated_z_values", sum(1 for v_ in cz.values() if v_ > 1), "EMP")

# ---------------- 16 perturbation ----------------
G0 = G_np(X11); per = {}; tot = stay = leave = 0; pattern_ok_all = 0; sum36_all = 0
names = ["Q", "W", "E", "R", "T", "y"]
for k in range(6):
    for dlt_ in (1, -1):
        Pm = X11.copy(); Pm[:, k] += dlt_; ok = in_delta_np(Pm); Gp = G_np(Pm); dG = Gp - G0
        expected = np.zeros(7, dtype=np.int64); expected[k] = dlt_; expected[k + 1] = -dlt_
        per[f"{names[k]}{'+1' if dlt_ > 0 else '-1'}"] = [int(ok.sum()), int((~ok).sum())]
        tot += len(Pm); stay += int(ok.sum()); leave += int((~ok).sum())
        pattern_ok_all += int((dG == expected).all(1).sum()); sum36_all += int((Gp.sum(1) == 36).sum())
P("perturb_per_coordinate_stay_leave", per, "EMP"); P("perturb_total", tot, "EMP"); P("perturb_stay", stay, "EMP"); P("perturb_leave", leave, "EMP")
P("perturb_gap_pattern_holds_incl_outside_Delta", pattern_ok_all, "PROOF"); P("perturb_sumG36_incl_outside_Delta", sum36_all, "PROOF")
o = [2, 17, 19, 21, 26, 31]; p_ = [2, 17, 17, 21, 26, 31]
P("case_change_in_E", p_[2] - o[2], "DEF"); P("case_in_Delta", bool(in_delta_np(np.array([p_]))[0]), "DEF")
P("case_G", G_np(np.array([p_]))[0].tolist(), "DEF"); P("case_S", S_np(np.array([p_]))[0].tolist(), "DEF")
st.save()
