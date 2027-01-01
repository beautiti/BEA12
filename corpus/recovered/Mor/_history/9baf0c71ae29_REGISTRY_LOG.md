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
| — | 2026-11-10 | נוצרו 2 קבצים חדשים: `PASS.md` ו־`FAIL.md` (הפרדת חיוויי PASS/FAIL) |

סה״כ: 26 קבצים שהתקבלו ו־2 קבצים שנוצרו. הקידומת שנוספה בהעלאה הוסרה משמות הקבצים (למשל `6a27d71e-math_axioms.py` נשמר כ־`math_axioms.py`).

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

---

## 3. קבצים שמוזכרים אך חסרים

| קובץ | איפה הוא מוזכר |
|---|---|
| ☐ `expected_logs/`: 11 לוגים נוספים (constraints, verify_structure, structure_tests, recheck_table, math_structure, chi_D, answer4q, facts4q, why_329, verify_answers, codec_sorted) | README ("פלט הריצה שבוצעה בפועל נמצא ב־`expected_logs/`") |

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
