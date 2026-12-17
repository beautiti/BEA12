# s03: compare s01 (results.json) with s02 (independent.json) on every shared quantity. Usage: python3 -I s03_compare.py <s01_json> <s02_json>
import sys, json
a = json.load(open(sys.argv[1], encoding="utf-8"))["results"]; b = json.load(open(sys.argv[2]))
d21 = a["D2.1"]["value"]; S = a["S4.1"]["value"]; mk = a["S4.4"]["value"]["I"]["block"]["profile"]
pairs = [
 ("n_records", a["D1.1"]["value"]["records"], b["n_records"]),
 ("leading_zero_cells", a["D1.3"]["value"]["cells_with_explicit_leading_zero"], b["leading_zero_cells"]),
 ("dates strictly monotone", a["D1.1"]["value"]["adjacent_pairs_not_strictly_decreasing"] == 0, b["dates_strictly_decreasing_down_sheet"]),
 ("ids unique", a["D1.2"]["value"]["ids_injective"], b["ids_unique"]),
 ("rows not strictly increasing", [r for r, _ in a["D2.3"]["value"]["rows_not_strictly_increasing(row,six)"]], b["rows_not_strictly_increasing"]),
 ("whole-file duplicate six-sets", a["D2.3"]["value"]["duplicates"], b["whole_file_duplicate_six_sets"]),
 ("block n", d21["n=|T|"], b["block_n"]),
 ("block first row", a["REGIME_OPTIONS"]["S(37,7)"]["first_row"], b["block_first_sheet_row"]),
 ("block distinct six-sets", d21["|Im(O)| six-sets"], b["block_distinct_six_sets"]),
 ("block transitions", d21["transitions (b=1 block)"], b["block_transitions"]),
 ("per-position min", d21["per_position_min_obs"], b["block_per_position_min"]),
 ("per-position max", d21["per_position_max_obs"], b["block_per_position_max"]),
 ("values seen", d21["value_support |Im(values)|"], b["block_values_seen"]),
 ("I in six", d21["I_in_six_count"], b["block_I_in_six"]),
 ("|Omega|", a["D1.5"]["value"]["|Omega_def|"], b["omega_count_bruteforce"]),
 ("slack count", a["D1.6"]["value"]["|Omega_s| (DP count, 7 parts summing to L=M-6)"], b["slack_compositions_31_into_7"]),
 ("face histogram", {int(k): v for k, v in S["observed face dimension histogram (#positive slacks - 1 -> count)"].items()}, {int(k): v for k, v in b["block_face_dim_hist"].items()}),
 ("overlap histogram", {int(k): v for k, v in a["S4.8"]["value"]["overlap_hist"].items()}, {int(k): v for k, v in b["block_overlap_hist"].items()}),
 ("markov I m=1..6", {int(m): [v["classes"], v["contradictory"]] for m, v in mk.items() if int(m) >= 1}, {int(k): v for k, v in b["block_markov_I_classes_contradictory"].items()}),
 ("I graph", [a["S4.5"]["value"]["I"]["|V|"], a["S4.5"]["value"]["I"]["|E| observed arcs"], a["S4.5"]["value"]["I"]["#SCC"]], [b["block_I_graph"]["V"], b["block_I_graph"]["E"], b["block_I_graph"]["SCC"]]),
 ("AGL stabilizer", a["S4.2"]["value"]["AGL(1,37)"]["|Stab(Im O)|"], b["block_AGL_stabilizer"]),
 ("lex/colex discordant", a["S4.7"]["value"]["discordant"], b["block_lex_colex_discordant_pairs"]),
 ("I words len3 absent", a["S4.9"]["value"]["3"]["absent"], b["regime_option_I_words_len3_absent"]),
]
bad = 0
for name, x, y in pairs:
    ok = x == y; bad += not ok
    print(("AGREE   " if ok else "DISAGREE"), name, "| s01 =", x, "| s02 =", y)
print("quantities compared", len(pairs), "disagreements", bad)
