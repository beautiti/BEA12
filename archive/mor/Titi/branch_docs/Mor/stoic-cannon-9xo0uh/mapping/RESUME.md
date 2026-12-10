# נקודת עצירה והמשך (2026-11-24)

- **הושלם:** קבצים #1–#365 (עד investigation3/results/check5_output.txt; חקירות 4 ו־5 שוחזרו זהה בבייטים).
- **תיקיות שהושלמו:** קבצי השורש, `R1/`, `analysis_scripts/`.
- **הבא:** #366 investigation3/results/check_output.txt. איסוף בלבד, בלי הרצות חוזרות (SPEC §6.4, עדכון 2026-11-24).
- **נותרו בתיקייה:** #238–#266. ביניהם `build_*.py`, `matrix_350*.py`, `doc/build_doc.py`, `xl/build_xlsx.py` ו־`verification/`. כפילויות: #243–248 ו־#252–259 (נרשמות ב־`m.py dup`).
- **אחר כך:** `examiner_recomputation`, `examiner_review`, `investigation3`, `investigation6`, `investigation7`, ואז תור חברי הארכיון (584).

## איך ממשיכים
`M="python3 -I mapping/tools/m.py"`; `$M next` מראה את הקובץ הבא. לכל קובץ: קריאה מלאה, ואחריה `$M open` → `$M batch` → `$M done`. לקובץ זהה בבייטים לקובץ שכבר נקרא: `$M dup PATH`.
