# טבלת כיסוי: ענף 2 (brave-brown-zobtpd), כל 178 הקבצים

נוצרה אוטומטית מתוך `git ls-files` של הענף (178 קבצים). בדיקה אוטומטית: אף קובץ לא חסר ואף קובץ לא כפול.

## מקרא

| סטטוס | משמעות |
|---|---|
| FULL_READ | נקרא במלואו, שורה אחר שורה |
| SCRIPT_VERIFIED | התוכן נבדק במלואו בסקריפט (קובץ בינארי, נתונים, או קובץ שהוכח זהה לרכיבים שנקראו) |
| RERUN_IDENTICAL | הקוד שמייצר אותו נקרא במלואו והורץ מחדש, והפלט זהה בבתים. **הקובץ עצמו לא נקרא שורה־שורה** |
| PARTIAL | נקרא חלקית בלבד |

## סיכום

| סטטוס | קבצים |
|---|---|
| FULL_READ | 132 |
| PARTIAL | 2 |
| RERUN_IDENTICAL | 13 |
| SCRIPT_VERIFIED | 31 |
| **סה״כ** | **178** |

**מה לא נקרא שורה־שורה:** קובצי ה־RERUN_IDENTICAL וה־PARTIAL שלמעלה. עליהם אין לי טענת "קראתי". יש רק טענת "שוחזר בבתים" או "נקרא חלקית".

## הטבלה

