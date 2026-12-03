#!/usr/bin/env python3
"""Runner: executes ONLY the items of spec_frozen.json, in protocol order, for one dataset. Stops on the first error.
Resumes: an item (or unit) whose output exists with the current spec signature is not recomputed.
Usage: python3 -I run.py <S11|FULL> [--subset N] [--stage K] [--approve-6.1]
  --subset N : first run on the first N records only (outputs in outputs/<DS>_subsetN)"""
import sys, os, json, time, argparse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("OMP_NUM_THREADS", "4")
from s_lib import *
import s01, s2, s37
import numpy as np
from multiprocessing import Pool

ap = argparse.ArgumentParser(); ap.add_argument("ds"); ap.add_argument("--subset", type=int, default=0); ap.add_argument("--stage", type=int, default=None)
ap.add_argument("--approve-6.1", dest="approve61", action="store_true"); a = ap.parse_args()
data = load(a.ds)
if a.subset:
    k = a.subset
    for key in ("dates", "ids"): data[key] = data[key][:k]
    for key in ("d", "X", "Abc"): data[key] = data[key][:k]
    data["n"] = k
DSK = a.ds + (f"_subset{a.subset}" if a.subset else "")
def applies(item): return a.ds in ITEMS[item]["datasets"]
def want(stage): return a.stage is None or a.stage == stage
def log(msg): print(time.strftime("%H:%M:%S"), msg, flush=True)
def run_item(item, fn, *args):
    if not applies(item): return None
    r = done(DSK, item)
    if r: log(f"{item}: already done (resumed)"); return r
    t0 = time.time(); res, tried = fn(*args); rec = write(DSK, item, res, tried, extra=dict(seconds=round(time.time() - t0, 1)))
    log(f"{item}: done, rules tried {tried:,}, {time.time() - t0:.1f} s"); return rec

# ------------------------------------------------------------------ stages 0-1
if want(0):
    run_item("0.1", s01.i0_1, data); run_item("0.2", s01.i0_2, data); run_item("0.3", s01.i0_3, data); run_item("0.4", s01.i0_4, data)
if want(1):
    for it, fn in (("1.1", s01.i1_1), ("1.2", s01.i1_2), ("1.3", s01.i1_3), ("1.4", s01.i1_4), ("1.5", s01.i1_5), ("1.6", s01.i1_6)): run_item(it, fn, data)
    run_item("1.7", s01.i1_7, data, done(DSK, "1.6")["result"])

# ------------------------------------------------------------------ stage 2
def light_job(args):
    nm, v, asz, C, n = args
    os.environ["OMP_NUM_THREADS"] = "1"
    res, tried = s2.light_classes(nm, v, asz, C, n); return nm, res, tried
def stage2_on(sub, key_prefix):
    """all classes 2.1-2.9 on a dataset (or a segment); units checkpointed under key_prefix"""
    PRJ = projections(sub); C = clocks(sub); n = sub["n"]
    todo = [(nm, v.astype(np.int64), int(asz), C, n) for nm, (v, asz) in PRJ.items() if not done(DSK, key_prefix + "light", nm)]
    if todo:
        with Pool(4) as pool:
            for nm, res, tried in pool.imap_unordered(light_job, todo):
                write(DSK, key_prefix + "light", res, sum(tried.values()), unit=nm, extra=dict(tried_by_class=tried)); log(f"{key_prefix}light {nm} done")
    small, distinct = s2.split_projections(PRJ)
    for clk in ("C1", "C2"):
        for base, smax in s2.AUTOMATA_SMAX.items():
            for s in range(1, smax + 1):
                u = f"{clk}_base{base}_s{s}"
                if done(DSK, key_prefix + "automata", u): continue
                t0 = time.time(); best, count = s2.automata_unit(PRJ, C, clk, base, s, small, distinct)
                write(DSK, key_prefix + "automata", {k: dict(table=v[0], exceptions=v[1]) for k, v in best.items()}, count * len(PRJ), unit=u, extra=dict(canonical_tables=count))
                log(f"{key_prefix}automata {u}: {count:,} automata, {time.time() - t0:.0f} s")
    for iname, sym, Sig in (("slot", s2.slot_symbols(C), 4), ("gap", s2.gap_symbols(C), 5)):
        for s in (1, 2, 3):
            u = f"{iname}_s{s}"
            if done(DSK, key_prefix + "mealy", u): continue
            t0 = time.time(); best, count = s2.mealy_unit(PRJ, sym, Sig, s, small, distinct)
            write(DSK, key_prefix + "mealy", {k: dict(table=v[0], exceptions=v[1]) for k, v in best.items()}, count * len(PRJ), unit=u, extra=dict(canonical_tables=count))
            log(f"{key_prefix}mealy {u}: {count:,} machines, {time.time() - t0:.0f} s")
    return PRJ
