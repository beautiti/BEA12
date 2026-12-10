# מיפוי ענף: `claude/upbeat-davinci-lmgylr`

- **מצב מול main:** לא מוזג ל-main
- **קומיט אחרון:** 2026-11-19T07:59:53+00:00 — simplx: checklists (order of stages, list of issues) and first scripts s00-s04 (work in progress, not yet a complete run)
- **קומיטים:** 99 סה"כ · 1 לפני main · 0 מאחורי main
- **נקודת התפצלות:** 2026-11-15T21:06:44+02:00 (merge-base `e1c38e0b6e`)
- **קבצים:** 772 · **שורות טקסט:** 300,264 · **blobs שאינם ב-main:** 11

## 1. מבנה תיקיות (רמה עליונה)

| top_dir | files | lines | not_in_main | coverage |
|---|---|---|---|---|
| investigation6 | 144 | 81838 | 0 | 62.0 |
| investigation7 | 152 | 69145 | 0 | 64.0 |
| analysis_scripts | 176 | 54801 | 0 | 55.0 |
| investigation3 | 121 | 42332 | 0 | 67.0 |
| examiner_recomputation | 71 | 30787 | 0 | 70.0 |
| discrete_combinatorial_system | 80 | 12623 | 0 | 65.0 |
| R1 | 3 | 4854 | 0 | 0.0 |
| simplx | 11 | 2164 | 11 | 45.0 |
| examiner_review | 7 | 1007 | 0 | 33.0 |
| (root) | 7 | 713 | 0 | 67.0 |


## 2. cloc לפי שפה

| language | files | code | comment | blank |
|---|---|---|---|---|
| JSON | 332 | 208679 | 0 | 8 |
| CSV | 24 | 37354 | 0 | 0 |
| Python | 151 | 18016 | 1378 | 1109 |
| Markdown | 63 | 9095 | 13 | 1935 |
| Text | 127 | 7757 | 0 | 276 |
| Bourne Shell | 7 | 129 | 22 | 0 |


## 3. תפקידי קבצים

| role | files |
|---|---|
| output-data | 395 |
| code-core | 154 |
| output-log | 95 |
| theory-spec | 33 |
| code-test | 31 |
| report | 21 |
| input-data | 19 |
| readme | 6 |
| note-draft | 6 |
| meta | 5 |
| archive | 4 |
| code-draft | 2 |
| figure | 1 |


## 4. תחומי מחקר (BGE-M3 + מילות מפתח; לפלטים: תחום לפי מקור) × רמת בשלות אפקטיבית

| domain | שם | 1 | 2 | 3 | 4 | void | coverage% |
|---|---|---|---|---|---|---|---|
| logic_computability | לוגיקה מתמטית ותורת החישוביות | 1 | 4 | 7 | 10 | 0 | 73.0 |
| audit_meta | ביקורת, בקרה וניהול מחקר | 3 | 4 | 43 | 9 | 0 | 66.0 |
| verification_repro | אימות ושחזוריות | 0 | 6 | 9 | 8 | 0 | 70.0 |
| order_statistics | סטטיסטיקות סדר וסטטיסטיקה לא-פרמטרית | 2 | 2 | 5 | 6 | 0 | 67.0 |
| coding_ranking | קידוד, דירוג והעתקות חח"ע | 0 | 4 | 15 | 5 | 0 | 68.0 |
| null_models | מודלי אפס ומבחני ערבוב | 3 | 2 | 86 | 4 | 0 | 65.0 |
| literature | סקירת ספרות ומקורות | 0 | 3 | 5 | 4 | 0 | 69.0 |
| partitions_q | חלוקות שלמים ו-q-אנלוגים | 0 | 11 | 4 | 4 | 0 | 54.0 |
| measure_spaces | תורת המידה ומרחבים בדידים | 1 | 1 | 2 | 4 | 0 | 71.0 |
| protocol_spec | פרוטוקול מחקר ומפרט מוקפא | 12 | 12 | 271 | 3 | 2 | 63.0 |
| combinatorics | קומבינטוריקה מנייתית | 0 | 10 | 5 | 3 | 0 | 54.0 |
| data_encoding | קליטת נתונים וקידוד מצב | 0 | 5 | 5 | 3 | 0 | 62.0 |
| order_lattice | תורת הסדר והסריגים | 0 | 3 | 1 | 3 | 0 | 67.0 |
| contingency_tables | טבלאות שכיחות | 0 | 5 | 7 | 2 | 0 | 60.0 |
| epistemology | אפיסטמולוגיה ותורת המדידה | 1 | 1 | 3 | 2 | 0 | 62.0 |
| recurrence_ordinal | ניתוח חזרות ודפוסים סודרים | 0 | 5 | 2 | 2 | 0 | 56.0 |
| number_theory | תורת המספרים וחשבון מודולרי | 0 | 3 | 2 | 2 | 0 | 62.0 |
| prediction_eval | הערכת חיזוי מחוץ למדגם | 0 | 2 | 1 | 2 | 0 | 67.0 |
| power_prereg | רישום מוקדם ועוצמה סטטיסטית | 0 | 0 | 1 | 2 | 0 | 89.0 |
| series_descriptive | ניתוח סדרות תיאורי | 0 | 4 | 10 | 1 | 0 | 60.0 |
| automata_sysid | תורת האוטומטים וזיהוי מערכות | 0 | 3 | 6 | 1 | 0 | 60.0 |
| time_clocks | איבר הזמן, שעונים ולוח שנה | 1 | 1 | 6 | 1 | 0 | 59.0 |
| graph_theory | תורת הגרפים וטופולוגיה דיסקרטית | 0 | 3 | 3 | 1 | 0 | 57.0 |
| compression_mdl | דחיסה ואורך תיאור | 0 | 4 | 0 | 1 | 0 | 47.0 |
| dynamical_systems | מערכות דינמיות בדידות | 3 | 11 | 5 | 0 | 0 | 37.0 |
| information_theory | תורת האינפורמציה | 0 | 2 | 3 | 0 | 0 | 53.0 |
| regimes_segments | משטרים, מקטעים ונקודות שבר | 0 | 3 | 1 | 0 | 0 | 42.0 |
| linear_algebra | אלגברה ליניארית ומופשטת | 0 | 4 | 0 | 0 | 0 | 33.0 |
| sensitivity_jackknife | ניתוח רגישות וג'קנייף | 0 | 2 | 0 | 0 | 0 | 33.0 |
| simplex_geometry | גאומטריה דיסקרטית של סריג הסימפלקס | 0 | 2 | 0 | 0 | 0 | 33.0 |
| path_homology_tda | הומולוגיית מסלולים וניתוח טופולוגי | 1 | 1 | 0 | 0 | 0 | 17.0 |
| group_symmetry | תורת החבורות וסימטריות | 2 | 0 | 0 | 0 | 0 | 0.0 |


