# מיפוי ענף: `claude/epic-gauss-vc5clg`

- **מצב מול main:** לא מוזג ל-main
- **קומיט אחרון:** 2026-11-20T17:42:07+00:00 — Add reproduction run output
- **קומיטים:** 100 סה"כ · 2 לפני main · 0 מאחורי main
- **נקודת התפצלות:** 2026-11-15T21:06:44+02:00 (merge-base `e1c38e0b6e`)
- **קבצים:** 770 · **שורות טקסט:** 299,252 · **blobs שאינם ב-main:** 9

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
| prereg | 9 | 1152 | 9 | 46.0 |
| examiner_review | 7 | 1007 | 0 | 33.0 |
| (root) | 7 | 713 | 0 | 67.0 |


## 2. cloc לפי שפה

| language | files | code | comment | blank |
|---|---|---|---|---|
| JSON | 328 | 207541 | 0 | 8 |
| CSV | 24 | 37354 | 0 | 0 |
| Python | 146 | 17371 | 1283 | 1029 |
| Markdown | 65 | 9178 | 13 | 1964 |
| Text | 129 | 7784 | 0 | 276 |
| Bourne Shell | 9 | 166 | 27 | 0 |


## 3. תפקידי קבצים

| role | files |
|---|---|
| output-data | 391 |
| code-core | 150 |
| output-log | 97 |
| theory-spec | 35 |
| code-test | 32 |
| report | 21 |
| input-data | 19 |
| meta | 6 |
| readme | 6 |
| note-draft | 6 |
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
| protocol_spec | פרוטוקול מחקר ומפרט מוקפא | 12 | 11 | 271 | 3 | 2 | 63.0 |
| combinatorics | קומבינטוריקה מנייתית | 0 | 10 | 5 | 3 | 0 | 54.0 |
| data_encoding | קליטת נתונים וקידוד מצב | 0 | 4 | 5 | 3 | 0 | 64.0 |
| order_lattice | תורת הסדר והסריגים | 0 | 3 | 1 | 3 | 0 | 67.0 |
| contingency_tables | טבלאות שכיחות | 0 | 5 | 7 | 2 | 0 | 60.0 |
| power_prereg | רישום מוקדם ועוצמה סטטיסטית | 1 | 3 | 5 | 2 | 0 | 58.0 |
| epistemology | אפיסטמולוגיה ותורת המדידה | 1 | 1 | 3 | 2 | 0 | 62.0 |
| recurrence_ordinal | ניתוח חזרות ודפוסים סודרים | 0 | 5 | 2 | 2 | 0 | 56.0 |
| number_theory | תורת המספרים וחשבון מודולרי | 0 | 2 | 2 | 2 | 0 | 67.0 |
| prediction_eval | הערכת חיזוי מחוץ למדגם | 0 | 2 | 1 | 2 | 0 | 67.0 |
| series_descriptive | ניתוח סדרות תיאורי | 0 | 4 | 10 | 1 | 0 | 60.0 |
| automata_sysid | תורת האוטומטים וזיהוי מערכות | 0 | 3 | 6 | 1 | 0 | 60.0 |
| time_clocks | איבר הזמן, שעונים ולוח שנה | 1 | 1 | 6 | 1 | 0 | 59.0 |
| graph_theory | תורת הגרפים וטופולוגיה דיסקרטית | 0 | 3 | 3 | 1 | 0 | 57.0 |
| compression_mdl | דחיסה ואורך תיאור | 0 | 4 | 0 | 1 | 0 | 47.0 |
| information_theory | תורת האינפורמציה | 0 | 2 | 3 | 0 | 0 | 53.0 |
| dynamical_systems | מערכות דינמיות בדידות | 3 | 8 | 1 | 0 | 0 | 28.0 |
| regimes_segments | משטרים, מקטעים ונקודות שבר | 0 | 3 | 1 | 0 | 0 | 42.0 |
| linear_algebra | אלגברה ליניארית ומופשטת | 0 | 4 | 0 | 0 | 0 | 33.0 |
| sensitivity_jackknife | ניתוח רגישות וג'קנייף | 0 | 2 | 0 | 0 | 0 | 33.0 |
| simplex_geometry | גאומטריה דיסקרטית של סריג הסימפלקס | 0 | 2 | 0 | 0 | 0 | 33.0 |
| group_symmetry | תורת החבורות וסימטריות | 2 | 0 | 0 | 0 | 0 | 0.0 |
| path_homology_tda | הומולוגיית מסלולים וניתוח טופולוגי | 1 | 0 | 0 | 0 | 0 | 0.0 |


- **תחומים שאין להם אף קובץ בענף:** קמירות ומבנה אפיני
- **תחומים תקועים ברמה 1–2 בלבד:** אלגברה ליניארית ומופשטת, ניתוח רגישות וג'קנייף, גאומטריה דיסקרטית של סריג הסימפלקס, תורת החבורות וסימטריות, הומולוגיית מסלולים וניתוח טופולוגי

## 5. תלויות (tree-sitter imports + הפניות לקבצים)

