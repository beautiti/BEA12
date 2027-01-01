# יומן רישום מסמכים — `analysis_scripts/`

> לכל קובץ: מה הוא, אילו נתונים יש בו, ממה הוא תלוי ומה הוא מייצר.
> מקרא: ☑ = התקבל · ☐ = חסר

---

## 0. סטטוס

| מנה | תאריך | מה התקבל |
|---|---|---|
| 1 | 2026-11-10 | 10 קבצים: README ו־9 סקריפטים |
| 2 | 2026-11-10 | 9 קבצים: 5 סקריפטים ו־4 לוגים מקוריים |
| 3 | 2026-11-10 | 7 קבצים: 4 קובצי נתונים, 2 קובצי צירופים, `run_all.sh` |
| — | 2026-11-10 | נוצרו 5 קבצים: `PASS.md`, `FAIL.md`, `SYNTHESIS.md`, `DOMAINS.md`, `GAPS.md` |
| 4 | 2026-11-10 | 10 קבצי CSV על הקובץ המלא (4,558 שורות), נשמרו ב־`full_4558/` |
| 5 | 2026-11-10 | 10 קבצי CSV נוספים על הקובץ המלא, נשמרו ב־`full_4558/` |
| 6 | 2026-11-10 | קובץ אחד: `z_and_dz_comprehensive_dynamics.csv` (4,558 שורות), נשמר ב־`full_4558/` |
| 7 | 2026-11-10 | קובץ md אחד (אוטוקורלציות בפיגורים 1–20) וטקסט שהודבק בצ'אט, נשמר כקובץ. שניהם ב־`full_4558/` |
| 8 | 2026-11-10 | 3 קטעי טקסט שהודבקו בצ'אט, נשמרו כ־3 קבצים ב־`full_4558/` |

סה״כ: 52 קבצים שהתקבלו (26 במנות 1–3, 20 במנות 4–5, 1 במנה 6, 2 במנה 7 ו־3 במנה 8; 4 מהם טקסט מודבק) ו־5 קבצים שנוצרו. ב־20 הקבצים של מנות 4–5 יש 11 תכנים שונים, כי 9 קבצים הם עותקים זהים. הקידומת שנוספה בהעלאה הוסרה משמות הקבצים (למשל `6a27d71e-math_axioms.py` נשמר כ־`math_axioms.py`).

---

## 1. רשימת הקבצים

