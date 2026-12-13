#!/usr/bin/env python3
"""Aggregation for one dataset: global selection cost and every decision, exactly by the spec's decision rules.
R_total = 2 x (sum of rules tried over every MDL item of stages 2-7)  [two codes per rule]; threshold = log2(R_total).
Writes outputs/<DS>/_selection_cost.json and _decisions.json. Usage: python3 -I agg.py <S11|FULL>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s_lib import *

DS = sys.argv[1]; D = os.path.join(OUTROOT, DS)
def R(it):
    r = done(DS, it)
    if r is None and DS in ITEMS[it]["datasets"]: raise SystemExit(f"missing output {it}")
    return r
MDL = ["2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8", "2.9", "2.10", "3.1", "3.2", "3.3b", "3.5", "3.6", "4.1", "4.2", "5.1", "5.2", "6.1", "6.2", "7.1"]
present = [it for it in MDL if DS in ITEMS[it]["datasets"]]
Rt = 2 * sum(R(it)["rules_tried"] for it in present); tau = lg(Rt)
json.dump(dict(spec_sha256=SIG, dataset=DS, R_total=Rt, selection_cost_bits=tau, items=present), open(os.path.join(D, "_selection_cost.json"), "w"), indent=1)
rows = []
def dec(item, where, g, rule=None):
    rows.append(dict(item=item, where=where, rule=rule, raw_gain=float(g), raw_gain_3dp=f3(g), decision="information" if g > tau else "no information"))
for it in ("2.2", "2.3", "2.4", "2.5", "2.6", "2.9"):
    for k, r in R(it)["result"].items(): dec(it, k, r["raw_gain"], r.get("rule"))
for it in ("2.7", "2.8", "2.10"):
    for k, r in R(it)["result"].items(): dec(it, k, r["raw_gain"], r.get("rule"))
for m, r in R("3.1")["result"]["measures"].items(): dec("3.1", m, r["best_raw_gain"], f"h={r['best_h']}")
for k, r in R("3.2")["result"]["by_projection"].items(): dec("3.2", k, r["best_raw_gain"], f"h={r['best_h']}")
if DS in ITEMS["3.3b"]["datasets"]:
    r = R("3.3b")["result"]; dec("3.3b", "AGL(1,37)", r["best_raw_gain"], f"a={r['best_a']} b={r['best_b']} h={r['best_h']}")
for k, r in R("3.5")["result"]["by_projection"].items(): dec("3.5", k, r["best_raw_gain"], r["best_context"])
for k, r in R("3.6")["result"]["by_projection"].items(): dec("3.6", k, r["best_raw_gain"], r["best"])
for k, r in R("4.1")["result"].items(): dec("4.1", k, r["raw_gain"])
for k, ks in R("4.2")["result"].items():
    for kk, r in ks.items(): dec("4.2", f"{k} {kk}", r["raw_gain"])
if DS in ITEMS["5.1"]["datasets"]:
    for k, r in R("5.1")["result"].items(): dec("5.1", k, r["raw_gain"], f"a={r['a']} b={r['b']}")
    for k, r in R("5.2")["result"].items(): dec("5.2", k, r["raw_gain"])
r = R("6.1")["result"]; t0 = r["top"][0] if r["top"] else None
dec("6.1", "best implication", r["max_raw_gain"], f"{t0['premise']} -> {t0['conclusion']}" if t0 else None)
r = R("6.2")["result"]; dec("6.2", "time order as linear extension", r["raw_gain"])
for k, r in R("7.1")["result"].items(): dec("7.1", k, r["raw_gain"])
exact = {}
if DS in ITEMS["3.3a"]["datasets"]:
    exact["3.3a"] = {k: v["differences_with_a_consistent_output"] for k, v in R("3.3a")["result"].items()}
    exact["3.3c"] = {k: v["differences_with_a_law"] for k, v in R("3.3c")["result"].items()}
    exact["3.4"] = R("3.4")["result"]["statement"]
exact["3.5_step_laws"] = R("3.5")["result"]["affine_laws_per_step_type"]
exact["2.7_kernel_note"] = "kernel lower bounds per projection are in 2.7.json"
findings = [x for x in rows if x["decision"] == "information"]
json.dump(dict(spec_sha256=SIG, dataset=DS, threshold_bits=tau, R_total=Rt, decisions=rows, findings=findings, exact=exact,
               largest=sorted(rows, key=lambda x: -x["raw_gain"])[:25]), open(os.path.join(D, "_decisions.json"), "w"), ensure_ascii=False, indent=1)
print(f"{DS}: R_total {Rt:,}, threshold {tau:.3f} bits, decisions {len(rows)}, findings {len(findings)}")
