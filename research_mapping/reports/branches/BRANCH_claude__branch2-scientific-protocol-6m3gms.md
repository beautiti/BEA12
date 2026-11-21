# מיפוי ענף: `claude/branch2-scientific-protocol-6m3gms`

- **מצב מול main:** לא מוזג ל-main
- **קומיט אחרון:** 2026-11-18T21:40:11+00:00 — Protocol rewritten on D = simplex x [7] x {Tue,Sat}; f: D->D with observations as points on its graph; per-regime facts script and output
- **קומיטים:** 120 סה"כ · 22 לפני main · 0 מאחורי main
- **נקודת התפצלות:** 2026-11-15T21:06:44+02:00 (merge-base `e1c38e0b6e`)
- **קבצים:** 805 · **שורות טקסט:** 316,106 · **blobs שאינם ב-main:** 44

## 1. מבנה תיקיות (רמה עליונה)

| top_dir | files | lines | not_in_main | coverage |
|---|---|---|---|---|
| investigation6 | 144 | 81838 | 0 | 62.0 |
| investigation7 | 152 | 69145 | 0 | 64.0 |
| analysis_scripts | 176 | 54801 | 0 | 58.0 |
| investigation3 | 121 | 42332 | 0 | 67.0 |
| examiner_recomputation | 71 | 30787 | 0 | 70.0 |
| discrete_combinatorial_system | 80 | 12623 | 0 | 65.0 |
| spec_v2 | 9 | 7621 | 9 | 44.0 |
| branch2_direction_report | 11 | 5139 | 11 | 39.0 |
| R1 | 3 | 4854 | 0 | 0.0 |
| branch2_protocol_review | 4 | 2993 | 4 | 50.0 |
| s11_corrected | 5 | 1133 | 5 | 40.0 |
| s11_questions | 10 | 1015 | 10 | 60.0 |
| examiner_review | 7 | 1007 | 0 | 33.0 |
| (root) | 11 | 713 | 4 | 67.0 |
| spec_v3 | 1 | 105 | 1 | 0.0 |


## 2. cloc לפי שפה

| language | files | code | comment | blank |
|---|---|---|---|---|
| JSON | 332 | 209318 | 0 | 8 |
| CSV | 27 | 44218 | 0 | 0 |
| Python | 158 | 18514 | 1402 | 1058 |
| Markdown | 70 | 11334 | 13 | 2430 |
| Text | 135 | 8218 | 0 | 289 |
| Bourne Shell | 7 | 129 | 22 | 0 |


## 3. תפקידי קבצים

| role | files |
|---|---|
| output-data | 400 |
| code-core | 157 |
| output-log | 103 |
| theory-spec | 38 |
| code-test | 34 |
| report | 23 |
| input-data | 19 |
| archive | 8 |
| note-draft | 7 |
| readme | 6 |
| meta | 5 |
| code-draft | 4 |
| figure | 1 |


## 4. תחומי מחקר (BGE-M3 + מילות מפתח; לפלטים: תחום לפי מקור) × רמת בשלות אפקטיבית

