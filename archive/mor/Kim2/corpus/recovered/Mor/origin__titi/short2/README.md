# short2: אימות 14 הנוסחאות מול 29 הקבצים ומול הקובץ הגולמי

- `TRUTH.md`: מסמך האמת. כל מספר בו נקרא מ-`outputs/`.
- `inputs/`: 30 הקבצים, ביט-בביט: 29 מ-`mapping/duplicates/` (קומיט `27199f9`), ו-`analysis_scripts/raw/jspreadsheet.xlsx` (קומיט `e7abe80`). ‏`scripts/00_verify_inputs.py` מוודא את הזהות מול מזהי ה-blob של git.
- `schema/schema.json`: הסכמה הסגורה. היא מגדירה את מילוני התוויות, את המזהים הנדרשים, את שדות החובה ואת דרישת המקור לכל חוק.
- `scripts/`: הקוד. ‏`06_check.py` הוא הבודק החיצוני: הוא דוחה תווית חדשה, מזהה חסר, וחוק [מחושב] בלי מקור חישובי.
- `outputs/`: כל הפלטים, כולל `truth.json`, ‏`06_checker_report.txt` ו-`run_log.txt`.

הרצה מחדש: `./run_all.sh`. נדרשים python3 ו-openpyxl בלבד.
