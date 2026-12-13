#!/usr/bin/env python3
"""Aggregation: global selection cost, decisions per test, validation verdicts, confirmation (stage 9).
Decision rules (fixed in the protocol):
  description-length tests: information  <=>  raw gain > log2(R_total), R_total = every rule tried on the dataset
  automatic class (2.7): only an upper bound on the gain exists -> 'excluded' if the bound <= log2(R_total), else 'undecided'
  exact algebraic laws (3.3, 3.5 per step type): information  <=>  a consistent over-determined system exists
  exact enumeration (6.2): information  <=>  -log2(smallest tail share) > log2(number of tails examined)
Usage: python3 -I t_aggregate.py <results_dir> <out.json>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_lib import *

R, OUT = sys.argv[1], sys.argv[2]
def J(name):
    p = os.path.join(R, name); return json.load(open(p)) if os.path.exists(p) else None
out = {}
P = lambda k, v: put(out, k, v)
for DS in ("S11", "FULL"):
    s2, s3, s45, s67 = J(f"{DS}_stage2.json"), J(f"{DS}_stage3.json"), J(f"{DS}_stage45.json"), J(f"{DS}_stage67.json")
    tried = {}
    if s2: tried["stage2"] = s2["S2_rules_tried_total"]
    if s3:
        t = s3.get("S3_1_rules_tried", 0) + s3.get("S3_2_rules_tried", 0) + s3.get("S3_5_6_rules_tried", 0)
        for k, v in s3.get("S3_3_autonomous_laws", {}).items(): t += v.get("rules_tried", v.get("differences_tested", 0))
        t += len(s3.get("S3_5_affine_laws_per_step_type", {}))
        tried["stage3"] = t
    if s45:
        t = sum(len(v) for v in s45.get("S4_1_ordinal_patterns", {}).values()) + sum(len(v) for v in s45.get("S4_2_forbidden_words", {}).values())
        t += s45.get("S5_1_rules_tried", 0) + s45.get("S5_2_rules_tried", 0); tried["stage45"] = t
    if s67:
        tried["stage67"] = s67.get("S6_1_rules_tried", 0) + 2 * s67.get("S6_2_windows", 0) + len(s67.get("S7_1_same_week", {}))
    if not tried: continue
    Rt = int(sum(tried.values())); tau = lg(Rt)
    P(f"{DS}_rules_tried_by_stage", tried); P(f"{DS}_R_total", Rt); P(f"{DS}_selection_cost_bits_3dp", f3(tau))
    rows = []                                                                  # (stage, test, where, raw gain, decision)
    def dl(stage, test, where, g, ub=False):
        dec = ("undecided" if g > tau else "excluded") if ub else ("information" if g > tau else "no information")
        rows.append(dict(stage=stage, test=test, where=where, raw_gain_3dp=f3(g), raw_gain=g, decision=dec))
    if s2:
        for pn, pr in s2["S2_projections"].items():
            for cls, r in pr["classes"].items(): dl("2", cls, f"{pn}: {r['rule']}", r["raw_gain"], r.get("is_upper_bound", False))
    if s3:
        for m, r in s3.get("S3_1_by_difference", {}).items(): dl("3.1", m, f"h={r['best_h']}", r["best_raw_gain"])
        for pn, r in s3.get("S3_2_by_projection", {}).items(): dl("3.2", "conditional on pi(d) at difference h", f"{pn}: h={r['best_h']}", r["best_raw_gain"])
        agl = s3.get("S3_3_autonomous_laws", {}).get("AGL_1_37_actions")
        if agl: dl("3.3", "AGL(1,37) action per h", f"a={agl['best_a']} b={agl['best_b']} h={agl['best_h']}", agl["best_raw_gain"])
        for pn, r in s3.get("S3_5_6_skew_and_hidden_state", {}).items(): dl("3.5-3.6", "skew product / memory", f"{pn}: {r['best_context']}", r["best_raw_gain"])
    if s45:
        for sn, ks in s45.get("S4_1_ordinal_patterns", {}).items():
            for k, r in ks.items(): dl("4.1", "forbidden ordinal patterns", f"{sn} {k}", r["raw_gain"])
        for pn, ks in s45.get("S4_2_forbidden_words", {}).items():
            best = max(ks.items(), key=lambda kv: kv[1]["raw_gain"]); dl("4.2", "forbidden words", f"{pn} {best[0]}", best[1]["raw_gain"])
        for tn, r in s45.get("S5_1_group_actions", {}).items(): dl("5.1", "AGL(1,37) on consecutive records", f"{tn}: a={r['a']} b={r['b']}", r["raw_gain"])
        for cn, r in s45.get("S5_2_cellular_automata", {}).items(): dl("5.2", "cellular automaton", cn, r["raw_gain"])
    if s67:
        if s67.get("S6_1_top_implications"):
            t0 = s67["S6_1_top_implications"][0]; dl("6.1", "FCA implication", f"{' & '.join(t0['premise'])} -> {t0['conclusion']} (support {t0['support']})", t0["raw_gain"])
        for tn, r in s67.get("S7_1_same_week", {}).items(): dl("7.1", "same-week intersections", tn, r["raw_gain"])
    P(f"{DS}_decisions", rows)
    P(f"{DS}_tests_with_information", [r for r in rows if r["decision"] == "information"])
    und = [r for r in rows if r["decision"] == "undecided"]
    P(f"{DS}_tests_undecided", und); P(f"{DS}_undecided_count", len(und))
    P(f"{DS}_undecided_test_names", sorted({r["test"] for r in und}))
    if und: P(f"{DS}_undecided_max_upper_bound_3dp", f3(max(r["raw_gain"] for r in und)))
    P(f"{DS}_largest_raw_gains", sorted([r for r in rows if r["decision"] != "undecided" and r["decision"] != "excluded"], key=lambda r: -r["raw_gain"])[:15])
    # exact laws and exact enumeration
    exact = {}
    if s3:
        for k, v in s3.get("S3_3_autonomous_laws", {}).items():
            if "differences_with_a_consistent_output" in v: exact[f"3.3 {k}"] = dict(tested=v["differences_tested"], consistent=v["differences_with_a_consistent_output"])
        for k, v in s3.get("S3_5_affine_laws_per_step_type", {}).items():
            exact[f"3.5 {k}"] = dict(steps=v["steps"], b_GF2_consistent_outputs=v["b_GF2_consistent_outputs"], x_GF37_consistent_outputs=v["x_GF37_consistent_outputs"])
        exact["3.4 composition"] = s3.get("S3_4_composition")
    if s67 and s67.get("S6_2_windows"):
        m = -float(s67["S6_2_min_log2_share_any_tail"]); lt = float(s67["S6_2_log2_number_of_tails"])
        exact["6.2 window enumeration"] = dict(min_minus_log2_share=f3(m), log2_tails=f3(lt), information=m > lt)
    P(f"{DS}_exact_tests", exact)

# ---------------- validation verdicts ----------------
V = J("S11_validation.json")
if V and "S11_R_total" in out:
    tau = lg(out["S11_R_total"]); ver = {}
    for tag, r in sorted(V.items()):
        if "error" in r: ver[tag] = dict(error=True); continue
        if r["job"] == "P_lattice_windows": det = r["raw_gain"] > 0
        elif r.get("is_upper_bound"): det = r["raw_gain"] > tau
        else: det = r["raw_gain"] > tau and r["rule_matches"]
        ver[tag] = dict(job=r["job"], percent=r["percent_of_days"], raw_gain_3dp=f3(r["raw_gain"]), rule_found=str(r["rule_found"]),
                        rule_matches=r["rule_matches"], detected=bool(det))
    P("V_results", ver)
    summ = {}
    for r in ver.values():
        if "job" not in r: continue
        s = summ.setdefault(r["job"], dict(detected_at_percent=[], smallest_percent_detected=None))
        if r["detected"]: s["detected_at_percent"].append(r["percent"])
    for s in summ.values():
        s["detected_at_percent"].sort(reverse=True); s["smallest_percent_detected"] = min(s["detected_at_percent"]) if s["detected_at_percent"] else None
    P("V_summary", summ); P("V_jobs_never_detected", [k for k, v in summ.items() if v["smallest_percent_detected"] is None])

# ---------------- stage 9: confirmation ----------------
found = out.get("S11_tests_with_information", []) + out.get("FULL_tests_with_information", [])
P("C9_rules_to_confirm", len(found))
P("C9_note", "no rule passed the decision threshold, so there is nothing to confirm" if not found else "see C9_results")
save(OUT, out)