| domain | שם | 1 | 2 | 3 | 4 | void | coverage% |
|---|---|---|---|---|---|---|---|
| verification_repro | אימות ושחזוריות | 0 | 7 | 13 | 10 | 1 | 68.0 |
| logic_computability | לוגיקה מתמטית ותורת החישוביות | 1 | 4 | 7 | 10 | 0 | 73.0 |
| audit_meta | ביקורת, בקרה וניהול מחקר | 3 | 4 | 45 | 9 | 1 | 65.0 |
| order_statistics | סטטיסטיקות סדר וסטטיסטיקה לא-פרמטרית | 2 | 2 | 5 | 6 | 0 | 67.0 |
| coding_ranking | קידוד, דירוג והעתקות חח"ע | 0 | 4 | 15 | 5 | 0 | 68.0 |
| measure_spaces | תורת המידה ומרחבים בדידים | 1 | 1 | 6 | 5 | 0 | 72.0 |
| null_models | מודלי אפס ומבחני ערבוב | 3 | 2 | 86 | 4 | 0 | 65.0 |
| literature | סקירת ספרות ומקורות | 1 | 3 | 6 | 4 | 0 | 64.0 |
| combinatorics | קומבינטוריקה מנייתית | 0 | 9 | 5 | 4 | 0 | 57.0 |
| partitions_q | חלוקות שלמים ו-q-אנלוגים | 0 | 11 | 4 | 4 | 0 | 54.0 |
| order_lattice | תורת הסדר והסריגים | 0 | 2 | 1 | 4 | 0 | 76.0 |
| protocol_spec | פרוטוקול מחקר ומפרט מוקפא | 14 | 13 | 273 | 3 | 4 | 62.0 |
| data_encoding | קליטת נתונים וקידוד מצב | 0 | 4 | 5 | 3 | 0 | 64.0 |
| number_theory | תורת המספרים וחשבון מודולרי | 0 | 1 | 2 | 3 | 0 | 78.0 |
| prediction_eval | הערכת חיזוי מחוץ למדגם | 0 | 1 | 1 | 3 | 0 | 80.0 |
| contingency_tables | טבלאות שכיחות | 0 | 5 | 7 | 2 | 0 | 60.0 |
| epistemology | אפיסטמולוגיה ותורת המדידה | 1 | 1 | 3 | 2 | 0 | 62.0 |
| recurrence_ordinal | ניתוח חזרות ודפוסים סודרים | 0 | 5 | 2 | 2 | 0 | 56.0 |
| power_prereg | רישום מוקדם ועוצמה סטטיסטית | 0 | 0 | 1 | 2 | 0 | 89.0 |
| series_descriptive | ניתוח סדרות תיאורי | 0 | 4 | 10 | 1 | 0 | 60.0 |
| time_clocks | איבר הזמן, שעונים ולוח שנה | 1 | 1 | 9 | 1 | 0 | 61.0 |
| automata_sysid | תורת האוטומטים וזיהוי מערכות | 0 | 3 | 6 | 1 | 0 | 60.0 |
| graph_theory | תורת הגרפים וטופולוגיה דיסקרטית | 0 | 3 | 4 | 1 | 0 | 58.0 |
| compression_mdl | דחיסה ואורך תיאור | 0 | 4 | 0 | 1 | 0 | 47.0 |
| dynamical_systems | מערכות דינמיות בדידות | 4 | 9 | 6 | 0 | 1 | 33.0 |
| information_theory | תורת האינפורמציה | 0 | 2 | 3 | 0 | 0 | 53.0 |
| simplex_geometry | גאומטריה דיסקרטית של סריג הסימפלקס | 0 | 2 | 2 | 0 | 0 | 50.0 |
| group_symmetry | תורת החבורות וסימטריות | 4 | 0 | 2 | 0 | 0 | 22.0 |
| regimes_segments | משטרים, מקטעים ונקודות שבר | 0 | 3 | 1 | 0 | 0 | 42.0 |
| linear_algebra | אלגברה ליניארית ומופשטת | 0 | 4 | 0 | 0 | 0 | 33.0 |
| sensitivity_jackknife | ניתוח רגישות וג'קנייף | 0 | 3 | 0 | 0 | 0 | 33.0 |
| path_homology_tda | הומולוגיית מסלולים וניתוח טופולוגי | 1 | 0 | 0 | 0 | 0 | 0.0 |


- **תחומים שאין להם אף קובץ בענף:** קמירות ומבנה אפיני
- **תחומים תקועים ברמה 1–2 בלבד:** אלגברה ליניארית ומופשטת, ניתוח רגישות וג'קנייף, הומולוגיית מסלולים וניתוח טופולוגי

## 5. תלויות (tree-sitter imports + הפניות לקבצים)

