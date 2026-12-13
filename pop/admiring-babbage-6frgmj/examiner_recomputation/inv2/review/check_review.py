#!/usr/bin/env python3
"""Checker for investigation 2: values, free digits, consistency, coverage of M-items.
Usage: python3 -I check_review.py <sources_review.json> <REPORT_marked.md> <CHECKLIST.md>"""
import sys, re, json
S = json.load(open(sys.argv[1])); md = open(sys.argv[2]).read(); chk = open(sys.argv[3]).read()
errs = []
def get(key, path):
    v = S[key]["value"]
    if path and not path.startswith("@"):
        for p in path.split("."): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def show(v, sep=True):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}" if sep else str(v)
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t, False) for t in v) + "]"
    if isinstance(v, dict): return "{" + ", ".join(f"{k}: {show(t, False)}" for k, t in v.items()) + "}"
    return str(v)
marks = re.findall(r"⟦([^|⟧]+)\|([^|⟧]*)\|([01])\|([^⟧]*)⟧", md)
for key, path, sep, shown in marks:
    if key not in S: errs.append(f"unknown key {key}"); continue
    if path.startswith("@"):
        sub = path[1:]
        if sub not in get(key, "") or shown not in (sub, re.sub(r"^\D+", "", sub)): errs.append(f"label mismatch {key}#{sub}")
        continue
    if show(get(key, path), sep == "1") != shown: errs.append(f"value mismatch {key}#{path}")
rest = re.sub(r"⟦[^⟧]*⟧", " ", md)
CODE_WL = {"0", "1", "2", "3", "4", "16", "50", "7919"}   # 7919 = control multiplier (key R_control_multiplier)
for ln in rest.split("\n"):
    if ln.lstrip().startswith("#"): continue
    ln = re.sub(r"GF\(2\)", "GF", ln)                                      # field name
    ln2 = re.sub(r"(טענה|טענות|סעיף|סעיפים|חקירה|מודול)\s+\d+(\.\d+)?(?:(?:–|,\s*)\d+(\.\d+)?)*", " ", ln)
    for code in re.findall(r"`([^`]*)`", ln2):
        if re.fullmatch(r"[A-Za-z0-9_.()+\-,]+", code) and ("M0." in code or "M1" in code or code.endswith(".py") or code.endswith(".sh") or code.endswith(".json")):
            continue                                                  # key names / file names
        for tok in re.findall(r"(?<![A-Za-z_\d.])\d+(?:\.\d+)?(?![\d])", code):
            if tok not in CODE_WL: errs.append(f"non-whitelisted number in code span: {tok} in {code}")
    ln3 = re.sub(r"`[^`]*`", " ", ln2)
    for tok in re.findall(r"(?<![A-Za-z_\d.א-ת])\d+(?:[.,]\d+)*", ln3):
        errs.append(f"free digit outside markers: {tok} | {ln3.strip()[:80]}")
V = lambda k: S[k]["value"]
C = [
 ("control multiplier key equals whitelisted constant", V("R_control_multiplier") == 7919),
 ("R1.1 degenerate hold on data and control", V("R1.1_every_degenerate_holds_on_both_data_and_control") is True),
 ("R1.1 total equals per-modulus sum", V("R1.1_total_degenerate_counted_in_first_run") == sum(v["degenerate_in_bound16"] for v in V("R1.1_degenerate_relations_per_modulus").values())),
 ("R1.2 old check vacuous, new checks correct", V("R1.2_old_check_on_cubes_(rank<4 or True)") is True and V("R1.2_rank_cubes") == 4 and V("R1.2_new_check_cubes_rank_equals_4") and V("R1.2_new_check_progression_rank_below_4")),
 ("R2.1 self-tests", V("R2.1_kt_probabilities_sum_to_1") and V("R2.1_constant_S_below_baseline") and V("R2.1_cyclic_Abc_order1_below_baseline")),
 ("R2.2 below-enumerative flags consistent with differences", all((not V(f"R2.2_{x}_below_enumerative_code")) == (not V(f"R2.2_{x}_adaptive_minus_enumerative_bits").startswith("-")) for x in ["S", "Abc", "z"])),
 ("R3.1 classification partitions claims", set(V("R3.1_classified_as_space_property")) | set(V("R3.1_classified_as_data_property")) | set(V("R3.1_equal_value_on_both_not_classified")) == set(V("R3.1_claims_on_data"))),
 ("R3.2 control next step correct", V("R3.2_control_next_step_correct") and V("R3.2_control_formula_found_and_passes_test")),
]
for nm, ok in C:
    if not ok: errs.append(f"consistency failed: {nm}")
COVER = {
 "R1.1": ["R1.1_degenerate_relations_per_modulus", "R1.1_every_degenerate_holds_on_both_data_and_control", "R1.1_total_degenerate_counted_in_first_run"],
 "R1.2": ["R1.2_rank_cubes", "R1.2_old_check_on_cubes_(rank<4 or True)", "R1.2_new_check_cubes_rank_equals_4"],
 "R2.1": ["R2.1_kt_probabilities_sum_to_1", "R2.1_constant_S_bits", "R2.1_cyclic_Abc_order1_bits"],
 "R2.2": ["R2.2_S_bits", "R2.2_enumerative_code_S_bits_(n*log2 C(37,6))", "R2.2_S_below_enumerative_code", "R2.2_z_below_enumerative_code"],
 "R3.1": ["R3.1_claims_on_data", "R3.1_claims_on_control", "R3.1_classified_as_space_property"],
 "R3.2": ["R3.2_control_order1_per_prime_power", "R3.2_control_next_step_correct"],
 "R4.1": [], "R4.2": [],
}
marked = set(m.split("|")[0] for m in re.findall(r"⟦([^⟧]+)⟧", md))
ids = re.findall(r"^\| (R\d+\.\d+) \|", chk, re.M)
for i in ids:
    if i not in COVER: errs.append(f"R item not mapped: {i}"); continue
    for k in COVER[i]:
        if k not in S: errs.append(f"{i}: key missing {k}")
        elif k not in marked: errs.append(f"{i}: key not shown in report {k}")
print(f"marked values: {len(marks)} ; consistency constraints: {len(C)} ; R items: {len(ids)}")
print(f"errors: {len(errs)}")
for e in errs: print("  ", e)
sys.exit(1 if errs else 0)
