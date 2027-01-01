# robot: סינתזת הגרפים מול נקודת הייחוס titi2

**נקודת הייחוס ונקודת ההשוואה:** מאגר Mor99, ענף `titi2` (‏`angel33/formal_map/SYSTEM_MAP_FORMAL.md`). כל הקבצים כאן נשענים עליו.

**סדר העבודה (כפי שהתבקש):**
1. תשתית: סריקה מהירה של titi2, ושחזור חישובי של ההגדרות שלו.
2. סריקה מהירה של קובצי הגרפים.
3. מיני-מסמך של הטעויות המהותיות.
4. סינתזה.
5. דוח החלטות.

| קובץ | תוכן |
|---|---|
| [00_INFRASTRUCTURE.md](00_INFRASTRUCTURE.md) | סריקת titi2, ההגדרות המחייבות, השחזור (‏ZT1 4,557/4,557; ‏26 בלוקים; ‏8 ב-S11), ואי-התאמות בתוך titi2 (I1–I5) |
| [01_REGISTRY_GRAPH_FILES.md](01_REGISTRY_GRAPH_FILES.md) | **תיעוד רישומי:** ‏200 קובצי הגרפים שמופו, עם קישורים, וסטטוס לכל קובץ. גרסת מכונה: [registry.tsv](registry.tsv) |
| [02_CORE_ERRORS_MINI.md](02_CORE_ERRORS_MINI.md) | חמשת השורשים שמהם נגזרות הטעויות (T1–T9) |
| [03_SYNTHESIS_GRAPHS.md](03_SYNTHESIS_GRAPHS.md) | **הסינתזה המלאה:** מה בוצע כהלכה; בעייתיות בחוק הזמן, בפונקציית ההזזה, באופרטור Amat_j/off_j ובאיפוס; רכיבים שחושבו לא נכון |
| [04_DECISIONS.md](04_DECISIONS.md) | **דוח קבלת החלטות:** הכרעות הגדרה (D-1–D-5), גורל הגרפים שלא בוצעו, סדר הבדיקות לפי ארבעת העקרונות |
| [05_CORRECTIONS.md](05_CORRECTIONS.md) | **גרסה 2:** תיקונים ממקורות במאגר: 16/26/8/4 בלוקים, ‏D-1 ו-D-3 שהוכרעו, ומקורות I_j, ‏L1–L4 ו-H/C/E של §4.10 |
| [automata/](automata/) | **סינתזת האוטומטים (77 קבצים):** רישום, טעויות מהותיות, סינתזה ודוח החלטות. כוללת תיקון ל-L_max שב-04 ג.1 (‏k ≤ 17, או 16 ב-v2 עם התחלה חופשית) |
| [code/](code/) | כל הסקריפטים (Python 3, ללא תלויות חיצוניות) |
| [out/](out/) | הפלטים |

**הרצה מחדש:**
```bash
git -C <Mor99> show origin/titi2:angel33/claude/out/records.csv > records.csv
python3 code/ref.py records.csv; python3 code/ref2.py; python3 code/iso.py records.csv; python3 code/blockgraphs.py records.csv; python3 code/d3.py records.csv
```
(הסקריפטים `ref2.py` ו-`iso.py` קוראים את `records.csv` מהתיקייה הנוכחית.)