- קשתות import מקומיות: 49 · קשתות הפניה (קוד↔פלט, מסמך→קוד): 1442
- קבצי קוד עם עדות להרצה (פלט מקושר): 111 מתוך 195
- ספריות מיובאות נפוצות: `sys`×158, `math`×106, `csv`×89, `itertools`×85, `json`×82, `numpy`×67, `collections`×51, `os`×51, `datetime`×44, `re`×37, `pandas`×36, `openpyxl`×34, `warnings`×30, `hashlib`×28, `fractions`×17
- הקבצים המרכזיים ביותר (הכי הרבה הפניות נכנסות): `analysis_scripts/blind_audit/agent_workspace/data/segments.csv` (39); `analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx` (24); `R1/data/jspreadsheet.xlsx` (21); `discrete_combinatorial_system/sources/zip_A_scripts_14/scripts_14/uploads/d20451ca-table7_sorted.csv` (20); `discrete_combinatorial_system/sources/zip_B_scripts_all/scripts/data/table7_sorted.csv` (18); `analysis_scripts/math_axioms.py` (16); `analysis_scripts/structure_tests.py` (15); `examiner_recomputation/results/sources.json` (15)

## 6. אשכולות מחקר לא מונחים (HDBSCAN על קבצי קוד ומסמכים) שהענף מחזיק

| cluster | files | top_domain | share_not_in_main | top_terms |
|---|---|---|---|---|
| 3 | 21 | partitions_q | 0.0 | sum int max mean min dtype int64 len std pass |
| 18 | 9 | protocol_spec | 0.0 | הזמן מספר כלל שלב s11_stage01 מידע הייחוס ימים יום נבדק |
| 7 | 8 | coding_ranking | 0.111 | rank n_a abc unranking ranking משטר rem six vec generator |
| 6 | 8 | contingency_tables | 0.0 | span class append tbl div המבנה dir ltr head join |
| 8 | 7 | dynamical_systems | 0.0 | delta המעבר הצעד z_t התצפיות המערכת מקדם text הצעדים במערכת |
| 22 | 7 | dynamical_systems | 0.222 | thm-d מערכת סופית קומבינטורית דיסקרטית מחייבת framework מסגרת מסדר ודטרמיניסטית |
| 9 | 6 | literature | 0.167 | מנה full_4558 קלט מודבק במנה טקסט expected_logs הקבצים הכי math_axioms |
| 15 | 5 | audit_meta | 0.286 | key path mark sep else show isinstance s11_failing_rows core argv |
| 0 | 4 | time_clocks | 0.333 | time tried item recs stage log2 enumerative get counts rng |
| 12 | 4 | protocol_spec | 0.333 | path errs ln2 report marked tok sub list kind findall |
| 17 | 3 | audit_meta | 0.625 | הסוכן צודק העבודה מזהה חלק כללית טענה גוש לכל run_all |
| 14 | 3 | verification_repro | 0.85 | python3 tests echo data exit run_all sha256 zip xlsx sha256sum |
| 10 | 2 | epistemology | 0.714 | אמפירי ספירה מלאה הוכחה core טענה התאריך הגדרה מחרוזות s11 |
| 1 | 1 | dynamical_systems | 1.0 | regime set rank_q row system criterion regimes degree clock over |
| 21 | 1 | sensitivity_jackknife | 0.97 | קבצים main תחומים קוד ענף ב-main חקירה claude analysis_scripts קבצי |


## 7. תוכן ייחודי לענף (לא קיים ב-main)

