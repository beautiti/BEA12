# אשכולות לא מונחים (HDBSCAN על BGE-M3)

## א. אשכולות מחקר: קבצי קוד ומסמכים בלבד

רעש (לא שויכו לאשכול): 440 מתוך 734 blobs של קוד ומסמכים. אשכול שכל התוכן שלו מחוץ ל-main הוא **תת-תחום שלא מוזג**.

| cluster | n_blobs | share_not_in_main | top_domain | top_dirs | only_in | top_terms |
|---|---|---|---|---|---|---|
| 19 | 25 | 1.0 | simplex_geometry | s11_alphabet/A8a_cloud_4558.py;s11_alphabet/A8b_cloud_31Delta6.py;s11_alphabet/ANSWERS_STANDARD.md | claude/festive-brown-05zgwx;claude/simplex-merge-identity-iilny6;claude/upbeat-brown-osjnq5 | קיים הבסיס נקודות מרחב הענן המערכת ספרות חושב s11_alphabet נצפה |
| 5 | 18 | 1.0 | path_homology_tda | simplx/structure_Ch;simplx/foundations;simplx/joint | nan | phase delta tuesday tue order points phi lattice joint len |
| 24 | 12 | 1.0 | verification_repro | R1/tests | claude/R1-blind | passed total name rep rejected enum_delta share לחשב נדחים state_counts_over_d |
| 20 | 10 | 1.0 | combinatorics | R1/tests | claude/R1-blind | min task env e_supp comb check fractions v-1 warnings pandas |
| 1 | 9 | 1.0 | dynamical_systems | simplx/code;s11_questions/s11_operator_tests.py;simplx/decisions | nan | regime set rank_q row system criterion regimes degree clock over |
| 11 | 8 | 1.0 | coding_ranking | R1/tests | claude/R1-blind | is_valid rho axis x_k w_k componentwise poset sum_k minimum meet |
| 23 | 8 | 1.0 | number_theory | R1/tests | claude/R1-blind | array_split idx halves thirds based index rows sum_mean z_std z_mean |
| 4 | 7 | 1.0 | time_clocks | simplx/code;simplx/decisions;simplx/s00_data.py | claude/dazzling-edison-5c0ijv;claude/upbeat-davinci-lmgylr;simplx | out tue sat weekday rows s11 date gap int other |
| 28 | 7 | 1.0 | time_clocks | R1/tests | claude/R1-blind | math task n_viable check fractions warnings pandas numpy itertools openpyxl |
| 2 | 6 | 1.0 | data_encoding | system_identity/package | claude/upbeat-brown-osjnq5 | date seg raw to_datetime rows abc duplicated pdate system_identity sum |
| 13 | 6 | 1.0 | group_symmetry | R1/tests | claude/R1-blind | mu_x mu_k int64 fliplr eye asarray dtype array_equal xdm bool |
| 16 | 6 | 1.0 | linear_algebra | R1/tests | claude/R1-blind | m_inc hstack zeros m_full arange int64 x_coord linalg dx7 onehot |
| 26 | 6 | 1.0 | coding_ranking | R1/tests | claude/R1-blind | rank ctx formula task check fractions warnings pandas numpy itertools |
| 25 | 5 | 1.0 | measure_spaces | R1/tests | claude/R1-blind | לחשב std task ddof check fractions warnings pandas numpy itertools |
| 27 | 5 | 1.0 | partitions_q | R1/tests | claude/R1-blind | mean task bool check fractions ctx המרווחים warnings pandas non-increasing |
| 21 | 33 | 0.97 | sensitivity_jackknife | research_mapping/reports;analysis_scripts/DOMAINS.md;branch_mapping_report/00_INDEX.md | nan | קבצים main תחומים קוד ענף ב-main חקירה claude analysis_scripts קבצי |
| 14 | 20 | 0.85 | verification_repro | R1/run_all.sh;analysis_scripts/blind_audit;examiner_recomputation/inv2 | nan | python3 tests echo data exit run_all sha256 zip xlsx sha256sum |
| 10 | 7 | 0.714 | epistemology | agent2_examiner_package/final_pipeline;examiner_recomputation/REPORT_corrected_research.md;examiner_recomputation/results | nan | אמפירי ספירה מלאה הוכחה core טענה התאריך הגדרה מחרוזות s11 |
| 17 | 8 | 0.625 | audit_meta | R1/AGENT_INSTRUCTIONS.md;R1_COMPARISON.md;R2/T1_definitions | nan | הסוכן צודק העבודה מזהה חלק כללית טענה גוש לכל run_all |
| 0 | 6 | 0.333 | time_clocks | investigation6/t_aggregate.py;investigation7/run.py;investigation7/s8.py | nan | time tried item recs stage log2 enumerative get counts rng |
| 12 | 6 | 0.333 | protocol_spec | investigation3/i3_check.py;investigation6/t_check.py;investigation7/check.py | nan | path errs ln2 report marked tok sub list kind findall |
| 15 | 7 | 0.286 | audit_meta | examiner_recomputation/inv2;examiner_recomputation/scripts;agent2_examiner_package/earlier_runs | nan | key path mark sep else show isinstance s11_failing_rows core argv |
| 22 | 9 | 0.222 | dynamical_systems | research_mapping/topology;discrete_combinatorial_system/CONVERSIONS.md;discrete_combinatorial_system/DOMAINS_MAP.md | nan | thm-d מערכת סופית קומבינטורית דיסקרטית מחייבת framework מסגרת מסדר ודטרמיניסטית |
| 9 | 6 | 0.167 | literature | analysis_scripts/REGISTRY_LOG.md;analysis_scripts/FAIL.md;analysis_scripts/PASS.md | nan | מנה full_4558 קלט מודבק במנה טקסט expected_logs הקבצים הכי math_axioms |
| 7 | 9 | 0.111 | coding_ranking | analysis_scripts/generator;analysis_scripts/full_4558;analysis_scripts/stage2 | nan | rank n_a abc unranking ranking משטר rem six vec generator |
| 3 | 21 | 0.0 | partitions_q | analysis_scripts/blind_audit;agent2_examiner_package/earlier_runs | nan | sum int max mean min dtype int64 len std pass |
| 18 | 9 | 0.0 | protocol_spec | investigation3/results;examiner_recomputation/inv3_time;examiner_review/PROTOCOL_CHECKLIST.md | nan | הזמן מספר כלל שלב s11_stage01 מידע הייחוס ימים יום נבדק |
| 6 | 8 | 0.0 | contingency_tables | discrete_combinatorial_system/sources | nan | span class append tbl div המבנה dir ltr head join |
| 8 | 7 | 0.0 | dynamical_systems | analysis_scripts/full_4558 | nan | delta המעבר הצעד z_t התצפיות המערכת מקדם text הצעדים במערכת |


