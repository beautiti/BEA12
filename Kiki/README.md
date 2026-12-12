# Kiki — אינדקס

| קובץ | מה |
|---|---|
| `ANSWERS.md` | **התוצר:** תשובות לשאלות 1–3, מה נמצא, מה לא נמצא, מבחיני העדכניות |
| `JOURNAL.md` | יומן העבודה (R000–R001 של הסוכן הקודם; R100–R111 של הסבב הזה) |
| `code/inventory.py` → `out/inventory.out`, `out/inventory_blobs.tsv`, `out/blobs_over_2MiB.tsv` | מלאי של כל blob בכל ההיסטוריה של שני המאגרים, לפי סיומת ולפי היקף |
| `code/ast_scan.py` → `out/ast_summary.out`, `out/ast_scripts.tsv` | ‏AST של 1,353 ‏`.py`: נתוני קלט, API של פותר, משמעויות K |
| `code/archives.py` → `out/archives.out`, `out/archive_members.tsv` | פתיחת 832 ‏zip/gz בזיכרון, והשוואת כל רכיב ל-blobs במאגרים |
| `code/dot_graphs.py` → `out/dot_graphs.out`, `out/dot_graphs.tsv` | סיווג 32 קבצי `.dot` |
| `code/unsat_chain.py` → `out/unsat_chain.out`, `out/unsat_runs.tsv`, `out/unsat_frontier.tsv` | שרשרת ה-SAT/UNSAT: הסרת עותקים וחזית מונוטונית (מבחין ב') |
| `code/mealy_decompose.py` → `out/mealy_decompose.out` | פירוק 164 ה-UNSAT של `05_mealy` לפי סיבה |
| `code/currency.py` → `out/currency.out`, `out/currency.tsv` | הישגיות ב-DAG לכל מקור מצוטט (מבחין א') |
| `SYNTHESIS_SELECTION.md` | קריאה מעמיקה של הסקריפטים והפלטים מ-R112. ציטוטים, ובהפרדה: ראיה וראיה תומכת לעומת ראיה שלילית והעדר ראיה (R115, R117 ואילך) |
| `code/selection_search.py` → `out/selection_search.out`, `out/selection_search_hits.tsv`, `out/selection_search_topics.tsv` | חיפוש סקריפטים ופלטים על פונקציית הבחירה, המשקלים, מבנה וקטור המשקלים, איזומטריה/כיווץ, זוגות תאים (j_n, j_{n+1}) ופונקציית המעבר; כל blob בכל ההיסטוריה של שני המאגרים, לא רגיש לאותיות (R112) |
| `code/dag_blobs.py` → `out/dag_blobs.out`, `out/dag_history_only_blobs.tsv` | של הסוכן הקודם (נשמר) |

**הרצה:** כל סקריפט רץ מכל תיקייה עם `python3 -I <path>`. הוא קורא את `/home/user/Mor` ואת `/home/user/mor99` (ב-`selection_search.py` הנתיבים הם ארגומנטים) דרך git, וכותב רק ל-`Kiki/out/`. אף סקריפט לא קורא את הרשומות הגולמיות, ולא מריץ קוד מהמאגר. `archives.py`, ‏`dot_graphs.py` ו-`unsat_chain.py` צריכים את `out/inventory_blobs.tsv`, ולכן מריצים קודם את `inventory.py`.
