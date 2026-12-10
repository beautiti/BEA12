# דוח ענפים יתומים (Orphan Branches Report)

main = `claude/fervent-knuth-gd0wpk` (ענף ברירת המחדל של המאגר). ענף "יתום" = ענף שאינו אב-קדמון של main ומחזיק קבצים ברמת בשלות פנימית 2 ומעלה, שאין להם עותק זהה בשום מקום ב-main.

## סיכום לפי ענף

| branch | status | ahead | behind | orphan_files | L2 | L3 | L4 | void | main_domains | new_dirs | last_commit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| claude/R1-blind | שורש נפרד | 7 | 98 | 444 | 4 | 432 | 8 | 0 | ניתוח סדרות תיאורי, איבר הזמן, שעונים ולוח שנה, קידוד, דירוג והעתקות חח"ע, חלוקות שלמים ו-q-אנלוגים | (root), R1, R2, agent2_examiner_package, breaks_dependence | 2026-11-13 |
| claude/dazzling-edison-5c0ijv | לא מוזג | 28 | 0 | 138 | 10 | 91 | 37 | 0 | אימות ושחזוריות, מערכות דינמיות בדידות, גאומטריה דיסקרטית של סריג הסימפלקס, תורת המספרים וחשבון מודולרי | simplx | 2026-11-19 |
| simplx | לא מוזג | 25 | 0 | 105 | 5 | 61 | 39 | 0 | אימות ושחזוריות, מערכות דינמיות בדידות, משטרים, מקטעים ונקודות שבר, ביקורת, בקרה וניהול מחקר | simplx | 2026-11-19 |
| claude/festive-brown-05zgwx | לא מוזג | 45 | 0 | 90 | 21 | 47 | 22 | 0 | גאומטריה דיסקרטית של סריג הסימפלקס, קליטת נתונים וקידוד מצב, קמירות ומבנה אפיני, איבר הזמן, שעונים ולוח שנה | s11_alphabet | 2026-11-21 |
| claude/determined-hamilton-qg6l05 | לא מוזג | 8 | 0 | 40 | 13 | 20 | 7 | 2 | הומולוגיית מסלולים וניתוח טופולוגי, ביקורת, בקרה וניהול מחקר, לוגיקה מתמטית ותורת החישוביות, סקירת ספרות ומקורות | research_mapping | 2026-11-21 |
| claude/branch2-scientific-protocol-6m3gms | לא מוזג | 22 | 0 | 34 | 6 | 19 | 9 | 4 | אימות ושחזוריות, מערכות דינמיות בדידות, תורת המידה ומרחבים בדידים, פרוטוקול מחקר ומפרט מוקפא | branch2_direction_report, branch2_protocol_review, s11_corrected, s11_questions, spec_v2, spec_v3 | 2026-11-18 |
| claude/upbeat-brown-osjnq5 | לא מוזג | 4 | 0 | 31 | 6 | 21 | 4 | 0 | קליטת נתונים וקידוד מצב, קמירות ומבנה אפיני, תורת המידה ומרחבים בדידים, טבלאות שכיחות | system_identity | 2026-11-20 |
| claude/blissful-gauss-a9wsla | לא מוזג | 13 | 0 | 29 | 12 | 13 | 4 | 0 | ביקורת, בקרה וניהול מחקר, קליטת נתונים וקידוד מצב, סקירת ספרות ומקורות, אימות ושחזוריות | branch_mapping_report | 2026-11-18 |
| claude/youthful-lamport-vkt3vv | לא מוזג | 3 | 0 | 13 | 4 | 6 | 3 | 0 | איבר הזמן, שעונים ולוח שנה, ביקורת, בקרה וניהול מחקר, תורת הסדר והסריגים, ניתוח חזרות ודפוסים סודרים | investigation8_time_element, literature_review_time | 2026-11-20 |
| claude/upbeat-davinci-lmgylr | לא מוזג | 1 | 0 | 11 | 7 | 4 | 0 | 0 | מערכות דינמיות בדידות, פרוטוקול מחקר ומפרט מוקפא, תורת המספרים וחשבון מודולרי, קליטת נתונים וקידוד מצב | simplx | 2026-11-19 |
| claude/epic-gauss-vc5clg | לא מוזג | 2 | 0 | 7 | 3 | 2 | 2 | 0 | רישום מוקדם ועוצמה סטטיסטית | prereg | 2026-11-20 |
| claude/merge-combinatorial-topological-identities-9u7csw | לא מוזג | 3 | 0 | 5 | 0 | 2 | 3 | 0 | איבר הזמן, שעונים ולוח שנה, תורת המידה ומרחבים בדידים, קמירות ומבנה אפיני | s11_merge_identities | 2026-11-21 |
| claude/simplex-merge-identity-iilny6 | לא מוזג | 1 | 0 | 2 | 0 | 1 | 1 | 0 | גאומטריה דיסקרטית של סריג הסימפלקס | simplex_identity | 2026-11-21 |


## חפיפה בין ענפים יתומים (Jaccard על blobs שאינם ב-main)

זוגות עם חפיפה חיובית; חפיפה גבוהה = אותו קו מחקר בשתי גרסאות (יש למזג אחד מהם, לא את שניהם):

| branch_a | branch_b | jaccard | shared_blobs |
|---|---|---|---|
| claude/dazzling-edison-5c0ijv | simplx | 0.58 | 110 |
| claude/dazzling-edison-5c0ijv | claude/upbeat-davinci-lmgylr | 0.01 | 1 |
| simplx | claude/upbeat-davinci-lmgylr | 0.01 | 1 |
| claude/branch2-scientific-protocol-6m3gms | claude/blissful-gauss-a9wsla | 0.01 | 1 |


_L4 פנימי = מסמך מסכם/קוד מתועד ומורץ שלא מוזג; לפי ההגדרה הוא נשאר ברמה 3 עד שימוזג ל-main._

## ענפים שמוזגו (לא יתומים)

