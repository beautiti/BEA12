# 14 סקריפטים — מבנה הנתונים (328 שורות: Q,W,E,R,T,Y,ABC)

## הרצה
מתוך תיקייה זו:  `bash run_all.sh`
(Python 3; ‏constraints / verify_structure / structure_tests צריכים pandas, numpy, openpyxl)
הפלטים נכתבים ל־`logs/`. פלט הריצה שבוצעה בפועל נמצא ב־`expected_logs/`.

## קבצי קלט (`uploads/`)
| קובץ | מקור |
|---|---|
| d20451ca-table7_sorted.csv | הקובץ שהעלית (sha256 0e4f1c12…d9997f) |
| 966b16f7-table_____________.csv | אותם נתונים, סדר עמודות אחר (שהעלית) |
| edc8af2e-C1.xlsx, 61d7427c-order_statistics_7.xlsx | קבצי Excel שהעלית |
| combinations_QWERTYABC.csv | 7 העמודות Q..ABC בסדר הקובץ — קלט ל־verify_codec |
| combinations_QWERTYABC_sorted.csv | אותן 328 שורות ממוינות — קלט ל־verify_codec |

## הסקריפטים, סדר ההרצה ותוצאות הריצה
| # | סקריפט | קלט → פלט | תוצאה |
|---|---|---|---|
| 1 | constraints.py | uploads → constraints.json | rc=0 |
| 2 | verify_structure.py | uploads → facts.json | rc=0 |
| 3 | structure_tests.py | uploads → tests.json | rc=0 |
| 4 | structure_log.py | uploads + 3 קבצי ה־json | 84/84 PASS |
| 5 | recheck_table.py | table7_sorted.csv | 45/45 PASS |
| 6 | math_structure.py | uploads → math.json | 88/88 PASS |
| 7 | math_axioms.py | uploads → axioms.json | 74/74 PASS |
| 8 | chi_D.py | `--file` table7_sorted.csv | 328 מתוך 328 מותרות |
| 9 | answer4q.py | table7_sorted.csv | f, Δz, שמורות, סדר |
| 10 | facts4q.py | table7_sorted.csv | עובדות נוספות |
| 11 | why_329.py | table7_sorted.csv | מבחן זיהוי 329 |
| 12 | verify_answers.py | table7_sorted.csv | 46/47 PASS, 1 FAIL (ראו למטה) |
| 13 | filter_enum.py | table7_sorted.csv | מבחן מנייה מסוננת |
| 14 | codec/verify_codec.py | combinations csv | סדר הקובץ: 1 FAIL; ממוין: ללא FAIL |

## שני ה־FAIL — ידועים ומתועדים
- **verify_answers.py, בדיקה 4-SIEVE:** הטענה שנבדקת, (1,2,3,4,7,10,1), חושבה במקור בסדר לקסיקוגרפי. בסדר z הנקודה ה־329 היא (1,2,5,7,8,9,1). הבדיקה מסמנת את הטענה הישנה כשגויה, וזו התוצאה הנכונה.
- **verify_codec.py, בדיקה 52:** הערכים הצפויים לגדלי gzip/bz2/xz נקבעו על קלט ממוין. על סדר הקובץ המקורי הגדלים שונים. על הקובץ הממוין אין אף FAIL.
