# יומן הסוכן העוקב (Kiki2/agent)

תפקיד: לעקוב אחרי הסריקה הראשית של Claude (`Kiki2/`, קומיט `4ce363b`), למצוא סקריפטים ופלטים של "מצבי מכונה" שלא נכללו, ולבדוק מה נכלל בטעות. לא נגעתי בקבצים של Claude. כל הביטויים רצים עם `re.I`. השעות לפי UTC, 2026-12-11.

## A01: קריאת העבודה של Claude
- נקראו: `MACHINE_STATES_LIST.md`, `EXCLUSIONS.md`, `JOURNAL.md`, `code/ms_scan.py`, `code/ms_classify.py`, `out/ms_scan.out`.
- מה Claude סרק: 52 refs, אחרי `git fetch origin '+refs/heads/*:refs/remotes/origin/*'`. כלומר רק `refs/heads` בשרת, ועוד ה-refs המקומיים.
- נקודות חשודות שזיהיתי בקוד, לפני הרצה:
  1. **refs:** לא נבדקו `refs/pull/*` בשרת, ולא קומיטים של ענפים שנמחקו מהשרת לפני שה-clone נוצר.
  2. **שורת ריצה:** `RX_RUN` דורש `k\s*=\s*\d+` באותה שורה עם `SAT|UNSAT`. פלט JSON (`"k": 13`), שורות `s UNSATISFIABLE` של פותר, ואימות DRAT (`VERIFIED`) לא נתפסים.
  3. **חסמים בלי פותר:** "clique lower bound on k", "contradictory contexts" לא מוגדרים כמבנה.
  4. **`META_PATH` רחב מדי** (`spec`, `truth`, `render`, `verification`, `/raw/`, `signature`...), אבל פטור ממנו כל קובץ עם שורת ריצה, ולכן נכנסו inventories וטבלאות ציטוטים.
  5. **סיומות:** `.c`, `.patch`, `.jsonl` הוחרגו לפי סוג בלבד.
  6. **ארכיונים:** שני `.gz` קטועים נרשמו כשגיאה ולא פוענחו חלקית.
  7. **חתימה:** נאספו hash-ים רק משורות שמתחילות ב-hash, בקבצים בשם `SHA256SUMS`/`*.sha256`/`MANIFEST*`.

## A02: refs שלא נסרקו (ממצא)
- `git ls-remote origin` ב-Mor: מלבד 27 `refs/heads` יש **9 refs מסוג `refs/pull/N/head`**. ב-Mor99: אין.
- הקומיטים של PR 6 (`f60ba15`) ו-PR 7 (`739b57f`) **לא היו קיימים בכלל ב-clone**.
  - **פקודה:** `git fetch origin '+refs/pull/*/head:refs/agentpull/*'`
- `gh api repos/beautiti/<repo>/events` (אירועי Push/Create/Delete): בדקתי שכל `head` ו-`before` של Push קיים מקומית (`git cat-file -e`).
  - ב-Mor חסרו 8 קומיטים, וב-Mor99 0.
  - הבאתי את כולם לפי SHA: `git fetch origin +<sha>:refs/agentsha/<sha>`. כל 8 הצליחו.
- **מה הם הוסיפו** (`git rev-list <new> --not <52 refs>`): 10 קומיטים ו-45 אובייקטים חדשים.
  - 8 מהקומיטים הם "move all N files to branch 'copies' … branch is now empty", כלומר מחיקות בלבד.
  - **2 קומיטים עם תוכן, מהענף `Titi` של Mor, שנמחק מהשרת:**
    - `030e52a` "robot/automata: synthesis of the 77 automata files": בתוכו `a2_mealy.py` (pysat, Mealy, K, reset), `a2_k13_proof.txt` (K=13 UNSAT), `a4_clique.py`, `a5_open.py` ועוד.
    - `efff515` "add independent verifier a6": בתוכו `a6_verify_cal.py` ו-`a6_verify_cal_out.txt`.
  - שני הקומיטים קיימים בשרת: `gh api repos/beautiti/Mor/commits/<sha>` החזיר אותם. לכן יש להם לינק לחיץ.
- **ענפים שנמחקו מהשרת ולא הופיעו ברשימה של Claude:** `Titi` (Mor), `claude/fix-dynamic-system-state-1749-lbkkhg` (PR 6), `claude/statistical-order-file-y5yu17` (PR 7), `claude/github-documentation-system-29xco7`, `claude/vigilant-clarke-2eu6w3` (PR 5; ה-ref המקומי `pr5`), `claude/vigilant-einstein-4kjf2y` ב-Mor.

