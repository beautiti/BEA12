# (E) חיפוש עצמאי של `k13_v0_free_canon.cnf/.drat` ו-`k13_v2_free_canon.cnf/.drat`, ובדיקה צולבת של השחזור של המתאם

**מקור:** הסוכן העוקב, סבב 2. הקוד: [`code/k13_search.py`](code/k13_search.py). הפלטים: [`out/k13_hits.tsv`](out/k13_hits.tsv), [`out/k13_dimacs_headers.tsv`](out/k13_dimacs_headers.tsv), [`out/gh_search.txt`](out/gh_search.txt), [`out/k13_regenerated/`](out/k13_regenerated/).

## התשובה בקצרה

- **ארבעת הקבצים המקוריים לא נמצאים באף מקום שאפשר להגיע אליו**:
  - לא בשני המאגרים, כולל אובייקטים שלא נגישים מאף ref;
  - לא בתוך אף ארכיון, בשום שם ובשום נתיב;
  - לא ב-GitHub.
- **הם נכתבו רק לתיקייה זמנית של סשן אחר**, שכבר לא קיים:
  `/tmp/claude-0/-home-user/e40220be-2ce4-58c2-9d5e-a4445ab45b32/scratchpad/auto/proof/`. כך כתוב ב-`robot/automata/out/a2_k13_proof.txt` (Mor, 030e52a).
- **השחזור של המתאם מאושר:**
  - הרצתי את השחזור בעצמי, באופן בלתי תלוי, וקיבלתי פלט זהה בבית.
  - כל המספרים שנרשמו במקור תואמים: מספר המשתנים, מספר הסעיפים, ו-UNSAT.
  - גם מספר הלמות שבדק ה-RUP תואם: 330518 ו-412002.
  - הקלטים הם הקלטים הקנוניים שהסקריפט מצפה להם.
- **זהות לקבצים המקוריים לא ניתנת להוכחה ב-hash:**
  - ה-hash של המקור לא נרשם בשום מקום.
  - הראיה לזהות היא הדטרמיניזם: אותו קוד, אותם קלטים ואותה גרסת solver נותנים אותם מספרים בדיוק.

## איפה חיפשתי, ומה נמצא

| # | איפה | איך | תוצאה |
|---|---|---|---|
| 1 | **כל האובייקטים** בשני המאגרים (Mor: 2,137 blobs עם מועמדים; Mor99: 744). כולל אובייקטים שלא נגישים, refs/pull, וקומיטים שהובאו לפי SHA | `git cat-file --batch-all-objects`, ב-4 shards (`k13_search.py`) | אין קובץ בשם `free_canon` או `k13_v0`/`k13_v2` עם התחלה חופשית. אין כותרת `p cnf 49634 565228` ואין `p cnf 49894 566541`. |
| 2 | **כל איברי הארכיונים**, ברקורסיה: zip, tar, gz, bz2 ו-xz, כולל cnf.gz ו-drat.gz קטועים (zlib.decompressobj) | אותו סקריפט | נמצאו 27 כותרות DIMACS, ב-13 צורות שונות. כולן של T4 או CAL, בלי איפוס: (28457,480670) (51194,569856) (51454,574315) (51454,578839) (55094,597221) (57694,610351) (60814,626107) (65494,649741) (71734,681253) (82654,736399) (96434,805988). בנוסף יש שני קובצי בדיקה של הבודק, `t1.cnf`/`t2.cnf`: (3,2) ו-(2,4). **אין אף כותרת עם 565228 או 566541.** |
| 3 | **שמות בכל נתיב**, כולל נתיבים בתוך ארכיונים | regex `free_canon\|k13_v0\|k13_v2` על השם | 32 התאמות שם. כולן `k13_v0_split_...`/`k13_v2_full_...`/`k13_v2_split_...` של T4. אף אחת לא `free_canon`. |
| 4 | **טקסט**: `free_canon`, `e40220be`, `auto/proof`, `565228`, `566541`, `330518`, `412002` | חיפוש בתוכן של כל blob | `free_canon`, `e40220be` ו-`auto/proof` נמצאים רק ב-`robot/automata/out/a2_k13_proof.txt` ובקבצים שלנו. `565228`/`566541` נמצאים רק כטקסט: בפלט של Tomi2 (`angel/Tomi2/computations/t2_c1_c1b_out.txt`, Mor99, 55b1c36) ובהעתקים שלו (`branch_docs/Mor99/Titi/...`, `archive/unmerged_commits/.../0012-Tomi2-output-agent-2.patch`, `ALL_TOKENS*`, `Kiki/out/unsat_runs.tsv`). שאר ההופעות של 566541, 330518 ו-412002 הן מספרים מקריים, כמו float ב-`s11_questions_output.json`. |
| 5 | **תעודות יתומות**: DRAT בלי CNF תואם | הצלבה של 13 שמות הבסיס של DRAT | לכל אחד מ-13 קובצי ה-DRAT יש CNF תאום, ואף אחד מהתאומים אינו בגודל של התחלה חופשית. |
| 6 | **שני ה-gz הקטועים** | פריסה חלקית | `metonic_year` cnf.gz: `p cnf 82654 736399` (CAL). `year_kind` drat.gz: התעודה של CAL. אף אחד מהם אינו free_canon. |
| 7 | **GitHub code search** (`gh api search/code`), שני המאגרים | `free_canon`, `k13_v0_free_canon`, `k13_v2_free_canon`, `565228`, `566541` | 0 תוצאות, חוץ מ-`565228`/`566541` ב-Mor: `branch_docs/Mor99/Titi/angel/Tomi2/computations/t2_c1_c1b_out.txt` (הפלט של Tomi2). ב-Mor99: 0. |
| 8 | **GitHub commit search** | `free_canon`, `k13 proof`, `free start`, `DRAT` | 0 תוצאות, חוץ מ-`DRAT`: `6ff98ac9ee` ו-`08457b35ab`, שניהם של T4. |
| 9 | **רשימת הענפים** בשני המאגרים, ו-push events | `gh api .../branches` ו-`.../events` | אין ענף או push שמכילים את הקבצים. |
| 10 | **ה-producer האחר עם אותם מספרים** (Tomi2 `t2_c1b_mealy_freestart.py`) | קריאת הקוד ותיעוד הריצה | הוא הפיק `freestart_v0 K=13 sb=on constr=off: ... vars=49634 clauses=565228 -> UNSAT in 11s` ו-`freestart_v2 ... vars=49894 clauses=566541 -> UNSAT in 15s`. הסקריפט **לא כותב** CNF או DRAT, ותיעוד הריצה של Tomi2 אומר שלא הופקו תעודות DRAT. |

