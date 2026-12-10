# מיפוי ענף: `claude/R1-blind`

- **מצב מול main:** היסטוריה בלתי קשורה ל-main (שורש נפרד)
- **קומיט אחרון:** 2026-11-13T12:29:20+00:00 — Agent 2 package: extracted files, registry checklist (505 files), verification, final conclusions
- **קומיטים:** 7 סה"כ · 7 לפני main · 98 מאחורי main
- **נקודת התפצלות:** אין (שורש נפרד, `git merge-base` נכשל)
- **קבצים:** 522 · **שורות טקסט:** 122,429 · **blobs שאינם ב-main:** 450

## 1. מבנה תיקיות (רמה עליונה)

| top_dir | files | lines | not_in_main | coverage |
|---|---|---|---|---|
| R1 | 431 | 79209 | 428 | 67.0 |
| agent2_examiner_package | 74 | 27684 | 13 | 59.0 |
| R2 | 10 | 13965 | 4 | 17.0 |
| breaks_dependence | 4 | 789 | 2 | 67.0 |
| (root) | 3 | 782 | 3 | 33.0 |


## 2. cloc לפי שפה

| language | files | code | comment | blank |
|---|---|---|---|---|
| Python | 230 | 59166 | 1210 | 14499 |
| JSON | 12 | 16859 | 0 | 0 |
| CSV | 2 | 6309 | 0 | 0 |
| Text | 242 | 4789 | 0 | 282 |
| Markdown | 14 | 3119 | 0 | 561 |
| Bourne Shell | 3 | 278 | 13 | 0 |


## 3. תפקידי קבצים

| role | files |
|---|---|
| code-core | 236 |
| output-data | 233 |
| output-log | 23 |
| input-data | 8 |
| theory-spec | 6 |
| report | 5 |
| code-test | 5 |
| note-draft | 2 |
| meta | 2 |
| readme | 2 |


## 4. תחומי מחקר (BGE-M3 + מילות מפתח; לפלטים: תחום לפי מקור) × רמת בשלות אפקטיבית

| domain | שם | 1 | 2 | 3 | 4 | void | coverage% |
|---|---|---|---|---|---|---|---|
| series_descriptive | ניתוח סדרות תיאורי | 0 | 0 | 218 | 0 | 0 | 67.0 |
| time_clocks | איבר הזמן, שעונים ולוח שנה | 0 | 0 | 49 | 0 | 1 | 65.0 |
| coding_ranking | קידוד, דירוג והעתקות חח"ע | 0 | 0 | 21 | 0 | 0 | 67.0 |
| partitions_q | חלוקות שלמים ו-q-אנלוגים | 0 | 0 | 19 | 0 | 0 | 67.0 |
| verification_repro | אימות ושחזוריות | 1 | 0 | 18 | 0 | 0 | 63.0 |
| measure_spaces | תורת המידה ומרחבים בדידים | 0 | 0 | 13 | 0 | 0 | 67.0 |
| data_encoding | קליטת נתונים וקידוד מצב | 0 | 0 | 12 | 0 | 0 | 67.0 |
| audit_meta | ביקורת, בקרה וניהול מחקר | 1 | 2 | 10 | 0 | 0 | 56.0 |
| logic_computability | לוגיקה מתמטית ותורת החישוביות | 0 | 2 | 9 | 0 | 0 | 61.0 |
| automata_sysid | תורת האוטומטים וזיהוי מערכות | 1 | 0 | 9 | 0 | 0 | 60.0 |
| information_theory | תורת האינפורמציה | 0 | 0 | 9 | 0 | 0 | 67.0 |
| recurrence_ordinal | ניתוח חזרות ודפוסים סודרים | 0 | 0 | 9 | 0 | 0 | 67.0 |
| compression_mdl | דחיסה ואורך תיאור | 0 | 0 | 8 | 0 | 0 | 67.0 |
| simplex_geometry | גאומטריה דיסקרטית של סריג הסימפלקס | 0 | 0 | 8 | 0 | 0 | 67.0 |
| linear_algebra | אלגברה ליניארית ומופשטת | 0 | 2 | 7 | 0 | 0 | 59.0 |
| dynamical_systems | מערכות דינמיות בדידות | 1 | 1 | 7 | 0 | 0 | 56.0 |
| number_theory | תורת המספרים וחשבון מודולרי | 0 | 0 | 7 | 0 | 0 | 67.0 |
| literature | סקירת ספרות ומקורות | 0 | 2 | 6 | 0 | 0 | 58.0 |
| protocol_spec | פרוטוקול מחקר ומפרט מוקפא | 0 | 2 | 6 | 0 | 0 | 58.0 |
| group_symmetry | תורת החבורות וסימטריות | 0 | 0 | 6 | 0 | 0 | 67.0 |
| null_models | מודלי אפס ומבחני ערבוב | 0 | 0 | 6 | 0 | 0 | 67.0 |
| order_lattice | תורת הסדר והסריגים | 0 | 2 | 5 | 0 | 0 | 57.0 |
| combinatorics | קומבינטוריקה מנייתית | 0 | 0 | 5 | 0 | 0 | 67.0 |
| regimes_segments | משטרים, מקטעים ונקודות שבר | 0 | 2 | 4 | 0 | 0 | 56.0 |
| epistemology | אפיסטמולוגיה ותורת המדידה | 0 | 0 | 4 | 0 | 0 | 67.0 |
| path_homology_tda | הומולוגיית מסלולים וניתוח טופולוגי | 1 | 0 | 3 | 0 | 0 | 50.0 |
| contingency_tables | טבלאות שכיחות | 0 | 0 | 3 | 0 | 0 | 67.0 |
| power_prereg | רישום מוקדם ועוצמה סטטיסטית | 0 | 0 | 3 | 0 | 0 | 67.0 |
| convex_affine | קמירות ומבנה אפיני | 0 | 0 | 2 | 0 | 0 | 67.0 |
| order_statistics | סטטיסטיקות סדר וסטטיסטיקה לא-פרמטרית | 0 | 0 | 2 | 0 | 0 | 67.0 |
| sensitivity_jackknife | ניתוח רגישות וג'קנייף | 0 | 0 | 2 | 0 | 0 | 67.0 |
| graph_theory | תורת הגרפים וטופולוגיה דיסקרטית | 0 | 0 | 1 | 0 | 0 | 67.0 |
| prediction_eval | הערכת חיזוי מחוץ למדגם | 0 | 0 | 1 | 0 | 0 | 67.0 |