## A03: בדיקה ידנית של פריטים שנכללו אצל Claude
- `robot/audit77/code/titi14.py`: סקריפט סיווג שכותב `TITI14_CATEGORIES.md`/`.tsv`. הוא דוח, לא חישוב.
- `step1749_rebuild/T1b_lp.py` ו-`T4_rerun/t1b_B.py`: התאמת פונקציית תועלת ליניארית `w·phi(y)` ב-z3 (העדפה מוצהרת). אין בהם מצבי מכונה. אצל Claude הם בקטגוריות S3 ו-S6.
- `simplx/deg23/outputs/deg23_Q.txt`: השורה "states per weekday label k=0 (1=Sun..7=Sat" נתפסה בגלל Sat (שבת). שם k הוא היסט (shift) בבדיקת דרגה. זו הכללה שגויה.
- `kim3/sat.py` ו-`kim2_code/mealy_test.py`: חישובי Mealy אמיתיים. אצל Claude הם נכללו בצדק.
- inventories וטבלאות ציטוטים שנכנסו ל-O1/O2 בגלל שורת ריצה: `FULL_LIST.tsv`, `*_items.tsv`, `marker_lines.tsv`, `units.tsv`, `ALL_TOKENS_definitions.tsv`, `*COMMITS.txt`, `auto_quotes.tsv`, `strong_defs.tsv`, `formulas14/ACCOUNTING.tsv`, `raw/hits_all_lines.tsv`, `raw/statements.tsv`, `copies63_categories.tsv`, `titi14_categories.tsv`. הם מוחרגים כקבצי מטא.

## A04: סריקה עצמאית (`code/agent_scan.py`)
- **הרצה ראשונה:** נעצרה אחרי 30 דקות (מגבלת זמן של משימת רקע), בלי פלט.
- **התיקון:**
  - prefilter של מחרוזות לפני הביטויים של הסוכן. שלושת הביטויים של המשתמשת רצים תמיד.
  - 4 shards (`SHARD`/`NSHARD`), ואיחוד ב-`code/agent_merge.py`, שגם מחיל את בדיקת החתימה על כל התוצאות יחד.
- **הרצה שנייה:** 4 shards, בערך 400–530 שניות לכל אחד. נמצא באג: `.cnf.gz` ו-`.drat.gz` לא היו ב-`ARCH`, ולכן לא פוענחו. התיקון נרשם ב-`out/ag_run_history.txt`.
- **הרצה שלישית (הסופית):**
  - נסרקו 69 refs (Mor 61, Mor99 8) ו-11,312 זוגות (מאגר, blob).
  - נפתחו 1,579 ארכיונים, ובהם 7,405 קבצים.
  - 5,240 מיקומים מועמדים.
  - נמצאו 3,448 hash-ים שונים בקבצי checksum ו-182 קבצי `.sig`.
  - שני ה-`.gz` הקטועים פוענחו חלקית.

## A05: סיווג (`code/agent_classify.py`) והשוואה ל-Claude לפי sha256
- **סבב 1:** 112 תכנים נכללו. 58 תוספות ו-68 דחיות לעומת Claude.
  - **הבדיקה הראתה ש-32 מהדחיות היו טעות שלי:** בדקתי הקשר של מצבי מכונה רק במונחים שנמצאו בקובץ, ולא בשם הקובץ. לכן `05_mealy_S*.out` ו-`log_v*_full.txt` נדחו.
  - **תיקון:** ההקשר נבדק גם בנתיב, וגם במונחים של `RX_MS` של המשתמשת (`clauses=`, `vars=`, `symbols=`, `reset=`, `planted`, `solver`, `cnf`).
- **סבב 2:** 36 דחיות. כולן נבדקו ביד, וכולן הן קבצי מטא או הכללות שגויות (A03).
- **9 תכנים ש-Claude כלל לא היו מועמדים אצלי:** `05b_mealy_ext_S7..S10.out` ו-`07_reset_conflict.out`. הביטוי שלי לא כלל את "input prefix" ו-"output alphabet".
  - `07_reset_conflict.out`: חישוב אמיתי.
  - `05b_mealy_ext_*`: מכילים רק "INTERRUPTED … הפלט חלקי", ולכן מוטלים בספק.