- `claude/brave-brown-zobtpd` — מוזג. 0 גרסאות ישנות של קבצים שהוחלפו מאז ב-main (superseded), לא תוכן אבוד.
- `claude/focused-ramanujan-rznyro` — מוזג. 0 גרסאות ישנות של קבצים שהוחלפו מאז ב-main (superseded), לא תוכן אבוד.
- `claude/hopeful-darwin-6rj5pd` — מוזג. 2 גרסאות ישנות של קבצים שהוחלפו מאז ב-main (superseded), לא תוכן אבוד.
- `claude/nice-pasteur-w3a30u` — מוזג. 0 גרסאות ישנות של קבצים שהוחלפו מאז ב-main (superseded), לא תוכן אבוד.

## פירוט: הקבצים המשמעותיים בכל ענף יתום (רמה 3–4 פנימית, דוחות/קוד/מפרטים)

### `claude/R1-blind` (229 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| agent2_examiner_package/final_pipeline/scripts/render.py | code-core | סקירת ספרות ומקורות | 4.0 | False | 607 | קובץ חדש שאינו ב-main |
| R1/tests/B3.5.py | code-core | תורת הסדר והסריגים | 4.0 | False | 344 | קובץ חדש שאינו ב-main |
| R1/tests/A.1.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 341 | קובץ חדש שאינו ב-main |
| R1/tests/10.11.py | code-core | ניתוח חזרות ודפוסים סודרים | 4.0 | False | 336 | קובץ חדש שאינו ב-main |
| R1/run_all.sh | code-core | ניתוח סדרות תיאורי | 4.0 | False | 216 | קובץ חדש שאינו ב-main |
| agent2_examiner_package/final_pipeline/scripts/check_report.py | code-test | סקירת ספרות ומקורות | 4.0 | False | 98 | קובץ חדש שאינו ב-main |
| breaks_dependence/check_uniform_dependence.py | code-test | חלוקות שלמים ו-q-אנלוגים | 4.0 | False | 92 | קובץ חדש שאינו ב-main |
| agent2_examiner_package/final_pipeline/scripts/check_coverage.py | code-test | אימות ושחזוריות | 4.0 | False | 72 | קובץ חדש שאינו ב-main |
| agent2_examiner_package/final_pipeline/REPORT_corrected_research.md | report | אפיסטמולוגיה ותורת המדידה | 3.0 | False | 958 | קובץ חדש שאינו ב-main |
| agent2_examiner_package/final_pipeline/results/report_marked.md | report | אפיסטמולוגיה ותורת המדידה | 3.0 | False | 958 | קובץ חדש שאינו ב-main |
| agent2_examiner_package/earlier_runs/first_pipeline_scripts/render.py | code-core | סקירת ספרות ומקורות | 3.0 | False | 480 | קובץ חדש שאינו ב-main |
| R1/tests/14.7.py | code-core | תורת הסדר והסריגים | 3.0 | False | 387 | קובץ חדש שאינו ב-main |
| R1/tests/14.8.py | code-core | תורת הסדר והסריגים | 3.0 | False | 382 | קובץ חדש שאינו ב-main |
| R1/tests/11.1.py | code-core | תורת החבורות וסימטריות | 3.0 | False | 362 | קובץ חדש שאינו ב-main |
| R1/tests/15.5.py | code-core | קמירות ומבנה אפיני | 3.0 | False | 357 | קובץ חדש שאינו ב-main |
| R1/tests/09.6.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 356 | קובץ חדש שאינו ב-main |
| R1/tests/09.7.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 355 | קובץ חדש שאינו ב-main |
| R1/tests/09.8.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 355 | קובץ חדש שאינו ב-main |
| R1/tests/B1.5.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 355 | קובץ חדש שאינו ב-main |
| R1/tests/11.8.py | code-core | לוגיקה מתמטית ותורת החישוביות | 3.0 | False | 349 | קובץ חדש שאינו ב-main |
| R1/tests/15.6.py | code-core | מערכות דינמיות בדידות | 3.0 | False | 349 | קובץ חדש שאינו ב-main |
| R1/tests/13.8.py | code-core | מודלי אפס ומבחני ערבוב | 3.0 | False | 348 | קובץ חדש שאינו ב-main |
| R1/tests/13.6.py | code-core | אלגברה ליניארית ומופשטת | 3.0 | False | 347 | קובץ חדש שאינו ב-main |
| R1/tests/02.4.py | code-core | איבר הזמן, שעונים ולוח שנה | 3.0 | False | 345 | קובץ חדש שאינו ב-main |
| R1/tests/B6.5.py | code-core | חלוקות שלמים ו-q-אנלוגים | 3.0 | False | 345 | קובץ חדש שאינו ב-main |
| R1/tests/04.3.py | code-core | מודלי אפס ומבחני ערבוב | 3.0 | False | 344 | קובץ חדש שאינו ב-main |
| R1/tests/11.6.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 344 | קובץ חדש שאינו ב-main |
| R1/tests/14.1.py | code-core | תורת הסדר והסריגים | 3.0 | False | 344 | קובץ חדש שאינו ב-main |
| R1/tests/A.6.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 344 | קובץ חדש שאינו ב-main |
| R1/tests/B2.4.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 3.0 | False | 344 | קובץ חדש שאינו ב-main |
| R1/tests/04.10.py | code-core | איבר הזמן, שעונים ולוח שנה | 3.0 | False | 343 | קובץ חדש שאינו ב-main |
| R1/tests/11.3.py | code-core | תורת החבורות וסימטריות | 3.0 | False | 343 | קובץ חדש שאינו ב-main |
| R1/tests/B6.3.py | code-core | איבר הזמן, שעונים ולוח שנה | 3.0 | False | 343 | קובץ חדש שאינו ב-main |
| R1/tests/02.1.py | code-core | לוגיקה מתמטית ותורת החישוביות | 3.0 | False | 342 | קובץ חדש שאינו ב-main |
| R1/tests/09.5.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 342 | קובץ חדש שאינו ב-main |
| R1/tests/11.4.py | code-core | איבר הזמן, שעונים ולוח שנה | 3.0 | False | 342 | קובץ חדש שאינו ב-main |
| R1/tests/11.5.py | code-core | איבר הזמן, שעונים ולוח שנה | 3.0 | False | 342 | קובץ חדש שאינו ב-main |
| R1/tests/15.3.py | code-core | אלגברה ליניארית ומופשטת | 3.0 | False | 342 | קובץ חדש שאינו ב-main |
| R1/tests/A.5.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 342 | קובץ חדש שאינו ב-main |
| R1/tests/B5.1.py | code-core | ניתוח רגישות וג'קנייף | 3.0 | False | 342 | קובץ חדש שאינו ב-main |

