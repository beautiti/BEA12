# סקריפטים — מבנה הנתונים (328 שורות, Q,W,E,R,T,Y,ABC)

קובץ נתונים: `data/table7_sorted.csv` (sha256 0e4f1c1232bfd44bbfc160b67988047dbf29ff0ae2f000a2754578d9d8d9997f)
הרצה כללית: `python3 <script>.py data/table7_sorted.csv`

| סקריפט | מה הוא עושה |
|---|---|
| chi_D.py | פונקציית החוקיות χ_D (בדיקת שורה / קובץ / מנייה מלאה) |
| answer4q.py | f, Δz, שמורות, יחס סדר — ארבע השאלות |
| facts4q.py | עובדות נוספות על f, Δz, שמורות, סדר |
| why_329.py | בדיקת זיהוי שורה 329 ומבחן חיזוי קדימה |
| verify_answers.py | אימות כל התשובות בשני מימושים בלתי תלויים (A נוסחה, B כוח גס) |
| recheck_table.py | אימות חוזר של טבלאות D/G (45 בדיקות) |
| constraints.py | חישוב האילוצים D1–D11, G1–G3 → constraints.json |
| verify_structure.py / structure_tests.py / structure_log.py | אימות המבנה ומבחני 342 תת־קבוצות |
| math_structure.py / math_axioms.py | המבנה המתמטי והאקסיומות (לוגים) |
| filter_enum.py | מנייה מסוננת של המרחב |
| matrix_350_*.py / build_matrix.py | המשך מ־z של שורה 328 (329–350) |
| codec/verify_codec.py | בדיקת קידוד/פענוח (קלט ממוין) |
| build_*.py / doc/build_doc.py / xl/build_xlsx.py | בניית דוחות PDF ו־Excel |
