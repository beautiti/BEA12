# נקודת עצירה והמשך (2026-11-24)

- **הושלם:** קבצים #1–#364 (עד סוף examiner_review).
- **תיקיות שהושלמו:** קבצי השורש, `R1/`, `analysis_scripts/`.
- **הבא:** #365 investigation3/REPORT_investigation3_U1_U2.md.
- **נותרו בתיקייה:** #238–#266. ביניהם `build_*.py`, `matrix_350*.py`, `doc/build_doc.py`, `xl/build_xlsx.py` ו־`verification/`. כפילויות: #243–248 ו־#252–259 (נרשמות ב־`m.py dup`).
- **אחר כך:** `examiner_recomputation`, `examiner_review`, `investigation3`, `investigation6`, `investigation7`, ואז תור חברי הארכיון (584).

## איך ממשיכים
`M="python3 -I mapping/tools/m.py"`; `$M next` מראה את הקובץ הבא. לכל קובץ: קריאה מלאה, ואחריה `$M open` → `$M batch` → `$M done`. לקובץ זהה בבייטים לקובץ שכבר נקרא: `$M dup PATH`.
