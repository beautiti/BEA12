# master_synthesis: מסמך המאסטר ומסמכי העבודה שלו

**אוכלוסייה:** S11 בלבד (N = 1,749).

| קובץ | תפקיד |
|---|---|
| `MASTER_SYNTHESIS.md` | מסמך המאסטר: שכבות I–IV, ספר הזהויות (41 זהויות), מילון האילוצים, מטריצת ההתאמה, מגבלות, עקיבות, וארכיטקטורת 6 השכבות |
| `01_REGISTRY_ALL_FILES.tsv` | יומן רישום: כל קובץ בכל 20 הענפים ובתוך כל קובץ zip, עם SHA-256, רשימת ענפים, הענף שבבעלותו (`owner`) וסטטוס סקירה (`review`) (4,125 שורות) |
| `02_CHECKLIST.md` | הצ׳ק־ליסט המתודולוגי, כל פריט מסומן |
| `03_SOURCES_MAP.md` | מפת המחקרים לפי ענף, תיקייה, שכבה ומעמד |
| `04_BRANCH_BY_BRANCH.md` | **הדוח השיטתי, ענף אחר ענף:** כל 20 הענפים לפי סדר כרונולוגי. לכל ענף: זהות, מה נעשה, ממצאים עם מקור, מעמד ושיוך לשכבות. בסוף: סינתזה בין הענפים ורכיבי האוטומט |
| `tools/` | הקוד שחישב מחדש כל מספר (S11, המרחב, Aut, תאים), והבודק `check_master.py` |
| `outputs/` | הפלטים, אחד לכל סקריפט |
| `SHA256SUMS` | טביעות של כל הקבצים בתיקייה |

**שחזור** (משורש הריפו, אחרי `git fetch origin`):
```
python3 -I master_synthesis/tools/recompute_S11.py
python3 -I master_synthesis/tools/space_closure.py
python3 -I master_synthesis/tools/aut_p128.py
python3 -I master_synthesis/tools/cells_affine.py
python3 -I master_synthesis/tools/check_master.py
```
**הערה:** `REPORT.pdf` אינו בריפו. כל ערך שמקורו רק בו מסומן «…» במסמך המאסטר, ומופיע ברשימה נפרדת בפלט הבודק.