### `claude/dazzling-edison-5c0ijv` (75 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| simplx/deg23/deg23_Q.py | code-core | תורת הגרפים וטופולוגיה דיסקרטית | 4.0 | False | 231 | קובץ חדש שאינו ב-main |
| simplx/spec/spec_numbers.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 167 | קובץ חדש שאינו ב-main |
| simplx/code/c03_promotion.py | code-core | תורת החבורות וסימטריות | 4.0 | False | 164 | קובץ חדש שאינו ב-main |
| simplx/audit/audit_inventory.py | code-test | ביקורת, בקרה וניהול מחקר | 4.0 | False | 163 | קובץ חדש שאינו ב-main |
| simplx/code/c05_criteria.py | code-core | תורת האינפורמציה | 4.0 | False | 155 | קובץ חדש שאינו ב-main |
| simplx/code/lib.py | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 128 | קובץ חדש שאינו ב-main |
| simplx/code/c06_excess_check.py | code-test | תורת המידה ומרחבים בדידים | 4.0 | False | 124 | קובץ חדש שאינו ב-main |
| simplx/audit_two_folders/audit_two_folders.py | code-test | ביקורת, בקרה וניהול מחקר | 4.0 | False | 121 | קובץ חדש שאינו ב-main |
| simplx/code/c01_poly.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 118 | קובץ חדש שאינו ב-main |
| simplx/code/c04_homomesy.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 98 | קובץ חדש שאינו ב-main |
| simplx/code/s04_lattice_closure.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 97 | קובץ חדש שאינו ב-main |
| simplx/code/c02_modular.py | code-core | תורת החבורות וסימטריות | 4.0 | False | 96 | קובץ חדש שאינו ב-main |
| simplx/code/q02_union.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 90 | קובץ חדש שאינו ב-main |
| simplx/decisions/d10_law_with_exceptions.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 90 | קובץ חדש שאינו ב-main |
| simplx/code/c00_assumptions.py | code-core | אפיסטמולוגיה ותורת המדידה | 4.0 | False | 78 | קובץ חדש שאינו ב-main |
| simplx/code/q06_A3.py | code-core | תורת המידה ומרחבים בדידים | 4.0 | False | 75 | קובץ חדש שאינו ב-main |
| simplx/code/q00_boundaries.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 67 | קובץ חדש שאינו ב-main |
| simplx/code/q01_table.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 67 | קובץ חדש שאינו ב-main |
| simplx/code/q09_closure.py | code-core | תורת הסדר והסריגים | 4.0 | False | 62 | קובץ חדש שאינו ב-main |
| simplx/decisions/d03_mod_L31.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 60 | קובץ חדש שאינו ב-main |
| simplx/deg23/REPORT_deg23.md | report | מערכות דינמיות בדידות | 4.0 | False | 52 | קובץ חדש שאינו ב-main |
| simplx/code/q03_time.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 45 | קובץ חדש שאינו ב-main |
| simplx/code/q08_lattice.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 45 | קובץ חדש שאינו ב-main |
| simplx/decisions/d04_Q.py | code-core | תורת המספרים וחשבון מודולרי | 4.0 | False | 45 | קובץ חדש שאינו ב-main |
| simplx/decisions/d06_D37.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 43 | קובץ חדש שאינו ב-main |
| simplx/code/q05_A2.py | code-core | קמירות ומבנה אפיני | 4.0 | False | 42 | קובץ חדש שאינו ב-main |
| simplx/code/s00_data.py | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 38 | קובץ חדש שאינו ב-main |
| simplx/code/make_report.py | code-core | אפיסטמולוגיה ותורת המדידה | 4.0 | False | 37 | קובץ חדש שאינו ב-main |
| simplx/code/q04_A1.py | code-core | משטרים, מקטעים ונקודות שבר | 4.0 | False | 33 | קובץ חדש שאינו ב-main |
| simplx/decisions/d08_sparsity.py | code-core | תורת המידה ומרחבים בדידים | 4.0 | False | 29 | קובץ חדש שאינו ב-main |
| simplx/decisions/d02_dimension_of_state.py | code-core | משטרים, מקטעים ונקודות שבר | 4.0 | False | 28 | קובץ חדש שאינו ב-main |
| simplx/code/q07_otherdays.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 27 | קובץ חדש שאינו ב-main |
| simplx/decisions/d01_names.py | code-core | קידוד, דירוג והעתקות חח"ע | 4.0 | False | 26 | קובץ חדש שאינו ב-main |
| simplx/decisions/d05_weekday_labels.py | code-core | תורת המספרים וחשבון מודולרי | 4.0 | False | 25 | קובץ חדש שאינו ב-main |
| simplx/run_all.sh | code-core | אימות ושחזוריות | 4.0 | False | 23 | קובץ חדש שאינו ב-main |
| simplx/decisions/d07_weight_vector_name.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 16 | קובץ חדש שאינו ב-main |
| simplx/deg23/run.sh | code-core | אימות ושחזוריות | 4.0 | False | 8 | קובץ חדש שאינו ב-main |
| simplx/audit_two_folders/AUDIT_TWO_FOLDERS.md | report | ביקורת, בקרה וניהול מחקר | 3.0 | False | 197 | קובץ חדש שאינו ב-main |
| simplx/code/s02_spaces.py | code-core | משטרים, מקטעים ונקודות שבר | 3.0 | False | 176 | קובץ חדש שאינו ב-main |
| simplx/unified/X1_unified.py | code-core | הומולוגיית מסלולים וניתוח טופולוגי | 3.0 | False | 176 | קובץ חדש שאינו ב-main |


