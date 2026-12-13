#!/usr/bin/env python3
"""Checker for investigation 2: values, free digits, consistency, coverage of M-items.
Usage: python3 -I check2.py <sources2.json> <REPORT_marked.md> <CHECKLIST.md>"""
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
CODE_WL = {"0", "1", "2", "3", "4", "5", "8", "16", "24", "32", "50", "873", "874", "1748"}
for ln in rest.split("\n"):
    if ln.lstrip().startswith("#"): continue
    ln = re.sub(r"GF\(2\)", "GF", ln)                                      # field name
    ln2 = re.sub(r"(טענה|טענות|סעיף|סעיפים|חקירה)\s+\d+(\.\d+)?(?:(?:–|,\s*)\d+(\.\d+)?)*", " ", ln)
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
 ("M0.2 all equal", V("M0.2_all_equal") is True),
 ("train+test == n", V("M0.1_train_count") + V("M0.1_test_count") == V("M0.1_n_records")),
 ("next index == n", V("M0.1_next_record_index") == V("M0.1_n_records") and V("M0.1_next_record_ordinal") == V("M0.1_n_records") + 1),
 ("all synthetic self-tests passed", all(V(k) is True for k in S if k.startswith("M0.") and isinstance(V(k), bool) and k[:4] in ("M0.3", "M0.4", "M0.5", "M0.6", "M0.7", "M0.8"))),
 ("BM self-test length 10", V("M0.5_bm_length_recovered") == 10),
 ("M2.4 none on train implies none passing", (not V("M2.4_nondegenerate_relation_mod_N_exists_on_train")) <= (not V("M2.4_nondegenerate_relation_mod_N_passing_test"))),
 ("M6.2 consistent with module verdicts", V("M6.2_a_full_state_formula_passed") == (V("M4.1_z_formula_mod_N_exists_passing_test") or V("M4.2_z_formula_mod_N_exists_passing_test") or len(V("M3.4_bits_fully_predicted_on_test")) == 24 or V("M2.4_nondegenerate_relation_mod_N_passing_test") or V("M2.4_integer_relation_exists_on_train") or len(V("M3.3_test_matches")) > 0 or len(V("M3.2_gf2_affine_order1")["bits_consistent_train_and_test"]) == 24 or len(V("M4.3_gf2_affine_order2")["bits_consistent_train_and_test"]) == 24 or any(r["test_passing"] for r in V("M2.1-2.2_exhaustive_triple_relations_bound16").values()) or all(V("M5.2_symbolic_search")[f"S{i}_next"]["test_passing_count"] > 0 for i in range(7)))),
 ("BM test totals == test pairs", all(r["test_total"] == V("M0.1_order1_test_pairs") for r in V("M3.4_berlekamp_massey_per_bit"))),
 ("M5 evaluations sum", sum(v["evaluations"] for v in V("M5.2_symbolic_search").values()) == V("M5.2_total_expression_evaluations")),
]
for nm, ok in C:
    if not ok: errs.append(f"consistency failed: {nm}")
COVER = {
 "M0.1": ["M0.1_n_records", "M0.1_train_count", "M0.1_test_count"], "M0.2": ["M0.2_crosscheck_with_investigation1", "M0.2_all_equal"],
 "M0.3": ["M0.3_order1_planted_(5,12345)_recovered_mod_every_prime_power_and_passes_test", "M0.3_order2_planted_(3,7,1001)_recovered_mod_every_prime_power_and_passes_test"],
 "M0.4": ["M0.4_gf2_affine_planted_map_reproduces_all_test_bits"], "M0.5": ["M0.5_bm_length_recovered", "M0.5_bm_predicts_all_500_held_out_bits"],
 "M0.6": ["M0.6_exhaustive_planted_(5,-6,1,0)_found", "M0.6_complete_mod_q_planted_relation_found_for_every_q"],
 "M0.7": ["M0.7_symbolic_depth3_planted_max(S1-S3,G6)_found", "M0.7_planted_permutation_found"], "M0.8": ["M0.8_every_compressor_below_baseline_on_repetitive_input"],
 "M1.1": ["M1.1_z_compressed_bits", "M1.1_z_any_compressor_below_baseline"], "M1.2": ["M1.2_dz_compressed_bits"], "M1.3": ["M1.3_S_compressed_bits"],
 "M1.4": ["M1.4_entropy"], "M2.1": ["M2.1-2.2_exhaustive_triple_relations_bound16"], "M2.2": ["M2.1-2.2_exhaustive_triple_relations_bound16"],
 "M2.3": ["M2.3_lll_relations_on_first_8_train_triples"], "M2.4": ["M2.4_complete_relations_mod_each_prime_power", "M2.4_rank_over_Q_of_train_triples_with_constant"],
 "M3.1": ["M3.1_max_z"], "M3.2": ["M3.2_gf2_affine_order1"], "M3.3": ["M3.3_shift_rotation_family_size", "M3.3_train_matches"],
 "M3.4": ["M3.4_berlekamp_massey_per_bit", "M3.4_bits_fully_predicted_on_test"],
 "M4.1": ["M4.1_z_mod_prime_powers_of_N", "M4.1_integers_fit_holds_on_test_pairs"], "M4.2": ["M4.2_z_mod_prime_powers_of_N", "M4.2_integers_fit_holds_on_test"],
 "M4.3": ["M4.3_gf2_affine_order2"], "M5.1": ["M5.1_grammar"], "M5.2": ["M5.2_symbolic_search", "M5.2_total_expression_evaluations"],
 "M5.3": ["M5.3_permutations_scanned", "M5.3_abc_conditioned_permutations"], "M5.4": ["M5.4_G_minus_S_constant"],
 "M6.1": ["M6.1_table"], "M6.2": ["M6.2_a_full_state_formula_passed", "M0.1_next_record_ordinal"], "M6.3": [], "Q.5": [],
}
marked = set(m.split("|")[0] for m in re.findall(r"⟦([^⟧]+)⟧", md))
ids = re.findall(r"^\| (M\d+\.\d+) \|", chk, re.M)
for i in ids:
    if i not in COVER: errs.append(f"M item not mapped: {i}"); continue
    for k in COVER[i]:
        if k not in S: errs.append(f"{i}: key missing {k}")
        elif k not in marked: errs.append(f"{i}: key not shown in report {k}")
print(f"marked values: {len(marks)} ; consistency constraints: {len(C)} ; M items: {len(ids)}")
print(f"errors: {len(errs)}")
for e in errs: print("  ", e)
sys.exit(1 if errs else 0)