- **תחומים שאין להם אף קובץ בענף:** קמירות ומבנה אפיני
- **תחומים תקועים ברמה 1–2 בלבד:** אלגברה ליניארית ומופשטת, ניתוח רגישות וג'קנייף, גאומטריה דיסקרטית של סריג הסימפלקס, הומולוגיית מסלולים וניתוח טופולוגי, תורת החבורות וסימטריות

## 5. תלויות (tree-sitter imports + הפניות לקבצים)

- קשתות import מקומיות: 54 · קשתות הפניה (קוד↔פלט, מסמך→קוד): 1188
- קבצי קוד עם עדות להרצה (פלט מקושר): 92 מתוך 187
- ספריות מיובאות נפוצות: `sys`×154, `math`×99, `csv`×87, `itertools`×77, `json`×77, `numpy`×57, `os`×57, `collections`×45, `datetime`×44, `re`×37, `openpyxl`×35, `pandas`×29, `warnings`×25, `hashlib`×21, `fractions`×15
- הקבצים המרכזיים ביותר (הכי הרבה הפניות נכנסות): `analysis_scripts/blind_audit/agent_workspace/data/segments.csv` (38); `analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx` (24); `discrete_combinatorial_system/sources/zip_A_scripts_14/scripts_14/uploads/d20451ca-table7_sorted.csv` (20); `discrete_combinatorial_system/sources/zip_B_scripts_all/scripts/data/table7_sorted.csv` (18); `analysis_scripts/uploads/d20451ca-table7_sorted.csv` (15); `examiner_recomputation/results/sources.json` (15); `R1/data/jspreadsheet.xlsx` (15); `examiner_recomputation/inv2/results/seq.json` (13)

## 6. אשכולות מחקר לא מונחים (HDBSCAN על קבצי קוד ומסמכים) שהענף מחזיק

| cluster | files | top_domain | share_not_in_main | top_terms |
|---|---|---|---|---|
| 3 | 21 | partitions_q | 0.0 | sum int max mean min dtype int64 len std pass |
| 18 | 9 | protocol_spec | 0.0 | הזמן מספר כלל שלב s11_stage01 מידע הייחוס ימים יום נבדק |
| 7 | 8 | coding_ranking | 0.111 | rank n_a abc unranking ranking משטר rem six vec generator |
| 6 | 8 | contingency_tables | 0.0 | span class append tbl div המבנה dir ltr head join |
| 22 | 7 | dynamical_systems | 0.222 | thm-d מערכת סופית קומבינטורית דיסקרטית מחייבת framework מסגרת מסדר ודטרמיניסטית |
| 8 | 7 | dynamical_systems | 0.0 | delta המעבר הצעד z_t התצפיות המערכת מקדם text הצעדים במערכת |
| 9 | 6 | literature | 0.167 | מנה full_4558 קלט מודבק במנה טקסט expected_logs הקבצים הכי math_axioms |
| 15 | 5 | audit_meta | 0.286 | key path mark sep else show isinstance s11_failing_rows core argv |
| 0 | 4 | time_clocks | 0.333 | time tried item recs stage log2 enumerative get counts rng |
| 12 | 4 | protocol_spec | 0.333 | path errs ln2 report marked tok sub list kind findall |
| 17 | 3 | audit_meta | 0.625 | הסוכן צודק העבודה מזהה חלק כללית טענה גוש לכל run_all |
| 14 | 3 | verification_repro | 0.85 | python3 tests echo data exit run_all sha256 zip xlsx sha256sum |
| 1 | 2 | dynamical_systems | 1.0 | regime set rank_q row system criterion regimes degree clock over |
| 10 | 2 | epistemology | 0.714 | אמפירי ספירה מלאה הוכחה core טענה התאריך הגדרה מחרוזות s11 |
| 4 | 2 | time_clocks | 1.0 | out tue sat weekday rows s11 date gap int other |
| 5 | 1 | path_homology_tda | 1.0 | phase delta tuesday tue order points phi lattice joint len |
| 21 | 1 | sensitivity_jackknife | 0.97 | קבצים main תחומים קוד ענף ב-main חקירה claude analysis_scripts קבצי |