def collect_stage2(sub, PRJ, key_prefix):
    """absolute code lengths and raw gains per class and projection"""
    n = sub["n"]; out = collections.defaultdict(dict); tried = collections.Counter()
    for nm, (v, asz) in PRJ.items():
        L = done(DSK, key_prefix + "light", nm); base = L["result"]["baseline_bits"]
        out["2.1"][nm] = dict(alphabet=int(asz), baseline_bits=base, baseline_bits_3dp=f3(base)); tried["2.1"] += 1
        for cls, r in L["result"]["classes"].items():
            item = cls.split("_")[0]; out[item][f"{nm}|{cls}"] = r
        for cls, c in L["tried_by_class"].items(): tried[cls.split("_")[0]] += c
        for unit_prefix, item, units in (("automata", "2.7", [f"{clk}_base{b}_s{s}" for clk in ("C1", "C2") for b, sm in s2.AUTOMATA_SMAX.items() for s in range(1, sm + 1)]),
                                         ("mealy", "2.8", [f"{i}_s{s}" for i in ("slot", "gap") for s in (1, 2, 3)])):
            best = None
            for u in units:
                rec = done(DSK, key_prefix + unit_prefix, u); s = int(u.split("_s")[-1]); cnt = rec["canonical_tables"]
                e = rec["result"][nm]["exceptions"]; cost = lg(cnt) + s * (s2.AUTOMATA_SMAX and 1) * 0 + (s if unit_prefix == "automata" else s * (4 if u.startswith("slot") else 5)) * lg(asz) + exc_code(n, int(e), asz)
                g = base - cost
                if best is None or g > best["raw_gain"]: best = dict(rule=u, raw_gain=float(g), exceptions=int(e), raw_gain_3dp=f3(g))
            out[item][nm] = best
    for unit_prefix, item, units in (("automata", "2.7", [f"{clk}_base{b}_s{s}" for clk in ("C1", "C2") for b, sm in s2.AUTOMATA_SMAX.items() for s in range(1, sm + 1)]),
                                     ("mealy", "2.8", [f"{i}_s{s}" for i in ("slot", "gap") for s in (1, 2, 3)])):
        tried[item] = sum(done(DSK, key_prefix + unit_prefix, u)["rules_tried"] for u in units)
    return out, tried
if want(2):
    PRJ = stage2_on(data, "2_")
    if not all(done(DSK, it) for it in ("2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8", "2.9")):
        out, tried = collect_stage2(data, PRJ, "2_")
        kern = {}
        for nm, (v, asz) in PRJ.items():                       # 2.7: exact kernel lower bound on the number of states
            kern[nm] = {f"{clk}_base{b}": s2_kernel for clk in ("C1", "C2") for b in list(range(2, 11)) + ["zeck"] for s2_kernel in [None]}
        for it in ("2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8", "2.9"):
            if not done(DSK, it): write(DSK, it, out[it], tried[it]); log(f"{it}: written, rules tried {tried[it]:,}")
    # 2.10: every class inside every segment of 1.6
    s16 = done(DSK, "1.6")["result"]; segsets = {"weekly": [0] + s01.segment_index_weekly(data, s16)}
    if "space_segments" in s16:
        segsets["space"] = [0] + [[str(x) for x in data["dates"]].index(sg["first_date"]) for sg in s16["space_segments"][1:]]
    if not done(DSK, "2.10"):
        res = {}; tried = 0
        for sname, starts in segsets.items():
            cuts = starts + [data["n"]]; seg_codes = collections.defaultdict(float)
            for si, (s0, s1) in enumerate(zip(cuts[:-1], cuts[1:])):
                sub = {k: (v[s0:s1] if k in ("d", "X", "Abc") else v) for k, v in data.items()}
                sub["dates"] = data["dates"][s0:s1]; sub["n"] = s1 - s0; sub["ids"] = data["ids"][s0:s1]
                kp = f"2.10_{sname}_seg{si}_"; P2 = stage2_on(sub, kp); o2, t2 = collect_stage2(sub, P2, kp); tried += sum(t2.values())
                for nm in P2:
                    base = o2["2.1"][nm]["baseline_bits"]
                    gains = [r["raw_gain"] for k_, r in itertools.chain.from_iterable(((k2, r2) for k2, r2 in o2[it].items() if k2 == nm or k2.startswith(nm + "|")) for it in ("2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8", "2.9"))]
                    seg_codes[nm] += base - max([0.0] + gains)
            for nm in PRJ:
                glob = done(DSK, "2.1")["result"][nm]["baseline_bits"]; total = seg_codes[nm] + (len(cuts) - 2) * lg(data["n"])
                g = glob - total; r = res.get(nm)
                if r is None or g > r["raw_gain"]: res[nm] = dict(rule=f"{sname} segments ({len(cuts) - 1})", raw_gain=float(g), raw_gain_3dp=f3(g))
        write(DSK, "2.10", res, tried); log(f"2.10: written, rules tried {tried:,}")

# ------------------------------------------------------------------ stages 3-7
if want(3):
    run_item("3.1", s37.i3_1, data); run_item("3.2", s37.i3_2, data)
    r3a = run_item("3.3a", s37.i3_3a, data); r3b = run_item("3.3b", s37.i3_3b, data); r3c = run_item("3.3c", s37.i3_3c, data)
    if applies("3.4"): run_item("3.4", s37.i3_4, r3a["result"], r3b["result"], r3c["result"])
    run_item("3.5", s37.i3_5, data); run_item("3.6", s37.i3_6, data)
    run_item("3.7", s37.i3_7, data, out_path(DSK, "3.7_recurrence_plot").replace(".json", ".png"))
if want(4): run_item("4.1", s37.i4_1, data); run_item("4.2", s37.i4_2, data)
if want(5): run_item("5.1", s37.i5_1, data); run_item("5.2", s37.i5_2, data)
if want(6):
    c = done(DSK, "6.1_count") or write(DSK, "6.1_count", *s37.i6_1_count(data))
    log(f"6.1: closed sets with support >= 2: {c['result']['closed_sets_with_support_ge_2']:,} (shown before the full run)")
    if a.approve61: run_item("6.1", s37.i6_1, data)
    else: log("6.1: full run waits for approval (--approve-6.1)")
    run_item("6.2", s37.i6_2, data)
if want(7): run_item("7.1", s37.i7_1, data); run_item("7.2", s37.i7_2, data); run_item("7.3", s37.i7_3, data)
log("runner finished")