_90 מהקבצים האלה זהים גם בענפים לא-ממוזגים אחרים: claude/upbeat-davinci-lmgylr, simplx_

### `simplx` (57 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| simplx/spec/spec_numbers.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 167 | קובץ חדש שאינו ב-main |
| simplx/code/c03_promotion.py | code-core | תורת החבורות וסימטריות | 4.0 | False | 164 | קובץ חדש שאינו ב-main |
| simplx/audit/audit_inventory.py | code-test | ביקורת, בקרה וניהול מחקר | 4.0 | False | 163 | קובץ חדש שאינו ב-main |
| simplx/code/c05_criteria.py | code-core | תורת האינפורמציה | 4.0 | False | 155 | קובץ חדש שאינו ב-main |
| simplx/structure_Ch/dlib.py | code-core | קידוד, דירוג והעתקות חח"ע | 4.0 | False | 131 | קובץ חדש שאינו ב-main |
| simplx/code/lib.py | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 128 | קובץ חדש שאינו ב-main |
| simplx/code/c06_excess_check.py | code-test | תורת המידה ומרחבים בדידים | 4.0 | False | 124 | קובץ חדש שאינו ב-main |
| simplx/audit_two_folders/audit_two_folders.py | code-test | ביקורת, בקרה וניהול מחקר | 4.0 | False | 121 | קובץ חדש שאינו ב-main |
| simplx/code/c01_poly.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 118 | קובץ חדש שאינו ב-main |
| simplx/code/c04_homomesy.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 98 | קובץ חדש שאינו ב-main |
| simplx/code/s04_lattice_closure.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 97 | קובץ חדש שאינו ב-main |
| simplx/code/c02_modular.py | code-core | תורת החבורות וסימטריות | 4.0 | False | 96 | קובץ חדש שאינו ב-main |
| simplx/code/q02_union.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 90 | קובץ חדש שאינו ב-main |
| simplx/decisions/d10_law_with_exceptions.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 90 | קובץ חדש שאינו ב-main |
| simplx/code/c00_assumptions.py | code-core | אפיסטמולוגיה ותורת המדידה | 4.0 | False | 78 | קובץ חדש שאינו ב-main |
| simplx/structure_Ch/h_structure.py | code-core | אפיסטמולוגיה ותורת המדידה | 4.0 | False | 76 | קובץ חדש שאינו ב-main |
| simplx/code/q06_A3.py | code-core | תורת המידה ומרחבים בדידים | 4.0 | False | 75 | קובץ חדש שאינו ב-main |
| simplx/code/q00_boundaries.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 67 | קובץ חדש שאינו ב-main |
| simplx/code/q01_table.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 67 | קובץ חדש שאינו ב-main |
| simplx/code/q09_closure.py | code-core | תורת הסדר והסריגים | 4.0 | False | 62 | קובץ חדש שאינו ב-main |
| simplx/structure_Ch/c_structure.py | code-core | תורת הסדר והסריגים | 4.0 | False | 62 | קובץ חדש שאינו ב-main |
| simplx/decisions/d03_mod_L31.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 60 | קובץ חדש שאינו ב-main |
| simplx/code/q03_time.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 45 | קובץ חדש שאינו ב-main |
| simplx/code/q08_lattice.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 45 | קובץ חדש שאינו ב-main |
| simplx/decisions/d04_Q.py | code-core | תורת המספרים וחשבון מודולרי | 4.0 | False | 45 | קובץ חדש שאינו ב-main |
| simplx/decisions/d06_D37.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 43 | קובץ חדש שאינו ב-main |
| simplx/code/q05_A2.py | code-core | קמירות ומבנה אפיני | 4.0 | False | 42 | קובץ חדש שאינו ב-main |
| simplx/code/s00_data.py | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 38 | קובץ חדש שאינו ב-main |
| simplx/code/make_report.py | code-core | אפיסטמולוגיה ותורת המדידה | 4.0 | False | 37 | קובץ חדש שאינו ב-main |
| simplx/code/q04_A1.py | code-core | משטרים, מקטעים ונקודות שבר | 4.0 | False | 33 | קובץ חדש שאינו ב-main |
| simplx/decisions/d08_sparsity.py | code-core | תורת המידה ומרחבים בדידים | 4.0 | False | 29 | קובץ חדש שאינו ב-main |
| simplx/decisions/d02_dimension_of_state.py | code-core | משטרים, מקטעים ונקודות שבר | 4.0 | False | 28 | קובץ חדש שאינו ב-main |
| simplx/code/q07_otherdays.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 27 | קובץ חדש שאינו ב-main |
| simplx/decisions/d01_names.py | code-core | קידוד, דירוג והעתקות חח"ע | 4.0 | False | 26 | קובץ חדש שאינו ב-main |
| simplx/decisions/d05_weekday_labels.py | code-core | תורת המספרים וחשבון מודולרי | 4.0 | False | 25 | קובץ חדש שאינו ב-main |
| simplx/run_all.sh | code-core | אימות ושחזוריות | 4.0 | False | 23 | קובץ חדש שאינו ב-main |
| simplx/decisions/d07_weight_vector_name.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 16 | קובץ חדש שאינו ב-main |
| simplx/decisions/run_all.sh | code-core | אימות ושחזוריות | 4.0 | False | 12 | קובץ חדש שאינו ב-main |
| simplx/structure_Ch/run_all.sh | code-core | אימות ושחזוריות | 4.0 | False | 11 | קובץ חדש שאינו ב-main |
| simplx/audit_two_folders/AUDIT_TWO_FOLDERS.md | report | ביקורת, בקרה וניהול מחקר | 3.0 | False | 197 | קובץ חדש שאינו ב-main |


_90 מהקבצים האלה זהים גם בענפים לא-ממוזגים אחרים: claude/dazzling-edison-5c0ijv, claude/upbeat-davinci-lmgylr_

