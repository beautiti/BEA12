# short1: חבילה עצמאית לאימות 14 הנוסחאות

המסמך הראשי הוא [TRUTH.md](TRUTH.md). כל השאר נמצא כאן כדי שאפשר יהיה לשחזר אותו בלי שום כלי חיצוני חוץ מ-Python 3 ו-openpyxl.

| תיקייה / קובץ | מה יש בו |
|---|---|
| `inputs/mapping/duplicates/` | 29 הקבצים, ביט-בביט כפי שהם ב-commit `27199f9` |
| `inputs/analysis_scripts/raw/jspreadsheet.xlsx` | יומן הרישום הגולמי, ביט-בביט כפי שהוא ב-commit `e7abe80` |
| `spec/formulas_verbatim.tsv` | 14 הנוסחאות כפי שנמסרו |
| `spec/formulas_spec.json` | האסימונים של כל נוסחה, התבניות הקרובות וסמני האוכלוסייה (החלטות המבקר) |
| `spec/user_declared_formal.json` | החוקים שהמתודולוגיה מגדירה [נקבע]/[הגדרה] |
| `spec/inputs_expected.tsv` | מזהי ה-blob של git של 30 הקלטים |
| `spec/schema.json` | הסכמה: מילון סגור, כל המזהים הנדרשים, שדות חובה, כלל המקור לכל חוק |
| `scripts/00…09` | הצינור. `08_check.py` הוא הבודק החיצוני |
| `out/` | כל הפלטים הגולמיים, יחד עם יומני ההרצה `log_*.txt` |
| `SHA256SUMS` | sha256 של כל קובץ בחבילה |
| `short1_bundle.zip` | כל מה שלמעלה בקובץ אחד |

הרצה: `bash run_all.sh` (בערך דקה וחצי). שלב 0 נכשל אם קובץ קלט כלשהו שונה מה-blob המקורי, ושלב 8 נכשל אם `truth.json` מפר את הסכמה.