| # | קובץ | מנה | סוג | שורות | בייטים | sha256 (16 תווים ראשונים) |
|---|---|---|---|---|---|---|
| 1 | README.md | 1 | תיעוד | 37 | 2,614 | `aca6ee59a8f0d536` |
| 2 | verify_structure.py | 1 | סקריפט | 193 | 9,755 | `3a771bfabb482d32` |
| 3 | structure_tests.py | 1 | סקריפט | 176 | 10,199 | `05ed3fa621fc31ab` |
| 4 | structure_log.py | 1 | סקריפט | 116 | 8,887 | `bdc4fe60798090ce` |
| 5 | recheck_table.py | 1 | סקריפט | 63 | 5,080 | `34e301012e0fef2c` |
| 6 | math_structure.py | 1 | סקריפט | 113 | 8,326 | `77862def90512eb5` |
| 7 | math_axioms.py | 1 | סקריפט | 189 | 14,548 | `acc6b20672ced6a7` |
| 8 | why_329.py | 1 | סקריפט | 27 | 1,790 | `10c53eb109d64fe6` |
| 9 | verify_answers.py | 1 | סקריפט | 109 | 6,070 | `8dafdf50d9753205` |
| 10 | filter_enum.py | 1 | סקריפט | 65 | 3,596 | `fa2c33b333d197b6` |
| 11 | constraints.py | 2 | סקריפט | 131 | 10,250 | `19920553d75b7147` |
| 12 | chi_D.py | 2 | סקריפט | 87 | 4,269 | `ded3a726e5140704` |
| 13 | answer4q.py | 2 | סקריפט | 26 | 1,838 | `100dba2eefce7485` |
| 14 | facts4q.py | 2 | סקריפט | 24 | 1,763 | `a2de6dbb8a6fbc72` |
| 15 | codec/verify_codec.py | 2 | סקריפט | 264 | 13,980 | `452aaf5261d74b49` |
| 16 | expected_logs/math_axioms.txt | 2 | לוג | 98 | 8,001 | `abb402e9fc0b6d34` |
| 17 | expected_logs/filter_enum.txt | 2 | לוג | 29 | 1,805 | `9343a99bad314ffb` |
| 18 | expected_logs/structure_log.txt | 2 | לוג | 98 | 6,274 | `e8863e8f7c094579` |
| 19 | expected_logs/codec_file_order.txt | 2 | לוג | 125 | 11,069 | `4ffbf05a98873a11` |
| 20 | uploads/d20451ca-table7_sorted.csv | 3 | נתונים | 329 | 15,419 | `0e4f1c1232bfd44b` |
| 21 | uploads/966b16f7-table_____________.csv | 3 | נתונים | 329 | 7,640 | `5721fc901273162a` |
| 22 | uploads/edc8af2e-C1.xlsx | 3 | נתונים | — | 131,124 | `025bbb3b26c67555` |
| 23 | uploads/61d7427c-order_statistics_7.xlsx | 3 | נתונים | — | 32,716 | `2228feeeefe86956` |
| 24 | uploads/combinations_QWERTYABC.csv | 3 | נתונים | 329 | 6,432 | `c426f661e2af6cb1` |
| 25 | uploads/combinations_QWERTYABC_sorted.csv | 3 | נתונים | 329 | 6,432 | `44d3430e3fbc109a` |
| 26 | run_all.sh | 3 | סקריפט הרצה | 21 | 1,171 | `925ff879373b38c6` |
| 27 | PASS.md | נוצר | ריכוז | 260 | 25,400 | `5297413dcac06d44` |
| 28 | FAIL.md | נוצר | ריכוז | 56 | 5,540 | `d2be34585c8a43e0` |
| 29 | SYNTHESIS.md | נוצר | תמונה מסכמת | 101 | 7,180 | `ee8f81de53b5a829` |
| 30 | DOMAINS.md | נוצר | מפת תחומים | 122 | 9,011 | `1599d8b1840c1863` |
| 31 | GAPS.md | נוצר | הצלבה מול מסמך חיצוני | 142 | 8,987 | `c9b11039c180668e` |
| 32 | full_4558/final_overall_transition_rules.csv | 4 | נתונים | 3 | 443 | `fdfab9d9c394a0d9` |
| 33 | full_4558/final_transition_rules_by_column.csv | 4 | נתונים | 8 | 750 | `9a4a6f8aaa590fcd` |
| 34 | full_4558/cross_correlation_spearman_full.csv | 4 | נתונים | 8 | 875 | `7fc014aca3dbb92c` |
| 35 | full_4558/final_spearman_correlation_matrix.csv | 4 | נתונים | 8 | 875 | `7fc014aca3dbb92c` (זהה ל־34) |
| 36 | full_4558/cross_correlation_pearson_full.csv | 4 | נתונים | 8 | 869 | `d4498abf911ead13` |
| 37 | full_4558/final_pearson_correlation_matrix.csv | 4 | נתונים | 8 | 869 | `d4498abf911ead13` (זהה ל־36) |
| 38 | full_4558/descriptive_statistics.csv | 4 | נתונים | 8 | 518 | `69be3cdb2c5aa726` |
| 39 | full_4558/final_descriptive_statistics.csv | 4 | נתונים | 8 | 518 | `69be3cdb2c5aa726` (זהה ל־38) |
| 40 | full_4558/final_lag_autocorrelations_1_20.csv | 4 | נתונים | 21 | 3,340 | `a1cd4de4e8da9f49` |
| 41 | full_4558/complete_fft_spectrum_4558.csv | 4 | נתונים | 2,281 | 309,749 | `c55f2db65f6d9599` |
| 42 | full_4558/transition_rules_by_column.csv | 5 | נתונים | 8 | 107 | `99855bce1a18146c` |
| 43 | full_4558/time_trend_correlations.csv | 5 | נתונים | 9 | 223 | `31e04b904a264da6` |
| 44 | full_4558/time_trend_correlations_full.csv | 5 | נתונים | 9 | 223 | `31e04b904a264da6` (זהה ל־43) |
| 45 | full_4558/transition_regression_parameters.csv | 5 | נתונים | 4 | 289 | `a5ce9d7bc0e9b02e` |
| 46 | full_4558/overall_transition_rules_summary.csv | 5 | נתונים | 5 | 355 | `e1df0362aae5963f` |
| 47 | full_4558/pearson_correlation_matrix.csv | 5 | נתונים | 8 | 869 | `d4498abf911ead13` (זהה ל־36, 37) |
| 48 | full_4558/spearman_correlation_matrix.csv | 5 | נתונים | 8 | 875 | `7fc014aca3dbb92c` (זהה ל־34, 35) |
| 49 | full_4558/lag_autocorrelations_1_20.csv | 5 | נתונים | 21 | 3,340 | `a1cd4de4e8da9f49` (זהה ל־40) |
| 50 | full_4558/total_lag_autocorrelations.csv | 5 | נתונים | 21 | 3,340 | `a1cd4de4e8da9f49` (זהה ל־40) |
| 51 | full_4558/total_lag_autocorrelations_full.csv | 5 | נתונים | 21 | 3,340 | `a1cd4de4e8da9f49` (זהה ל־40) |
| 52 | full_4558/z_and_dz_comprehensive_dynamics.csv | 6 | נתונים | 4,559 | 185,144 | `f510dbf928aa1dc0` |
| 53 | full_4558/Full_Chronological_Lag_Autocorrelations_Lags_1_20.md | 7 | מסמך | 42 | 3,380 | `bab07048776110ee` |
| 54 | full_4558/pasted_z_dz_dynamics_and_transition_rules.md | 7 | טקסט מודבק | 28 | 2,468 | `7dd61dd735a9c94c` |
| 55 | full_4558/pasted_answers_4_questions.md | 8 | טקסט מודבק | 17 | 2,800 | `96d621074db53c8b` |
| 56 | full_4558/pasted_formulas_7_components.md | 8 | טקסט מודבק | 36 | 3,232 | `215ed7db844c7b89` |
| 57 | full_4558/pasted_tightenings_and_meta_mechanisms.md | 8 | טקסט מודבק | 13 | 2,575 | `53955550751acfeb` |