### `claude/festive-brown-05zgwx` (57 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| s11_alphabet/V1_verdicts.py | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 218 | קובץ חדש שאינו ב-main |
| s11_alphabet/A7_skew_product.py | code-core | הומולוגיית מסלולים וניתוח טופולוגי | 4.0 | False | 189 | קובץ חדש שאינו ב-main |
| s11_alphabet/A6_identity.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 167 | קובץ חדש שאינו ב-main |
| s11_alphabet/V6_four_measures/V6_four_measures.py | code-core | תורת המידה ומרחבים בדידים | 4.0 | False | 163 | קובץ חדש שאינו ב-main |
| s11_alphabet/A8a_cloud_4558.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 161 | קובץ חדש שאינו ב-main |
| s11_alphabet/A8b_cloud_31Delta6.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 161 | קובץ חדש שאינו ב-main |
| s11_alphabet/A8c_cloud_31Delta6_C7.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 161 | קובץ חדש שאינו ב-main |
| s11_alphabet/V3_joint_facts.py | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 148 | קובץ חדש שאינו ב-main |
| s11_alphabet/FINAL_ANSWERS.md | report | חלוקות שלמים ו-q-אנלוגים | 4.0 | False | 119 | קובץ חדש שאינו ב-main |
| s11_alphabet/SUMMARY_GEOMETRIC_IDENTITY.md | report | תורת המידה ומרחבים בדידים | 4.0 | False | 100 | קובץ חדש שאינו ב-main |
| s11_alphabet/V2_audit_pasted_answer.py | code-test | קליטת נתונים וקידוד מצב | 4.0 | False | 89 | קובץ חדש שאינו ב-main |
| s11_alphabet/A2_where.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 83 | קובץ חדש שאינו ב-main |
| s11_alphabet/A9_identity_points_transitions.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 83 | קובץ חדש שאינו ב-main |
| s11_alphabet/A0_alphabet.py | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 77 | קובץ חדש שאינו ב-main |
| s11_alphabet/A3_one_vector_law.py | code-test | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 76 | קובץ חדש שאינו ב-main |
| s11_alphabet/A4_mod_L31.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 72 | קובץ חדש שאינו ב-main |
| s11_alphabet/A1_joint_state.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 70 | קובץ חדש שאינו ב-main |
| s11_alphabet/AUDIT_PASTED_ANSWER.md | report | אפיסטמולוגיה ותורת המדידה | 4.0 | False | 68 | קובץ חדש שאינו ב-main |
| s11_alphabet/SUMMARY_JOINT.md | report | מערכות דינמיות בדידות | 4.0 | False | 56 | קובץ חדש שאינו ב-main |
| s11_alphabet/A5_which_mod.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 48 | קובץ חדש שאינו ב-main |
| s11_alphabet/A6b_degree3_relations.py | code-core | תורת הגרפים וטופולוגיה דיסקרטית | 4.0 | False | 19 | קובץ חדש שאינו ב-main |
| s11_alphabet/A6c_week_wraps.py | code-core | תורת הגרפים וטופולוגיה דיסקרטית | 4.0 | False | 18 | קובץ חדש שאינו ב-main |
| s11_alphabet/V16_identity_36D7.py | code-core | קומבינטוריקה מנייתית | 3.0 | False | 72 | קובץ חדש שאינו ב-main |
| s11_alphabet/V10_rank_36D7/V10_rank_36D7.py | code-core | קידוד, דירוג והעתקות חח"ע | 3.0 | False | 55 | קובץ חדש שאינו ב-main |
| s11_alphabet/V14_m_cloud_in_36D7.py | code-core | קמירות ומבנה אפיני | 3.0 | False | 53 | קובץ חדש שאינו ב-main |
| s11_alphabet/V8_sum36_question.py | code-core | קומבינטוריקה מנייתית | 3.0 | False | 50 | קובץ חדש שאינו ב-main |
| s11_alphabet/V17_36D7_criteria.py | code-core | קמירות ומבנה אפיני | 3.0 | False | 49 | קובץ חדש שאינו ב-main |
| s11_alphabet/V9_append_C_question.py | code-core | תורת החבורות וסימטריות | 3.0 | False | 45 | קובץ חדש שאינו ב-main |
| s11_alphabet/V15_ambient_invariants.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 3.0 | False | 40 | קובץ חדש שאינו ב-main |
| s11_alphabet/V13_which_step_is_affine.py | code-test | אלגברה ליניארית ומופשטת | 3.0 | False | 38 | קובץ חדש שאינו ב-main |
| s11_alphabet/V4_check_three_component_premise.py | code-test | קמירות ומבנה אפיני | 3.0 | False | 35 | קובץ חדש שאינו ב-main |
| s11_alphabet/V11_space_change_question.py | code-core | קומבינטוריקה מנייתית | 3.0 | False | 26 | קובץ חדש שאינו ב-main |
| s11_alphabet/check_1to1.py | code-test | אימות ושחזוריות | 3.0 | False | 25 | קובץ חדש שאינו ב-main |
| s11_alphabet/V7_merge_C_check.py | code-test | קליטת נתונים וקידוד מצב | 3.0 | False | 24 | קובץ חדש שאינו ב-main |
| s11_alphabet/V5_element_components.py | code-core | קליטת נתונים וקידוד מצב | 3.0 | False | 18 | קובץ חדש שאינו ב-main |
| s11_alphabet/run_all.sh | code-core | משטרים, מקטעים ונקודות שבר | 3.0 | False | 12 | קובץ חדש שאינו ב-main |
| s11_alphabet/ANSWERS_STANDARD.md | theory-spec | סקירת ספרות ומקורות | 2.0 | False | 210 | קובץ חדש שאינו ב-main |
| s11_alphabet/README.md | readme | משטרים, מקטעים ונקודות שבר | 2.0 | False | 129 | קובץ חדש שאינו ב-main |
| s11_alphabet/ANSWER_36D7_STANDARD.md | theory-spec | סקירת ספרות ומקורות | 2.0 | False | 123 | קובץ חדש שאינו ב-main |
| s11_alphabet/IDENTITY_SKEW.md | theory-spec | תורת המידה ומרחבים בדידים | 2.0 | False | 119 | קובץ חדש שאינו ב-main |

