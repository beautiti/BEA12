#!/usr/bin/env python3
"""Spec item 8: validation. For every item of stages 2-7 and every clock it runs on, a known function is planted
into the real records on the same days T, holding on 100/75/50/25/10 % of the eligible days; the SAME item code is run
on the planted data. Detected = the item's decision rule fires AND the class/parameters/clock found = those planted.
Outputs: outputs/<DS>/8__<job>_q<percent>.json (checkpointed). Usage: python3 -I s8.py <S11|FULL> [job ...]"""
import sys, os, json, random, time, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s_lib import *
import s2, s37
import numpy as np

QS = (100, 75, 50, 25, 10)
def g_act(x, a, b, N): return sorted(((a * (u - 1) + b) % N) + 1 for u in x)
def with_member(x, v, rng, N):
    x = list(x)
    if v in x: return x
    x[rng.randrange(6)] = v; return sorted(x)
def without_member(x, v, rng, N):
    x = list(x)
    if v not in x: return x
    x[x.index(v)] = rng.choice([u for u in range(1, N + 1) if u not in x]); return sorted(x)
def share_k(xp, k, rng, N):
    keep = rng.sample(sorted(xp), k); return sorted(keep + rng.sample([u for u in range(1, N + 1) if u not in xp], 6 - k))
def tm(t): return bin(int(t)).count("1") % 2

