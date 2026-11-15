#!/usr/bin/env python3
"""Protocol stages 0 and 1: preparing time, and the time column alone (information inside T).
Usage: python3 -I t_stage01.py <S11|FULL> <out.json>"""
import sys, os, datetime, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_lib import *

DS, OUT = sys.argv[1], sys.argv[2]
data = load(DS); d = data["d"]; n = data["n"]; out = {}
P = lambda k, v: put(out, k, v)

# ================= stage 0 =================
P("S0_dataset", DS); P("S0_records", n)
P("S0_first_last_date", [str(data["dates"][0]), str(data["dates"][-1])])
P("S0_first_last_day_number", [int(d[0]), int(d[-1])])
P("S0_round_trip_errors", sum(1 for di, dt in zip(d.tolist(), data["dates"]) if datetime.date.fromordinal(di) != dt))
P("S0_days_with_two_or_more_records", int(sum(1 for c in collections.Counter(d.tolist()).values() if c > 1)))
P("S0_span_days", int(d[-1] - d[0]))
P("S0_strictly_increasing", bool(np.all(np.diff(d) > 0)))
P("S0_rows_whose_numbers_were_not_in_increasing_order_and_were_sorted", data.get("rows_reordered", 0))
C = clocks(data)
P("S0_clocks", ["c1_day: days since first record", "c2_event: record index", "c3: (week index, weekday slot)",
                "c4: circular, derived from c1 (residues and rotations)", "c5: calendar (year, month, day, date digits)"])
P("S0_space_N_max", space_N(data["X"])); PR = projections(data)
P("S0_projections", {k: dict(alphabet=int(a)) for k, (v, a) in PR.items()})

# ================= stage 1 =================
g = np.diff(d).tolist(); L = len(g)
P("S1_1_gap_alphabet_counts", {str(k): v for k, v in sorted(collections.Counter(g).items())})
Ag = len(set(g))
pk = {}; k = 1; all_distinct_k = None
while k <= L:
    f = len(set(tuple(g[i:i + k]) for i in range(L - k + 1))); pk[k] = f
    if f == L - k + 1 and all_distinct_k is None: all_distinct_k = k
    if all_distinct_k is not None and k >= all_distinct_k + 2: break
    k += 1
P("S1_1_factor_complexity", {str(k): dict(p=v, sturmian=k + 1, maximum=min(Ag ** k if Ag ** k < 10 ** 9 else 10 ** 9, L - k + 1)) for k, v in pk.items() if k <= 40 or k == all_distinct_k})
P("S1_1_first_k_all_factors_distinct", all_distinct_k)
P("S1_1_first_k_with_p_le_k", next((k for k, v in pk.items() if v <= k), None))

def smallest_period(w):
    for p in range(1, len(w)):
        if all(w[i] == w[i + p] for i in range(len(w) - p)): return p
    return len(w)
P("S1_2_smallest_period_whole_gap_word", smallest_period(g))
runs = {}
for p in range(1, 15):
    best, cur, start, bstart = 0, 0, 0, 0
    for i in range(L - p):
        if g[i] == g[i + p]:
            if cur == 0: start = i
            cur += 1
            if cur > best: best, bstart = cur, start
        else: cur = 0
    runs[str(p)] = dict(longest_factor_with_period=best + p if best else 0, starts_at_gap_index=bstart if best else None,
                        start_date=str(data["dates"][bstart]) if best else None)
P("S1_2_longest_factor_with_period_p", runs)
fw = []
for p in range(1, 15):
    for q in range(p + 1, 15):
        need = p + q - math.gcd(p, q)
        if runs[str(p)]["longest_factor_with_period"] >= need and runs[str(q)]["longest_factor_with_period"] >= need: fw.append([p, q])
P("S1_2_period_pairs_both_long_enough_for_Fine_Wilf", fw)

imb = 0; imb_at = None
for k in range(1, 51):
    for a in set(g):
        s = [sum(1 for x in g[i:i + k] if x == a) for i in range(L - k + 1)]
        if max(s) - min(s) > imb: imb, imb_at = max(s) - min(s), [k, a]
P("S1_3_max_imbalance_k_le_50", imb); P("S1_3_balanced", imb <= 1); P("S1_3_imbalance_attained_at_length_letter", imb_at)