### `claude/determined-hamilton-qg6l05` (23 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| research_mapping/reports/ORPHAN_BRANCHES_REPORT.md | report | ביקורת, בקרה וניהול מחקר | 4.0 | True | 343 | קובץ חדש שאינו ב-main |
| research_mapping/topology/topology_per_population.py | code-core | הומולוגיית מסלולים וניתוח טופולוגי | 4.0 | False | 259 | קובץ חדש שאינו ב-main |
| research_mapping/topology/render_report.py | code-core | הומולוגיית מסלולים וניתוח טופולוגי | 4.0 | False | 138 | קובץ חדש שאינו ב-main |
| research_mapping/s11_identity/rerun_s11_and_charts.py | code-core | לוגיקה מתמטית ותורת החישוביות | 4.0 | False | 110 | קובץ חדש שאינו ב-main |
| research_mapping/verification/verify_merge_claims_S11.py | code-test | אלגברה ליניארית ומופשטת | 4.0 | False | 63 | קובץ חדש שאינו ב-main |
| research_mapping/reports/GAPS_REPORT.md | report | ניתוח רגישות וג'קנייף | 4.0 | True | 52 | קובץ חדש שאינו ב-main |
| research_mapping/verification/reproduce_adhoc_checks.py | code-test | הומולוגיית מסלולים וניתוח טופולוגי | 4.0 | False | 43 | קובץ חדש שאינו ב-main |
| research_mapping/topology/TOPOLOGY_REPORT.md | report | הומולוגיית מסלולים וניתוח טופולוגי | 3.0 | False | 697 | קובץ חדש שאינו ב-main |
| research_mapping/scripts/06_validate_classifier.py | code-test | הערכת חיזוי מחוץ למדגם | 3.0 | False | 96 | קובץ חדש שאינו ב-main |
| research_mapping/recommendation6/arxiv_verify.py | code-test | סקירת ספרות ומקורות | 3.0 | False | 26 | קובץ חדש שאינו ב-main |
| research_mapping/scripts/05_maturity_reports.py | code-core | ביקורת, בקרה וניהול מחקר | 2.0 | False | 541 | קובץ חדש שאינו ב-main |
| research_mapping/scripts/01_inventory_extract.py | code-core | ביקורת, בקרה וניהול מחקר | 2.0 | False | 436 | קובץ חדש שאינו ב-main |
| research_mapping/scripts/04_embed_classify_cluster.py | code-core | ביקורת, בקרה וניהול מחקר | 2.0 | False | 188 | קובץ חדש שאינו ב-main |
| research_mapping/scripts/taxonomy.py | code-core | ניתוח חזרות ודפוסים סודרים | 2.0 | False | 170 | קובץ חדש שאינו ב-main |
| research_mapping/s11_identity/IDENTITY_AND_CHARTS.md | theory-spec | גאומטריה דיסקרטית של סריג הסימפלקס | 2.0 | False | 135 | קובץ חדש שאינו ב-main |
| research_mapping/scripts/03_depgraph.py | code-core | תורת הגרפים וטופולוגיה דיסקרטית | 2.0 | False | 110 | קובץ חדש שאינו ב-main |
| research_mapping/reports/CLUSTERS.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 94 | קובץ חדש שאינו ב-main |
| research_mapping/topology/DEFINITIONS.md | theory-spec | הומולוגיית מסלולים וניתוח טופולוגי | 2.0 | False | 55 | קובץ חדש שאינו ב-main |
| research_mapping/verification/MERGE_CLAIMS_S11.md | theory-spec | לוגיקה מתמטית ותורת החישוביות | 2.0 | False | 34 | קובץ חדש שאינו ב-main |
| research_mapping/recommendation6/MERGE_PLAN.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 31 | קובץ חדש שאינו ב-main |
| research_mapping/recommendation6/SOURCES_VERIFICATION.md | theory-spec | סקירת ספרות ומקורות | 2.0 | False | 26 | קובץ חדש שאינו ב-main |
| research_mapping/scripts/02_cloc.sh | code-core | ביקורת, בקרה וניהול מחקר | 2.0 | False | 17 | קובץ חדש שאינו ב-main |
| research_mapping/run_all.sh | code-core | ביקורת, בקרה וניהול מחקר | 2.0 | False | 14 | קובץ חדש שאינו ב-main |

