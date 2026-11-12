# שחזור ואימות עצמאי (2026-11-12)

## 1. הרצה חוזרת של ארכיון A

- **סביבה:** Python 3, ‏pandas, ‏numpy, ‏openpyxl. עותק נקי של `scripts_14/`.
- **פקודה:** `bash run_all.sh`
- **השוואה:** כל לוג מול `expected_logs/`, אחרי סינון שורות `outdir` ו־`sha256 *.py`, שתלויות במיקום ההרצה.

| לוג | תוצאה |
|---|---|
| answer4q, chi_D, codec_file_order, codec_sorted, constraints, facts4q, filter_enum, math_axioms, math_structure, recheck_table, structure_log, structure_tests, verify_answers, verify_structure, why_329 | **15/15 זהים** |

שני ה־FAIL הידועים (verify_answers 4-SIEVE, ‏codec_file_order בדיקה 52) שוחזרו גם הם בדיוק.

## 2. הרצת סקריפטים מארכיון B

| סקריפט | פלט |
|---|---|
| `matrix_350_scan.py` | 328 שורות נתונים ו־22 שורות סריקה. שורה 329 = (1,4,5,6,7,9,7), כלומר z = 328 |
| `matrix_350_scan_v2.py` | שורה 329 = (5,9,12,21,22,28,2), כלומר z = 2,249,808 |
| `matrix_350_from328.py` | זהה ל־v2. ‏z_last מחושב: 2,249,807 |
| `build_matrix.py` | 328 שורות. לא נכתבו שורות 329–350, כי אין להן נתונים אמיתיים |
| `xl/build_xlsx.py` | `constraints_D_G.xlsx`: ‏30 אילוצי D, ‏85 שורות בדיקה |

את סקריפטי `build_*` שמפיקים HTML לא הרצתי מחדש. חלק מהקלט שלהם חסר (ראו `REGISTRY_LOG.md` סעיף 3.4), והם לא מוסיפים ראיה חדשה.

## 3. מבחנים חדשים שנוספו בעבודה הזו

| קובץ | מה עושה | פלט |
|---|---|---|
| `null_model_tests.py` | השוואה למודל אפס של דגימה אחידה ובלתי תלויה מ־D. ההתפלגויות התאורטיות חושבו במנייה מלאה של Δ. ‏χ² עם איחוד תאים לפי Cochran, ‏KS, פישר, בינומי, 10,000 פרמוטציות עם זרע קבוע (20261112), ‏Ljung–Box ותיקון Holm | `null_model_results.json`, ‏`null_model_log.txt` |
| `identifications_check.py` | אימות במנייה של שלוש זהויות: ‏(1) Δ ≅ חלוקות בתיבה, והתפלגות הסכום = [37 מעל 6]_q · ‏(2) סכמת ג'ונסון J(37,6) · ‏(3) קוד במשקל קבוע | `identifications_log.txt` |

**הרצה:**
```
python3 null_model_tests.py ../sources/zip_A_scripts_14/scripts_14/uploads/d20451ca-table7_sorted.csv null_model_results.json
python3 identifications_check.py ../sources/zip_A_scripts_14/scripts_14/uploads/d20451ca-table7_sorted.csv
```
תלויות: numpy, ‏scipy. ‏scipy הותקנה בסביבה הזו לצורך ההרצה.
