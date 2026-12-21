# מצב ההרצה: מעבר A הושלם, ‏IDP עדיין רץ

- **התחלה:** ‏`run_all.sh` רץ מ־2026-12-21T18:02:09Z, מנותק (`setsid nohup`), בלי מגבלת זמן או זיכרון. היומן נכתב ל־`pipeline_log.txt`.
- **מנועים:** כל ההרצות הסתיימו עם exit 0. הפקודות, הזמנים וה־sha256 נמצאים ב־`engines/run_metadata.json`.
  - lrsgmp: ‏6 הרצות.
  - lrs 7.1: הרצה אחת.
  - scdd_gmp: ‏4 הרצות.
  - cdd.gmp ו־PyNormaliz.
  - Normaliz ‎-B: ‏8 הרצות.
  - Ehrhart: נמשך 18:03:35–19:23:45 UTC.
- **IDP:** ‏`engines/run_idp.py` (‏Normaliz ‎-B, ‏HilbertBasis, בלי מגבלות) רץ מ־19:23 UTC בערך. בסיומו `run_all.sh` מריץ את מעבר B, שבונה מחדש את כל הדוחות.

## שלוש תקלות בקוד שלי שהתגלו במעבר A, ותוקנו (רק בתיקייה הזאת)
1. **‏parser של סדרת Ehrhart** (`engines/common.py`, ‏`nmz_series`).
   - Normaliz מדפיס את המכנה כ־`1:8`, והקוד ציפה ל־`1: 8`.
   - התוצאה: `verify_normaliz.py` ו־`integrality_report.py` נעצרו ב־IndexError.
   - הקלט של Normaliz תקין: ‏h* = [1, 10898608, 991805948, 8681559833, 16064609220, 7275006200, 664956320, 4688720].
2. **`build_certificate.py`**: בטבלת שמות המנועים חסרה ההרצה החדשה של PyNormaliz, וזה גרם ל־KeyError.
3. **`negative_controls.py` (בדיקה EN2)**: כשלקובץ הקלט יש שם בן אות אחת, `v.ext`, ‏scdd_gmp כותב את הפלט ל־`v.ext.ine` ולא ל־`v.ine`. בדקתי את זה בהרצת ניסיון. שם הקובץ הוחלף ל־`vneg.ext`.

את דוחות מעבר A הרצתי שוב אחרי התיקונים, בלי להריץ שוב אף מנוע ובלי לעצור את IDP. היומן נמצא ב־`pass_A_rerun_log.txt`, והסקריפט ב־`rerun_passA_after_parser_fix.sh`.

## תוצאות מעבר A (אחרי התיקונים)
| דוח | תוצאה |
|---|---|
| `engines/verify_lrsgmp.txt` | ‏12 מתוך 12 PASS |
| `engines/verify_cddgmp.txt` | ‏14 מתוך 14 PASS |
| `engines/verify_normaliz.txt` | ‏14 מתוך 14 PASS (כולל PY1 של PyNormaliz 2.24) |
| `triangulation_witnesses.txt` | ‏9 מתוך 9 PASS |
| `integrality_report.txt` | ‏10 מתוך 10 PASS |
| `extras/extras_report.txt` | ‏5 מתוך 5 PASS |
| `verify_independent.txt` | ‏22 מתוך 22 PASS |
| `negative_controls.txt` | ‏15 השחתות, וכל ה־15 נדחו |
| `verification_report.md` / `.json` | ‏27 מתוך 27 טענות PASS (כולל 0 ו־0ב), ‏9 מתוך 9 קביעות נוספות PASS, ‏0 מזהים יתומים |

- **IDP:** מסומן "pending" עד שההרצה מסתיימת. הוא אינו טענה של התעודה, ואף בדיקה לא נשענת עליו.
- **מחיקות:** לא נמחק שום דבר.
