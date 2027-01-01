# יומן הסוכן העוקב, סבב 2

**המשימה מהמתאם:**
- (A) פירוט מלא של 55 התכנים.
- (B) אישור במספרי שורות.
- (C) הסבר של "משמעות מעורבת" ושל 05b.
- (D) לכל פריט: ישירה או עקיפה.
- (E) חיפוש עצמאי של k13 free_canon ובדיקה צולבת של השחזור של המתאם.

כתבתי רק תחת `Kiki2/agent/round2/`. לא נגעתי בקבצים של Claude, של המתאם, או של סבב 1.

## סדר העבודה

1. **(E) סריקה של כל האובייקטים** (`code/k13_search.py`):
   - `git cat-file --batch-all-objects` בשני המאגרים, ב-4 shards, עם כל איברי הארכיונים ברקורסיה.
   - הפלטים: `out/k13_hits.tsv` (70 התאמות) ו-`out/k13_dimacs_headers.tsv` (27 כותרות).
   - קובצי ה-pickle של ה-shards נמחקו לפני הקומיט. ה-logs נשארו.
2. **(E) GitHub:** search/code, search/commits ורשימת ענפים, דרך `gh api` (REST). הפלט: `out/gh_search.txt`.
3. **(E) שחזור:**
   - הרצתי `a2_mealy.py` (030e52a) על שני הקלטים, ב-scratchpad מחוץ למאגר. הקלטים חולצו ל-`in/` נפרד, והפייתון רץ עם `-I`.
   - בדקתי עם `c8_rupcheck.c` v2, שקומפל ב-gcc 13.3.0.
   - **אחר כך הגיעה ההודעה של המתאם "do not regenerate yourself".** לכן מחקתי את עותקי ה-gz שלי, כי הם כפילות, והשארתי רק `out/k13_regenerated/SHA256SUMS_uncompressed` ו-`rupcheck_out_regenerated.txt` כבדיקה צולבת.
4. **(E) בדיקה צולבת מול `origin/Kim` (5e49652):**
   - ארבעת ה-sha256 של הקבצים הלא-דחוסים זהים לשלי.
   - הקוד, הבודק ושני הקלטים הם אותם blob-ים.
   - מספרי הסעיפים והלמות זהים לטקסט המקורי.
   - מצאתי הבדל קטן אחד, שאינו סותר: השורה `original clauses read: ...` חסרה בפלט המקורי. כנראה הפלט סונן.
5. **(A) קריאה של כל תוכן ושל ה-producer שלו ב-git.** כולל:
   - `runcal.sh`/`t4_cal13.py`, `run13.sh`/`t4_exact13.py`;
   - קוד `robot/automata` (a2–a6, a_inputs, a4_verify, a_registry, README);
   - הדיפים בין 030e52a ל-efff515 (a4_clique: נתיב הפלט; a5_open: `json.dump` שהיה no-op, ולכן קובצי ה-CAL היו ריקים);
   - הדיף בין שתי הגרסאות של `c8_rupcheck.c`;
   - הדיף בין שתי הגרסאות של `mealy_test.py`;
   - `kim3/tests`, `reproduce_fast.sh`, `06_hidden_state.out`, `regularity_test.*`, `yes_no_verify.*`;
   - שני ה-gz הקטועים מול הגרסאות המלאות שלהם.
6. **(A) הפקה:**
   - `code/detailed_doc.py` קורא את `out/adds_facts.txt` (מיקומים, קומיט מכניס, קומיט הסרה) ואת ההערות שכתבתי ביד.
   - הוא בודק בזמן ההרצה באילו קצוות ענפים בשרת קיים כל blob, בכל נתיב, דרך `ls-tree -r` על כל `refs/remotes/origin/*` אחרי `git fetch origin Kim`.
   - הפלט: `COMPLEMENT_55_DETAILED.md` (55 תכנים, 67 מיקומים).
7. **(B), (C), (D):** `ROUND2_ANSWERS.md`. מספרי השורות נבדקו עם `git show 75e3ea7:Kiki2/agent/AGENT_COMPLEMENT_LIST.md | grep -n`.
8. **05b:** קראתי את שתי הגרסאות (88a845a, 2216871) של 4 הקבצים, את `runs.log`, את הדיף של `05_mealy.py` ב-88a845a ואת `SUPERVISOR_LOG.md`.