def plant(job, q, base):
    rng = random.Random(1000 + q); n = base["n"]; N = base["N"]; Am = base["Amax"]; d = base["d"]; C = clocks(base)
    X = [list(map(int, x)) for x in base["X"].tolist()]; A = base["Abc"].tolist(); pos = {int(x): i for i, x in enumerate(d.tolist())}
    def pick(elig): elig = list(elig); return set(rng.sample(elig, round(q / 100 * len(elig))))
    tab = lambda m: {i: rng.randrange(1, min(Am, 7) + 1) for i in range(m)}
    slotc = s2.slot_symbols(C); gapc = s2.gap_symbols(C)
    if job == "2.2_C1":   f = tab(53); [A.__setitem__(t, f[int(C["C1"][t] % 53)]) for t in pick(range(n))]
    elif job == "2.2_C2": f = tab(29); [A.__setitem__(t, f[int(C["C2"][t] % 29)]) for t in pick(range(n))]
    elif job == "2.2_C3": f = {(i, s): rng.randrange(1, 8) for i in range(5) for s in range(7)}; [A.__setitem__(t, f[(int(C["C3_week"][t] % 5), int(C["C3_slot"][t]))]) for t in pick(range(n))]
    elif job == "2.3_C1": [A.__setitem__(t, (3 * int(C["C1"][t]) + 5) % 7 + 1) for t in pick(range(n))]
    elif job == "2.3_C2": [A.__setitem__(t, (2 * int(C["C2"][t]) + 1) % 7 + 1) for t in pick(range(n))]
    elif job == "2.4_C1": f = {(i, j): rng.randrange(1, 8) for i in range(3) for j in range(5)}; [A.__setitem__(t, f[(int(C["C1"][t] % 3), int(C["C1"][t] % 5))]) for t in pick(range(n))]
    elif job == "2.4_C2": f = {(i, j): rng.randrange(1, 8) for i in range(7) for j in range(11)}; [A.__setitem__(t, f[(int(C["C2"][t] % 7), int(C["C2"][t] % 11))]) for t in pick(range(n))]
    elif job == "2.5_C1": [A.__setitem__(t, 3) for t in pick([t for t in range(n) if C["C1"][t] % 11 == 0])]
    elif job == "2.5_C2": [A.__setitem__(t, 3) for t in pick([t for t in range(n) if C["C2"][t] % 9 == 2])]
    elif job == "2.6_C4":
        for t in pick(range(n)): X[t] = with_member(X[t], 7, rng, N) if (13 * int(C["C1"][t])) % 37 < 37 / 2 else without_member(X[t], 7, rng, N)
    elif job in ("2.7_C1", "2.7_C2"):
        clk = job.split("_")[1]
        for t in pick(range(n)): X[t] = with_member(X[t], 7, rng, N) if tm(C[clk][t]) else without_member(X[t], 7, rng, N)
    elif job in ("2.8_slot", "2.8_gap"):
        sym, Sg = (slotc, 4) if job.endswith("slot") else (gapc, 5)
        dl = {(s, i): rng.randrange(2) for s in range(2) for i in range(Sg)}; out = {(s, i): rng.randrange(2) for s in range(2) for i in range(Sg)}
        S = pick(range(n)); st = 0
        for t in range(n):
            if t in S: X[t] = with_member(X[t], 7, rng, N) if out[(st, int(sym[t]))] else without_member(X[t], 7, rng, N)
            st = dl[(st, int(sym[t]))]
    elif job == "2.9_C5":  f = tab(13); [A.__setitem__(t, f[int(C["month"][t])]) for t in pick(range(n))]
    elif job == "2.10":
        half = n // 2; f1 = tab(3); f2 = tab(5)
        for t in pick(range(n)): A[t] = f1[t % 3] if t < half else f2[t % 5]
    elif job == "3.1_copy_h7":
        for t in sorted(pick([t for t in range(n) if int(d[t]) - 7 in pos])): X[t] = list(X[pos[int(d[t]) - 7]]); A[t] = A[pos[int(d[t]) - 7]]
    elif job == "3.2":
        f = tab(Am + 1); [A.__setitem__(t, f[A[pos[int(d[t]) - 3]]]) for t in sorted(pick([t for t in range(n) if int(d[t]) - 3 in pos]))]
    elif job == "3.3a_copy_h3":
        for t in sorted(pick([t for t in range(n) if int(d[t]) - 3 in pos])): X[t] = list(X[pos[int(d[t]) - 3]])
    elif job == "3.3b":
        for t in sorted(pick([t for t in range(n) if int(d[t]) - 3 in pos])): X[t] = g_act(X[pos[int(d[t]) - 3]], 5, 11, N)
    elif job in ("3.3c_join", "3.3c_meet"):
        c = [5, 10, 15, 20, 25, 30] if job.endswith("join") else [10, 15, 20, 25, 30, 35]; fn = max if job.endswith("join") else min
        for t in sorted(pick([t for t in range(n) if int(d[t]) - 3 in pos])): X[t] = [fn(u, v) for u, v in zip(X[pos[int(d[t]) - 3]], c)]
    elif job == "3.4":
        for t in pick(range(n)): X[t] = list(X[0])
    elif job == "3.5":
        f = {(a_, s_): rng.randrange(1, 8) for a_ in range(1, Am + 1) for s_ in range(7)}
        for t in sorted(pick(range(1, n))): A[t] = f[(A[t - 1], int(C["C3_slot"][t]))]
    elif job == "3.6_C2":
        f = {(a_, b_): rng.randrange(1, 8) for a_ in range(1, Am + 1) for b_ in range(1, Am + 1)}
        for t in sorted(pick(range(2, n))): A[t] = f[(A[t - 1], A[t - 2])]
    elif job == "3.6_C3":
        f = tab(Am + 1); [A.__setitem__(t, f[A[pos[int(d[t]) - 7]]]) for t in sorted(pick([t for t in range(n) if int(d[t]) - 7 in pos]))]
    elif job == "3.6_C1":
        H = (d[None, :] - d[:, None])[np.triu_indices(n, 1)]; hc = np.bincount(H); hc[0] = 0; h1 = int(np.argmax(hc)); f = tab(Am + 1)
        for t in sorted(pick([t for t in range(n) if int(d[t]) - h1 in pos])): A[t] = f[A[pos[int(d[t]) - h1]]]
    elif job == "4.1":
        M = comb(N, 6)
        for t in sorted(pick(range(1, n))):
            z = colex(X[t - 1]); z2 = 2 * z if z < M // 2 else 2 * (M - 1 - z); X[t] = unrank_colex(min(z2, M - 1))
    elif job == "4.2":
        for t in sorted(pick(range(1, n))):
            if 7 in X[t - 1]: X[t] = without_member(X[t], 7, rng, N)
    elif job == "5.1":
        for t in sorted(pick([t for t in range(1, n) if C["C3_slot"][t - 1] == 6 and C["C3_slot"][t] == 2])): X[t] = g_act(X[t - 1], 5, 11, N)
    elif job == "5.2":
        for t in sorted(pick(range(1, n))): X[t] = g_act(X[t - 1], 1, 1, N)
    elif job == "6.1":
        for t in pick([t for t in range(n) if C["C3_slot"][t] == 4]): X[t] = with_member(X[t], 7, rng, N)
    elif job == "6.2":
        for s in pick(range(0, n - 15, 16)):
            idx = list(range(s, s + 16)); xs = sorted([X[t] for t in idx], key=lambda x: (sum(x), x))
            for t, x in zip(idx, xs): X[t] = x
    elif job == "7.1":
        w = C["C3_week"]
        for t in sorted(pick([t for t in range(1, n) if w[t] == w[t - 1]])): X[t] = share_k(X[t - 1], 3, rng, N)
    elif job == "7.2":
        w = C["C3_week"]
        for t in sorted(pick([t for t in range(1, n) if w[t] == w[t - 1]])): X[t] = sorted(rng.sample([u for u in range(1, N + 1) if u not in X[t - 1]], 6))
    elif job == "7.3":
        pairs = set(); t = 0; full = set(itertools.combinations(range(1, N + 1), 2)); S = pick(range(n))
        for t in range(n):
            if t not in S: continue
            if pairs == full: break
            best = max((sorted(rng.sample(range(1, N + 1), 6)) for _ in range(60)), key=lambda x: len(set(itertools.combinations(x, 2)) - pairs))
            X[t] = best; pairs |= set(itertools.combinations(best, 2))
    else: raise SystemExit(f"unknown validation job {job}")
    out = dict(base); out["X"] = np.sort(np.array(X, dtype=np.int64), axis=1); out["Abc"] = np.array(A, dtype=np.int64); return out