**הערה על הזמן:** הסריקה רצה לפני שהמתאם דחף את `5e49652` ואת `dcab7ab`. הקבצים שהמתאם שחזר (`Kiki2/restore/k13_free_canon_REGENERATED/*.gz`) לא נספרים בטבלה כ"נמצאו". הם שחזור, לא המקור.

**הערה על Tomi2 מול a2:**
- לשתי הריצות אותם מספרי משתנים וסעיפים בדיוק: v0 49634/565228, v2 49894/566541.
- זה לא מוכיח שהנוסחאות זהות. ב-registry של robot/automata (`a_registry.py`) כתוב ש-v2 של Tomi2 משתמש במחלקה comp1 (TA3), ו-a2 משתמש במחלקה הקנונית.
- החלפה של תוויות הקלט יכולה לשמור על מספר הסעיפים ולשנות את הנוסחה. לכן "אותם מספרים" לבדם לא מזהים קובץ.
- מה שמזהה את הקבצים של a2 הוא הנתיב `auto/proof/k13_*_free_canon.*` שבתוך `a2_k13_proof.txt`.

## השחזור שלי, והבדיקה הצולבת מול המתאם

**המתאם ביקש לא לשחזר.** ההודעה הגיעה אחרי שכבר הרצתי. לכן השתמשתי בהרצה שלי רק כבדיקה בלתי תלויה, ומחקתי את עותקי ה-gz שלי כי הם כפילות. נשארו רק ה-hash-ים ופלט הבודק.

| רכיב | מה אני השתמשתי בו | מה המתאם השתמש בו (`origin/Kim`, 5e49652) | זהה? |
|---|---|---|---|
| `a2_mealy.py` | `030e52a:robot/automata/code/a2_mealy.py`, blob `75f9568b` | `code/a2_mealy.py`, blob `75f9568b` | כן. גם ב-efff515 זה אותו blob. |
| `records.csv` (titi2) | Mor99 `a22d6f7:angel33/claude/out/records.csv`, blob `8a6bbee4…` | `inputs/records.csv`, מ-`4470898^` | כן (אותו blob) |
| `06_records_full.csv` | Mor99 `d4b43e2:$P/06_records_full.csv`, blob `2808e574…`. ‏`P=three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units`, הנתיב שב-README | `inputs/06_records_full.csv`, מ-`3da600b^` | כן (אותו blob) |
| הבודק | `c8_rupcheck.c` v2, blob `bbf52fa` (sha256 `998a55c6…`), Mor99 84893db, gcc 13.3.0 | `code/c8_rupcheck.c`, blob `bbf52fa` | כן |
| solver | python-sat 1.9.dev27 (cadical153), Python 3.13 | לפי `ENV.txt` | — |

**הפלט:**
```
v0 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=16 clauses=565228 -> UNSAT (15s)
v2 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=566541 -> UNSAT (20s)
p cnf 49634 565228      (k13_v0_free_canon.cnf)
p cnf 49894 566541      (k13_v2_free_canon.cnf)
== v0  lemmas checked (RUP): 330518  VERIFIED: top-level conflict -> UNSATISFIABLE
== v2  lemmas checked (RUP): 412002  VERIFIED: top-level conflict -> UNSATISFIABLE
```