---

## 2. צ׳קליסט: הנתונים שיש בכל קובץ

### 1) README.md
- [x] הוראת הרצה: `bash run_all.sh`. תלויות: Python 3, pandas, numpy, openpyxl
- [x] טבלה של 6 קובצי קלט בתיקייה `uploads/`
- [x] טבלה של 14 סקריפטים: סדר הרצה, קלט, פלט ותוצאה
- [x] שני FAIL מתועדים: `verify_answers` בדיקה 4-SIEVE, `verify_codec` בדיקה 52

### 2) verify_structure.py
- **קלט:** 2 קובצי CSV ו־2 קובצי XLSX מ־`uploads/` · **פלט:** `facts.json`
- [x] מספר שורות, זהות בין 4 קובצי המקור, ערכים חסרים, שורות שונות זו מזו
- [x] סטטיסטיקה לכל עמודה: מינימום, מקסימום, מספר ערכים שונים, סכום, ממוצע, חציון
- [x] שרשרת CDF, שרשרת דרגות, טבלת שכיחות 37×6
- [x] תמיכה משותפת לזוגות עמודות, ABC מול כל עמודה
- [x] מטריצות Pearson ו־Spearman, ערכים עצמיים, דרגת המטריצה
- [x] התפלגות pos(ABC), חפיפה בין זוגות שורות

### 3) structure_tests.py
- **קלט:** 2 קובצי CSV ו־C1.xlsx · **פלט:** `tests.json`
- [x] 342 תת־קבוצות מחיקה: 328 שורות בודדות, 10 בלוקים, 4 חצאים
- [x] ייצוגים: עמודות מוחלפות, בדיקות Excel, S1..S7, Spearman, Kendall, מראה, פערים, וקטור אינצידנס
- [x] ספירות Kendall ותרומת כל שורה ל־Pearson
- [x] ביטים ואנטרופיות
- [x] יציבות סימן הקורלציות

### 4) structure_log.py
- **קלט:** CSV, `facts.json`, `tests.json`, `constraints.json`
- [x] חלק 1, מבנה · חלק 2, אילוצים P1–P3, D1–D11, G1–G3 · חלק 3, חוקים A3, A4, E1–E7

### 5) recheck_table.py
- **קלט:** table7_sorted.csv
- [x] ערכים צפויים ל־D1–D11 ול־G1–G3, מול ערכים מחושבים מחדש

### 6) math_structure.py
- **קלט:** table7_sorted.csv · **פלט:** `math.json`
- [x] מנייה מלאה של Δ (C(37,6) = 2,324,784), ביג׳קציות, התפלגות לכל מקום
- [x] D5, D6, D7, D10 על כל D. פירוק ביטים
- [x] D1–D11 ו־G1–G3 על 328 השורות

### 7) math_axioms.py
- **קלט:** table7_sorted.csv · **פלט:** `axioms.json`
- [x] G-SHAPE (סימפלקס, 7 קודקודים, נפח, Ehrhart)
- [x] אקסיומות AX1–AX4 וחוקים L1–L4

### 8) why_329.py
- **קלט:** table7_sorted.csv
- [x] המיפוי f על z, ערכי Δz, מבחן קדימה (4 כללים)

### 9) verify_answers.py
- **קלט:** table7_sorted.csv
- [x] שני מימושים של סדר z: נוסחה, ומעבר מלא על כל המרחב
- [x] בדיקות לתשובות 1–6: χ_D, המשך משורה 328, לולאה, מסננת, מונה, מיון

### 10) filter_enum.py
- **קלט:** table7_sorted.csv
- [x] מסננים F0 ו־F1, מנייה לקסיקוגרפית מלאה, בדיקה ב־6 סדרי מנייה