- **בדיקה ידנית של התוספות** (כל אחת נקראה; ההחלטות ב-`code/review.tsv`):
  - **נכללו:**
    - `log_cal13.txt` ו-`log_k13_exact.txt`: ריצות K=13 ששמן `k13_…`, ו-`RX_RUN` של Claude דורש `k=`.
    - `out_check*.txt`: אימות RUP של תעודות K=13.
    - `rupcheck.c` ו-`c8_rupcheck.c`.
    - `reproduce_fast.sh`.
    - `06_hidden_state.out`: חסם clique.
    - גרסה נוספת של `mealy_test.py`.
    - `kim3/tests/test_sat.py` ו-`RESULTS.txt`.
    - `kim2_code/regularity_test.*` ו-`yes_no_verify.*`, מסומנים "mixed".
    - כל קבצי החישוב ב-`robot/automata`.
  - **הוחרגו:**
    - קבצי ledger, תמלילי סוכנים (`.jsonl`), אינדקס טוקנים, טבלאות aspects, ופלטי סריקה של michel/short1.
    - `t_cost.py` ("Nothing here computes a result") ו-`coverage_audit.py`.
    - `id_component/out_*` ו-`step1749_rebuild/out_C3/C4/C5`: בודקים פונקציונליות של מפתח, ואין בהם ספירת מצבים K.
    - בינאריים מהודרים (`c8_rupcheck`, ‏`rupcheck`).
    - `06_regimes_clocks.out`: שם K=N הוא פרמטר המשטר.
- **סריקה נוספת** של קבצים שגם Claude וגם הסוכן החריגו, אבל יש בהם סימן חזק (pysat, cadical, drat, unsat, mealy, automat, clique): 346 תכנים, ונקראו ביד לפי נתיב.
  - מכאן נוספו `kim3/tests/*` ו-`kim2_code/regularity_test.*`/`yes_no_verify.*`.
  - `investigation7/…/2_automata__C*_base*_s*.json` (בתוך `MOR_complete_export_all_scripts_and_outputs.zip`): K = בסיס אוטומט, ולכן הוחרגו כמשמעות K אחרת.
- **קבצים בלי שום פגיעה של ביטוי** (`code/extra.tsv`): `robot/automata/code/a4_verify.py` ו-9 קבצי `clique_*.json`, תעודות של k ≥ N. קבצי ה-clique מגרסת `030e52a` (7 מהם) ריקים (0 בתים) ולא נכללו. הגרסאות המלאות שלהם הן מ-`efff515`.
- **תיקון סימון "נמחק":** ה-refs `refs/agentsha/*` ו-`refs/agentpull/*` אינם ענפים, ולכן הם לא נספרים כקצה ענף.

## A06: חתימה
- **על פריטים משותפים:** אין הבדל בין Claude לסוכן בסימון ✍️.
- **בתוספות:** תוכן אחד חתום מתוך 55: `step1749_rebuild/reproduce_fast.sh`, שרשום ב-`step1749_rebuild/MANIFEST.sha256`.
- **ארכיונים:** 2 מתוך 67 הארכיונים שמכילים פריטים שנכללו רשומים ב-`reports/formula_truth_14/MANIFEST.tsv` (`out/ag_archive_signed.tsv`).

## A07: שמות קבצים שמוזכרים ולא נמצאו (`code/agent_refcheck.py`)
- **9 שמות חסרים.** הממשי שבהם: `k13_v0_free_canon.cnf/.drat` ו-`k13_v2_free_canon.cnf/.drat`.
  - אלה תעודות ה-UNSAT של K=13 עם התחלה חופשית, ש-`a2_mealy.py` כתב ל-`/tmp/.../scratchpad`. הן לא נשמרו במאגר.
- **השאר:** שמות של ארגומנטים, או מחרוזות usage.

## A08: בדיקת לינקים (`code/agent_linkcheck.py`)
- **133 לינקים**, ב-70 קומיטים שונים.
- **מקומית:** `git rev-parse <commit>:<path>`.
- **בשרת:** `gh api repos/beautiti/<repo>/commits/<sha>`.
- **תוצאה: 0 תקלות.**

## A09: מספרים סופיים
- **הסוכן מוסיף 55 תכנים שונים, ב-67 מיקומים.**
  - 27 מהם נמחקו מכל הענפים, ו-1 חתום.
  - 27 מהם לא היו מועמדים אצל Claude, ו-28 היו מועמדים והוחרגו.
- **לדעת הסוכן, Claude כלל בטעות 36 תכנים**, רובם קבצי מטא. הם מפורטים ב-`AGENT_EXCLUSIONS.md`, סעיף 7.

**הרצה חוזרת** (מתוך `Kiki2/agent`):
```
for i in 0 1 2 3; do SHARD=$i NSHARD=4 python3 -I code/agent_scan.py & done; wait
python3 -I code/agent_merge.py
python3 -I code/agent_classify.py
python3 -I code/agent_refcheck.py
python3 -I code/agent_docs.py
python3 -I code/agent_linkcheck.py
```
הסריקה צריכה את ה-refs הנוספים: `refs/agentpull/*` ו-`refs/agentsha/*`. הפקודות שיוצרות אותם מופיעות ב-A02.