| path | role | domain | level_intrinsic | void | lines | path_in_main |
|---|---|---|---|---|---|---|
| branch2_direction_report/build_direction_disposition.py | code-core | dynamical_systems | 4 | True | 85 | False |
| spec_v2/build_disposition.py | code-core | graph_theory | 4 | False | 45 | False |
| branch2_protocol_review/REPORT_v2.md | report | audit_meta | 4 | True | 432 | False |
| s11_corrected/facts/d_weekday_facts.py | code-core | time_clocks | 4 | False | 36 | False |
| spec_v2/build_spec.py | code-core | protocol_spec | 4 | False | 309 | False |
| branch2_direction_report/REPORT_DIRECTION.md | report | literature | 4 | False | 296 | False |
| branch2_direction_report/facts_fds_embedding.py | code-core | dynamical_systems | 4 | False | 20 | False |
| branch2_protocol_review/verify_report_claims.py | code-test | audit_meta | 4 | False | 198 | False |
| branch2_direction_report/facts_identifiability.py | code-core | time_clocks | 4 | False | 19 | False |
| s11_questions/s11_questions_space.py | code-core | measure_spaces | 3 | False | 97 | False |
| s11_questions/space_level_facts_output.txt | output-log | simplex_geometry | 3 | False | 8 | False |
| branch2_protocol_review/verify_report_claims_output.txt | output-log | verification_repro | 3 | False | 75 | False |
| spec_v2/spec_check.py | code-test | protocol_spec | 3 | False | 60 | False |
| branch2_direction_report/facts_identifiability_output.txt | output-log | group_symmetry | 3 | False | 6 | False |
| branch2_direction_report/direction_disposition_summary.txt | output-data | verification_repro | 3 | True | 49 | False |
| s11_corrected/facts/d_weekday_facts_output.json | output-data | time_clocks | 3 | False | 239 | False |
| branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | output-data | verification_repro | 3 | False | 2288 | False |
| branch2_protocol_review/02_brave-brown_CHECK_LEDGER.csv | output-data | verification_repro | 3 | False | 2288 | False |
| spec_v2/02_brave-brown_CHECK_LEDGER.csv | output-data | verification_repro | 3 | False | 2288 | False |
| spec_v2/disposition_2287.csv | output-data | verification_repro | 3 | False | 2288 | False |
| s11_questions/space_level_facts.py | code-core | simplex_geometry | 3 | False | 18 | False |
| s11_questions/s11_operator_tests.py | code-test | dynamical_systems | 3 | False | 164 | False |
| s11_questions/s11_questions_space_output.json | output-data | measure_spaces | 3 | False | 164 | False |
| s11_questions/s11_questions_space_output.txt | output-log | measure_spaces | 3 | False | 164 | False |
| s11_questions/s11_operator_tests_output.json | output-data | dynamical_systems | 3 | False | 158 | False |
| s11_questions/s11_operator_tests_output.txt | output-log | dynamical_systems | 3 | False | 158 | False |
| branch2_direction_report/facts_symmetry_operators_output.txt | output-log | group_symmetry | 3 | False | 10 | False |
| s11_questions/facts_symmetry_operators_output.txt | output-log | measure_spaces | 3 | False | 10 | False |
| s11_corrected/PROTOCOL_PER_QUESTION.md | theory-spec | measure_spaces | 2 | False | 524 | False |
| branch2_direction_report/direction_disposition_2287.csv | output-data | verification_repro | 2 | False | 2288 | False |
| s11_corrected/s11_corrected_analysis.py | code-core | dynamical_systems | 2 | False | 224 | False |
| spec_v2/spec_v2.json | theory-spec | sensitivity_jackknife | 2 | False | 1216 | False |
| spec_v2/SPEC_v2_CHECKS.md | theory-spec | protocol_spec | 2 | False | 1137 | False |
| spec_v3/SPEC_v3.md | theory-spec | protocol_spec | 2 | True | 105 | False |
| branch2_direction_report/facts_symmetry_operators.py | code-draft | group_symmetry | 1 | False | 74 | False |
| s11_questions/facts_symmetry_operators.py | code-draft | group_symmetry | 1 | False | 74 | False |
| branch2_direction_report/facts_fds_embedding_output.txt | output-log | dynamical_systems | 1 | False | 4 | False |
| spec_v2/D0_DATASHEET_TEMPLATE.md | note-draft | literature | 1 | False | 37 | False |
| spec_v2/SPEC_v2.md | theory-spec | protocol_spec | 1 | True | 241 | False |
| s11_corrected/PROTOCOL_ORDERED.md | theory-spec | protocol_spec | 1 | False | 110 | False |
| branch2_direction_report_export.zip | archive | audit_meta |  | False | 0 | False |
| branch2_protocol_review_export.zip | archive | audit_meta |  | False | 0 | False |
| spec_v2_export.zip | archive | protocol_spec |  | False | 0 | False |
| spec_v3_export.zip | archive | protocol_spec |  | False | 0 | False |