### 11) constraints.py
- **קלט:** table7_sorted.csv (כולל העמודה `row`) · **פלט:** `constraints.json`
- [x] P1–P3, D1–D11: ניסוח, גזירה, שורות שבהן האילוץ הדוק, שרידות, ייצוגים
- [x] G1–G3, E1–E7, טבלת ביטים

### 12) chi_D.py
- **קלט:** שורה בודדת, או `--file` עם קובץ CSV, או `--count`
- [x] פונקציית החוקיות χ_D, מצבים `--strict` ו־`--observed`

### 13) answer4q.py
- **קלט:** table7_sorted.csv
- [x] Q1: f · Q2: ערכי Δz ומחזוריות · Q3: שמורות ושרשרת קינון · Q4: סדרים

### 14) facts4q.py
- **קלט:** table7_sorted.csv
- [x] F1–F4: עובדות על z ועל Δz

### 15) codec/verify_codec.py
- **קלט:** קובץ צירופים (`--outdir` אופציונלי)
- [x] דירוג colex ו־lex, קידוד ופענוח, גדלים, השוואה ל־gzip, bz2 ו־xz

### 16) expected_logs/math_axioms.txt
- [x] פלט של math_axioms.py: 74 בדיקות, 74 PASS

### 17) expected_logs/filter_enum.txt
- [x] פלט של filter_enum.py: F0 ו־F1, מעברים עולים ב־6 סדרים

### 18) expected_logs/structure_log.txt
- [x] פלט של structure_log.py: 84 בדיקות, 84 PASS. כולל sha256 של 4 קובצי הנתונים ו־4 סקריפטים