### `claude/branch2-scientific-protocol-6m3gms` (18 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| branch2_protocol_review/REPORT_v2.md | report | ביקורת, בקרה וניהול מחקר | 4.0 | True | 432 | קובץ חדש שאינו ב-main |
| spec_v2/build_spec.py | code-core | פרוטוקול מחקר ומפרט מוקפא | 4.0 | False | 309 | קובץ חדש שאינו ב-main |
| branch2_direction_report/REPORT_DIRECTION.md | report | סקירת ספרות ומקורות | 4.0 | False | 296 | קובץ חדש שאינו ב-main |
| branch2_protocol_review/verify_report_claims.py | code-test | ביקורת, בקרה וניהול מחקר | 4.0 | False | 198 | קובץ חדש שאינו ב-main |
| branch2_direction_report/build_direction_disposition.py | code-core | מערכות דינמיות בדידות | 4.0 | True | 85 | קובץ חדש שאינו ב-main |
| spec_v2/build_disposition.py | code-core | תורת הגרפים וטופולוגיה דיסקרטית | 4.0 | False | 45 | קובץ חדש שאינו ב-main |
| s11_corrected/facts/d_weekday_facts.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 36 | קובץ חדש שאינו ב-main |
| branch2_direction_report/facts_fds_embedding.py | code-core | מערכות דינמיות בדידות | 4.0 | False | 20 | קובץ חדש שאינו ב-main |
| branch2_direction_report/facts_identifiability.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 19 | קובץ חדש שאינו ב-main |
| s11_questions/s11_operator_tests.py | code-test | מערכות דינמיות בדידות | 3.0 | False | 164 | קובץ חדש שאינו ב-main |
| s11_questions/s11_questions_space.py | code-core | תורת המידה ומרחבים בדידים | 3.0 | False | 97 | קובץ חדש שאינו ב-main |
| spec_v2/spec_check.py | code-test | פרוטוקול מחקר ומפרט מוקפא | 3.0 | False | 60 | קובץ חדש שאינו ב-main |
| s11_questions/space_level_facts.py | code-core | גאומטריה דיסקרטית של סריג הסימפלקס | 3.0 | False | 18 | קובץ חדש שאינו ב-main |
| spec_v2/spec_v2.json | theory-spec | ניתוח רגישות וג'קנייף | 2.0 | False | 1216 | קובץ חדש שאינו ב-main |
| spec_v2/SPEC_v2_CHECKS.md | theory-spec | פרוטוקול מחקר ומפרט מוקפא | 2.0 | False | 1137 | קובץ חדש שאינו ב-main |
| s11_corrected/PROTOCOL_PER_QUESTION.md | theory-spec | תורת המידה ומרחבים בדידים | 2.0 | False | 524 | קובץ חדש שאינו ב-main |
| s11_corrected/s11_corrected_analysis.py | code-core | מערכות דינמיות בדידות | 2.0 | False | 224 | קובץ חדש שאינו ב-main |
| spec_v3/SPEC_v3.md | theory-spec | פרוטוקול מחקר ומפרט מוקפא | 2.0 | True | 105 | קובץ חדש שאינו ב-main |


_1 מהקבצים האלה זהים גם בענפים לא-ממוזגים אחרים: claude/blissful-gauss-a9wsla_

### `claude/upbeat-brown-osjnq5` (15 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| system_identity/identity.py | code-core | קמירות ומבנה אפיני | 4.0 | False | 388 | קובץ חדש שאינו ב-main |
| system_identity/package/code/10_identity.py | code-core | קמירות ומבנה אפיני | 4.0 | False | 388 | קובץ חדש שאינו ב-main |
| system_identity/REPORT.md | report | תורת המידה ומרחבים בדידים | 4.0 | False | 167 | קובץ חדש שאינו ב-main |
| system_identity/package/run_all.sh | code-core | קליטת נתונים וקידוד מצב | 4.0 | False | 13 | קובץ חדש שאינו ב-main |
| system_identity/package/code/13_exact_facts.py | code-core | קליטת נתונים וקידוד מצב | 3.0 | False | 35 | קובץ חדש שאינו ב-main |
| system_identity/package/code/04_xlsx_types_check.py | code-test | קליטת נתונים וקידוד מצב | 3.0 | False | 19 | קובץ חדש שאינו ב-main |
| system_identity/package/code/08_census_quick.py | code-core | טבלאות שכיחות | 3.0 | False | 18 | קובץ חדש שאינו ב-main |
| system_identity/package/code/09_week_regime_explore.py | code-core | טבלאות שכיחות | 3.0 | False | 16 | קובץ חדש שאינו ב-main |
| system_identity/package/code/07_loader_final.py | code-core | קליטת נתונים וקידוד מצב | 3.0 | False | 13 | קובץ חדש שאינו ב-main |
| system_identity/package/code/06_xlsx_column_types.py | code-core | קליטת נתונים וקידוד מצב | 3.0 | False | 6 | קובץ חדש שאינו ב-main |
| system_identity/package/code/11_identity_stubbed_section7_test.py | code-test | דחיסה ואורך תיאור | 3.0 | False | 6 | קובץ חדש שאינו ב-main |
| system_identity/META_COGNITION.md | theory-spec | תורת המידה ומרחבים בדידים | 2.0 | False | 149 | קובץ חדש שאינו ב-main |
| system_identity/FACTS_MAP.md | theory-spec | משטרים, מקטעים ונקודות שבר | 2.0 | False | 81 | קובץ חדש שאינו ב-main |
| system_identity/JOINT_IDENTITY.md | theory-spec | תורת המידה ומרחבים בדידים | 2.0 | False | 48 | קובץ חדש שאינו ב-main |
| system_identity/package/README.md | readme | תורת האוטומטים וזיהוי מערכות | 2.0 | False | 21 | קובץ חדש שאינו ב-main |

### `claude/blissful-gauss-a9wsla` (20 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| branch_mapping_report/evidence_reruns/branch2_build_ledger.py | code-core | לוגיקה מתמטית ותורת החישוביות | 4.0 | False | 329 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_erules_mdl.py | code-core | הערכת חיזוי מחוץ למדגם | 4.0 | False | 28 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_t13_identity.py | code-core | ביקורת, בקרה וניהול מחקר | 4.0 | False | 16 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_modsync.py | code-core | ביקורת, בקרה וניהול מחקר | 4.0 | False | 8 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_recheck.py | code-test | קליטת נתונים וקידוד מצב | 3.0 | False | 101 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_build_coverage.py | code-test | אימות ושחזוריות | 3.0 | False | 43 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_segment_bounds.py | code-core | משטרים, מקטעים ונקודות שבר | 3.0 | False | 33 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_full4558_check.py | code-test | קליטת נתונים וקידוד מצב | 3.0 | False | 16 | קובץ חדש שאינו ב-main |
| branch_mapping_report/02_brave-brown_ALL_CHECKS.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 2577 | קובץ חדש שאינו ב-main |
| branch_mapping_report/BRANCH_MAPPING_REPORT_ALL_5_BRANCHES.md | report | ביקורת, בקרה וניהול מחקר | 2.0 | False | 687 | קובץ חדש שאינו ב-main |
| branch_mapping_report/02_brave-brown_PROPER_PROTOCOL_2026.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 391 | קובץ חדש שאינו ב-main |
| branch_mapping_report/02_brave-brown_FULL_178_FILES.md | theory-spec | טבלאות שכיחות | 2.0 | False | 293 | קובץ חדש שאינו ב-main |
| branch_mapping_report/02_brave-brown-zobtpd_CHECK_BY_CHECK.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 248 | קובץ חדש שאינו ב-main |
| branch_mapping_report/02_brave-brown_COVERAGE_178.md | theory-spec | טבלאות שכיחות | 2.0 | False | 207 | קובץ חדש שאינו ב-main |
| branch_mapping_report/03_nice-pasteur-w3a30u.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 116 | קובץ חדש שאינו ב-main |
| branch_mapping_report/05_R1-blind.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 113 | קובץ חדש שאינו ב-main |
| branch_mapping_report/00_INDEX.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 84 | קובץ חדש שאינו ב-main |
| branch_mapping_report/00_CRITERIA.md | theory-spec | סקירת ספרות ומקורות | 2.0 | False | 51 | קובץ חדש שאינו ב-main |
| branch_mapping_report/02_brave-brown-zobtpd.md | theory-spec | ביקורת, בקרה וניהול מחקר | 2.0 | False | 40 | קובץ חדש שאינו ב-main |
| branch_mapping_report/evidence_reruns/branch2_poset_extrema.py | code-core | קליטת נתונים וקידוד מצב | 2.0 | False | 19 | קובץ חדש שאינו ב-main |