- קשתות import מקומיות: 49 · קשתות הפניה (קוד↔פלט, מסמך→קוד): 1224
- קבצי קוד עם עדות להרצה (פלט מקושר): 94 מתוך 184
- ספריות מיובאות נפוצות: `sys`×150, `math`×99, `csv`×86, `itertools`×76, `json`×76, `numpy`×56, `os`×51, `datetime`×43, `collections`×42, `re`×37, `openpyxl`×34, `pandas`×29, `warnings`×24, `hashlib`×20, `fractions`×16
- הקבצים המרכזיים ביותר (הכי הרבה הפניות נכנסות): `analysis_scripts/blind_audit/agent_workspace/data/segments.csv` (38); `analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx` (24); `discrete_combinatorial_system/sources/zip_A_scripts_14/scripts_14/uploads/d20451ca-table7_sorted.csv` (20); `discrete_combinatorial_system/sources/zip_B_scripts_all/scripts/data/table7_sorted.csv` (18); `R1/data/jspreadsheet.xlsx` (15); `examiner_recomputation/results/sources.json` (15); `analysis_scripts/uploads/d20451ca-table7_sorted.csv` (15); `examiner_recomputation/inv2/results/seq.json` (13)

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
| 10 | 2 | epistemology | 0.714 | אמפירי ספירה מלאה הוכחה core טענה התאריך הגדרה מחרוזות s11 |
| 21 | 1 | sensitivity_jackknife | 0.97 | קבצים main תחומים קוד ענף ב-main חקירה claude analysis_scripts קבצי |


## 7. תוכן ייחודי לענף (לא קיים ב-main)

| path | role | domain | level_intrinsic | void | lines | path_in_main |
|---|---|---|---|---|---|---|
| prereg/reproduce.sh | code-test | power_prereg | 4 | False | 32 | False |
| prereg/freeze.sh | code-core | power_prereg | 4 | False | 10 | False |
| prereg/power_output_222.txt | output-log | power_prereg | 3 | False | 16 | False |
| prereg/reproduce_output.txt | output-log | power_prereg | 3 | False | 11 | False |
| prereg/power.py | code-core | power_prereg | 2 | False | 58 | False |
| prereg/QUESTIONS.md | theory-spec | power_prereg | 2 | False | 40 | False |
| prereg/PREREGISTRATION.md | theory-spec | power_prereg | 2 | False | 170 | False |
| prereg/REPRODUCIBILITY.md | theory-spec | power_prereg | 1 | False | 50 | False |
| prereg/MANIFEST.sha256 | meta | power_prereg |  | False | 765 | False |


## 8. סימני עבודה פתוחה (TODO / בתהליך / טיוטה) וקבצים מבוטלים

| path | role | n_open_markers | void |
|---|---|---|---|
| R1/AGENT_INSTRUCTIONS.md | theory-spec | 7 | False |
| discrete_combinatorial_system/FRAMEWORK.md | theory-spec | 5 | False |
| prereg/REPRODUCIBILITY.md | theory-spec | 5 | False |
| discrete_combinatorial_system/SYNTHESIS.md | report | 5 | False |
| examiner_review/CRITICAL_REVIEW_investigation2.md | theory-spec | 3 | False |
| examiner_review/TIME_IN_DISCRETE_SYSTEMS.md | theory-spec | 3 | False |
| investigation3/results/report_marked.md | report | 3 | False |
| investigation3/REPORT_investigation3_U1_U2.md | report | 3 | False |
| examiner_review/PROTOCOL_CHECKLIST.md | theory-spec | 3 | True |
| discrete_combinatorial_system/README.md | readme | 2 | False |
| analysis_scripts/REGISTRY_LOG.md | note-draft | 2 | False |
| HANDOFF.md | report | 2 | False |
| prereg/PREREGISTRATION.md | theory-spec | 2 | False |
| examiner_review/KNOWLEDGE_MAP.md | theory-spec | 2 | False |
| examiner_recomputation/REPORT_corrected_research.md | report | 2 | False |
| examiner_recomputation/results/report_marked.md | report | 2 | False |
| analysis_scripts/full_4558/pasted_4558_regimes_k1_generator.md | theory-spec | 2 | False |
| analysis_scripts/generator/GENERATOR_REPORT.md | report | 2 | False |
| discrete_combinatorial_system/CONVERSIONS.md | theory-spec | 2 | False |
| examiner_recomputation/CHECKLIST.md | theory-spec | 2 | False |
| discrete_combinatorial_system/SEGMENTS.md | theory-spec | 1 | False |
| analysis_scripts/full_4558/pasted_KEY_piecewise_model_toolbox_outputs.md | theory-spec | 1 | False |
| AUDIT_REPORT_blind_audit.md | report | 1 | False |
| analysis_scripts/GAPS.md | theory-spec | 1 | False |
| examiner_recomputation/inv3_time/SPEC_DRAFT.md | note-draft | 1 | False |
| examiner_review/WORK_PROTOCOL_TIME.md | theory-spec | 1 | False |
| investigation3/REPORT_investigation4_time_rules.md | report | 1 | False |
| investigation3/results/report4_marked.md | report | 1 | False |


קבצים שמסומנים כבטלים/מוחלפים בכותרת: 2: `examiner_recomputation/results/stage0_core.json`, `examiner_review/PROTOCOL_CHECKLIST.md`