### 19) expected_logs/codec_file_order.txt
- [x] פלט של verify_codec.py על `combinations_QWERTYABC.csv`: 35 בדיקות, 34 PASS, 1 FAIL (#52)

### 20) uploads/d20451ca-table7_sorted.csv
- [x] 328 שורות, 18 עמודות: `row`, Q, W, E, R, T, Y, ABC, S1..S7, `ABC_pos`, `ABC_tie`, `distinct_in_row`

### 21) uploads/966b16f7-table_____________.csv
- [x] 328 שורות, 8 עמודות בסדר `row,ABC,T,Q,E,Y,R,W`

### 22) uploads/edc8af2e-C1.xlsx
- [x] גיליון `Data` (328 שורות) וגיליון `Checks`

### 23) uploads/61d7427c-order_statistics_7.xlsx
- [x] גיליון אחד, 328 שורות Q..ABC

### 24) uploads/combinations_QWERTYABC.csv
- [x] 328 שורות, עמודות Q..ABC, בסדר הקובץ

### 25) uploads/combinations_QWERTYABC_sorted.csv
- [x] אותן 328 שורות, ממוינות

### 26) run_all.sh
- [x] 15 פקודות הרצה לפי סדר התלויות. הפלט נכתב לתיקייה `logs/`

### 27) PASS.md
- [x] צ׳קליסט של 26 קובצי המקור: כמה שורות PASS הועתקו מכל אחד
- [x] 201 שורות שהועתקו מילה במילה, עם מספר השורה בקובץ המקור:
  - `expected_logs/math_axioms.txt`: 75
  - `expected_logs/structure_log.txt`: 85
  - `expected_logs/codec_file_order.txt`: 35
  - `README.md`: 6

### 28) FAIL.md
- [x] צ׳קליסט של 26 קובצי המקור: כמה שורות FAIL הועתקו מכל אחד
- [x] 7 שורות שהועתקו מילה במילה, עם מספר השורה בקובץ המקור:
  - `README.md`: 5 (שורות 31, 33, 35, 36, 37)
  - `expected_logs/codec_file_order.txt`: 2 (בדיקה #52 ושורת הסיכום)

### 29) SYNTHESIS.md
- [x] ההבחנה המרכזית: תוכן (כולו עבר) מול סדר (שני הכשלים)
- [x] מה שעבר, בארבע שכבות: המרחב, כל שורה, הקבוצה (נגזר / תצפית / A3 / A4 / שבירת סימטריה), תיאור ומידע (קודק)
- [x] מה שלא עבר: 7 שורות שמתארות 2 כשלים (4-SIEVE, codec #52), והמשותף להם
- [x] תרשים שמחבר את הנקודות, ו־4 מסקנות
- [x] צ׳קליסט מקורות: PASS.md, FAIL.md, 3 לוגים, README

### 30) DOMAINS.md
- [x] 16 תחומים, ולכל תחום תיאור ורשימת הקבצים שמכסים אותו:
  1. קומבינטוריקה
  2. גאומטריה בדידה ופוליטופים
  3. אלגברה לינארית
  4. תורת החבורות וסימטריה
  5. תורת הסדר וסטטיסטיי סדר
  6. תורת הקבוצות
  7. לוגיקה ושיטה אקסיומטית
  8. תורת המספרים וחשבון מודולרי
  9. סטטיסטיקה תיאורית ומתאמים
  10. התפלגויות ושכיחויות
  11. ניתוח רגישות ויציבות
  12. תורת האינפורמציה
  13. קידוד ודחיסה
  14. ניתוח רצפים
  15. אימות תוכנה ושלמות נתונים
  16. מתודולוגיה ואפיסטמולוגיה
- [x] מטריצה קובץ × תחום ל־29 קבצים
- [x] תחומים שלא מכוסים: פיזיקה (רק מונחים בהשאלה), תדרים במובן ספקטרלי, הסתברות ומודלים סטוכסטיים

### 31) GAPS.md
- [x] מקור חיצוני: המסמך "מיפוי מלא – מערכת QWERTY-ABC (שלב 14)" (https://claude.ai/artifact/RwwMEGLaSxmaHuA9yzDok2). נקרא במלואו. שני הקישורים שנשלחו זהים
- [x] סעיף 1, מידע שיש במסמך ואין בקבצים:
  1. הקובץ המלא של 4,558 שורות
  2. ציר הזמן
  3. מדדי דינמיקה של z ו־Δz
  4. סדר שורות שני
  5. תדרים
  6. מודל משוב
  7. נקודות הכרעה K1–K19
  8. בדיקות ונוסחאות חסרות
- [x] סעיף 2, הכיוון ההפוך: 7 פריטים שהמסמך מסמן כחסרים ונמצאים בתיקייה, וביניהם expected_logs, ספירות העליות, F1, מספר השכנים, קובצי ה־CSV, answer4q.py, verify_codec.py
- [x] סעיף 3: מה עדיין חסר לשני הצדדים (jspreadsheet.xlsx, סדר א', תאריכים, פלט FFT, 11 לוגים)

### 32–41) full_4558/ — 10 קבצים על הקובץ המלא (4,558 שורות)
שלושה זוגות זהים לגמרי (sha256 זהה): 34=35, 36=37, 38=39. לכן ב־10 הקבצים יש 7 תכנים שונים.
העמודות בכולם נקראות `Q, W, E, R, T, y, Abc` (באותיות קטנות חלקית).

**32) final_overall_transition_rules.csv** — 2 חוקים, בעמודות Rule_Name, Formula, Correlation_r, R_squared, Description
- [x] G_linear(z): z_{t+1} = 0.5291·z_t + 6,792,207.38. r = 0.5291, R² = 0.2800
- [x] G_momentum(dz): dz_t = −0.4728·dz_{t−1} − 1,180.64. r = −0.4728, R² = 0.2235

**33) final_transition_rules_by_column.csv** — רגרסיה של כל עמודה על הערך הקודם שלה, בעמודות Slope_a, Intercept_b, Correlation_r, R_squared, MAE
- [x] 7 שורות. השיפוע לכל עמודה: Q −0.0053, W 0.0276, E 0.0584, R 0.1223, T 0.2040, y 0.3649, Abc 0.5027
- [x] MAE: Q 3.58, W 4.82, E 5.43, R 5.42, T 5.08, y 4.09, Abc 7.78

**34 / 35) cross_correlation_spearman_full.csv = final_spearman_correlation_matrix.csv**
- [x] מטריצת Spearman 7×7. זוגות סמוכים: Q–W 0.620, W–E 0.723, E–R 0.753, R–T 0.729, T–y 0.708. Abc עם y: 0.352, ועם Q: 0.026

**36 / 37) cross_correlation_pearson_full.csv = final_pearson_correlation_matrix.csv**
- [x] מטריצת Pearson 7×7. זוגות סמוכים: Q–W 0.661, W–E 0.742, E–R 0.760, R–T 0.746, T–y 0.739. Abc עם y: 0.365, ועם Q: 0.042

**38 / 39) descriptive_statistics.csv = final_descriptive_statistics.csv** — count, mean, std, min, 25%, 50%, 75%, max
- [x] count = 4,558 בכל עמודה
- [x] מקסימום: Q 31, W 37, E 44, R 46, T 48, y 49, Abc 49
- [x] ממוצע: Q 5.68, W 11.37, E 17.04, R 22.81, T 28.61, y 34.42, Abc 12.28

**40) final_lag_autocorrelations_1_20.csv** — אוטוקורלציה בפיגורים 1 עד 20, ל־8 סדרות (Q, W, E, R, T, y, Abc, z_index)
- [x] פיגור 1: Q −0.005, W 0.028, E 0.058, R 0.122, T 0.204, y 0.365, Abc 0.503, z_index 0.529
- [x] פיגורים 2–20: Abc בין 0.511 ל־0.538, z_index בין 0.485 ל־0.543

