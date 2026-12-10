"""Spec items 0.1-0.4 and 1.1-1.7. Every function returns (result, rules_tried)."""
import datetime, collections, math
import numpy as np
from s_lib import *

# ------------------------------------------------------------------ stage 0
def i0_1(data):
    errs = sum(1 for di, dt in zip(data["d"].tolist(), data["dates"]) if datetime.date.fromordinal(di) != dt)
    return dict(round_trip_errors=errs, passed=errs == 0, first_last_date=[str(data["dates"][0]), str(data["dates"][-1])],
                first_last_day_number=[int(data["d"][0]), int(data["d"][-1])], records=data["n"]), data["n"]
def i0_2(data):
    C = clocks(data); d = data["d"]; bad = 0
    bad += int((C["C1"] != d - d[0]).sum()); bad += int((C["C2"] != np.arange(data["n"])).sum())
    bad += int((C["C3_week"] * 7 + d[0] // 7 * 7 + C["C3_slot"] != d).sum())
    bad += int(sum(1 for i, x in enumerate(data["dates"]) if (C["year"][i], C["month"][i], C["dom"][i]) != (x.year, x.month, x.day)))
    bad += int(sum(1 for i, x in enumerate(data["dates"]) if int("".join(map(str, C["digits"][i]))) != int(f"{x.day:02d}{x.month:02d}{x.year:04d}")))
    return dict(mismatches=bad, passed=bad == 0, clocks=["C1 day", "C2 event", "C3 (week, slot)", "C4 circular (from C1)", "C5 calendar"]), 5 * data["n"]
def i0_3(data):
    c = collections.Counter(data["d"].tolist()); dup = sum(1 for v in c.values() if v > 1)
    return dict(days_with_two_or_more_records=dup, strictly_increasing=bool(np.all(np.diff(data["d"]) > 0)), rows_reordered=data["rows_reordered"]), 1
def i0_4(data):
    P = projections(data); N = data["N"]; X = data["X"]; bad = 0
    bad += int((gaps(X, N).sum(1) != N - 6).sum()); bad += int((membership(X, N).sum(1) != 6).sum())
    bad += sum(1 for x, z in zip(X.tolist(), P["z"][0].tolist()) if unrank_colex(z) != x)
    for k, (v, a) in P.items(): bad += int(((v < 0) | (v >= a)).sum())
    return dict(mismatches=bad, passed=bad == 0, space_N=N, Abc_max=data["Amax"], projections={k: int(a) for k, (v, a) in P.items()}), len(P)

# ------------------------------------------------------------------ stage 1
def gap_word(data): return np.diff(data["d"]).tolist()
def factor_complexity(g):
    L = len(g); pk = {}; kd = None; k = 1
    while k <= L:
        f = len(set(tuple(g[i:i + k]) for i in range(L - k + 1))); pk[k] = f
        if kd is None and f == L - k + 1: kd = k
        if kd is not None and k >= kd + 2: break
        k += 1
    return pk, kd
def i1_1(data):
    g = gap_word(data); A = len(set(g)); L = len(g); pk, kd = factor_complexity(g)
    rows = {str(k): dict(p=v, sturmian=k + 1, maximum=min(A ** k if k < 60 else 10 ** 18, L - k + 1)) for k, v in pk.items()}
    return dict(gap_alphabet={str(a): c for a, c in sorted(collections.Counter(g).items())}, first_k_all_distinct=kd,
                first_k_with_p_le_k=next((k for k, v in pk.items() if v <= k), None), complexity=rows), len(pk)
def run_lengths(e):
    """R[s] = length of the run of True starting at s"""
    R = np.zeros(len(e) + 1, dtype=np.int64)
    for s in range(len(e) - 1, -1, -1): R[s] = R[s + 1] + 1 if e[s] else 0
    return R[:-1]
def i1_2(data):
    g = np.array(gap_word(data)); L = len(g); per = {}; Rs = {}
    smallest = next((p for p in range(1, L) if np.all(g[:-p] == g[p:])), L)
    for p in range(1, L):
        e = g[:-p] == g[p:]; R = run_lengths(e); m = int(R.max()) if len(R) else 0
        per[p] = (m + p if m else p, int(R.argmax()) if m else None)
        if m: Rs[p] = R
    nontriv = sorted(Rs)
    fw = []
    for i, p in enumerate(nontriv):
        for q in nontriv[i + 1:]:
            Lm = min(len(Rs[p]), len(Rs[q])); lmax = np.minimum(Rs[p][:Lm] + p, Rs[q][:Lm] + q)
            need = p + q - math.gcd(p, q)
            if int(lmax.max()) >= need: fw.append([p, q, math.gcd(p, q)])
    out = dict(smallest_period_whole_word=smallest, nontrivial_periods=len(nontriv),
               longest_factor_by_period={str(p): dict(length=per[p][0], start=per[p][1]) for p in nontriv},
               fine_wilf_pairs=fw)
    return out, L - 1
def i1_3(data):
    g = np.array(gap_word(data)); L = len(g); letters = sorted(set(g.tolist())); worst = 0; at = None
    pref = {a: np.concatenate([[0], np.cumsum(g == a)]) for a in letters}
    for k in range(1, L + 1):
        for a in letters:
            c = pref[a][k:] - pref[a][:-k]; im = int(c.max() - c.min())
            if im > worst: worst, at = im, [k, int(a)]
    return dict(max_imbalance=worst, balanced=worst <= 1, attained_at_length_letter=at), L
def i1_4(data):
    d = data["d"]; span = int(d[-1] - d[0]); rows = {}
    for m in range(2, span // 2 + 1):
        cnt = np.bincount(d % m, minlength=m); r = int(cnt.argmax())
        days = sum(1 for x in range(int(d[0]), int(d[0]) + 1) if False)        # placeholder never used
        first = int(d[0]); dr = (r - first) % m; days_in_class = (span - dr) // m + 1 if dr <= span else 0
        rows[str(m)] = dict(occupied=int((cnt > 0).sum()), fullest_class=r, records_in_fullest=int(cnt[r]), days_in_fullest_class=days_in_class)
    return dict(by_modulus=rows), span // 2 - 1
def i1_5(data):
    d = data["d"]; n = data["n"]; span = int(d[-1] - d[0])
    hc = np.bincount((d[None, :] - d[:, None])[np.triu_indices(n, 1)], minlength=span + 1)
    return dict(pairs_by_h=hc[1:].tolist(), distinct_differences=int((hc[1:] > 0).sum()), max_difference=span), span
def weekly_segmentation(patl, W):
    bits = [[(q >> s) & 1 for q in patl] for s in range(7)]
    def cost(i, j, k): m = j - i + 1; return sum(lg(m + 1) + lcomb(m, k[s]) for s in range(7))
    best = [0.0] + [None] * W; arg = [0] * (W + 1); BND = lg(W)
    cum = [np.concatenate([[0], np.cumsum(bits[s])]) for s in range(7)]
    for j in range(1, W + 1):
        bj, aj = None, 0
        for i in range(j):
            k = [int(cum[s][j] - cum[s][i]) for s in range(7)]
            c = best[i] + cost(i, j - 1, k) + (BND if i > 0 else 0)
            if bj is None or c < bj: bj, aj = c, i
        best[j], arg[j] = bj, aj
    segs = []; j = W
    while j > 0: i = arg[j]; segs.append((i, j - 1)); j = i
    segs.reverse()
    one = cost(0, W - 1, [int(cum[s][W]) for s in range(7)])
    return segs, best[W], one
def space_segmentation(mx, am, n):
    LCB = [lg(comb(N_, 6)) if N_ >= 6 else 0.0 for N_ in range(80)]; LGA = [lg(a) for a in range(80)]; NB = lg(n) + 2 * lg(64)
    best = [0.0] + [None] * n; arg = [0] * (n + 1)
    for j in range(1, n + 1):
        bj, aj = None, 0; Nm = 0; Am = 0
        for i in range(j - 1, -1, -1):
            Nm = max(Nm, mx[i]); Am = max(Am, am[i]); c = best[i] + (j - i) * (LCB[Nm] + LGA[Am]) + NB
            if bj is None or c < bj: bj, aj = c, i
        best[j], arg[j] = bj, aj
    segs = []; j = n
    while j > 0: i = arg[j]; segs.append((i, j - 1)); j = i
    segs.reverse(); return segs, best[n]
def i1_6(data):
    C = clocks(data); d = data["d"]; w = C["C3_week"]; W = int(w.max()) + 1
    pat = np.zeros(W, dtype=np.int64)
    for wi, s in zip(w.tolist(), C["C3_slot"].tolist()): pat[wi] |= 1 << s
    patl = pat.tolist(); segs, bseg, bone = weekly_segmentation(patl, W)
    def wd(wi): return str(datetime.date.fromordinal(int((d[0] // 7 + wi) * 7)))
    out = []
    for i, j in segs:
        m = j - i + 1; sw = {SLOTS[s]: sum(1 for q in patl[i:j + 1] if q >> s & 1) for s in range(7)}
        out.append(dict(first_week_sunday=wd(i), last_week_sunday=wd(j), weeks=m, weeks_with_slot=sw, canonical_slots=[k for k, v in sw.items() if 2 * v >= m]))
    res = dict(weekly_segments=out, bits_segmented=f3(bseg), bits_one_segment=f3(bone), segmentation_kept=bseg < bone)
    rules = 1
    if data["dataset"] == "FULL":
        sg, bs = space_segmentation(data["X"].max(1).tolist(), data["Abc"].tolist(), data["n"])
        res["space_segments"] = [dict(first_date=str(data["dates"][i]), last_date=str(data["dates"][j]), records=j - i + 1,
                                      N_max=int(data["X"][i:j + 1].max()), Abc_max=int(data["Abc"][i:j + 1].max())) for i, j in sg]
        rules += 1
    return res, rules
def segment_index_weekly(data, seg):
    d = data["d"]; idx = []
    for s in seg["weekly_segments"][1:]:
        idx.append(int(np.searchsorted(d, datetime.date.fromisoformat(s["first_week_sunday"]).toordinal())))
    return idx
def i1_7(data, s16):
    C = clocks(data); d = data["d"]; w = C["C3_week"]; slot = C["C3_slot"]; dates = data["dates"]
    seg_of_week = {}; canon = []
    for k, s in enumerate(s16["weekly_segments"]):
        a = (datetime.date.fromisoformat(s["first_week_sunday"]).toordinal() // 7) - d[0] // 7
        b = (datetime.date.fromisoformat(s["last_week_sunday"]).toordinal() // 7) - d[0] // 7
        for wi in range(int(a), int(b) + 1): seg_of_week[wi] = k
        canon.append(sorted(SLOTS.index(x) for x in s["canonical_slots"]))
    def cycle_gaps(cs):
        if not cs: return set()
        return {(cs[(i + 1) % len(cs)] - cs[i]) % 7 or 7 for i in range(len(cs))}
    shifted, unusual = [], []
    for t in range(data["n"]):
        k = seg_of_week[int(w[t])]
        if int(slot[t]) not in canon[k]: shifted.append(dict(date=str(dates[t]), slot=SLOTS[int(slot[t])]))
        if t and int(d[t] - d[t - 1]) not in cycle_gaps(canon[k]): unusual.append(dict(after=str(dates[t - 1]), gap=int(d[t] - d[t - 1])))
    return dict(shifted_slots=shifted, shifted_count=len(shifted), unusual_gaps=unusual, unusual_count=len(unusual)), data["n"]