## 8. סימני עבודה פתוחה (TODO / בתהליך / טיוטה) וקבצים מבוטלים

| path | role | n_open_markers | void |
|---|---|---|---|
| R1/AGENT_INSTRUCTIONS.md | theory-spec | 7 | False |
| discrete_combinatorial_system/FRAMEWORK.md | theory-spec | 5 | False |
| discrete_combinatorial_system/SYNTHESIS.md | report | 5 | False |
| spec_v2/SPEC_v2.md | theory-spec | 4 | True |
| examiner_review/PROTOCOL_CHECKLIST.md | theory-spec | 3 | True |
| investigation3/REPORT_investigation3_U1_U2.md | report | 3 | False |
| examiner_review/CRITICAL_REVIEW_investigation2.md | theory-spec | 3 | False |
| investigation3/results/report_marked.md | report | 3 | False |
| s11_corrected/PROTOCOL_ORDERED.md | theory-spec | 3 | False |
| examiner_review/TIME_IN_DISCRETE_SYSTEMS.md | theory-spec | 3 | False |
| examiner_recomputation/REPORT_corrected_research.md | report | 2 | False |
| HANDOFF.md | report | 2 | False |
| analysis_scripts/generator/GENERATOR_REPORT.md | report | 2 | False |
| discrete_combinatorial_system/README.md | readme | 2 | False |
| analysis_scripts/full_4558/pasted_4558_regimes_k1_generator.md | theory-spec | 2 | False |
| analysis_scripts/REGISTRY_LOG.md | note-draft | 2 | False |
| spec_v3/SPEC_v3.md | theory-spec | 2 | True |
| s11_corrected/PROTOCOL_PER_QUESTION.md | theory-spec | 2 | False |
| examiner_recomputation/results/report_marked.md | report | 2 | False |
| examiner_review/KNOWLEDGE_MAP.md | theory-spec | 2 | False |
| examiner_recomputation/CHECKLIST.md | theory-spec | 2 | False |
| discrete_combinatorial_system/CONVERSIONS.md | theory-spec | 2 | False |
| AUDIT_REPORT_blind_audit.md | report | 1 | False |
| analysis_scripts/full_4558/pasted_KEY_piecewise_model_toolbox_outputs.md | theory-spec | 1 | False |
| examiner_recomputation/inv3_time/SPEC_DRAFT.md | note-draft | 1 | False |
| discrete_combinatorial_system/SEGMENTS.md | theory-spec | 1 | False |
| analysis_scripts/GAPS.md | theory-spec | 1 | False |
| examiner_review/WORK_PROTOCOL_TIME.md | theory-spec | 1 | False |
| investigation3/REPORT_investigation4_time_rules.md | report | 1 | False |
| investigation3/results/report4_marked.md | report | 1 | False |


קבצים שמסומנים כבטלים/מוחלפים בכותרת: 7: `branch2_direction_report/build_direction_disposition.py`, `branch2_direction_report/direction_disposition_summary.txt`, `branch2_protocol_review/REPORT_v2.md`, `examiner_recomputation/results/stage0_core.json`, `examiner_review/PROTOCOL_CHECKLIST.md`, `spec_v2/SPEC_v2.md`, `spec_v3/SPEC_v3.md`