_1 מהקבצים האלה זהים גם בענפים לא-ממוזגים אחרים: claude/branch2-scientific-protocol-6m3gms_

### `claude/youthful-lamport-vkt3vv` (9 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| investigation8_time_element/te_run.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 517 | קובץ חדש שאינו ב-main |
| investigation8_time_element/te_render.py | code-core | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 266 | קובץ חדש שאינו ב-main |
| investigation8_time_element/te_check.py | code-test | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 54 | קובץ חדש שאינו ב-main |
| investigation8_time_element/te_tests.py | code-test | איבר הזמן, שעונים ולוח שנה | 3.0 | False | 78 | קובץ חדש שאינו ב-main |
| investigation8_time_element/run.sh | code-core | ביקורת, בקרה וניהול מחקר | 3.0 | False | 8 | קובץ חדש שאינו ב-main |
| investigation8_time_element/REPORT.md | report | תורת הסדר והסריגים | 2.0 | False | 240 | קובץ חדש שאינו ב-main |
| investigation8_time_element/results/REPORT_marked.md | report | תורת הסדר והסריגים | 2.0 | False | 240 | קובץ חדש שאינו ב-main |
| investigation8_time_element/te_lib.py | code-core | איבר הזמן, שעונים ולוח שנה | 2.0 | False | 236 | קובץ חדש שאינו ב-main |
| literature_review_time/VERIFIED_QUOTES.md | theory-spec | ניתוח חזרות ודפוסים סודרים | 2.0 | False | 34 | קובץ חדש שאינו ב-main |

### `claude/upbeat-davinci-lmgylr` (7 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| simplx/lib.py | code-core | תורת המספרים וחשבון מודולרי | 2.0 | False | 327 | קובץ חדש שאינו ב-main |
| simplx/s02_space_S11.py | code-core | הומולוגיית מסלולים וניתוח טופולוגי | 2.0 | False | 224 | קובץ חדש שאינו ב-main |
| simplx/CHECKLISTS.md | theory-spec | פרוטוקול מחקר ומפרט מוקפא | 2.0 | False | 148 | קובץ חדש שאינו ב-main |
| simplx/s04_affine_degrees.py | code-core | מערכות דינמיות בדידות | 2.0 | False | 112 | קובץ חדש שאינו ב-main |
| simplx/s01_regimes.py | code-core | מערכות דינמיות בדידות | 2.0 | False | 110 | קובץ חדש שאינו ב-main |
| simplx/s03_weekday.py | code-core | מערכות דינמיות בדידות | 2.0 | False | 63 | קובץ חדש שאינו ב-main |
| simplx/s00_data.py | code-core | קליטת נתונים וקידוד מצב | 2.0 | False | 42 | קובץ חדש שאינו ב-main |


_1 מהקבצים האלה זהים גם בענפים לא-ממוזגים אחרים: claude/dazzling-edison-5c0ijv, simplx_

### `claude/epic-gauss-vc5clg` (5 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| prereg/reproduce.sh | code-test | רישום מוקדם ועוצמה סטטיסטית | 4.0 | False | 32 | קובץ חדש שאינו ב-main |
| prereg/freeze.sh | code-core | רישום מוקדם ועוצמה סטטיסטית | 4.0 | False | 10 | קובץ חדש שאינו ב-main |
| prereg/PREREGISTRATION.md | theory-spec | רישום מוקדם ועוצמה סטטיסטית | 2.0 | False | 170 | קובץ חדש שאינו ב-main |
| prereg/power.py | code-core | רישום מוקדם ועוצמה סטטיסטית | 2.0 | False | 58 | קובץ חדש שאינו ב-main |
| prereg/QUESTIONS.md | theory-spec | רישום מוקדם ועוצמה סטטיסטית | 2.0 | False | 40 | קובץ חדש שאינו ב-main |

### `claude/merge-combinatorial-topological-identities-9u7csw` (3 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| s11_merge_identities/REPORT.md | report | קמירות ומבנה אפיני | 4.0 | False | 252 | קובץ חדש שאינו ב-main |
| s11_merge_identities/time_audit.py | code-test | איבר הזמן, שעונים ולוח שנה | 4.0 | False | 88 | קובץ חדש שאינו ב-main |
| s11_merge_identities/verify_all.py | code-test | תורת המידה ומרחבים בדידים | 4.0 | False | 85 | קובץ חדש שאינו ב-main |

### `claude/simplex-merge-identity-iilny6` (1 קבצי מחקר)

| path | role | domain_he | level_intrinsic | void | lines | kind |
|---|---|---|---|---|---|---|
| simplex_identity/verify_36D7.py | code-test | גאומטריה דיסקרטית של סריג הסימפלקס | 4.0 | False | 140 | קובץ חדש שאינו ב-main |