## ממצאים חדשים בסבב הזה

- **Kim מחזיק עכשיו את הקומיטים של Titi.** אחרי הדחיפה של המתאם (`dcab7ab`, merge מסוג `-s ours`), הקומיטים 030e52a ו-efff515 נגישים מ-Kim, ויש עותק של הקבצים תחת `Kiki2/restore/`. המסמך המפורט מציין את זה בכל 25 הפריטים של robot/automata.
- **"קיים בקצה" לא אומר "קיים בנתיב המקורי".** רוב קובצי ה-CAL וה-T4 כבר לא קיימים בנתיב `unified_units/...` בשום קצה. הם שרדו רק כעותקים (`corpus/recovered/Mor/_history/...`, `branch_docs/...`, Mor99:copies). זה מפורט בכל פריט.
- **"נמחק" בסבב 1 כלל גם גרסאות שהוחלפו.** `c8_rupcheck.c` v1 (aefd341), `mealy_test.py` v1 (525fdeb) ו-`RESULTS.txt` (da02014) לא נמחקו מענף, אלא הוחלפו בגרסה חדשה באותו ענף. המסמך המפורט מבחין בין המקרים.
- **הקבצים הקטועים הם snapshot-ים באמצע כתיבה.** `metonic_year` cnf.gz (547b082) ו-`year_kind` drat.gz (1a3a033) נכנסו בזמן שהריצה עוד כתבה. הגרסאות המלאות נכנסו 22 שניות אחרי (5989940) ובקומיט הבא (547b082), והן ברשימה של Claude.
- **קובץ שאינו מדידה.** `robot/automata/out/a2_v0_k17_free.txt` הוא ריצה שנעצרה ביד ("no result"). הוא לא נכלל, ובצדק.
- **מספרים זהים לא מזהים נוסחה.** ל-Tomi2 `t2_c1b_mealy_freestart.py` יש אותם מספרי משתנים וסעיפים כמו ל-a2 (49634/565228, 49894/566541). אבל ב-v2 של Tomi2 המחלקה היא comp1 (TA3, לפי `a_registry.py`), ולכן הנוסחה לא בהכרח זהה. בנוסף, Tomi2 לא כתב תעודות.

## מקור הקבצים: פלט מכונה או עריכה

| קובץ | מקור |
|---|---|
| `out/k13_hits.tsv`, `out/k13_dimacs_headers.tsv`, `out/k13_shard*.log` | פלט מכונה ישיר של `code/k13_search.py`, בלי עריכה |
| `out/gh_search.txt` | פלט מכונה ישיר של `gh api` (נאסף בלולאת shell), בלי עריכה |
| `out/adds_facts.txt` | פלט מכונה ישיר, בלי עריכה. הוא נוצר מקטע קוד inline (פייתון ו-git: `log --all --find-object`, `for-each-ref --contains`) שלא נשמר כקובץ. הנתונים שלו נבדקו מחדש ב-`code/detailed_doc.py` (קצוות הענפים) |
| `out/k13_regenerated/SHA256SUMS_uncompressed`, `out/k13_regenerated/rupcheck_out_regenerated.txt` | פלט מכונה ישיר של `sha256sum` ושל `c8_rupcheck`, בלי עריכה |
| `COMPLEMENT_55_DETAILED.md` | פלט מכונה של `code/detailed_doc.py`. הטקסטים שבתוך הקוד נכתבו ביד. לא נערך אחרי שנוצר |
| `ROUND2_ANSWERS.md`, `K13_FREE_CANON_SEARCH.md`, `ROUND2_JOURNAL.md` | נכתבו ביד. כל הציטוטים שבהם הועתקו מילה במילה מ-`git show` |

## חריגות ומגבלות

- **סדר מול ההוראה:** השחזור שלי רץ לפני שההוראה "do not regenerate" הגיעה. לא דחפתי gz משוחזרים.
- **תזמון הסריקה:** הסריקה של k13 רצה לפני שהמתאם דחף את 5e49652. לכן היא לא כוללת את הקבצים המשוחזרים, וגם לא אמורה לכלול אותם.
- **מה לא הוכח:** זהות בבית בין השחזור לבין הקבצים המקוריים. ה-hash המקורי לא נרשם מעולם (0 התאמות בכל קובצי ה-checksum).