**41) complete_fft_spectrum_4558.csv** — ספקטרום FFT
- [x] 2,280 שורות, k מ־0 עד 2279. העמודות: k, Frequency (k/4558, מ־0 עד 0.5), Period_Rows, Real, Imag, Magnitude, Phase_rad, Power
- [x] על איזו סדרה חושב הספקטרום — לא מצוין בקובץ

### 42–51) full_4558/ — מנה 5 (10 קבצים)
ב־10 הקבצים יש 4 תכנים חדשים בלבד (42, 43=44, 45, 46). חמשת האחרים זהים בדיוק לקבצים ממנה 4:
- 47 זהה ל־36 ול־37 (מטריצת Pearson)
- 48 זהה ל־34 ול־35 (מטריצת Spearman)
- 49, 50 ו־51 זהים ל־40 (אוטוקורלציות בפיגורים 1–20)

**42) transition_rules_by_column.csv** — אילוץ מעבר לכל עמודה, בעמודות Column, Transition_Constraint
- [x] Q < W, W < E, E < R, R < T, T < y
- [x] y ≤ 49
- [x] Abc: "Mod 7 sync with Rank"

**43 / 44) time_trend_correlations.csv = time_trend_correlations_full.csv** — מתאם של כל משתנה עם הזמן
- [x] Q −0.039, W −0.072, E −0.102, R −0.143, T −0.190, y −0.268, Abc −0.599, z_index −0.274

**45) transition_regression_parameters.csv** — Slope, Intercept, Correlation, R_squared ל־3 משתנים
- [x] z_index: שיפוע 0.5291, חיתוך 6,792,207.38, r 0.5291, R² 0.2800
- [x] Abc: שיפוע 0.5027, חיתוך 6.11, r 0.5027, R² 0.2527
- [x] y: שיפוע 0.3649, חיתוך 21.86, r 0.3649, R² 0.1331

**46) overall_transition_rules_summary.csv** — 4 חוקים, בעמודות Rule_Name, Formula_Description, Status
- [x] Slack Invariant: סכום ה־slack g_i = 31. סטטוס "Active & Verified"
- [x] Modular Synchronization: ΔRank mod 7 == ΔAbc mod 7. סטטוס "Active & Verified"
- [x] Mean Reversion Autocorrelation: Rank(t+1) ≈ 0.522·Rank(t). סטטוס "Active & Verified"
- [x] Primary Resonance Frequency: שיא ספקטרלי שולט ב־f = 1/7 מחזורים לצעד. סטטוס "Active & Verified"

**47–51)** תוכן זהה לקבצים 34–37 ו־40 שתוארו למעלה

### 52) full_4558/z_and_dz_comprehensive_dynamics.csv — מנה 6
- [x] 4,558 שורות. עמודות: `מספר מזהה`, `תאריך`, `Rank`, `Delta_Rank`, `Abc`, `Delta_Abc`
- [x] מספר מזהה: 1035 עד 9934, וכל 4,558 המזהים שונים זה מזה
- [x] תאריך: שנים 1968 עד 2026, בשני פורמטים (`DD/MM/YYYY` ו־`YYYY-MM-DD HH:MM:SS`)
- [x] Rank: 443 עד 13,957,695 · Abc: 1 עד 49
- [x] Delta_Rank ו־Delta_Abc ריקים בשורה הראשונה בלבד
- [x] קובץ ברמת השורה עם תאריכים. זה המקור הראשון בתיקייה ברמת השורה על 4,558 השורות

### 53) full_4558/Full_Chronological_Lag_Autocorrelations_Lags_1_20.md — מנה 7
- [x] כותרת: "Full Chronological Lag Autocorrelations (Lags 1–20)". היקף: 4,558 תצפיות (1968–2026), |D| = 16.27 מיליון
- [x] סעיף 1: טבלת אוטוקורלציה של 8 סדרות (Q, W, E, R, T, y, Abc, z) בפיגורים 1–20, ב־4 ספרות. למשל בפיגור 20: Abc 0.3510, z 0.3200
- [x] סעיף 2: שתי מסקנות: "Bottom-to-Top Memory Gradient" ו־"Aggregate State Inertia (z)"
- [x] **השוואה לקובץ 40 (`final_lag_autocorrelations_1_20.csv`):** שורת פיגור 1 זהה ב־4 ספרות. בפיגורים 2–20 הערכים שונים. למשל בפיגור 20 הקובץ מציג Abc 0.5308 ו־z 0.4889, וה־md מציג 0.3510 ו־0.3200