def stage2_result(sub, proj, classes):
    """run the stage-2 code for one projection; return {class: (rule, raw_gain)}"""
    PRJ = projections(sub); C = clocks(sub); n = sub["n"]; v, a = PRJ[proj]; res = {}
    if any(c[:3] in ("2.2", "2.3", "2.4", "2.5", "2.6", "2.9") for c in classes):
        L, _ = s2.light_classes(proj, v.astype(np.int64), int(a), C, n)
        for k, r in L["classes"].items(): res[k] = (r["rule"], r["raw_gain"])
        base = L["baseline_bits"]
    else: base = baseline(v.astype(np.int64), int(a))
    one = {proj: PRJ[proj]}; small, dist = ([proj], []) if a <= 400 else ([], [proj])
    if "2.7" in classes:
        best = None
        for clk in ("C1", "C2"):
            for b, sm in s2.AUTOMATA_SMAX.items():
                for s in range(1, sm + 1):
                    bb, cnt = s2.automata_unit(one, C, clk, b, s, small, dist); e = bb[proj][1]
                    g = base - (lg(cnt) + s * lg(a) + exc_code(n, int(e), a))
                    if best is None or g > best[1]: best = (f"{clk}_base{b}_s{s}", g)
        res["2.7"] = best
    if "2.8" in classes:
        best = None
        for iname, sym, Sg in (("slot", s2.slot_symbols(C), 4), ("gap", s2.gap_symbols(C), 5)):
            for s in (1, 2, 3):
                bb, cnt = s2.mealy_unit(one, sym, Sg, s, small, dist); e = bb[proj][1]
                g = base - (lg(cnt) + s * Sg * lg(a) + exc_code(n, int(e), a))
                if best is None or g > best[1]: best = (f"{iname}_s{s}", g)
        res["2.8"] = best
    return res

