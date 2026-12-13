#!/usr/bin/env python3
"""Q.3 coverage checker: every item ID in CHECKLIST.md must be mapped here to source keys, and every mapped
key must appear as a provenance marker in the marked report. An unmapped item or a missing key fails.
Usage: python3 -I check_coverage.py <CHECKLIST.md> <report_marked.md> <sources.json>"""
import sys, re, json
chk = open(sys.argv[1]).read(); md = open(sys.argv[2]).read(); S = json.load(open(sys.argv[3]))
COVER = {
 "F0.1": ["core:n_rows_total", "core:header"], "F0.2": ["F0.2_cell_types_per_column", "F0.2_row_type_patterns"],
 "F0.3": ["F0.3_id_jumps_count", "F0.3_id_jumps", "F0.3_id_min_max"], "F0.4": ["core:string_dates_first_field_gt12", "core:string_dates_valid_as_dd/mm/yyyy"],
 "F0.5": ["core:last_row_with_Abc_gt_7", "n_S11", "core:S11_equals_rows_dated_2011-03-05..2026-11-07"], "F0.6": ["n_W328", "S11_ids_after_W328"],
 "F0.7": ["segments_conditional_table"], "F0.8": ["F0.8_ambiguous_rows", "F0.8_ambiguous_decided_ddmm_only", "F0.8_ambiguous_undecided"],
 "F1.1": ["Delta_size", "core:Delta_count_by_exhaustive_enumeration", "core:count_of_s_in_Z7_nonneg_sum_31_by_DP"], "F1.2": ["D_size_enum", "D_size_formula"],
 "F1.3": ["core:Vol(P)_exact", "core:Vol(P)_decimal_50_truncated"], "F1.4": ["core:vertices", "core:det(V1-V0,...,V6-V0)"],
 "F1.5": ["core:Delta_x1_min_max", "core:Delta_rowsum_min_max"], "F1.6": ["core:count_of_s_in_Z7_nonneg_sum_31_by_DP"],
 "F2.1": ["colex_rank_is_bijection_onto_0..C-1", "rank_order_is_strictly_colex_increasing"], "F2.2": ["decode_then_encode_mismatches_over_all_D"],
 "F2.3": ["decoded_x_outside_Delta", "decoded_Abc_outside_1..7"], "F2.4": ["S11_distinct_z"], "F2.5": ["file_rows_not_strictly_increasing"],
 "F2.6": ["F2.6_rows_encoded_decoded"], "F2.7": ["F2.7_max_err_z", "F2.7_max_err_rank", "F2.7_max_err_Abc"], "F2.8": ["F2.8_max_err_x_vs_given", "F2.8_max_err_x_vs_sorted"],
 "F2.9": ["decode_then_encode_mismatches_over_all_D"],
 "F3.1": ["F3.1_A_gap", "F3.1_b_gap", "F3.1_b_slack"], "F3.2": ["rank_A_gap"], "F3.3": ["ones7_A_gap"], "F3.4": ["F3.4_rows_written", "F3.4_file_sha256"],
 "F3.5": ["S11_sumG36", "S11_sumS31", "S11_span_identity"], "F3.6": ["Delta_iff_G_ge_gmin_disagreements_on_Delta", "sumG_for_points_outside_Delta"],
 "F3.7": ["Esupp_formula", "Esupp_diff_cells"], "F3.8": ["Esupp_row_sums", "Esupp_col_sums_set", "C36_5"], "F3.9": ["S11_rows_G_ge_gmin"],
 "F4.1": ["S11_pass_Phi_Axiomatic"], "F4.2": ["S11_duplicate_(x,Abc)_keys"], "F4.3": ["S11_pass_E2"],
 "F4.4": ["S11_pass_E3_pos_tie_before", "S11_pass_E3_pos_tie_after", "S11_pass_E3_R_ge_Abc"], "F4.5": ["S11_pass_E4", "S11_pass_E5", "S11_pass_E6", "S11_pass_E7"],
 "F4.6": ["S11_pass_Phi_Total"], "F4.7": ["S11_failing_rows"], "F4.8": ["S11_rows_Q_le_24"],
 "F4.9": ["D_pass_E2", "D_pass_E7", "D_pass_pct50_E4"], "F4.10": ["Delta_eff"], "F4.11": ["D_eff", "D_eff_with_E3_tie_after"],
 "F4.12": ["ratio_nS11_over_D", "ratio_nS11_over_Deff"], "F4.13": ["D_E3_tie_after_vs_R_ge_Abc_disagreements", "D_E3_tie_before_vs_R_ge_Abc_disagreements"],
 "F4.14": ["E2_rej_by_Esupp", "E6_rej_by_inclusion_exclusion", "E6_vs_longest_run_le4_disagreements_over_Delta"],
 "F4.15": ["F4.15_pct_nS11_over_D", "F4.15_pct_nS11_over_Deff"],
 "F5.1": ["S11_meet_not_in_Delta", "S11_join_not_in_Delta"], "F5.2": [], "F5.3": ["rank_function_min_max"], "F5.4": ["bottom_top", "bottom_top_colex"],
 "F5.5": ["mobius_intervals_tested", "mobius_disagree_claimed_formula"], "F5.6": ["F5.6_first10_disagreements"],
 "F5.7": ["interval_size_nonoverlap_agree_disagree", "interval_size_overlap_agree_disagree"], "F5.8": ["mobius_disagree_corrected_formula"],
 "F6.1": ["F6.1_J_rev", "F6.1_J_rev_7"], "F6.2": ["mux_maps_Delta_into_Delta_failures", "mux_involution_failures"],
 "F6.3": ["G(mux x)==J7 G(x)_failures", "S(mux x)==J7 S(x)_failures"], "F6.4": ["muK_involution_failures"], "F6.5": ["mux_muK_commute_failures_over_D"],
 "F6.6": ["group_elements_pairwise_distinct_witness_counts"], "F6.7": ["dual_rank_claimed_holds_count"], "F6.8": ["F6.8_multiplication_table_g_after_h", "F6.8_element_orders"],
 "F6.9": ["S11_mux_image_in_Delta"], "F6.10": ["S11_39-x_stays_in_range", "example_38-x", "example_39-x"],
 "F6.11": ["dual_rank_corrected_colex(mux x)==C-1-lex(x)_holds", "Aut(JI(Delta))_count_by_exhaustive_backtracking_(stops_at_2)", "Aut(JI(D))_count_by_exhaustive_backtracking_(stops_at_2)"],
 "F7.1": ["D2_mean", "D2_min", "D2_max"], "F7.2": ["F7.2_distinct_x_in_S11", "F7.2_distinct_rank_among_them"], "F7.3": ["colex_rank_is_bijection_onto_0..C-1"],
 "F7.4": ["five_coords_plus_sum_recovery_failures_all_omissions"], "F7.5": [], "F7.6": ["S11_repeated_z_values"],
 "F7.7": ["perturb_per_coordinate_stay_leave", "perturb_stay", "perturb_leave"], "F7.8": ["perturb_gap_pattern_holds_incl_outside_Delta", "perturb_sumG36_incl_outside_Delta"],
 "F7.9": ["case_G", "case_S", "case_in_Delta"],
 "F8.1": ["segments_conditional_table"], "F8.2": ["segments_conditional_table"], "F8.3": ["F8.3-5_segment_min_max_violations"],
 "F8.4": ["F8.3-5_segment_min_max_violations"], "F8.5": ["F8.3-5_segment_min_max_violations"], "F8.6": ["S11_coord_min", "S11_coord_max"],
 "F8.7": ["S11_rowsum_mean", "S11_rowsum_std0_50", "S11_rowsum_std1_50"], "F8.8": ["Delta_Q_gt23", "C14_6", "Delta_y_lt11", "C10_6", "D_Q_gt23", "D_y_lt11"],
 "F8.9": ["tr_halvesA_first874_mean_z50", "tr_thirds_3_mean_rank50"], "F8.10": ["tr_halvesA_first874_std0_z50", "tr_thirds_3_std0_z50"],
 "F8.11": ["tr_parity1_even_mean_z50", "tr_parity1_odd_mean_z50"], "F8.12": ["mg_Q_mean", "mg_y_std1_50"], "F8.13": ["gap_g1_mean", "pairs_QW_distinct", "triples_QWE_distinct", "mg_W_unobserved_in_range"],
 "F8.14": ["mg_Q_std0_50", "mg_y_std0_50"], "F8.15": ["F8.15_Delta_mean_x1", "F8.15_Delta_mean_x6", "F8.15_S11_minus_Delta_mean_x1"],
 "F9.1": ["Xcoord_rank_exact"], "F9.2": ["Xcoord_det_first7_exact"], "F9.3": ["F9.3_det_float64", "F9.3_abs_gap_float_vs_exact"],
 "F9.4": ["Minc_rank_exact", "Minc_row_sums_set"], "F9.5": ["Minc_singular_values_50_desc", "eigen_isolation_37_disjoint_sign_change_intervals"],
 "F9.6": ["Mabc_rank_exact", "Mabc_col_sums"], "F9.7": ["Mfull_rank_exact", "Mfull_times_(1_37,-6*1_7)_all_zero"],
 "F10.1": ["S11_mean_dz", "S11_corr_z_dz50", "S11_HF_i_DCexcl_gt025"], "F10.2": ["W328c_mean_dz", "W328c_corr_z_dz50"], "F10.3": ["W328r_mean_dz", "W328r_corr_z_dz50"],
 "F10.4": ["S11_identity_corr_z_dz_from_2x2_cov_exact", "S11_corr_z_t_z_t1_50"],
 "F11.1": ["log2_CN_50", "log2_D_50", "difference_50", "ratio_50"], "F11.2": ["minbits_D", "fieldwise_bits_6x6_plus_3"],
 "F12.1": ["claims_numeric", "claims_numeric_verdict_counts"], "F12.2": ["claims_text"], "F12.3": ["claims_numeric"],
 "F13.1": ["minbits_D", "rank_function_min_max"], "F13.2": ["claims_numeric_verdict_counts"],
 "Q.1": ["crosscheck_n", "crosscheck_mismatches"], "Q.2": [], "Q.3": [], "Q.4": [],
 "F14.2": ["S11_distinct_z", "S11_repeated_z_values", "S11_steps"],
 "Q.5": [],   # investigation 2 quality control: verified by inv2/check2.py
 "Q.6": [],   # investigation 2 review quality control: verified by inv2/review/check_review.py
}
TEXT_ONLY = {"F5.2": "(F5.2)", "F7.5": "מחזור אחד", "Q.2": None, "Q.3": None, "Q.4": None, "Q.5": None, "Q.6": None}   # prose anchors / process items
rows = [l for l in chk.split("\n") if re.match(r"^\| (?:F\d+|Q)\.\d+ \|", l)]
def status(l):
    cells = [x.strip() for x in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
    return next((s for s in ["✔", "⇄", "◐", "✗", "⊘", "?"] if s in cells), None)
open_items = [l.split("|")[1].strip() for l in rows if status(l) in ("✗", "◐", "?")]
ids = [l.split("|")[1].strip() for l in rows if status(l) not in ("✗", "◐", "?")]   # closed items must have evidence
marked_keys = set(m.split("|")[0] for m in re.findall(r"⟦([^⟧]+)⟧", md))
errs = []
for i in ids:
    if i not in COVER: errs.append(f"checklist item not mapped: {i}"); continue
    for k in COVER[i]:
        if k not in S: errs.append(f"{i}: key missing from sources: {k}")
        elif k not in marked_keys: errs.append(f"{i}: key not shown in report: {k}")
    if not COVER[i] and i in TEXT_ONLY and TEXT_ONLY[i] and TEXT_ONLY[i] not in md: errs.append(f"{i}: prose anchor missing: {TEXT_ONLY[i]}")
    if not COVER[i] and i not in TEXT_ONLY: errs.append(f"{i}: no evidence mapped")
for i in COVER:
    if i not in ids and i not in open_items: errs.append(f"mapped item not in checklist: {i}")
    if i in open_items: errs.append(f"item mapped but still marked open: {i}")
print(f"closed checklist items: {len(ids)} ; mapped: {sum(1 for i in ids if i in COVER)} ; open items (not yet required): {len(open_items)} ; coverage errors: {len(errs)}")
for e in errs: print("  ", e)
sys.exit(1 if errs else 0)