### 54) full_4558/pasted_z_dz_dynamics_and_transition_rules.md — מנה 7 (טקסט שהודבק בצ'אט)
- [x] סעיף 1: 9 מדדים של z ו־Δz על 4,558 תצפיות:
  - z: ממוצע 14,422,741.68 · סטיית תקן 16,299,843.12 · autocorr בפיגור 1: 0.5291 · מתאם עם הזמן: −0.2745
  - Δz: ממוצע −98.56 · סטיית תקן 15,818,695.70 · ממוצע \|Δz\| 9,888,652.44 · מרחק קפיצה יחסי 60.77% · autocorr בפיגור 1: −0.4728
- [x] סעיף 2: כותרות לשני חוקי מעבר (z ו־Δz). הנוסחאות עצמן ריקות בטקסט שהודבק
- [x] סעיף 3: משוואת מעבר X_{t+1} = a·X_t + b לכל עמודה, עם r, R² ו־MAE
- [x] **השוואה לקובץ 33 (`final_transition_rules_by_column.csv`):** השיפוע, r ו־R² זהים. החיתוך זהה ב־Abc וב־y, ושונה בשאר (T 22.84 מול 22.78, R 18.91 מול 20.03, E 15.36 מול 16.05, W 10.96 מול 11.06, Q 5.09 מול 5.71). ה־MAE שונה בכל העמודות (למשל Abc 1.98 מול 7.78)
- [x] הערכים 0.5291, −0.2745 ו־−0.4728 זהים לקבצים 32, 40 ו־43

### 55) full_4558/pasted_answers_4_questions.md — מנה 8 (טקסט מודבק, קטע 1 מתוך 3)
תשובות ל־4 שאלות, "בהסתמך על 4,558 התצפיות":
- [x] **1. הצעד הצפוי אחרי שורה:** לפי חוק תנופת הצעדים, הצעד הבא הפוך בכיוונו לקודם (r ≈ −0.47 עד −0.70). ☐ הנוסחה עצמה ריקה בטקסט
- [x] **2. אופי המעבר:** "הליכה אקראית מרוסנת" עם זיכרון תנופתי, או "תהליך סטוכסטי מרוסן עם אינרציה ותנופה (Non-Markovian)". הנימוק: אינרציה r = 0.53 ב־z ותלות ב־Δz_{t−1}
- [x] **3. מחולל המעבר G(z, Δz):** "אופרטור משולב של שלושה רכיבים דטרמיניסטיים וסטוכסטיים". ☐ הנוסחה ריקה בטקסט
- [x] **4. הסברים לזיגזג:** שלושה:
  - אוטוקורלציה שלילית בצעדים (r ≈ −0.47)
  - מבנה הסימפלקס: שינוי בעמודה אחת גורר קפיצה גדולה ב־z
  - תיקון שיווי משקל סביב μ_z ≈ 14.4 מיליון

### 56) full_4558/pasted_formulas_7_components.md — מנה 8 (טקסט מודבק, קטע 2 מתוך 3)
"הנוסחאות המלאות" ל־7 רכיבים. **בכל 7 הסעיפים שורות הנוסחה עצמן ריקות בטקסט שהודבק.** נשארו רק התיאורים:
- [x] **1. פוטנציאל V(z):** בור ריבועי סביב μ_z. G(z) = 0.5291·z + 6,792,207.38, ו־k ≈ 0.47. ☐ נוסחת V(z) ריקה
- [x] **2. מעריך ליאפונוב λ:** "שלילי (λ < 0), המערכת יציבה ומתכנסת". ☐ נוסחה וערך מספרי ריקים
- [x] **3. Φ(Abc) ו־Abc_t:** כלל מעבר אוטו־רגרסיבי. ☐ נוסחה ריקה
- [x] **4. N_viable ו־P(Δz | z):** ☐ שתי הנוסחאות ריקות
- [x] **5. אלגוריתם הפעימה ("Biennial / Weekly Pulse"):** קשור לתדרים בספקטרום פורייה (N/2+1 תדרים). ☐ נוסחה ריקה
- [x] **6. משוואת ההתכנסות של M3:** γ הוא קצב הדעיכה. ☐ נוסחה ריקה
- [x] **7. נוסחת ה־Rank (colex) ונוסחת המיזוג:** ☐ שלוש שורות הנוסחה ריקות

### 57) full_4558/pasted_tightenings_and_meta_mechanisms.md — מנה 8 (טקסט מודבק, קטע 3 מתוך 3)
- [x] **שלושה סוגי הדוקות:**
  - קצה: גבולות הסימפלקס וערכי קיצון ב־Q או ב־Abc
  - פנימיות: אינרציה, תנופת Δz, רציפות מקומית
  - גורפות: חוקי שימור, זחיחה היסטורית, N_viable
- [x] **ארבעה מנגנוני־על:**
  - אינרציה, z_{t+1}, r ≈ 0.53
  - תנופה והחזרה למרכז, Δz, r ≈ −0.47
  - זחיחה כרונולוגית, 1968–2026, r ≈ −0.27
  - דרגתיות היררכית: Q, W, E כמעט אקראיות; y ו־Abc יציבות