## ב. אשכולות על כל הקבצים (כולל פלטים)

רעש: 833 מתוך 1637.

| cluster | n_blobs | share_not_in_main | top_domain | domain_purity | top_dirs | top_terms |
|---|---|---|---|---|---|---|
| 14 | 19 | 1.0 | partitions_q | 0.632 | R1/outputs | viol observed abc s11 empirical max run min filter envelope |
| 34 | 19 | 1.0 | simplex_geometry | 0.368 | s11_alphabet/ANSWERS_STANDARD.md;s11_alphabet/ANSWER_36D7_STANDARD.md;s11_alphabet/ANSWER_SIMPLEX_STANDARD.md | מרחב הבסיס קיים המערכת חושב נקודות הענן ספרות הזהות הופרך |
| 45 | 12 | 1.0 | verification_repro | 0.75 | R1/tests | passed total name rep enum_delta rejected share state_counts_over_d לחשב אחוז |
| 43 | 8 | 1.0 | number_theory | 0.375 | R1/tests | array_split idx halves thirds based index split_metrics sum_mean z_std z_mean |
| 42 | 9 | 1.0 | partitions_q | 0.444 | R1/outputs | slack rows entries sums ddof z_mean sum_mean z_std per-row based |
| 41 | 14 | 1.0 | coding_ranking | 0.357 | R1/tests;R1/outputs | rho x_k is_valid w_k minimum axis constraints poset scalar componentwise |
| 40 | 9 | 1.0 | coding_ranking | 0.333 | R1/outputs | m_inc x_coord m_full row-incidence onehot abc values לחשב task gram |
| 46 | 82 | 1.0 | time_clocks | 0.244 | R1/tests;R1/outputs | math fractions pandas task numpy warnings itertools check tests openpyxl |
| 26 | 12 | 1.0 | path_homology_tda | 0.833 | research_mapping/topology | topology diagrams png research_mapping s9_rips s6_rips s7_rips s8_rips s5_rips s4_rips |
| 30 | 14 | 1.0 | audit_meta | 0.643 | research_mapping/data;branch_mapping_report/02_brave-brown_CHECK_LEDGER.csv | header research_mapping data domain cluster void role branch blob macro |
| 27 | 10 | 1.0 | audit_meta | 0.4 | research_mapping/viz;research_mapping/data | viz html research_mapping treemap_branches_dirs sunburst_domains_levels treemap_non_main_content npz heatmap_macro_all embeddings_bge_m3 heatmap_main |
| 21 | 10 | 1.0 | order_lattice | 0.2 | simplx/decisions;simplx/structure;simplx/structure2 | cset set structure order regimes c-1 criterion states regime boundary |
| 18 | 18 | 1.0 | convex_affine | 0.278 | research_mapping/verification;s11_alphabet/A8a_cloud_4558.py;s11_alphabet/A8a_cloud_4558_output.txt | points phi range cloud sum qwerty merged delta_6 values sorted |
| 17 | 8 | 1.0 | dynamical_systems | 0.875 | simplx/outputs;simplx/code;simplx/deg23 | f_2 f_5 f_11 f_3 f_1000000007 f_7 excess rank_q degree rank |
| 15 | 10 | 1.0 | time_clocks | 0.6 | system_identity/package;agent2_examiner_package/earlier_runs;system_identity/identity_log.txt | default workbook style apply base contains t-1 openpyxl law singletons |
| 44 | 17 | 1.0 | compression_mdl | 0.471 | R1/outputs | z_t dz_t window definition ids chronological corr row order task |
| 32 | 35 | 1.0 | simplex_geometry | 0.429 | simplx/coords;simplx/foundations;simplx/joint | delta vertices simplex lattice points affine dimension joint out mod |
| 33 | 21 | 1.0 | epistemology | 0.238 | simplx/outputs;simplx/code;simplx/coords | tue sat phase week tuesday weekday days composition nominal anchored |
| 38 | 33 | 0.97 | sensitivity_jackknife | 0.485 | research_mapping/reports;analysis_scripts/DOMAINS.md;branch_mapping_report/00_INDEX.md | קבצים תחומים main קוד ענף ב-main חקירה claude analysis_scripts מחקר |
| 35 | 22 | 0.818 | verification_repro | 0.545 | simplx/structure_Ch;R1/run_all.sh;analysis_scripts/blind_audit | python3 tests echo run_all data exit sha256 sha256sum xlsx manifest |
| 25 | 22 | 0.318 | data_encoding | 0.318 | analysis_scripts/blind_audit;system_identity/package | sum int date int64 max tot seg min dtype segment |
| 37 | 8 | 0.25 | information_theory | 0.25 | investigation3/results;examiner_review/TIME_IN_DISCRETE_SYSTEMS.md;examiner_review/WORK_PROTOCOL_TIME.md | הזמן מספר כלל הייחוס זמן מידע נבדק המצב הסדר rules |
| 39 | 9 | 0.222 | dynamical_systems | 0.333 | research_mapping/topology;discrete_combinatorial_system/CONVERSIONS.md;discrete_combinatorial_system/DOMAINS_MAP.md | thm-d מערכת סופית קומבינטורית דיסקרטית מחייבת מסגרת framework המסלול מסדר |
| 36 | 16 | 0.188 | audit_meta | 0.312 | examiner_recomputation/inv2;examiner_recomputation/scripts;agent2_examiner_package/earlier_runs | path key show isinstance errs sub else sep mark get |
| 16 | 13 | 0.154 | audit_meta | 0.462 | investigation3/results;investigation6/results;investigation8_time_element/results | real user errors checked numbers marked investigation3 sys investigation6 check_output |
| 31 | 22 | 0.091 | data_encoding | 0.5 | analysis_scripts/full_4558;analysis_scripts/uploads;analysis_scripts/generator | header analysis_scripts full_4558 x-1 rows n_a dec_w dec_e dec_q r_squared |
| 5 | 18 | 0.0 | prediction_eval | 0.889 | investigation6/results | weekly_pattern_segments s2_rules_tried_by_class s2_projections s2_rules_tried_total s2_regime_boundaries s2_dataset is_upper_bound constant_classes baseline_bits_3dp base_2 |
| 0 | 55 | 0.0 | prediction_eval | 0.982 | investigation7/outputs | s11_subset150 tried_by_class residual_sizes kernel_lower_bounds c2_base2 c2_base3 c2_base4 c2_base5 c1_base10 c1_base2 |
| 1 | 9 | 0.0 | verification_repro | 0.444 | investigation7/outputs | s11_subset150 seconds unit spec_sha256 dataset item investigation7 rules_tried keys slot |
| 4 | 26 | 0.0 | automata_sysid | 0.808 | investigation7/outputs | s11_subset150 canonical_tables fullabc b34 b35 b36 b37 b12 b13 b24 |
| 3 | 12 | 0.0 | automata_sysid | 1.0 | investigation7/outputs | s11_subset150 canonical_tables fullabc b24 b28 b29 b27 b26 b25 b36 |
| 13 | 9 | 0.0 | dynamical_systems | 0.222 | discrete_combinatorial_system/sources | pass recomputed claim claimed cells_occupied cells_allowed chi_d pair survive statement |
| 12 | 38 | 0.0 | time_clocks | 0.737 | investigation6/results | validation dates investigation6 keys abc p_rotation_c4_q100_data p_toeplitz_c1_q010_data p_toeplitz_c1_q025_data p_mealy_q100_data p_poly_c1_q010_data |
| 11 | 18 | 0.0 | time_clocks | 0.389 | investigation3/results | investigation3 selftest3 date keys s11 abc selftest2 v4_weekday_number1 s_a2_pairs_gap50 s_b_johnson_gap7 |
| 10 | 12 | 0.0 | power_prereg | 0.333 | examiner_recomputation/inv2 | seq train_solutions examples train candidates mod bit train_and_test_solutions inv2 put |
| 8 | 11 | 0.0 | recurrence_ordinal | 1.0 | investigation6/results | forced_missing missing s4_1_ordinal_patterns s4_2_forbidden_words s45_dataset windows z_same_weekday_7_days z_event_clock rank_same_weekday_7_days rank_event_clock |
| 9 | 10 | 0.0 | recurrence_ordinal | 1.0 | investigation6/results | s4_1_ordinal_patterns s4_2_forbidden_words s45_dataset thu sat r3_circular_autonomous r3_circular_with_next_slot r2_circular_autonomous r1_linear_with_next_slot r1_linear_cell_dependent |
| 7 | 18 | 0.0 | group_symmetry | 0.5 | investigation6/results | month day_mod4 entries s67_dataset slot day_mod7 investigation6 s7_1_same_week s6_1_max_raw_gain s6_1_max_raw_gain_3dp |
| 6 | 14 | 0.0 | graph_theory | 0.571 | investigation6/results;investigation3/results | s3_space_regimes_used s3_dataset s3_1_pairs_total s3_1_by_difference s3_3_autonomous_laws s3_4_composition s3_2_by_projection s3_1_rules_tried s3_5_6_rules_tried s3_5_6_skew_and_hidden_state |
| 2 | 10 | 0.0 | verification_repro | 1.0 | investigation7/outputs | s11_subset150 canonical_tables fullabc b27 b28 b29 b30 b31 b24 b25 |
| 29 | 8 | 0.0 | series_descriptive | 1.0 | investigation3/results | positions xx_lag6 xx_lag9 xx_lag7 ss_lag7 pp_lag9 ss_lag9 xx_lag8 ss_lag8 pp_lag8 |
| 24 | 10 | 0.0 | null_models | 1.0 | investigation3/results | observed_6dp output_metric input_metric metric null_mean_6dp observed_exact d_l1x d_j record d_l1s |
| 28 | 8 | 0.0 | series_descriptive | 0.625 | investigation3/results | statistics pp_lag1 max_abs_z_3dp pass aa_lag1 omnibus_p_6dp omnibus_p_exact positions order2_output v2_statistics_rejected_maxt |
| 20 | 10 | 0.0 | contingency_tables | 0.3 | discrete_combinatorial_system/sources;discrete_combinatorial_system/verification | class span append div המבנה tbl ltr dir head tbody |
| 19 | 8 | 0.0 | data_encoding | 0.5 | agent2_examiner_package/earlier_runs | str obs remain date int mean sumg abc any n_a |
| 22 | 14 | 0.0 | recurrence_ordinal | 0.429 | investigation3/results | done permutations statistics families min_maxt_adjusted_p_6dp families_rejected_holm families_with_maxt_rejection a1_numbers_bands min_omnibus_p_6dp omnibus_p_exact |
| 23 | 14 | 0.0 | order_statistics | 1.0 | investigation3/results | over statistics h_h_dil_by_gap h_h_dil_bands h_h_tr_bands c1_rank_autocov_by_gap c1_rank_calendar d_s_calendar c5_front_min a2_coverage_pair |