- **תחומים שאין להם אף קובץ בענף:** —
- **תחומים תקועים ברמה 1–2 בלבד:** —

## 5. תלויות (tree-sitter imports + הפניות לקבצים)

- קשתות import מקומיות: 11 · קשתות הפניה (קוד↔פלט, מסמך→קוד): 1008
- קבצי קוד עם עדות להרצה (פלט מקושר): 231 מתוך 241
- ספריות מיובאות נפוצות: `sys`×238, `os`×228, `datetime`×221, `itertools`×220, `fractions`×219, `math`×219, `numpy`×219, `openpyxl`×218, `pandas`×213, `warnings`×213, `json`×15, `xcommon`×11, `decimal`×8, `collections`×5, `re`×5
- הקבצים המרכזיים ביותר (הכי הרבה הפניות נכנסות): `R1/data/jspreadsheet.xlsx` (217); `R1/data/stage2_colex_formal.csv` (217); `agent2_examiner_package/final_pipeline/results/sources.json` (15); `R2/T1_definitions/data/jspreadsheet.xlsx` (9); `agent2_examiner_package/final_pipeline/results/S11_G_S_per_row.csv` (9); `agent2_examiner_package/final_pipeline/results/crosscheck.json` (7); `breaks_dependence/REPORT.md` (7); `agent2_examiner_package/final_pipeline/results/stage0_core.json` (7)

## 6. אשכולות מחקר לא מונחים (HDBSCAN על קבצי קוד ומסמכים) שהענף מחזיק

| cluster | files | top_domain | share_not_in_main | top_terms |
|---|---|---|---|---|
| 24 | 12 | verification_repro | 1.0 | passed total name rep rejected enum_delta share לחשב נדחים state_counts_over_d |
| 20 | 10 | combinatorics | 1.0 | min task env e_supp comb check fractions v-1 warnings pandas |
| 11 | 8 | coding_ranking | 1.0 | is_valid rho axis x_k w_k componentwise poset sum_k minimum meet |
| 23 | 8 | number_theory | 1.0 | array_split idx halves thirds based index rows sum_mean z_std z_mean |
| 28 | 7 | time_clocks | 1.0 | math task n_viable check fractions warnings pandas numpy itertools openpyxl |
| 16 | 6 | linear_algebra | 1.0 | m_inc hstack zeros m_full arange int64 x_coord linalg dx7 onehot |
| 13 | 6 | group_symmetry | 1.0 | mu_x mu_k int64 fliplr eye asarray dtype array_equal xdm bool |
| 17 | 6 | audit_meta | 0.625 | הסוכן צודק העבודה מזהה חלק כללית טענה גוש לכל run_all |
| 26 | 6 | coding_ranking | 1.0 | rank ctx formula task check fractions warnings pandas numpy itertools |
| 25 | 5 | measure_spaces | 1.0 | לחשב std task ddof check fractions warnings pandas numpy itertools |
| 27 | 5 | partitions_q | 1.0 | mean task bool check fractions ctx המרווחים warnings pandas non-increasing |
| 3 | 2 | partitions_q | 0.0 | sum int max mean min dtype int64 len std pass |
| 15 | 2 | audit_meta | 0.286 | key path mark sep else show isinstance s11_failing_rows core argv |
| 10 | 2 | epistemology | 0.714 | אמפירי ספירה מלאה הוכחה core טענה התאריך הגדרה מחרוזות s11 |
| 14 | 1 | verification_repro | 0.85 | python3 tests echo data exit run_all sha256 zip xlsx sha256sum |