span = int(d[-1] - d[0]); res = {}
best_conc = []
for m in range(2, span // 2 + 1):
    r = (d % m); cnt = np.bincount(r, minlength=m)
    occupied = int((cnt > 0).sum()); top2 = int(np.sort(cnt)[-2:].sum())
    if m <= 14: res[str(m)] = dict(occupied_classes=occupied, counts=cnt.tolist())
    best_conc.append((occupied / m, m, occupied))
best_conc.sort()
P("S1_4_residues_m_le_14", res)
P("S1_4_moduli_with_fewest_occupied_share", [dict(m=m, occupied=o, share_6dp=f"{s:.6f}") for s, m, o in best_conc[:10]])
wd = collections.Counter((d % 7).tolist())
P("S1_4_weekday_counts", {SLOT_NAMES[k]: wd.get(k, 0) for k in range(7)})

diffs = (d[None, :] - d[:, None])[np.triu_indices(n, 1)]
hc = np.bincount(diffs)
P("S1_5_distinct_differences", int((hc > 0).sum())); P("S1_5_max_difference", int(diffs.max()))
P("S1_5_smallest_difference", int(diffs.min()))
P("S1_5_pairs_at_h_le_35", {str(h): int(hc[h]) for h in range(1, 36)})
P("S1_5_differences_with_no_pair_le_35", [h for h in range(1, 36) if hc[h] == 0])

# 1.6 regimes of the weekly pattern: optimal segmentation by description length (exact DP)
w = C["c3_week"]; W = int(w.max()) + 1
pat = np.zeros(W, dtype=np.int64)
for wi, s in zip(w.tolist(), C["c3_slot"].tolist()): pat[wi] |= 1 << s
patl = pat.tolist()
def seg_cost_table():
    """cost of a segment: for each of the 7 slots, which of the segment's m weeks contain it, coded enumeratively
    (log2(m+1) for the count + log2 C(m, count) for the positions)"""
    bits = [[(q >> sl) & 1 for q in patl] for sl in range(7)]
    cost = {}
    for i in range(W):
        k = [0] * 7
        for j in range(i, W):
            m = j - i + 1
            for sl in range(7): k[sl] += bits[sl][j]
            cost[(i, j)] = sum(lg(m + 1) + lcomb(m, k[sl]) for sl in range(7))
    return cost
cost = seg_cost_table(); BND = lg(W)
best = [0.0] + [None] * W; arg = [0] * (W + 1)
for j in range(1, W + 1):
    bj, aj = None, 0
    for i in range(j):
        c = best[i] + cost[(i, j - 1)] + (BND if i > 0 else 0)
        if bj is None or c < bj: bj, aj = c, i
    best[j], arg[j] = bj, aj
segs = []; j = W
while j > 0: i = arg[j]; segs.append((i, j - 1)); j = i
segs.reverse()
def week_date(wi): return str(datetime.date.fromordinal(int((d[0] // 7 + wi) * 7)))
seg_out = []
for i, j in segs:
    c = collections.Counter(patl[i:j + 1]); m = j - i + 1
    slot_weeks = {SLOT_NAMES[s]: sum(1 for q in patl[i:j + 1] if q >> s & 1) for s in range(7)}
    seg_out.append(dict(first_week_sunday=week_date(i), last_week_sunday=week_date(j), weeks=m,
                        weeks_with_slot=slot_weeks,
                        canonical_slots=[k for k, v in slot_weeks.items() if 2 * v >= m],
                        most_common_patterns=[dict(slots=[SLOT_NAMES[s] for s in range(7) if q >> s & 1], weeks=v) for q, v in c.most_common(4)]))
P("S1_6_weekly_pattern_segments", seg_out)
P("S1_6_bits_segmented_3dp", f3(best[W])); P("S1_6_bits_one_segment_3dp", f3(cost[(0, W - 1)]))
P("S1_6_segments", len(seg_out))

if DS == "FULL":
    # space regimes: segment records so that each segment is coded as 6-subsets of 1..N_seg plus Abc in 1..Amax_seg
    X, A = data["X"], data["Abc"]; mx = X.max(1).tolist(); am = A.tolist(); NB = lg(n) + lg(64) + lg(64)
    LCB = [lg(comb(N_, 6)) for N_ in range(65)]; LGA = [lg(a_) for a_ in range(65)]
    bestr = [0.0] + [None] * n; argr = [0] * (n + 1)
    for j in range(1, n + 1):
        bj, aj = None, 0; Nm, Am = 0, 0
        for i in range(j - 1, -1, -1):
            Nm = max(Nm, mx[i]); Am = max(Am, am[i])
            c = bestr[i] + (j - i) * (LCB[Nm] + LGA[Am]) + NB
            if bj is None or c < bj: bj, aj = c, i
        bestr[j], argr[j] = bj, aj
    sg = []; j = n
    while j > 0: i = argr[j]; sg.append((i, j - 1)); j = i
    sg.reverse()
    P("S1_6_space_regimes", [dict(first_date=str(data["dates"][i]), last_date=str(data["dates"][j]), records=j - i + 1,
                                  N_max=int(max(mx[i:j + 1])), Abc_max=int(max(am[i:j + 1]))) for i, j in sg])

# 1.7 anomalies: records whose slot is used in fewer than half of their segment's weeks; gaps outside the main gaps
canon = {}
for (i, j), so in zip(segs, seg_out):
    for wi in range(i, j + 1): canon[wi] = set(SLOT_NAMES.index(s) for s in so["canonical_slots"])
anom = [dict(date=str(dt), slot=SLOT_NAMES[s]) for dt, wi, s in zip(data["dates"], w.tolist(), C["c3_slot"].tolist()) if s not in canon[wi]]
P("S1_7_records_off_canonical_slot", len(anom)); P("S1_7_off_slot_list", anom)
P("S1_7_gaps_larger_than_5", [dict(after=str(data["dates"][i]), gap=g[i]) for i in range(L) if g[i] > 5])
save(OUT, out)
