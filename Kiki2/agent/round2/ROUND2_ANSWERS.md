# תשובות הסוכן העוקב, סבב 2: סעיפים B, C ו-D והשאלה הפתוחה

**מקור:** הסוכן העוקב. כל ציטוט כאן הוא מילה במילה מהקובץ שבקומיט המצוין. הפירוט של כל אחד מ-55 התכנים נמצא ב-[`COMPLEMENT_55_DETAILED.md`](COMPLEMENT_55_DETAILED.md). החיפוש של k13 נמצא ב-[`K13_FREE_CANON_SEARCH.md`](K13_FREE_CANON_SEARCH.md).

---

## B. האם הקבצים האלה רשומים במפורש ב-`AGENT_COMPLEMENT_LIST.md`?

**כן, כולם רשומים במפורש, כל אחד בשורה משלו עם לינק.** מספרי השורות נבדקו עם `grep -n` בקובץ שבקומיט `75e3ea7`. המתאם כתב "38-132", וזה נכון: הטווח הזה מכיל את כל הפריטים.

| קובץ | שורות ב-AGENT_COMPLEMENT_LIST.md | מה הוא מוכיח |
|---|---|---|
| `unified_units/CAL_params/log_cal13.txt` (6 גרסאות; לכל אחת יש blob אחר) | 38, 39, 40, 41, 42, 43 (AO1 #2-#7) | UNSAT ב-K=13 לכל אחד מ-7 פרמטרי הלוח העברי, כשהם מוסיפים לקלט v2. הגרסה הסופית (10daf30) מסתיימת ב-`k13_B_heb_day_v2_full_constr-on_sb-on_cadical153: ... vars=96434 clauses=805988 -> UNSAT in 108s` ואז `ALLDONE`. המודל הוא T4 בלי איפוס (TA9). |
| `unified_units/T4_rerun/log_k13_exact.txt` | 44 (AO1 #8) | UNSAT ב-K=13 בכל 7 המפרטים של T4 (v0/v2, full/split, constr, sb, ושני solvers), כולל sb-off: `vars=28457 clauses=480670 -> UNSAT in 86s`. מכאן שה-UNSAT לא תלוי ב-solver ולא בשבירת הסימטריה. |
| `unified_units/CAL_params/out_check.txt` (6 גרסאות) | 51, 52, 53, 54, 55, 56 (AO2 #2-#7) | אימות RUP עצמאי של 7 תעודות ה-DRAT של CAL. בגרסה הסופית יש 7 פעמים `VERIFIED: the empty clause is derived -> the formula is UNSATISFIABLE`, ומספרי הלמות הם 339122, 623573, 369920, 338017, 423855, 436508 ו-3260885. |
| `unified_units/T4_rerun/checker/out_check_k13.txt` (2 גרסאות) | 57, 58 (AO2 #8-#9) | אימות של 4 תעודות T4. ב-6ff98ac יש 3, ובלוק sb-off נקטע ("no-SB check pending"). ב-ba594f4 יש 4, ובהן `lemmas checked (RUP): 1339911` של sb-off. |
| `unified_units/T4_rerun/checker/rupcheck.c` | 120 (AS3 #3) | הבודק שהפיק את שני קובצי out_check. הוא "Independent forward RUP checker", ולמות RAT נדחות בו. |
| `c8_rupcheck.c` (2 גרסאות, בארכיון Kim2 וב-Mor99) | 118, 119 (AS3 #1-#2) | הבודק של Tomi1. גרסה 2 ("lemmas that are unit at top level are propagated") היא זו שאימתה את `a2_k13_proof.txt`, ובה השתמשנו בסבב 2. |
| `k13_B_metonic_year_..._cadical153.cnf.gz` (blob `dc03d69c`, קטוע) | 86 (AO4 #1) | מוכיח שכותרת ה-DIMACS `p cnf 82654 736399` זהה לשורה בלוג. זהו snapshot מ-547b082 שנלקח 22 שניות לפני הגרסה המלאה (`ad6ccd0f`, 5989940). אי אפשר להריץ עליו בודק. |
| `k13_B_year_kind_..._cadical153.drat.gz` (blob `0fbc7805`, קטוע) | 92 (AO5 #1) | תעודה חלקית: נכנסה ב-1a3a033 בזמן שהכתיבה עוד רצה. הגרסה המלאה (`f136295c`, 547b082) היא זו שאומתה ("lemmas checked (RUP): 623573"). הערכה שלה תיעודית בלבד. |
| `robot/automata/code/a4_verify.py` | 132 (AS4 #7) | בדיקה עצמאית של 84,255 הזוגות של קליקת v0. הפלט שלה נמצא בתוך `a4_clique_out.txt`: `clique size 411 pairs 84255 failed 0`. מכאן שהחסם k >= 411 עומד בבדיקה חיצונית. |
| 9 קובצי `clique_*.json` | 72-80 (AO3 #9-#17) | התעודות עצמן: רשימות אינדקסים שבזוגות אינם תואמים. k >= 411 (v0), k >= 408 (v2 קנוני), ו-k >= 258/211/190/145/45/48/31 לשבעת פרמטרי CAL. `clique_v2_411.json` זהה בבית ל-`clique_v0_411.json`, ולכן מופיע כמיקום שני של אותו תוכן. |

**אין פריט מהרשימה שחסר.** בסבב 1 `a4_verify.py` ו-9 קובצי ה-JSON לא נמצאו ב-regex, כי אין בהם ביטוי. הם נוספו אחרי קריאה ידנית של הקומיטים של `Titi` שנמחק (`code/extra.tsv`).

---

## C. "פריטים בעלי משמעות מעורבת": מה הכוונה

**ההגדרה:** פריט מעורב הוא קובץ שבו הביטוי של K מופיע ביותר ממשמעות אחת מתוך השלוש: מספר מצבי מכונה (`RX_MS`), רדיוס הסיב (`RX_FIBER`), ובסיס האוטומט (`RX_BASE`). לכן התאמה ל-regex לא מספיקה כדי לדעת איזה K נמדד, וצריך לקרוא את השאלה. אני כולל פריט כזה כי לפחות חלק אחד ממנו מודד מספר מצבים.

### `kim2_code/regularity_test.py` / `.out` (e30db8e)

ה-docstring מציג שתי שאלות:
```
Q1  Can block legality be decided reading left to right with finitely many
    summary states, or does it need an unbounded counter?
Q2  Can the reset-time rule be computed by an automaton reading t in base k
    (Thue-Morse style), or is it something else - primality, say?
```
- **Q1 = מצבי מכונה.** שואלים כמה מצבים יש לקורא שמכריע חוקיות. בפלט:
  - `R120 | PASS | Z1 phi_{n+1} = phi_n + h_n (mod 7): a 7-state counter | got (4547, 4547) | want (4547, 4547)`
  - `R122 | REPORT | bound on the number of summary states for S11 | |Omega_S11| * 7 = 113,479,786 - large, and finite`
- **Q2 = בסיס האוטומט (k של "k-automatic").** כאן k הוא הבסיס שבו קוראים את t, לא מספר מצבים:
  - `R230 | REPORT | why no automaton on t can compute A1a | ... An automaton reading t alone is given the wrong argument, in every base k`
  - `R250 | REPORT | ANSWER Q2 | NO for A1a: not computable by any automaton reading t in any base, because the rule is not a function of t. And not primality either. YES for A1b: period 7, hence k-automatic for every k.`
- **הסתייגות:** Q1 מודד את המצבים של קורא החוקיות, לא של מכונת ה-Mealy שחוזה את C. זו מדידה של מצבי מכונה, אבל של מכונה אחרת.

### `kim2_code/yes_no_verify.py` / `.out` (4f713ae)
- **Q1.40 = מצבי מכונה (ספירה ישירה):** `PASS Q1.40 reader-states-used : 4556 | הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים; כולם מתוך Omega x 7 סופי`
- **Q2.20–Q2.21 = בסיס האוטומט:** בונים DFA בבסיס 2 וסופרים את מצביו, כדי להראות שהוא משנן ולא מחשב:
  - `PASS Q2.20 dfa-exact : 4558 | DFA בבסיס 2 מקבל בדיוק את 15 זמני האיפוס, על כל 4,558 התאריכים`
  - `PASS Q2.21 dfa-states : 173 | אך הוא בן 173 מצבים ל-15 מספרים: הוא משנן, לא מחשב`
- **Q2.41 = בסיס האוטומט:** `PASS Q2.41 nominal-is-residue : [1, 2] | השריג = מחלקת שאריות mod 7 (או שתיים) -> k-אוטומטי לכל k>=2`
- **מה מעורב כאן:** ב-Q2.21 יש מספר מצבים (173), אבל של DFA שקורא את t בבסיס k=2. השאלה עצמה היא שאלת בסיס האוטומט. כל אחת משתי המשמעויות מופיעה בשורה הזו.

### `05b_mealy_ext_S7..S10.out` (Mor99, titi2): מה הורץ, איפה נעצר, והאם יש מדידה חלקית

- **מה הורץ:**
  - `angel33/limit/computations/05_mealy.py`. בקומיט `88a845a` נוסף לו `KMIN=int(sys.argv[3])`.
  - הוא הורץ ל-S7, S8, S9 ו-S10 עם k=21..60. ב-`runs.log`:
    `05b_mealy_ext_S7 START 2026-12-01T20:19:47Z (k=21..60)` (וכך גם ל-S8, S9 ו-S10).
  - אין סקריפט נפרד בשם 05b. ה-"ext" הוא אותו סקריפט עם KMIN=21.
- **איפה נעצר:**
  - `SUPERVISOR_LOG.md` (88a845a): `| 2026-12-01 20:20 | המשתמשת עצרה את הסוכן limit. נשמרו קבצי החישוב שלו (00–07). ...`.
  - לכן הריצה נעצרה כ-13 שניות אחרי שהתחילה.
  - הקומיט `2216871` הוסיף לכל קובץ: `INTERRUPTED: התהליך נעצר בהפעלה מחדש של המכונה (נמצא 2026-12-01 20:40 UTC). הפלט חלקי ואינו תוצאה סופית.`
- **התוכן המלא של כל קובץ** הוא שורת כותרת אחת ושורת INTERRUPTED. למשל:
  `segment S7: blocks 3, output steps 351, inputs 10, output alphabet 49`
- **האם יש מדידה חלקית?**
  - **אין.** אין אף שורת `k=..: SAT/UNSAT`.
  - הכותרת מודפסת לפני ה-solver הראשון, והיא מתארת רק את הנתונים: 3 בלוקים, 351 צעדים, 10 קלטים ו-49 ערכי פלט.
  - "output alphabet 49" אינו חסם על מספר המצבים בפני עצמו.
- **ההקשר:** הריצות הראשיות `05_mealy_S7..S10.out` (ברשימה של Claude) כן מכילות מדידות חלקיות:
  - S7 ו-S10 הגיעו ל-`k=13: UNSAT`, S8 ל-`k=11: UNSAT`, ו-S9 ל-`k=12: UNSAT`. כולן נקטעו באותה הפעלה מחדש.
  - **המסקנה:** לסגמנטים האלה התחום k=14..20 לא נבדק אף פעם, ו-k=21..60 רק התחיל.
- **סיכום:**
  - 05b נמצאים ברשימה של Claude. בסבב 1 סימנתי אותם כמוטלים בספק (`AGENT_EXCLUSIONS.md`, שורה 292).
  - הם תיעוד של ניסיון מדידה, לא מדידה.
  - אותו מצב קיים גם בקובץ `robot/automata/out/a2_v0_k17_free.txt`, שלא נכלל אצלי: `(stopped by hand after a4_clique proved k >= 411 > 17; no result)`.

---

## D. ישירה או עקיפה: פריטי AO2, AO3, AO6 ו-AS3

**הכלל:** מדידה ישירה קובעת עובדה על מספר המצבים של מכונה שמתאימה לנתונים, או מאמתת תעודה של עובדה כזו. מדידה עקיפה היא מכשיר או בדיקה של מכשיר, בלי טענה על הנתונים. לפי הכלל של המשתמשת, שני הסוגים נכללים.

### AO2: פלטי סטטוס ואימות של solver (9 פריטים). כולם ישירים.

| פריט | ישירה/עקיפה | נימוק |
|---|---|---|
| `robot/automata/out/a2_k13_proof.txt` | **ישירה** | UNSAT ב-K=13 עם התחלה חופשית ב-AP1 (v0 ו-v2 קנוני), ושני VERIFIED. זו ההוכחה היחידה בקומיטים לשאלת ה-AP1. |
| `CAL_params/out_check.txt` × 6 | **ישירה (אימות)** | כל בלוק הוא `VERIFIED ... UNSATISFIABLE` לנוסחה "מכונה עם 13 מצבים, קלט v2+פרמטר". אימות של תעודה הוא מדידה ישירה, כי הוא הופך טענת solver לעובדה מוכחת. הסתייגות: TA9, בלי איפוס. |
| `T4_rerun/checker/out_check_k13.txt` × 2 | **ישירה (אימות)** | אותו דבר ל-T4. בגרסה של 6ff98ac האימות של sb-off חסר. |

### AO3: חסמים ועקביות בלי solver (17 פריטים)

| פריט | ישירה/עקיפה | נימוק |
|---|---|---|
| `06_hidden_state.out` | **ישירה** | `clique lower bound on #states = 519 (verified=True) | upper bound = 4557`, וגם `NO machine of ANY size with this input resets at every block`. |
| `regularity_test.out` | **מעורבת**: Q1 ישירה, Q2 לא מצבים | ראו C. |
| `yes_no_verify.out` | **מעורבת**: Q1.40 ישירה, Q2.21 בסיס | ראו C. |
| `a3_checks_out.txt` | **(1) ישירה, (2) עקיפה** | (1) `NO reset machine of any size`. (2) אורך התיאור לכל k מול L_max קובע איזה k מותר, ולא מודד את המכונה. |
| `a4_clique_out.txt` | **ישירה** | `clique lower bound on k = 411 (verified=True)`, ועוד ביקורת שתולה שמחזירה 3. |
| `a5_open_out.txt` | **sh-3 ישירה, sh-2 עקיפה** | sh-3 נותן 7 חסמים תחתונים על k. sh-2 מראה הקשרים סותרים: המונים אינם מצב מספיק. זו שלילה של מועמד למצב, ולא ספירה. |
| `a6_verify_cal_out.txt` | **ישירה (אימות)** | `failed 0` ל-7 הקליקות. |
| `a_inputs_out.txt` | **בעיקר עקיפה**; 5A/5B ישירה | ביקורת קלטים. ההתנגשות בתחילת בלוק שוללת איפוס ל-q0 בכל גודל. |
| 9 × `clique_*.json` | **ישירה** | הנתון שממנו נובע החסם. בלי הקובץ אי אפשר לבדוק את החסם מחדש. |

### AO6: פלטי test-suite (2 פריטים). שניהם עקיפים.

| פריט | ישירה/עקיפה | נימוק |
|---|---|---|
| `kim3/tests/RESULTS.txt` (38d7b1f; da02014) | **עקיפה** | 4 בדיקות של `kim3/sat.py` על מכונות סינתטיות, למשל `test_minimal_states_unsat_then_sat PASSED`. הן מוכיחות שהכלי שסופר מצבים נכון: מוצא 2 מצבים כשצריך 2, ונותן UNSAT מוצלב. הן לא מודדות את הנתונים. |

### AS3: קוד מקור של בודקי RUP/DRAT (3 פריטים). כולם עקיפים.

| פריט | ישירה/עקיפה | נימוק |
|---|---|---|
| `c8_rupcheck.c` v1 (e5528ad), v2 (bbf52fa) | **עקיפה** | מכשיר. הוא לא מודד כלום בעצמו, אבל בלעדיו אין `VERIFIED` ב-a2_k13_proof.txt. v2 הוא הבודק שבו השתמשנו בסבב 2 (sha256 `998a55c6…`). |
| `T4_rerun/checker/rupcheck.c` | **עקיפה** | המכשיר שהפיק את out_check.txt ואת out_check_k13.txt. |

---

## השאלה הפתוחה: האם בודקים, פלטי אימות וחסמים נחשבים אצלי "חישובי מצבי מכונה"?

- **חסמים: כן, ישירות.** חסם תחתון מקליקה (k >= 411) או "אין מכונה בשום גודל" הוא טענה על מספר המצבים, בדיוק כמו UNSAT ב-K=13. ההבדל היחיד הוא שלא צריך solver.
- **פלטי אימות: כן, ישירות.** `VERIFIED ... UNSATISFIABLE` הוא השלב שהופך את "solver אמר UNSAT" ל"מוכח שאין מכונה עם 13 מצבים". בלעדיו התוצאה נשענת על ה-solver בלבד.
- **בודקים (קוד מקור): כן, בעקיפין.** הם המכשיר, לא המדידה. לפי הכלל "מדידה עקיפה נכללת", הם בפנים, ומסומנים כעקיפים כדי שלא יתבלבלו עם תוצאות.
- **בדיקות של הכלי על מכונות שתולות: כן, בעקיפין.** מאותה סיבה.
- **מה לא נכלל:**
  - ריצה שנקטעה בלי שורת תוצאה, כמו `a2_v0_k17_free.txt` ו-`05b_mealy_ext_*`. אין בה מדידה, לא ישירה ולא עקיפה.
  - סיכום או דוח שמצטט מדידה (`13_SYNTHESIS_AUTOMATA.md`, README). הוא מעתיק את המדידה ולא מבצע אותה.