**sha256 של הקבצים הלא-דחוסים.** כל ארבעת הערכים זהים לערכים ב-`origin/Kim:Kiki2/restore/k13_free_canon_REGENERATED/SHA256SUMS_uncompressed.txt`:
```
dba1546c810bb9a6450b7851515543f01e2971942e7022152733ebdce21b2e6b  k13_v0_free_canon.cnf
9497e99bd6863b4ad1518fdc2891891906019d2bb8ce0192e0e3991f36de7481  k13_v2_free_canon.cnf
d1f02a5ae3fe2f7a0127ca3d1a117db69b293c03c03872646fe6f36b57eb0672  k13_v0_free_canon.drat
826abe06958506bfb9231204a97c7196941030ef3c1540ba1365904383be149b  k13_v2_free_canon.drat
```

### בדיקה מול הטקסט המקורי (`a2_k13_proof.txt`, 030e52a)

| מספר | במקור | אצלי | אצל המתאם |
|---|---|---|---|
| clauses, v0 | 565228 | 565228 | 565228 |
| clauses, v2 | 566541 | 566541 | 566541 |
| symbols v0/v2 | 16 / 17 | 16 / 17 | 16 / 17 |
| blocks / steps | 8 / 1741 | 8 / 1741 | 8 / 1741 |
| lemmas checked, v0 | 330518 | 330518 | 330518 |
| lemmas checked, v2 | 412002 | 412002 | 412002 (לפי K13_FREE_CANON.md) |
| VERIFIED | `top-level conflict -> UNSATISFIABLE` | אותו טקסט | אותו טקסט |
| זמן solver | 12s / 18s | 15s / 20s | 16s / 20s |

**המסקנה: מאשר. לא מצאתי סתירה.** שתי הערות קטנות, ואף אחת מהן לא סותרת:
1. **הזמנים שונים.** זה זמן ריצה, לא תוכן.
2. **שורה חסרה במקור:**
   - הבודק v2 מדפיס ל-stdout `original clauses read: 565228 (header 565228)` (שורה 49 בקוד). גם הפלט שלי וגם הפלט של המתאם מכילים אותה.
   - ב-`a2_k13_proof.txt` המקורי היא לא מופיעה. מופיעות רק שתי השורות האחרונות ואחריהן `real/user/sys`.
   - ההסבר הסביר: הפלט המקורי סונן, למשל עם `| tail -2`. גרסה 1 של הבודק מדפיסה את אותה שורה, ולכן החוסר לא מעיד על בודק אחר.
   - זו השערה. היא לא מוכחת בקוד שבקומיט.

### האם הקלטים הם הקנוניים שהסקריפט מצפה להם

**כן**, משלוש סיבות:
1. **README של robot/automata (030e52a), סעיף "הרצה מחדש":**
   - כתוב שם: `git -C <Mor99> show origin/titi2:angel33/claude/out/records.csv` ו-`git -C <Mor99> show origin/Titi:$P/06_records_full.csv`, עם `P=three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units`.
   - שני הנתיבים כבר לא קיימים בקצה של הענפים האלה:
     - `records.csv` הועבר מ-titi2 ל-`copies` בקומיט `4470898` (2026-12-03 22:42).
     - הקורפוס הוסר מ-Titi בקומיט `ab22429` (2026-12-03 19:06, "Remove the 996-file corpus ...").
   - הריצה של a2 (קומיט 030e52a) הייתה ב-2026-12-03 16:28, לפני שתי ההסרות. לכן ה-blob שהריצה ראתה הוא זה שהיה שם לפני ההסרה:
     - `records.csv` = `8a6bbee4` (זהה ב-`4470898^` וב-`a22d6f7`);
     - `06_records_full.csv` = `2808e574` (זהה ב-`d4b43e2`, הקומיט שהכניס אותו ל-Titi, וב-`3da600b^`, ענף three-agents).
   - אני והמתאם השתמשנו באותם שני blob-ים.
2. **הקוד עצמו בודק את הקלט:** `a2_mealy.py` מריץ `assert len(canon)==1749` על ה-cls של S11 מ-records.csv, ואת ההנחה הזו גם `a3_checks.py`/`a4_clique.py` מניחים. ה-assert עבר.
3. **התוצאה תואמת:** symbols=16/17, steps=1741 ו-blocks=8 תואמים בדיוק. קלט אחר, למשל cls מסוג comp1, היה משנה את הנוסחה.

### hash של המקור

- חיפשתי את ארבעת ה-sha256 בכל קובצי ה-checksum של שני המאגרים: `ag_checksums.tsv` של סבב 1 ו-`git grep` על כל ה-refs.
- **0 התאמות.** ה-hash המקורי לא נרשם מעולם.
- לכן זהות בבית למקור לא ניתנת להוכחה. מה שמוכח הוא זה:
  - (א) השחזור דטרמיניסטי: שתי הרצות בלתי תלויות, בשני סשנים, נתנו את אותם בתים;
  - (ב) כל מספר שהמקור רשם מתקיים.