## 7. תוכן ייחודי לענף (לא קיים ב-main)

| path | role | domain | level_intrinsic | void | lines | path_in_main |
|---|---|---|---|---|---|---|
| agent2_examiner_package/final_pipeline/scripts/check_report.py | code-test | literature | 4 | False | 98 | False |
| breaks_dependence/check_uniform_dependence.py | code-test | partitions_q | 4 | False | 92 | False |
| agent2_examiner_package/final_pipeline/scripts/check_coverage.py | code-test | verification_repro | 4 | False | 72 | False |
| agent2_examiner_package/final_pipeline/scripts/render.py | code-core | literature | 4 | False | 607 | False |
| R1/tests/B3.5.py | code-core | order_lattice | 4 | False | 344 | False |
| R1/tests/A.1.py | code-core | simplex_geometry | 4 | False | 341 | False |
| R1/tests/10.11.py | code-core | recurrence_ordinal | 4 | False | 336 | False |
| R1/run_all.sh | code-core | series_descriptive | 4 | False | 216 | False |
| agent2_examiner_package/final_pipeline/REPORT_corrected_research.md | report | epistemology | 3 | False | 958 | False |
| agent2_examiner_package/final_pipeline/results/report_marked.md | report | epistemology | 3 | False | 958 | False |
| R1/outputs/01.2.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/01.3.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/04.10.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/04.5.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/05.1.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/06.7.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/06.8.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/09.1.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/09.2.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/10.18.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/10.19.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/15.2.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/15.4.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/B1.11.txt | output-data | series_descriptive | 3 | False | 9 | False |
| R1/outputs/B3.7.txt | output-data | series_descriptive | 3 | False | 9 | False |
| agent2_examiner_package/earlier_runs/first_pipeline_scripts/check_report.py | code-test | literature | 3 | False | 85 | False |
| R1/outputs/01.11.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/01.5.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/01.6.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/02.5.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/02.6.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/02.7.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/02.8.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/08.2.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/10.13.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/10.3.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/11.3.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/11.6.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/13.8.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/14.3.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/14.4.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/B2.9.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/B4.1.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/B5.1.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/B6.3.txt | output-data | series_descriptive | 3 | False | 8 | False |
| R1/outputs/F.12.txt | output-data | series_descriptive | 3 | False | 8 | False |
| breaks_dependence/check_uniform_dependence_output.txt | output-log | partitions_q | 3 | False | 77 | False |
| R1/outputs/05.3.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.1.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.10.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.11.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.12.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.14.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.15.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.16.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.17.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.2.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/10.9.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/11.4.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/11.5.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/12.2.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/12.4.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/12.5.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/14.2.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/15.7.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B2.1.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B2.2.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B2.7.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B5.6.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B6.1.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B6.2.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B6.4.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/B6.7.txt | output-data | series_descriptive | 3 | False | 7 | False |
| R1/outputs/04.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/04.7.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/04.8.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/04.9.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/06.1.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/06.2.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/06.3.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/08.3.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/08.5.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/08.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/09.3.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/09.4.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/10.4.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/10.5.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/10.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/10.7.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/10.8.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/11.7.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/12.1.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/12.3.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/13.1.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/13.3.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/13.4.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/13.5.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/13.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/13.7.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/14.5.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/14.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B1.1.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B1.4.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B1.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B1.9.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B2.8.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B3.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B3.8.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B4.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B5.3.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B5.4.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B7.5.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/B7.6.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/F.1.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/F.10.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/F.11.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/F.13.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/F.2.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/F.3.txt | output-data | series_descriptive | 3 | False | 6 | False |
| R1/outputs/F.4.txt | output-data | series_descriptive | 3 | False | 6 | False |


_…ועוד 330 קבצים; הרשימה המלאה ב-data/files_classified.csv_


## 8. סימני עבודה פתוחה (TODO / בתהליך / טיוטה) וקבצים מבוטלים

| path | role | n_open_markers | void |
|---|---|---|---|
| AGENT2_REGISTRY.md | note-draft | 7 | False |
| R2/T2_exact/AGENT_INSTRUCTIONS.md | theory-spec | 7 | False |
| R1/AGENT_INSTRUCTIONS.md | theory-spec | 7 | False |
| R2/T1_definitions/AGENT_INSTRUCTIONS.md | theory-spec | 3 | False |
| AGENT2_FINAL_CONCLUSIONS.md | report | 2 | False |
| agent2_examiner_package/final_pipeline/CHECKLIST.md | theory-spec | 2 | False |
| R2/T3_data/AGENT_INSTRUCTIONS.md | theory-spec | 1 | False |
| agent2_examiner_package/final_pipeline/REPORT_corrected_research.md | report | 1 | False |
| agent2_examiner_package/final_pipeline/results/report_marked.md | report | 1 | False |


קבצים שמסומנים כבטלים/מוחלפים בכותרת: 1: `agent2_examiner_package/final_pipeline/results/stage0_core.json`