def evaluate(job, sub, tau):
    """run the item's own code on the planted data; return (detected, rule found, raw gain, details)"""
    if job.startswith("2.") and job != "2.10":
        cls = {"2.2_C1": "2.2_C1", "2.2_C2": "2.2_C2", "2.2_C3": "2.2_C3", "2.3_C1": "2.3_C1", "2.3_C2": "2.3_C2", "2.4_C1": "2.4_C1", "2.4_C2": "2.4_C2",
               "2.5_C1": "2.5_C1", "2.5_C2": "2.5_C2", "2.6_C4": "2.6_C4", "2.7_C1": "2.7", "2.7_C2": "2.7", "2.8_slot": "2.8", "2.8_gap": "2.8", "2.9_C5": "2.9_C5"}[job]
        proj = "b7" if job[:3] in ("2.6", "2.7", "2.8") else "Abc"
        res = stage2_result(sub, proj, [cls]); rule, g = res[cls]
        want = {"2.2_C1": lambda r: r == "p53", "2.2_C2": lambda r: r == "p29", "2.2_C3": lambda r: r == "weekmod5_slot",
                "2.3_C1": lambda r: r.startswith("mod7_deg1_coefs[5, 3]"), "2.3_C2": lambda r: r.startswith("mod7_deg1_coefs[1, 2]"),
                "2.4_C1": lambda r: r == "crt3x5", "2.4_C2": lambda r: r == "crt7x11", "2.5_C1": lambda r: (r or "").startswith("p1=11 "), "2.5_C2": lambda r: (r or "").startswith("p1=9 "),
                "2.6_C4": lambda r: r == "a13/b37_K2", "2.7_C1": lambda r: r.startswith("C1_base2_"), "2.7_C2": lambda r: r.startswith("C2_base2_"),
                "2.8_slot": lambda r: r.startswith("slot_s"), "2.8_gap": lambda r: r.startswith("gap_s"), "2.9_C5": lambda r: r == "month"}[job]
        return bool(g > tau and want(rule)), rule, g
    if job == "2.10":
        n = sub["n"]; half = n // 2; PRJ = projections(sub); v, a = PRJ["Abc"]; glob = baseline(v, a); tot = lg(n)
        for s0, s1 in ((0, half), (half, n)):
            part = {k: (val[s0:s1] if k in ("d", "X", "Abc") else val) for k, val in sub.items()}; part["dates"] = sub["dates"][s0:s1]; part["n"] = s1 - s0
            r = stage2_result(part, "Abc", ["2.2_C2"]); bs = baseline(projections(part)["Abc"][0], a); tot += bs - max(0.0, max(x[1] for x in r.values()))
        g = glob - tot; return bool(g > tau), "two segments", g
    if job == "3.1_copy_h7":
        r, _ = s37.i3_1(sub); ok = all(m["best_h"] == 7 and m["best_raw_gain"] > tau for m in r["measures"].values())
        return ok, {k: m["best_h"] for k, m in r["measures"].items()}, min(m["best_raw_gain"] for m in r["measures"].values())
    if job == "3.2":
        r, _ = s37.i3_2(sub); x = r["by_projection"]["Abc"]; return bool(x["best_h"] == 3 and x["best_raw_gain"] > tau), x["best_h"], x["best_raw_gain"]
    if job == "3.3a_copy_h3":
        r, _ = s37.i3_3a(sub); ok = all(any(h["h"] == 3 for h in v["hits"]) for v in r.values()); return ok, {k: [h["h"] for h in v["hits"]][:5] for k, v in r.items()}, None
    if job == "3.3b":
        r, _ = s37.i3_3b(sub); return bool((r["best_a"], r["best_b"], r["best_h"]) == (5, 11, 3) and r["best_raw_gain"] > tau), [r["best_a"], r["best_b"], r["best_h"]], r["best_raw_gain"]
    if job in ("3.3c_join", "3.3c_meet"):
        r, _ = s37.i3_3c(sub); op = job.split("_")[1]; return any(L["h"] == 3 for L in r[op]["laws"]), [L["h"] for L in r[op]["laws"]][:5], None
    if job == "3.4":
        r3a, _ = s37.i3_3a(sub); r3c, _ = s37.i3_3c(sub); r, _ = s37.i3_4(r3a, None, r3c); return bool(r["applicable"]), r["statement"], None
    if job == "3.5":
        r, _ = s37.i3_5(sub); x = r["by_projection"]["Abc"]; return bool(x["best_context"] == "slot" and x["best_raw_gain"] > tau), x["best_context"], x["best_raw_gain"]
    if job.startswith("3.6"):
        r, _ = s37.i3_6(sub); x = r["by_projection"]["Abc"]; clk = job.split("_")[1]
        want = {"C2": "C2_k2", "C3": "C3_k1", "C1": "C1_k1"}[clk]; return bool(x["best"] == want and x["best_raw_gain"] > tau), x["best"], x["best_raw_gain"]
    if job == "4.1":
        r, _ = s37.i4_1(sub); b = max(r.items(), key=lambda kv: kv[1]["raw_gain"]); return bool(b[1]["raw_gain"] > tau and "_z_" in b[0]), b[0], b[1]["raw_gain"]
    if job == "4.2":
        r, _ = s37.i4_2(sub); x = r["b7"]["k2"]; return bool(x["raw_gain"] > tau), "b7 k2", x["raw_gain"]
    if job == "5.1":
        r, _ = s37.i5_1(sub); x = r["slots_Sat->Tue"]; return bool((x["a"], x["b"]) == (5, 11) and x["raw_gain"] > tau), [x["a"], x["b"]], x["raw_gain"]
    if job == "5.2":
        r, _ = s37.i5_2(sub); return bool(r["r1"]["raw_gain"] > tau), "r1", r["r1"]["raw_gain"]
    if job == "6.1":
        r, _ = s37.i6_1(sub); t = r["top"][0] if r["top"] else None
        return bool(t and t["premise"] == ["slot=Thu"] and t["conclusion"] == "7 in x" and t["raw_gain"] > tau), (t["premise"], t["conclusion"]) if t else None, t["raw_gain"] if t else 0.0
    if job == "6.2":
        r, _ = s37.i6_2(sub); return bool(r["raw_gain"] > tau), r["windows_where_time_order_is_extension"], r["raw_gain"]
    if job == "7.1":
        r, _ = s37.i7_1(sub); x = r["same_week:all"]; return bool(x["raw_gain"] > tau), "same_week:all", x["raw_gain"]
    if job == "7.2":
        r, _ = s37.i7_2(sub); return None, r["weeks_pairwise_disjoint"], None
    if job == "7.3":
        r, _ = s37.i7_3(sub); return None, r["t2"]["first_prefix_covering_all"], None