## 7. תוכן ייחודי לענף (לא קיים ב-main)

| path | role | domain | level_intrinsic | void | lines | path_in_main |
|---|---|---|---|---|---|---|
| simplx/results/s01.json | output-data | dynamical_systems | 3 | False | 465 | False |
| simplx/results/s03.json | output-data | dynamical_systems | 3 | False | 401 | False |
| simplx/results/s02.json | output-data | dynamical_systems | 3 | False | 143 | False |
| simplx/results/s00.json | output-data | dynamical_systems | 3 | False | 129 | False |
| simplx/s03_weekday.py | code-core | dynamical_systems | 2 | False | 63 | False |
| simplx/s00_data.py | code-core | data_encoding | 2 | False | 42 | False |
| simplx/lib.py | code-core | number_theory | 2 | False | 327 | False |
| simplx/s02_space_S11.py | code-core | path_homology_tda | 2 | False | 224 | False |
| simplx/CHECKLISTS.md | theory-spec | protocol_spec | 2 | False | 148 | False |
| simplx/s04_affine_degrees.py | code-core | dynamical_systems | 2 | False | 112 | False |
| simplx/s01_regimes.py | code-core | dynamical_systems | 2 | False | 110 | False |


## 8. סימני עבודה פתוחה (TODO / בתהליך / טיוטה) וקבצים מבוטלים

| path | role | n_open_markers | void |
|---|---|---|---|
| R1/AGENT_INSTRUCTIONS.md | theory-spec | 7 | False |
| discrete_combinatorial_system/FRAMEWORK.md | theory-spec | 5 | False |
| discrete_combinatorial_system/SYNTHESIS.md | report | 5 | False |
| examiner_review/PROTOCOL_CHECKLIST.md | theory-spec | 3 | True |
| investigation3/results/report_marked.md | report | 3 | False |
| examiner_review/TIME_IN_DISCRETE_SYSTEMS.md | theory-spec | 3 | False |
| examiner_review/CRITICAL_REVIEW_investigation2.md | theory-spec | 3 | False |
| investigation3/REPORT_investigation3_U1_U2.md | report | 3 | False |
| discrete_combinatorial_system/CONVERSIONS.md | theory-spec | 2 | False |
| HANDOFF.md | report | 2 | False |
| examiner_review/KNOWLEDGE_MAP.md | theory-spec | 2 | False |
| examiner_recomputation/results/report_marked.md | report | 2 | False |
| examiner_recomputation/REPORT_corrected_research.md | report | 2 | False |
| analysis_scripts/generator/GENERATOR_REPORT.md | report | 2 | False |
| analysis_scripts/REGISTRY_LOG.md | note-draft | 2 | False |
| analysis_scripts/full_4558/pasted_4558_regimes_k1_generator.md | theory-spec | 2 | False |
| examiner_recomputation/CHECKLIST.md | theory-spec | 2 | False |
| discrete_combinatorial_system/README.md | readme | 2 | False |
| analysis_scripts/full_4558/pasted_KEY_piecewise_model_toolbox_outputs.md | theory-spec | 1 | False |
| analysis_scripts/GAPS.md | theory-spec | 1 | False |
| AUDIT_REPORT_blind_audit.md | report | 1 | False |
| discrete_combinatorial_system/SEGMENTS.md | theory-spec | 1 | False |
| examiner_recomputation/inv3_time/SPEC_DRAFT.md | note-draft | 1 | False |
| examiner_review/WORK_PROTOCOL_TIME.md | theory-spec | 1 | False |
| investigation3/REPORT_investigation4_time_rules.md | report | 1 | False |
| investigation3/results/report4_marked.md | report | 1 | False |


קבצים שמסומנים כבטלים/מוחלפים בכותרת: 2: `examiner_recomputation/results/stage0_core.json`, `examiner_review/PROTOCOL_CHECKLIST.md`