---

## 3. קבצים שמוזכרים אך חסרים

| ☐ | קובץ | איפה הוא מוזכר |
|---|---|---|
| ☐ | `expected_logs/`: 11 לוגים נוספים (constraints, verify_structure, structure_tests, recheck_table, math_structure, chi_D, answer4q, facts4q, why_329, verify_answers, codec_sorted) | README |
| ☐ | `jspreadsheet.xlsx`: הקובץ הגולמי של 4,558 השורות | GAPS.md (המסמך החיצוני), ומנות 4–5 מחושבות ממנו |
| ☐ | "סדר א'" של 328 השורות | GAPS.md (K14) |
| ☐ | עמודת התאריכים של 328 השורות | GAPS.md (ציר הזמן) |
| ☐ | נוסחאות שהוכרזו ולא הודבקו (V(z), ליאפונוב, Φ(ABC), N_viable ועוד) | GAPS.md |

| ☑ | התקבל מאז שסומן כחסר | |
|---|---|---|
| ☑ | פלט FFT | `full_4558/complete_fft_spectrum_4558.csv` (מנה 4) |
| ☑ | נתונים ברמת השורה על 4,558 השורות, עם תאריכים (Rank ו־Abc בלבד, בלי Q..Y) | `full_4558/z_and_dz_comprehensive_dynamics.csv` (מנה 6) |

---

## 4. היסטוריית רישום

| תאריך | פעולה |
|---|---|
| 2026-11-10 | מנה 1: 10 קבצים נשמרו ב־`analysis_scripts/`. נפתח היומן |
| 2026-11-10 | מנה 2: 9 קבצים. הסקריפט של הקודק נשמר ב־`codec/`, והלוגים ב־`expected_logs/` |
| 2026-11-10 | מנה 3: 7 קבצים. קובצי הנתונים נשמרו ב־`uploads/`, ו־`run_all.sh` בתיקייה הראשית |
| 2026-11-10 | היומן נוקה: נשארו רק רישום הקבצים ותוכנם |
| 2026-11-10 | נוצרו `PASS.md` (201 שורות) ו־`FAIL.md` (7 שורות): חיוויי PASS/FAIL הועתקו מכל 26 הקבצים כפי שהם, בלי בדיקה. שני הקבצים יוצאו למשתמש |
| 2026-11-10 | נוצר `SYNTHESIS.md`: הבחנה בין מה שעבר למה שלא עבר, בתמונה אחת |
| 2026-11-10 | נוצר `DOMAINS.md`: 16 תחומים, מטריצה של קובץ × תחום, ותחומים שלא מכוסים |
| 2026-11-10 | נוצר `GAPS.md`: הצלבה מול המסמך החיצוני "מיפוי מלא (שלב 14)". 8 תחומי מידע חדשים, ו־7 פריטים שהמסמך מסמן כחסרים וקיימים בתיקייה |
| 2026-11-10 | מנה 4: 10 קבצי CSV על הקובץ המלא (4,558 שורות) נשמרו ב־`full_4558/`: חוקי מעבר, מטריצות Pearson ו־Spearman, סטטיסטיקה תיאורית, אוטוקורלציות בפיגורים 1–20, ספקטרום FFT. שלושה זוגות זהים. הקובץ הגולמי `jspreadsheet.xlsx` עצמו עדיין לא התקבל |
| 2026-11-10 | מנה 5: 10 קבצי CSV נשמרו ב־`full_4558/`. 4 תכנים חדשים: אילוצי מעבר לפי עמודה, מתאמי מגמה מול זמן, פרמטרי רגרסיית מעבר, סיכום 4 חוקי מעבר. 6 קבצים זהים לקבצים קיימים. `jspreadsheet.xlsx` עדיין לא התקבל |
| 2026-11-10 | מנה 6: `z_and_dz_comprehensive_dynamics.csv` נשמר ב־`full_4558/` (4,558 שורות: מזהה, תאריך, Rank, ΔRank, Abc, ΔAbc; 1968–2026) |
| 2026-11-10 | מנה 7: נשמרו `Full_Chronological_Lag_Autocorrelations_Lags_1_20.md` והטקסט שהודבק בצ'אט (`pasted_z_dz_dynamics_and_transition_rules.md`). נרשמו ההבדלים מקבצים 33 ו־40 |
| 2026-11-10 | מנה 8: 3 קטעי טקסט מודבק נשמרו כקבצים 55–57: תשובות ל־4 שאלות, "נוסחאות" ל־7 רכיבים (שורות הנוסחה ריקות), שלושה סוגי הדוקות וארבעה מנגנוני־על |