JOBS = {"S11": ["2.2_C1", "2.2_C2", "2.2_C3", "2.3_C1", "2.3_C2", "2.4_C1", "2.4_C2", "2.5_C1", "2.5_C2", "2.6_C4", "2.7_C1", "2.7_C2", "2.8_slot", "2.8_gap", "2.9_C5", "2.10",
                "3.1_copy_h7", "3.2", "3.3a_copy_h3", "3.3b", "3.3c_join", "3.3c_meet", "3.4", "3.5", "3.6_C1", "3.6_C2", "3.6_C3", "4.1", "4.2", "5.1", "5.2", "6.1", "6.2", "7.1", "7.2", "7.3"]}
JOBS["FULL"] = [j for j in JOBS["S11"] if not j.startswith(("3.3", "3.4", "5."))]
if __name__ == "__main__":
    DS = sys.argv[1]; only = sys.argv[2:]; base = load(DS)
    tau_file = os.path.join(OUTROOT, DS, "_selection_cost.json")
    if not os.path.exists(tau_file): raise SystemExit("run the aggregation of the main run first: the threshold log2(R_total) is needed")
    tau = json.load(open(tau_file))["selection_cost_bits"]
    for job in JOBS[DS]:
        if only and job not in only: continue
        for q in QS:
            unit = f"{job}_q{q:03d}"
            if done(DS, "8", unit): continue
            t0 = time.time(); sub = plant(job, q, base); det, rule, g = evaluate(job, sub, tau)
            write(DS, "8", dict(job=job, percent=q, detected=det, rule_found=rule, raw_gain=g, threshold=tau), 1, unit=unit)
            print(time.strftime("%H:%M:%S"), unit, det, rule, g, f"{time.time() - t0:.0f}s", flush=True)