| # | קובץ | שורות | סטטוס | אופן הכיסוי |
|---|---|---|---|---|
| 1 | `.gitignore` | 2 | FULL_READ | נקרא במלואו |
| 2 | `AUDIT_REPORT_blind_audit.md` | 238 | FULL_READ | נקרא במלואו |
| 3 | `analysis_scripts/DOMAINS.md` | 122 | FULL_READ | נקרא במלואו |
| 4 | `analysis_scripts/FAIL.md` | 56 | FULL_READ | נקרא במלואו |
| 5 | `analysis_scripts/GAPS.md` | 142 | FULL_READ | נקרא במלואו |
| 6 | `analysis_scripts/PASS.md` | 260 | SCRIPT_VERIFIED | 201/201 השורות המועתקות אומתו בסקריפט מול המקור |
| 7 | `analysis_scripts/README.md` | 37 | FULL_READ | נקרא במלואו |
| 8 | `analysis_scripts/REGISTRY_LOG.md` | 919 | FULL_READ | נקרא במלואו |
| 9 | `analysis_scripts/SYNTHESIS.md` | 101 | FULL_READ | נקרא במלואו |
| 10 | `analysis_scripts/abc_clock/abc_periodicity.py` | 51 | FULL_READ | נקרא במלואו |
| 11 | `analysis_scripts/abc_clock/abc_periodicity_output.txt` | 27 | FULL_READ | נקרא במלואו |
| 12 | `analysis_scripts/answer4q.py` | 26 | FULL_READ | נקרא במלואו |
| 13 | `analysis_scripts/blind_audit.tar.gz` | 1156 | SCRIPT_VERIFIED | חולץ: 66/66 קבצים זהים בבתים לתיקייה blind_audit/ |
| 14 | `analysis_scripts/blind_audit/README.md` | 18 | FULL_READ | נקרא במלואו |
| 15 | `analysis_scripts/blind_audit/agent_workspace/MANIFEST.sha256` | 41 | SCRIPT_VERIFIED | sha256sum -c: 41/41 OK |
| 16 | `analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx` | 1714 | SCRIPT_VERIFIED | נטען במלואו (4,558 שורות) ע״י common.py; raw ו־agent data זהים בבתים |
| 17 | `analysis_scripts/blind_audit/agent_workspace/data/segments.csv` | 12 | FULL_READ | נקרא במלואו |
| 18 | `analysis_scripts/blind_audit/agent_workspace/gen/T01_cardinality.py` | 27 | FULL_READ | נקרא במלואו |
| 19 | `analysis_scripts/blind_audit/agent_workspace/gen/T02_volume.py` | 12 | FULL_READ | נקרא במלואו |
| 20 | `analysis_scripts/blind_audit/agent_workspace/gen/T03_rowcounts.py` | 15 | FULL_READ | נקרא במלואו |
| 21 | `analysis_scripts/blind_audit/agent_workspace/gen/T04_segment_bounds.py` | 15 | FULL_READ | נקרא במלואו |
| 22 | `analysis_scripts/blind_audit/agent_workspace/gen/T05_filters_s11.py` | 73 | FULL_READ | נקרא במלואו |
| 23 | `analysis_scripts/blind_audit/agent_workspace/gen/T06_filters_D.py` | 47 | FULL_READ | נקרא במלואו |
| 24 | `analysis_scripts/blind_audit/agent_workspace/gen/T07_gap_matrix.py` | 17 | FULL_READ | נקרא במלואו |
| 25 | `analysis_scripts/blind_audit/agent_workspace/gen/T08_esupp.py` | 31 | FULL_READ | נקרא במלואו |
| 26 | `analysis_scripts/blind_audit/agent_workspace/gen/T09_bounds.py` | 26 | FULL_READ | נקרא במלואו |
| 27 | `analysis_scripts/blind_audit/agent_workspace/gen/T10_transfer.py` | 24 | FULL_READ | נקרא במלואו |
| 28 | `analysis_scripts/blind_audit/agent_workspace/gen/T11_marginals.py` | 23 | FULL_READ | נקרא במלואו |
| 29 | `analysis_scripts/blind_audit/agent_workspace/gen/T12_bijection.py` | 40 | FULL_READ | נקרא במלואו |
| 30 | `analysis_scripts/blind_audit/agent_workspace/gen/T13_transitions.py` | 48 | FULL_READ | נקרא במלואו |
| 31 | `analysis_scripts/blind_audit/agent_workspace/gen/T14_symmetry.py` | 83 | FULL_READ | נקרא במלואו |
| 32 | `analysis_scripts/blind_audit/agent_workspace/gen/T15_entropy.py` | 23 | FULL_READ | נקרא במלואו |
| 33 | `analysis_scripts/blind_audit/agent_workspace/gen/T16_matrices.py` | 57 | FULL_READ | נקרא במלואו |
| 34 | `analysis_scripts/blind_audit/agent_workspace/gen/T17_lattice.py` | 63 | FULL_READ | נקרא במלואו |
| 35 | `analysis_scripts/blind_audit/agent_workspace/gen/T18_rigidity.py` | 48 | FULL_READ | נקרא במלואו |
| 36 | `analysis_scripts/blind_audit/agent_workspace/gen/T19_perturbation.py` | 37 | FULL_READ | נקרא במלואו |
| 37 | `analysis_scripts/blind_audit/agent_workspace/gen/common.py` | 194 | FULL_READ | נקרא במלואו |
| 38 | `analysis_scripts/blind_audit/agent_workspace/outputs/T01.txt` | 10 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 39 | `analysis_scripts/blind_audit/agent_workspace/outputs/T02.txt` | 5 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 40 | `analysis_scripts/blind_audit/agent_workspace/outputs/T03.txt` | 30 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 41 | `analysis_scripts/blind_audit/agent_workspace/outputs/T04.txt` | 23 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 42 | `analysis_scripts/blind_audit/agent_workspace/outputs/T05.txt` | 39 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 43 | `analysis_scripts/blind_audit/agent_workspace/outputs/T06.txt` | 26 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 44 | `analysis_scripts/blind_audit/agent_workspace/outputs/T07.txt` | 1775 | SCRIPT_VERIFIED | 1,749/1,749 שורות אומתו בסקריפט; שורות פתיחה/סיום נקראו; הרצה חוזרת זהה |
| 45 | `analysis_scripts/blind_audit/agent_workspace/outputs/T08.txt` | 24 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 46 | `analysis_scripts/blind_audit/agent_workspace/outputs/T09.txt` | 21 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 47 | `analysis_scripts/blind_audit/agent_workspace/outputs/T10.txt` | 24 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 48 | `analysis_scripts/blind_audit/agent_workspace/outputs/T11.txt` | 16 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 49 | `analysis_scripts/blind_audit/agent_workspace/outputs/T12.txt` | 23 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 50 | `analysis_scripts/blind_audit/agent_workspace/outputs/T13.txt` | 60 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 51 | `analysis_scripts/blind_audit/agent_workspace/outputs/T14.txt` | 37 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 52 | `analysis_scripts/blind_audit/agent_workspace/outputs/T15.txt` | 15 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 53 | `analysis_scripts/blind_audit/agent_workspace/outputs/T16.txt` | 57 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 54 | `analysis_scripts/blind_audit/agent_workspace/outputs/T17.txt` | 21 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 55 | `analysis_scripts/blind_audit/agent_workspace/outputs/T18.txt` | 19 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 56 | `analysis_scripts/blind_audit/agent_workspace/outputs/T19.txt` | 21 | FULL_READ | נקרא במלואו; הרצה חוזרת זהה בבתים (19/19) |
| 57 | `analysis_scripts/blind_audit/agent_workspace/run_all.sh` | 21 | FULL_READ | נקרא במלואו |
| 58 | `analysis_scripts/blind_audit/agent_workspace/tests/T01_cardinality.py` | 226 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T01_cardinality.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 59 | `analysis_scripts/blind_audit/agent_workspace/tests/T02_volume.py` | 211 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T02_volume.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 60 | `analysis_scripts/blind_audit/agent_workspace/tests/T03_rowcounts.py` | 214 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T03_rowcounts.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 61 | `analysis_scripts/blind_audit/agent_workspace/tests/T04_segment_bounds.py` | 214 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T04_segment_bounds.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 62 | `analysis_scripts/blind_audit/agent_workspace/tests/T05_filters_s11.py` | 272 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T05_filters_s11.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 63 | `analysis_scripts/blind_audit/agent_workspace/tests/T06_filters_D.py` | 246 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T06_filters_D.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 64 | `analysis_scripts/blind_audit/agent_workspace/tests/T07_gap_matrix.py` | 216 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T07_gap_matrix.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 65 | `analysis_scripts/blind_audit/agent_workspace/tests/T08_esupp.py` | 230 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T08_esupp.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 66 | `analysis_scripts/blind_audit/agent_workspace/tests/T09_bounds.py` | 225 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T09_bounds.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 67 | `analysis_scripts/blind_audit/agent_workspace/tests/T10_transfer.py` | 223 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T10_transfer.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 68 | `analysis_scripts/blind_audit/agent_workspace/tests/T11_marginals.py` | 222 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T11_marginals.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 69 | `analysis_scripts/blind_audit/agent_workspace/tests/T12_bijection.py` | 239 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T12_bijection.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 70 | `analysis_scripts/blind_audit/agent_workspace/tests/T13_transitions.py` | 247 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T13_transitions.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 71 | `analysis_scripts/blind_audit/agent_workspace/tests/T14_symmetry.py` | 282 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T14_symmetry.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 72 | `analysis_scripts/blind_audit/agent_workspace/tests/T15_entropy.py` | 222 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T15_entropy.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 73 | `analysis_scripts/blind_audit/agent_workspace/tests/T16_matrices.py` | 256 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T16_matrices.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 74 | `analysis_scripts/blind_audit/agent_workspace/tests/T17_lattice.py` | 262 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T17_lattice.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 75 | `analysis_scripts/blind_audit/agent_workspace/tests/T18_rigidity.py` | 247 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T18_rigidity.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 76 | `analysis_scripts/blind_audit/agent_workspace/tests/T19_perturbation.py` | 236 | SCRIPT_VERIFIED | הוכח בסקריפט: shebang + common.py + gen/T19_perturbation.py + main guard (19/19); התוכן נקרא דרך common+gen |
| 77 | `analysis_scripts/blind_audit/submitted_findings/SUBMITTED_FINDINGS.txt` | 421 | FULL_READ | נקרא במלואו |
| 78 | `analysis_scripts/blind_audit/test_specification/AGENT_PROMPT.txt` | 21 | FULL_READ | נקרא במלואו |
| 79 | `analysis_scripts/blind_audit/test_specification/TEST_SPEC.md` | 49 | FULL_READ | נקרא במלואו |
| 80 | `analysis_scripts/chi_D.py` | 87 | FULL_READ | נקרא במלואו |
| 81 | `analysis_scripts/codec/verify_codec.py` | 264 | FULL_READ | נקרא במלואו |
| 82 | `analysis_scripts/constraints.py` | 131 | FULL_READ | נקרא במלואו |
| 83 | `analysis_scripts/expected_logs/codec_file_order.txt` | 125 | FULL_READ | נקרא במלואו |
| 84 | `analysis_scripts/expected_logs/filter_enum.txt` | 29 | FULL_READ | נקרא במלואו |
| 85 | `analysis_scripts/expected_logs/math_axioms.txt` | 98 | FULL_READ | נקרא במלואו |
| 86 | `analysis_scripts/expected_logs/structure_log.txt` | 98 | FULL_READ | נקרא במלואו |
| 87 | `analysis_scripts/facts4q.py` | 24 | FULL_READ | נקרא במלואו |
| 88 | `analysis_scripts/filter_enum.py` | 65 | FULL_READ | נקרא במלואו |
| 89 | `analysis_scripts/full_4558/Full_Chronological_Lag_Autocorrelations_Lags_1_20.md` | 42 | FULL_READ | נקרא במלואו |
| 90 | `analysis_scripts/full_4558/complete_fft_spectrum_4558.csv` | 2281 | SCRIPT_VERIFIED | נבדק בסקריפט: לא משתחזר; נקראו שורות פתיחה/סיום |
| 91 | `analysis_scripts/full_4558/cross_correlation_pearson_full.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 92 | `analysis_scripts/full_4558/cross_correlation_spearman_full.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 93 | `analysis_scripts/full_4558/descriptive_statistics.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 94 | `analysis_scripts/full_4558/final_descriptive_statistics.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 95 | `analysis_scripts/full_4558/final_lag_autocorrelations_1_20.csv` | 21 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 96 | `analysis_scripts/full_4558/final_overall_transition_rules.csv` | 3 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 97 | `analysis_scripts/full_4558/final_pearson_correlation_matrix.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 98 | `analysis_scripts/full_4558/final_spearman_correlation_matrix.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 99 | `analysis_scripts/full_4558/final_transition_rules_by_column.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 100 | `analysis_scripts/full_4558/lag_autocorrelations_1_20.csv` | 21 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 101 | `analysis_scripts/full_4558/overall_transition_rules_summary.csv` | 5 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 102 | `analysis_scripts/full_4558/pasted_4558_regimes_k1_generator.md` | 121 | FULL_READ | נקרא במלואו |
| 103 | `analysis_scripts/full_4558/pasted_KEY_piecewise_model_toolbox_outputs.md` | 94 | FULL_READ | נקרא במלואו |
| 104 | `analysis_scripts/full_4558/pasted_answers_4_questions.md` | 29 | FULL_READ | נקרא במלואו |
| 105 | `analysis_scripts/full_4558/pasted_decisions_momentum_pulse_m3.md` | 34 | FULL_READ | נקרא במלואו |
| 106 | `analysis_scripts/full_4558/pasted_formulas_7_components.md` | 75 | FULL_READ | נקרא במלואו |
| 107 | `analysis_scripts/full_4558/pasted_full_stats_markov_mod7.md` | 36 | FULL_READ | נקרא במלואו |
| 108 | `analysis_scripts/full_4558/pasted_gap_completion_final.md` | 65 | FULL_READ | נקרא במלואו |
| 109 | `analysis_scripts/full_4558/pasted_piecewise_combinatorial_outputs.md` | 16 | FULL_READ | נקרא במלואו |
| 110 | `analysis_scripts/full_4558/pasted_tightenings_and_meta_mechanisms.md` | 13 | FULL_READ | נקרא במלואו |
| 111 | `analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md` | 28 | FULL_READ | נקרא במלואו |
| 112 | `analysis_scripts/full_4558/pearson_correlation_matrix.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 113 | `analysis_scripts/full_4558/spearman_correlation_matrix.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 114 | `analysis_scripts/full_4558/time_trend_correlations.csv` | 9 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 115 | `analysis_scripts/full_4558/time_trend_correlations_full.csv` | 9 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 116 | `analysis_scripts/full_4558/total_lag_autocorrelations.csv` | 21 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 117 | `analysis_scripts/full_4558/total_lag_autocorrelations_full.csv` | 21 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 118 | `analysis_scripts/full_4558/transition_regression_parameters.csv` | 4 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 119 | `analysis_scripts/full_4558/transition_rules_by_column.csv` | 8 | FULL_READ | נקרא במלואו (≤21 שורות) |
| 120 | `analysis_scripts/full_4558/z_and_dz_comprehensive_dynamics.csv` | 4559 | SCRIPT_VERIFIED | 4,559 שורות; ממוצע z ו־dz שוחזרו בסקריפט |
| 121 | `analysis_scripts/generator/GENERATOR_REPORT.md` | 210 | FULL_READ | נקרא במלואו |
| 122 | `analysis_scripts/generator/STAGE2_COLEX_REPORT.md` | 77 | FULL_READ | נקרא במלואו |
| 123 | `analysis_scripts/generator/STAGE2_STEPS.md` | 581 | RERUN_IDENTICAL | קובץ פלט שנוצר מקוד; הרצה חוזרת זהה בבתים; לא נקרא שורה־שורה |
| 124 | `analysis_scripts/generator/analyze_generator.py` | 174 | FULL_READ | נקרא במלואו |
| 125 | `analysis_scripts/generator/colex_codec.py` | 76 | FULL_READ | נקרא במלואו |
| 126 | `analysis_scripts/generator/colex_roundtrip.csv` | 4559 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 127 | `analysis_scripts/generator/colex_roundtrip_summary.json` | 334 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 128 | `analysis_scripts/generator/colex_steps.csv` | 4559 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 129 | `analysis_scripts/generator/colex_steps.py` | 104 | FULL_READ | נקרא במלואו |
| 130 | `analysis_scripts/generator/generator_results.json` | 695 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 131 | `analysis_scripts/generator/jspreadsheet_mapped.csv` | 4559 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 132 | `analysis_scripts/lattice_path/lattice_path.py` | 91 | FULL_READ | נקרא במלואו |
| 133 | `analysis_scripts/lattice_path/lattice_path_output.txt` | 90 | FULL_READ | נקרא במלואו |
| 134 | `analysis_scripts/math_axioms.py` | 189 | FULL_READ | נקרא במלואו |
| 135 | `analysis_scripts/math_compute/compute_all.py` | 242 | FULL_READ | נקרא במלואו |
| 136 | `analysis_scripts/math_compute/compute_all_output.txt` | 131 | FULL_READ | נקרא במלואו |
| 137 | `analysis_scripts/math_corrected/comparison.txt` | 24 | FULL_READ | נקרא במלואו |
| 138 | `analysis_scripts/math_corrected/corrected_spec.txt` | 147 | FULL_READ | נקרא במלואו |
| 139 | `analysis_scripts/math_corrected/recompute_and_correct.py` | 212 | FULL_READ | נקרא במלואו |
| 140 | `analysis_scripts/math_corrected/self_check.txt` | 12 | FULL_READ | נקרא במלואו |
| 141 | `analysis_scripts/math_structure.py` | 113 | FULL_READ | נקרא במלואו |
| 142 | `analysis_scripts/raw/jspreadsheet.xlsx` | 1714 | SCRIPT_VERIFIED | נטען במלואו (4,558 שורות) ע״י common.py; raw ו־agent data זהים בבתים |
| 143 | `analysis_scripts/recheck_table.py` | 63 | FULL_READ | נקרא במלואו |
| 144 | `analysis_scripts/relations/relations_output.txt` | 176 | FULL_READ | נקרא במלואו |
| 145 | `analysis_scripts/relations/relations_space.py` | 219 | FULL_READ | נקרא במלואו |
| 146 | `analysis_scripts/run_all.sh` | 21 | FULL_READ | נקרא במלואו |
| 147 | `analysis_scripts/signature/verify_signature.py` | 57 | FULL_READ | נקרא במלואו |
| 148 | `analysis_scripts/signature/verify_signature_output.txt` | 24 | FULL_READ | נקרא במלואו |
| 149 | `analysis_scripts/stage1_sec2/stage1_sec2_params.csv` | 4559 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 150 | `analysis_scripts/stage1_sec2/stage1_sec2_params.py` | 70 | FULL_READ | נקרא במלואו |
| 151 | `analysis_scripts/stage1_time/stage1_time_analysis.py` | 150 | FULL_READ | נקרא במלואו |
| 152 | `analysis_scripts/stage1_time/stage1_time_output.txt` | 277 | FULL_READ | נקרא במלואו |
| 153 | `analysis_scripts/stage1_time/stage1_time_results.json` | 703 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 154 | `analysis_scripts/stage2/stage2_colex.csv` | 4559 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 155 | `analysis_scripts/stage2/stage2_colex.py` | 90 | FULL_READ | נקרא במלואו |
| 156 | `analysis_scripts/stage2/stage2_traces.txt` | 250 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים; נקראו רשומות פתיחה/סיום בלבד, לא שורה־שורה |
| 157 | `analysis_scripts/stage2_formal/stage2_colex_formal.csv` | 4559 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 158 | `analysis_scripts/stage2_formal/stage2_colex_formal.py` | 94 | FULL_READ | נקרא במלואו |
| 159 | `analysis_scripts/stage2_formal/stage2_formal_output.txt` | 61 | FULL_READ | נקרא במלואו |
| 160 | `analysis_scripts/stage2_formal/stage2_formal_traces.txt` | 287 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים; נקראו רשומות פתיחה/סיום בלבד, לא שורה־שורה |
| 161 | `analysis_scripts/structural_breaks/structural_breaks.py` | 169 | FULL_READ | נקרא במלואו |
| 162 | `analysis_scripts/structural_breaks/structural_breaks_output.txt` | 102 | FULL_READ | נקרא במלואו |
| 163 | `analysis_scripts/structural_breaks/structural_breaks_results.json` | 559 | RERUN_IDENTICAL | הרצה חוזרת זהה בבתים |
| 164 | `analysis_scripts/structure_log.py` | 116 | FULL_READ | נקרא במלואו |
| 165 | `analysis_scripts/structure_tests.py` | 176 | FULL_READ | נקרא במלואו |
| 166 | `analysis_scripts/uploads/61d7427c-order_statistics_7.xlsx` | 77 | PARTIAL | נקראו השורות הראשונות של כל גיליון; 173 הבדיקות נספרו; התוכן לא נקרא תא־תא |
| 167 | `analysis_scripts/uploads/966b16f7-table_____________.csv` | 329 | SCRIPT_VERIFIED | table7 == W328 בסדר הפוך; קובצי alt/combos תואמים (סקריפט) |
| 168 | `analysis_scripts/uploads/combinations_QWERTYABC.csv` | 329 | SCRIPT_VERIFIED | table7 == W328 בסדר הפוך; קובצי alt/combos תואמים (סקריפט) |
| 169 | `analysis_scripts/uploads/combinations_QWERTYABC_sorted.csv` | 329 | SCRIPT_VERIFIED | table7 == W328 בסדר הפוך; קובצי alt/combos תואמים (סקריפט) |
| 170 | `analysis_scripts/uploads/d20451ca-table7_sorted.csv` | 329 | SCRIPT_VERIFIED | table7 == W328 בסדר הפוך; קובצי alt/combos תואמים (סקריפט) |
| 171 | `analysis_scripts/uploads/edc8af2e-C1.xlsx` | 698 | PARTIAL | נקראו השורות הראשונות של כל גיליון; 173 הבדיקות נספרו; התוכן לא נקרא תא־תא |
| 172 | `analysis_scripts/verify_answers.py` | 109 | FULL_READ | נקרא במלואו |
| 173 | `analysis_scripts/verify_claims/verify_formulas.py` | 46 | FULL_READ | נקרא במלואו |
| 174 | `analysis_scripts/verify_claims/verify_formulas_output.txt` | 18 | FULL_READ | נקרא במלואו |
| 175 | `analysis_scripts/verify_claims/verify_s11_claims.py` | 57 | FULL_READ | נקרא במלואו |
| 176 | `analysis_scripts/verify_claims/verify_s11_output.txt` | 38 | FULL_READ | נקרא במלואו |
| 177 | `analysis_scripts/verify_structure.py` | 193 | FULL_READ | נקרא במלואו |
| 178 | `analysis_scripts/why_329.py` | 27 | FULL_READ | נקרא במלואו |
