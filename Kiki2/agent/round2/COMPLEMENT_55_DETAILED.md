# פירוט מלא: 55 התכנים (67 מיקומים) של הרשימה המשלימה

**מקור:** הסוכן העוקב, סבב 2. המסמך מפרט את 55 התכנים של [`AGENT_COMPLEMENT_LIST.md`](../AGENT_COMPLEMENT_LIST.md) אחרי קריאה של התוכן ושל המקור שלו ב-git.

**איך נבנה:** הלינקים, הקומיט המכניס, קצוות הענפים וקומיט ההסרה נלקחו מ-[`out/adds_facts.txt`](out/adds_facts.txt). הנתונים האלה חושבו מ-`git log --all --find-object`, מ-`for-each-ref --contains` ומ-`git branch -a --contains`. הטקסטים ("מה הוא מחשב", "שורת מפתח", "מפיק" ו"מדידה") נכתבו ביד אחרי קריאת הקובץ, הסקריפט שהפיק אותו, ה-README וה-runs.log של אותו קומיט. הקוד: [`code/detailed_doc.py`](code/detailed_doc.py).

**שורת מפתח:** ציטוט מילה במילה מהקובץ, מהגרסה שבלינק הראשון.

**מדידה ישירה:** הקובץ קובע עובדה על מספר המצבים של מכונה שמתאימה לנתונים (SAT/UNSAT ב-K, חסם תחתון או עליון, "אין מכונה בשום גודל"), או מאמת תעודה של עובדה כזו. **מדידה עקיפה:** מכשיר או בדיקה של מכשיר, כמו קוד בודק, בדיקות על מכונות שתולות או driver, או גודל קשור (אורך תיאור כפונקציה של k). לפי הכלל של המשתמשת, שני הסוגים שייכים לרשימה.

**TA9:** כל ה-DRAT שבקומיטים (T4 ו-CAL) הם של נוסחה בלי איפוס בבלוקי AP1. רק `a2_k13_proof.txt` עונה על שאלת ה-AP1, והתעודות שלו לא נכנסו ל-git. ראו [`K13_FREE_CANON_SEARCH.md`](K13_FREE_CANON_SEARCH.md).

## 1. AO1: `a2_v2_canon_free.txt` (sha256 `9d2153ccb033…`)

**מיקומים:**
- [Mor:robot/automata/out/a2_v2_canon_free.txt](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/a2_v2_canon_free.txt), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/a2_v2_canon_free.txt`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** ריצות SAT של מכונת Mealy עם התחלה חופשית בכל בלוק AP1 (h>=7), קלט v2 עם cls קנוני, ב-K=14 וב-K=15. המשך ישיר של ה-K=13 שב-a2_k13_proof.txt.
- **שורת מפתח:**
```
v2 cls=canon K=15 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=739051 -> UNSAT (131s)
K=16,17: stopped by hand after a4_clique proved k >= 408 (canonical v2); no result
```
- **סקריפט מפיק וקלטים:** `robot/automata/code/a2_mealy.py` (030e52a), קלטים: `records.csv` של titi2 (cls קנוני) ו-`unified_units/06_records_full.csv`. הפקודה לפי README: `python3 code/a2_mealy.py v2 <K> free canon 06_records_full.csv records.csv`.
- **מדידה:** ישירה: SAT/UNSAT על השאלה "האם יש מכונה עם K מצבים". לא נכתבו DRAT ל-K=14/15, ולכן התוצאה לא מאומתת בתעודה.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 2. AO1: `log_cal13.txt` (sha256 `ed276e3ec039…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/log_cal13.txt](https://github.com/beautiti/Mor/blob/10daf304cc0d4f17eafccce97ceeffa96486fd8c/unified_units/CAL_params/log_cal13.txt), נכנס ב-`10daf30` (2026-12-01, "Update run outputs (heb_day proof check, regenerated p3ext output)")
- [Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/log_cal13.txt](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/log_cal13.txt), נכנס ב-`d4b43e2` (2026-12-01, "Save agents' working materials: scoped corpus, scratch extracts, run transcripts")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 12 ענפים בשרת: `Mor99:copies`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`, `Mor:claude/charming-lamport-c9gm0d`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l` ועוד 4. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor99:copies:claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/log_cal13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'"); הוסר מ-Mor99:claude/three-agents-system-analysis-23x08h בקומיט `3da600b` ("move 1517 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** הגרסה הסופית (7 שורות UNSAT ו-ALLDONE) של ריצות K=13 על קלט v2 שעודן בפרמטר אחד של הלוח העברי של תאריך n+1, לכל אחד מ-7 הפרמטרים. מודל: T4 בלי איפוס (constr-on, sb-on).
- **שורת מפתח:**
```
k13_B_heb_day_v2_full_constr-on_sb-on_cadical153: symbols=196 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=96434 clauses=805988 -> UNSAT in 108s
```
- **סקריפט מפיק וקלטים:** `unified_units/CAL_params/runcal.sh`, שמריץ `t4_cal13.py v2 full on on cadical153 "$p" proof` לכל פרמטר. הקלטים: `06_records_full.csv`, `06_transitions_full.csv` ו-`hebrew_timeline_S11.csv` (נתיב scratchpad של סשן 47368e64).
- **מדידה:** ישירה: UNSAT ב-K=13 לכל פרמטר. כל שורה מאומתת ב-out_check.txt. הסתייגות TA9: זו נוסחת T4 בלי איפוס ב-AP1, ולא שאלת ה-AP1.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\s*=\s*\d+`), אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: clauses=,cnf,symbols=,unsat,va`)

## 3. AO1: `log_k13_exact.txt` (sha256 `d66c250159d3…`)

**מיקומים:**
- [Mor:unified_units/T4_rerun/log_k13_exact.txt](https://github.com/beautiti/Mor/blob/6ff98ac9ee0c1ad4c031d7107e9ccb93acfd8405/unified_units/T4_rerun/log_k13_exact.txt), נכנס ב-`6ff98ac` (2026-11-30, "08: T4 k=13 exact spec runs, DRAT proofs and independent RUP checker (no-SB check pending)")
- [Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_k13_exact.txt](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_k13_exact.txt), נכנס ב-`d4b43e2` (2026-12-01, "Save agents' working materials: scoped corpus, scratch extracts, run transcripts")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 12 ענפים בשרת: `Mor99:copies`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`, `Mor:claude/charming-lamport-c9gm0d`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l` ועוד 4. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor99:copies:claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_k13_exact.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'"); הוסר מ-Mor99:claude/three-agents-system-analysis-23x08h בקומיט `3da600b` ("move 1517 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** ריצות K=13 של T4 בשבעה מפרטים (v0/v2, full/split, constr on/off, sb on/off, cadical153/glucose4). אחרי ALLDONE נוספה ריצה חוזרת של sb-off עם proof.
- **שורת מפתח:**
```
k13_v2_full_constr-on_sb-on_cadical153: symbols=23 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=51454 clauses=578839 -> UNSAT in 17s
k13_v0_split_constr-off_sb-off_cadical153: symbols=22 constrained_steps=1400 excluded(step,value)=0 freeze_steps=0 vars=28457 clauses=480670 -> UNSAT in 86s
```
- **סקריפט מפיק וקלטים:** `unified_units/T4_rerun/run13.sh`, שמריץ `t4_exact13.py <var> <mode> <constr> <sb> <solver> [proof]`. הקלטים: `unified_units/06_records_full.csv` ו-`06_transitions_full.csv`.
- **מדידה:** ישירה: UNSAT ב-K=13 בכל שבעת המפרטים. 4 מהם מאומתים ב-out_check_k13.txt. הסתייגות TA9: בלי איפוס.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\s*=\s*\d+`), אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: clauses=,cnf,symbols=,unsat,va`)

## 4. AO1: `log_cal13.txt` (sha256 `9fcfd3c513d0…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/log_cal13.txt](https://github.com/beautiti/Mor/blob/280792045802ff46dd3906052fb8a7429b438f02/unified_units/CAL_params/log_cal13.txt), נכנס ב-`2807920` (2026-11-30, "Calendar-parameter k=13 runs: interim log and proofs")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/8b70c8b4955b_log_cal13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של log_cal13.txt (שורה אחת, B_leap). נוצרה בזמן שהריצה עוד רצה.
- **שורת מפתח:**
```
k13_B_leap_v2_full_constr-on_sb-on_cadical153: symbols=37 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=55094 clauses=597221 -> UNSAT in 11s
```
- **סקריפט מפיק וקלטים:** כמו בגרסה הסופית (runcal.sh → t4_cal13.py).
- **מדידה:** ישירה (חלקית: פרמטר אחד).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\s*=\s*\d+`), אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: clauses=,cnf,symbols=,unsat,va`)

## 5. AO1: `log_cal13.txt` (sha256 `2d39e9e95b2b…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/log_cal13.txt](https://github.com/beautiti/Mor/blob/598994056552ee4e1fef720a23615adf27547c21/unified_units/CAL_params/log_cal13.txt), נכנס ב-`5989940` (2026-12-01, "10: proof-status column fixed")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/3ee7619fdbe3_log_cal13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של log_cal13.txt (5989940): חלק מ-7 השורות, בלי ALLDONE.
- **שורת מפתח:**
```
(שורת B_leap זהה לגרסה הסופית; נוספו שורות לפרמטרים הבאים)
```
- **סקריפט מפיק וקלטים:** runcal.sh → t4_cal13.py
- **מדידה:** ישירה (חלקית).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\s*=\s*\d+`), אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: clauses=,cnf,symbols=,unsat,va`)

## 6. AO1: `log_cal13.txt` (sha256 `75b4d062da91…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/log_cal13.txt](https://github.com/beautiti/Mor/blob/1a3a0339c60900980359a42f071e619bbdcd4aa1/unified_units/CAL_params/log_cal13.txt), נכנס ב-`1a3a033` (2026-11-30, "Calendar-parameter k=13: B_year_kind result")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/e55001b82d5d_log_cal13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של log_cal13.txt (1a3a033, "B_year_kind result"): B_leap ו-B_year_kind.
- **שורת מפתח:**
```
k13_B_year_kind_v2_full_constr-on_sb-on_cadical153: symbols=47 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=57694 clauses=610351 -> UNSAT in 25s
```
- **סקריפט מפיק וקלטים:** runcal.sh → t4_cal13.py
- **מדידה:** ישירה (חלקית).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\s*=\s*\d+`), אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: clauses=,cnf,symbols=,unsat,va`)

## 7. AO1: `log_cal13.txt` (sha256 `9cf718e98ebd…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/log_cal13.txt](https://github.com/beautiti/Mor/blob/b402a7a7e1dae7ea2b0abea152880b6d05e5a314/unified_units/CAL_params/log_cal13.txt), נכנס ב-`b402a7a` (2026-12-01, "11: P3-ext (LCG/QCG/GF(2) per regime), P2-fiber (valid fibers, choice rules), P1-cycle (cy")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/e829496d2393_log_cal13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של log_cal13.txt (b402a7a).
- **שורת מפתח:**
```
(שורות זהות לתחילת הגרסה הסופית)
```
- **סקריפט מפיק וקלטים:** runcal.sh → t4_cal13.py
- **מדידה:** ישירה (חלקית).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\s*=\s*\d+`), אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: clauses=,cnf,symbols=,unsat,va`)

## 8. AO1: `log_cal13.txt` (sha256 `43aa13ee2222…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/log_cal13.txt](https://github.com/beautiti/Mor/blob/547b082c82ea49fc90a6edfe49ce89a9a1b9c4d1/unified_units/CAL_params/log_cal13.txt), נכנס ב-`547b082` (2026-12-01, "10: real-repetition tests, boundary/interior, operators per transition type (affine, LCG, ")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/188e3f9dc5c6_log_cal13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של log_cal13.txt (547b082).
- **שורת מפתח:**
```
(שורות זהות לתחילת הגרסה הסופית)
```
- **סקריפט מפיק וקלטים:** runcal.sh → t4_cal13.py
- **מדידה:** ישירה (חלקית).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". `RX_RUN` של Claude דורש `k=13` בשורה (`(?<![A-Za-z_])k\s*=\s*\d+`), אבל שורות הריצה כאן כותבות את K בתוך שם התג (`k13_..._cadical153: ... -> UNSAT`), ולכן אף שורה לא זוהתה כשורת ריצה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: clauses=,cnf,symbols=,unsat,va`)

## 9. AO2: `a2_k13_proof.txt` (sha256 `ed00c24c3b63…`)

**מיקומים:**
- [Mor:robot/automata/out/a2_k13_proof.txt](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/a2_k13_proof.txt), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** הפלט של ריצות K=13 עם התחלה חופשית ב-AP1 (v0 ו-v2 קנוני), כולל הנתיבים שאליהם נכתבו `k13_v0_free_canon.cnf/.drat` ו-`k13_v2_free_canon.cnf/.drat`, ובדיקת RUP של שתי התעודות. אלה התעודות הראשונות שעונות על שאלת ה-AP1 (TA9).
- **שורת מפתח:**
```
v0 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=16 clauses=565228 -> UNSAT (12s)
lemmas checked (RUP): 412002 / VERIFIED: top-level conflict -> UNSATISFIABLE
```
- **סקריפט מפיק וקלטים:** `a2_mealy.py` (030e52a) עם `PROOF=<prefix>`. הקלטים: `records.csv` של titi2 ו-`06_records_full.csv`. הבודק: `c8_rupcheck.c` v2 של Tomi1. קובצי ה-CNF/DRAT נכתבו ל-scratchpad של סשן e40220be, שנמחק, ולא נכנסו ל-git. ראו (E).
- **מדידה:** ישירה: הוכחה מאומתת שאין מכונה עם 13 מצבים בשני הקלטים.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 10. AO2: `out_check.txt` (sha256 `84323208eb97…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/out_check.txt](https://github.com/beautiti/Mor/blob/10daf304cc0d4f17eafccce97ceeffa96486fd8c/unified_units/CAL_params/out_check.txt), נכנס ב-`10daf30` (2026-12-01, "Update run outputs (heb_day proof check, regenerated p3ext output)")
- [Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/out_check.txt](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/out_check.txt), נכנס ב-`d4b43e2` (2026-12-01, "Save agents' working materials: scoped corpus, scratch extracts, run transcripts")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 12 ענפים בשרת: `Mor99:copies`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`, `Mor:claude/charming-lamport-c9gm0d`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l` ועוד 4. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor99:copies:claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/out_check.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'"); הוסר מ-Mor99:claude/three-agents-system-analysis-23x08h בקומיט `3da600b` ("move 1517 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** הגרסה הסופית של out_check.txt: בדיקת RUP של 7 תעודות ה-DRAT של CAL ב-K=13.
- **שורת מפתח:**
```
lemmas checked (RUP): 3260885, deletions skipped: 3437714 / VERIFIED: the empty clause is derived -> the formula is UNSATISFIABLE
```
- **סקריפט מפיק וקלטים:** `runcal.sh` (אחרי כל פרמטר: zcat של cnf/drat, ואז `../T4_rerun/checker/rupcheck`). הקלטים: `k13_B_*_v2_full_constr-on_sb-on_cadical153.cnf.gz/.drat.gz`.
- **מדידה:** ישירה (אימות): 7 פעמים VERIFIED, כך ש-UNSAT ב-K=13 מוכח לכל פרמטר. הסתייגות TA9.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 11. AO2: `out_check_k13.txt` (sha256 `d8015e575beb…`)

**מיקומים:**
- [Mor:unified_units/T4_rerun/checker/out_check_k13.txt](https://github.com/beautiti/Mor/blob/ba594f4d2f1b21d6d730c98992d48ceb50d420c4/unified_units/T4_rerun/checker/out_check_k13.txt), נכנס ב-`ba594f4` (2026-11-30, "08: no-symmetry-breaking k=13 proof verified; export")
- [Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/out_check_k13.txt](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/out_check_k13.txt), נכנס ב-`d4b43e2` (2026-12-01, "Save agents' working materials: scoped corpus, scratch extracts, run transcripts")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 12 ענפים בשרת: `Mor99:copies`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`, `Mor:claude/charming-lamport-c9gm0d`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l` ועוד 4. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor99:copies:claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/out_check_k13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'"); הוסר מ-Mor99:claude/three-agents-system-analysis-23x08h בקומיט `3da600b` ("move 1517 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** out_check_k13.txt המלא (ba594f4): 4 תעודות T4 מאומתות, כולל sb-off.
- **שורת מפתח:**
```
lemmas checked (RUP): 1339911, deletions skipped: 1416211 / VERIFIED: the empty clause is derived -> the formula is UNSATISFIABLE
```
- **סקריפט מפיק וקלטים:** `T4_rerun/checker/rupcheck` (rupcheck.c) על `k13_*.cnf.gz/.drat.gz` של run13.sh.
- **מדידה:** ישירה (אימות). התעודה בלי שבירת סימטריה (sb-off) מראה שה-UNSAT לא נובע מאילוצי הסימטריה.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 12. AO2: `out_check.txt` (sha256 `9259f3eb9e75…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/out_check.txt](https://github.com/beautiti/Mor/blob/598994056552ee4e1fef720a23615adf27547c21/unified_units/CAL_params/out_check.txt), נכנס ב-`5989940` (2026-12-01, "10: proof-status column fixed")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/83fdc8f7c792_out_check.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של out_check.txt (5989940), 5 בדיקות.
- **שורת מפתח:**
```
(בלוקים זהים לתחילת הגרסה הסופית)
```
- **סקריפט מפיק וקלטים:** runcal.sh → rupcheck
- **מדידה:** ישירה (אימות, חלקי).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 13. AO2: `out_check.txt` (sha256 `40b3a50e5f42…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/out_check.txt](https://github.com/beautiti/Mor/blob/547b082c82ea49fc90a6edfe49ce89a9a1b9c4d1/unified_units/CAL_params/out_check.txt), נכנס ב-`547b082` (2026-12-01, "10: real-repetition tests, boundary/interior, operators per transition type (affine, LCG, ")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/c5ec71ba9d87_out_check.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של out_check.txt (547b082), 5 בדיקות.
- **שורת מפתח:**
```
(בלוקים זהים לתחילת הגרסה הסופית)
```
- **סקריפט מפיק וקלטים:** runcal.sh → rupcheck
- **מדידה:** ישירה (אימות, חלקי).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 14. AO2: `out_check.txt` (sha256 `c7360a627d96…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/out_check.txt](https://github.com/beautiti/Mor/blob/2c745123c96f530f00cca674fbff6b9c0ec98b07/unified_units/CAL_params/out_check.txt), נכנס ב-`2c74512` (2026-12-01, "Calendar-parameter k=13: further results and proof checks")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/ed1de51113fd_out_check.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של out_check.txt (2c74512), 6 בדיקות.
- **שורת מפתח:**
```
(בלוקים זהים לתחילת הגרסה הסופית)
```
- **סקריפט מפיק וקלטים:** runcal.sh → rupcheck
- **מדידה:** ישירה (אימות, חלקי).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 15. AO2: `out_check.txt` (sha256 `82e83fa402b3…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/out_check.txt](https://github.com/beautiti/Mor/blob/b402a7a7e1dae7ea2b0abea152880b6d05e5a314/unified_units/CAL_params/out_check.txt), נכנס ב-`b402a7a` (2026-12-01, "11: P3-ext (LCG/QCG/GF(2) per regime), P2-fiber (valid fibers, choice rules), P1-cycle (cy")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/16e0c21c3146_out_check.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של out_check.txt (b402a7a), 6 בדיקות.
- **שורת מפתח:**
```
(בלוקים זהים לתחילת הגרסה הסופית)
```
- **סקריפט מפיק וקלטים:** runcal.sh → rupcheck
- **מדידה:** ישירה (אימות, חלקי).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 16. AO2: `out_check.txt` (sha256 `9c416495c38b…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/out_check.txt](https://github.com/beautiti/Mor/blob/b75f595500c53f904a3c5b76f2470ba97e5e1e54/unified_units/CAL_params/out_check.txt), נכנס ב-`b75f595` (2026-11-30, "Calendar-parameter k=13: B_leap proof verified")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/ede24a12bdad_out_check.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** הגרסה הראשונה של out_check.txt (b75f595, "B_leap proof verified"): בדיקה אחת.
- **שורת מפתח:**
```
lemmas checked (RUP): 339122, deletions skipped: 500120
```
- **סקריפט מפיק וקלטים:** runcal.sh → rupcheck
- **מדידה:** ישירה (אימות, B_leap).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 17. AO2: `out_check_k13.txt` (sha256 `db781f556d07…`)

**מיקומים:**
- [Mor:unified_units/T4_rerun/checker/out_check_k13.txt](https://github.com/beautiti/Mor/blob/6ff98ac9ee0c1ad4c031d7107e9ccb93acfd8405/unified_units/T4_rerun/checker/out_check_k13.txt), נכנס ב-`6ff98ac` (2026-11-30, "08: T4 k=13 exact spec runs, DRAT proofs and independent RUP checker (no-SB check pending)")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/67e8913dbbbc_out_check_k13.txt`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** גרסת ביניים של out_check_k13.txt (6ff98ac): 3 VERIFIED. הבלוק של sb-off נקטע (הכותרת קיימת, בלי תוצאה), כמו שכתוב בהודעת הקומיט: "no-SB check pending".
- **שורת מפתח:**
```
lemmas checked (RUP): 352131, deletions skipped: 520945
```
- **סקריפט מפיק וקלטים:** rupcheck.c על תעודות run13.sh
- **מדידה:** ישירה (אימות, חלקי).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line". בפלט בדיקה אין שורת `K=n ... UNSAT`, רק `VERIFIED: ... UNSATISFIABLE`, ול-Claude אין כלל לפלט אימות של תעודה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: unsat cadical`)

## 18. AO3: `06_hidden_state.out` (sha256 `db3b7f989f59…`)

**מיקומים:**
- [Mor:branch_docs/Mor99/titi2/angel33/exports/angel33_package.zip](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/titi2/angel33/exports/angel33_package.zip) → `angel33/limit/run2/computations/06_hidden_state.out`, נכנס ב-`2da89f4` (2026-12-02, "Titi (Mor): every textual record from all 33 branches incl. blind and mapping agents; cate")
- [Mor:reports/formula_truth_14/formula_truth_14.zip](https://github.com/beautiti/Mor/blob/68da2a6c40b07d84f2a22a9d7a806be93ab9c842/reports/formula_truth_14/formula_truth_14.zip) → `formula_truth_14/inputs/formal/angel33_package.zip!/angel33/limit/run2/computations/06_hidden_state.out`, נכנס ב-`68da2a6` (2026-12-07, "formula_truth_14: single truth document for the 14 formulas, per population, recomputed fr")
- [Mor99:angel33/exports/angel33_package.zip](https://github.com/beautiti/Mor99/blob/65761eeb53f5683fc2b2c99b95b083ca4dc685ed/angel33/exports/angel33_package.zip) → `angel33/limit/run2/computations/06_hidden_state.out`, נכנס ב-`65761ee` (2026-12-01, "Merge branch 'titi2' of https://github.com/beautiti/Mor99 into titi2")
- [Mor:branch_docs/Mor99/titi2/angel33/limit/run2/computations/06_hidden_state.out](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/titi2/angel33/limit/run2/computations/06_hidden_state.out), נכנס ב-`2da89f4` (2026-12-02, "Titi (Mor): every textual record from all 33 branches incl. blind and mapping agents; cate")
- [Mor99:angel33/limit/run2/computations/06_hidden_state.out](https://github.com/beautiti/Mor99/blob/65761eeb53f5683fc2b2c99b95b083ca4dc685ed/angel33/limit/run2/computations/06_hidden_state.out), נכנס ב-`65761ee` (2026-12-01, "Merge branch 'titi2' of https://github.com/beautiti/Mor99 into titi2")

- **✍️:** לא (הקובץ עצמו). הארכיון `angel33_package.zip` שמכיל אותו רשום ב-`Mor:reports/formula_truth_14/MANIFEST.tsv`
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 12 ענפים בשרת: `Mor99:copies`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`, `Mor:claude/charming-lamport-c9gm0d`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l` ועוד 4. בנתיב המקורי הוא קיים ב-`Mor:Kim`, `Mor:Kim2`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l`, `Mor:kill1`, `Mor:titi`, `Mor:titi2`, `Mor:titi3`. הוסר מ-Mor99:titi2 בקומיט `4470898` ("move 2187 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** חסמים על מספר המצבים הנסתרים בכל 4,558 הרשומות (26 בלוקים): גודל קליקה של זוגות לא-תואמים (חסם תחתון) מול מונה (חסם עליון), לשישה זוגות של קלט ופלט. בנוסף: איפוס בכל בלוק בלתי אפשרי בכל גודל.
- **שורת מפתח:**
```
input (seg,φ_{n+1}) | output C_{n+1}: distinct inputs=45 distinct outputs=49 | incompatible pairs=925735 | clique lower bound on #states = 519 (verified=True) | upper bound = 4557 (counter)
reset-at-each-block variant: incompatible pairs among the 25 block starts = 21 -> NO machine of ANY size with this input resets at every block
```
- **סקריפט מפיק וקלטים:** `angel33/limit/run2/computations/06_hidden_state.py` (Mor99, titi2, 65761ee), על טבלת הרשומות המאוחדת של angel33. הסקריפט נמצא ברשימה של Claude. הפלט לא נמצא שם.
- **מדידה:** ישירה: חסם תחתון מאומת על מספר המצבים (519 עד 760, לפי הקלט והפלט), ושלילת איפוס בכל גודל.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only, no run line, no automaton output". אין שורת `k=n ... SAT`. `CONSTRUCT_OUT` מחפש "no machine with" ו-"states = N" רק ב-ext_terms, והטקסט הוא "NO machine of ANY size" ו-"#states = 519". (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output:  states = 5,states = 7`)

## 19. AO3: `regularity_test.out` (sha256 `372e9afa0819…`)

**מיקומים:**
- [Mor:kim2_code/regularity_test.out](https://github.com/beautiti/Mor/blob/e30db8e92bd92503a947bbac4b943b589ba6e228/kim2_code/regularity_test.out), נכנס ב-`e30db8e` (2026-12-10, "kim2_code/regularity_test.py: two yes/no questions, verified from the raw file")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 2 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`. בנתיב המקורי הוא קיים ב-`Mor:Kim`, `Mor:Kim2`.
- **מה הוא מחשב:** שתי שאלות כן/לא. Q1: האם קורא משמאל לימין עם מספר סופי של מצבי סיכום מכריע חוקיות של בלוק. Q2: האם אוטומט שקורא את t בבסיס k מחשב את זמני האיפוס.
- **שורת מפתח:**
```
R122 | REPORT | bound on the number of summary states for S11 | |Omega_S11| * 7 = 113,479,786 - large, and finite
R250 | REPORT | ANSWER Q2 | NO for A1a: not computable by any automaton reading t in any base, because the rule is not a function of t. And not primality either. YES for A1b: period 7, hence k-automatic for every k.
```
- **סקריפט מפיק וקלטים:** `kim2_code/regularity_test.py` (e30db8e), על קובץ הרשומות הגולמי, שה-sha256 שלו נעוץ בקוד (R000 `fd6e00da…`).
- **מדידה:** מעורבת. Q1 ישירה, על אוטומט אחר: חסם על מספר המצבים של קורא החוקיות, וגם "a 7-state counter" (R120). Q2 היא K במובן בסיס האוטומט, לא מספר מצבים. ראו (C).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only ... automaton". `KIND` נדלק על "automaton", אבל אין ביטוי של `CONSTRUCT_OUT`. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output:  automaton`)

## 20. AO3: `yes_no_verify.out` (sha256 `9752f8b549b7…`)

**מיקומים:**
- [Mor:kim2_code/yes_no_verify.out](https://github.com/beautiti/Mor/blob/4f713aef9d1eb9a65291dc83147cb237858b4760/kim2_code/yes_no_verify.out), נכנס ב-`4f713ae` (2026-12-11, "Kim2: bit-by-bit verification of the two yes/no questions, and a retraction")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 2 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`. בנתיב המקורי הוא קיים ב-`Mor:Kim`, `Mor:Kim2`.
- **מה הוא מחשב:** אימות ביט-אחר-ביט של שתי שאלות הכן/לא. Q1.40 סופר את מצבי הסיכום שהקורא ביקר בהם. Q2.20–21 בונה DFA בבסיס 2 שמקבל בדיוק את 15 זמני האיפוס, וסופר את מצביו.
- **שורת מפתח:**
```
PASS Q1.40 reader-states-used : 4556 | הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים; כולם מתוך Omega x 7 סופי
PASS Q2.21 dfa-states : 173 | אך הוא בן 173 מצבים ל-15 מספרים: הוא משנן, לא מחשב
```
- **סקריפט מפיק וקלטים:** `kim2_code/yes_no_verify.py` (4f713ae), על אותו קובץ גולמי.
- **מדידה:** מעורבת. Q1.40 היא ספירה ישירה של מצבים (קורא החוקיות). Q2.21 היא ספירת מצבים של DFA לבסיס 2, כלומר K של בסיס האוטומט, שמשמש להראות שאין חישוב. ראו (C).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only ... dfa, אוטומט". אין ביטוי של `CONSTRUCT_OUT`. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output:  dfa,אוטומט`)

## 21. AO3: `a3_checks_out.txt` (sha256 `02736ac22723…`)

**מיקומים:**
- [Mor:robot/automata/out/a3_checks_out.txt](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/a3_checks_out.txt), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/a3_checks_out.txt`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** (1) איפוס ל-q0 בתחילת בלוק: זוג תחילות בלוק עם אותו (weekday_beg, C_beg, first input) ופלט שונה. לכן אין מכונה עם איפוס, בשום גודל. (2) אורך תיאור של מכונת Mealy לכל k=13..19 מול L_max=2000 ביט.
- **שורת מפתח:**
```
conflicting pairs with identical (weekday_beg, C_beg, first input): [('2011-03-05', '2025-06-28')] -> NO reset machine of any size
|Sigma|=16 (Tomi2 v0 AP1): k=13: 1354 / free 1380 | ... | k=18: 2009* / free 2039*
```
- **סקריפט מפיק וקלטים:** `a3_checks.py` (030e52a). הקלטים: `records.csv` של titi2 ו-`06_records_full.csv`.
- **מדידה:** (1) ישירה: שלילה בכל גודל. (2) עקיפה: אורך התיאור כפונקציה של k קובע את ה-k המקסימלי שמותר תחת L_max, ולא מודד את המכונה עצמה.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 22. AO3: `a4_clique_out.txt` (sha256 `d3c310c3895d…`)

**מיקומים:**
- [Mor:robot/automata/out/a4_clique_out.txt](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/a4_clique_out.txt), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** חסם תחתון על k במודל התחלה חופשית (Def 9.1): קליקה של צעדים שלא תואמים זה לזה בזוגות, לשלושה קלטים, ועוד ביקורת של מכונה שתולה עם 3 מצבים. כולל בדיקה עצמאית של a4_verify ואת עלות התיאור של מכונה עם k=411.
- **שורת מפתח:**
```
v0 (phi_n,h_{n+1}): positions 1741, incompatible pairs 421488, clique lower bound on k = 411 (verified=True)
CONTROL planted 3-state, start=free: positions 1741, incompatible pairs 280288, clique lower bound on k = 3 (verified=True)
```
- **סקריפט מפיק וקלטים:** `a4_clique.py` (030e52a) על `06_records_full.csv` ו-`records.csv`. השורה "clique size 411 pairs 84255 failed 0" באה מ-`a4_verify.py 06_records_full.csv out/clique_v0_411.json`.
- **מדידה:** ישירה: k >= 411 (v0), 408 (v2 קנוני), 411 (v2 comp1). זה מסביר למה K=13..15 יוצא UNSAT.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 23. AO3: `a5_open_out.txt` (sha256 `3ab44f7916c9…`)

**מיקומים:**
- [Mor:robot/automata/out/a5_open_out.txt](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/a5_open_out.txt), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** sh-2: האם המונים added/replaced (שמתאפסים בכל בלוק AP1) קובעים את הצעד הבא. sh-3: קליקות AP1 עם קלט v2 שעודן בכל אחד מ-7 פרמטרי הלוח העברי, וה-k המקסימלי שמותר תחת L_max.
- **שורת מפתח:**
```
v2+B_leap: positions 1741, incompatible pairs 221079, clique lower bound on k = 258 (verified=True)
B_leap                     |Sigma|=  31  admissible k <= 10
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (030e52a, מתוקן ב-efff515). הקלטים: `06_records_full.csv`, `06_transitions_full.csv`, `records.csv` ו-`hebrew_timeline_S11.csv`. הוא טוען את `a4_clique.py` ומריץ את `run()` שלו.
- **מדידה:** sh-3 ישירה: חסם תחתון על k לכל פרמטר, בסתירה ל-k המותר (258 מול 10 ומטה). sh-2 עקיפה: הקשרים סותרים מראים שהמונים אינם מצב מספיק.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 24. AO3: `a6_verify_cal_out.txt` (sha256 `fe8e095520e2…`)

**מיקומים:**
- [Mor:robot/automata/out/a6_verify_cal_out.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a6_verify_cal_out.txt), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/a6_verify_cal_out.txt`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** בדיקה עצמאית, בפייתון רגיל, של 7 קליקות CAL: הליכה קדימה בשני הבלוקים עם קלט זהה עד שהפלט נפרד.
- **שורת מפתח:**
```
B_leap                     clique 258 (distinct 258)  pairs  33153  failed 0
```
- **סקריפט מפיק וקלטים:** `a6_verify_cal.py` (efff515) על 7 קובצי `clique_v2+B_*.json` ועל אותם קלטים כמו a5.
- **מדידה:** ישירה (אימות): כל 7 החסמים התחתונים על k מאומתים, 0 כשלים.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 25. AO3: `a_inputs_out.txt` (sha256 `110eea22fd50…`)

**מיקומים:**
- [Mor:robot/automata/out/a_inputs_out.txt](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/a_inputs_out.txt), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/a_inputs_out.txt`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** ביקורת הקלטים של קובצי האוטומטים (Tomi1 c8, Tomi2 t2_c1*, T4): הסכמה של כלל המחלקה, מוסכמת phi, עוגן השבוע, תחילות בלוקי AP1, והתנגשות איפוס ל-q0 בשתי המוסכמות.
- **שורת מפתח:**
```
conflicting pairs (same first input, different first output): 5 [(('2011-03-05', ('Sat', 3), 3), ('2020-05-02', ('Sat', 3), 1)), ...
```
- **סקריפט מפיק וקלטים:** `a_inputs.py` (030e52a). הקלטים: `records.csv`, `06_records_full.csv` ו-`control_records.csv`.
- **מדידה:** בעיקר עקיפה (ביקורת קלטים). החלק 5A/5B ישיר: שלילת איפוס ל-q0 בכל גודל.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 26. AO3: `clique_v0_411.json` (sha256 `a6ea01f5c915…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v0_411.json](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/clique_v0_411.json), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v0_411.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 411 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v0. כל זוג דורש שני מצבים שונים, ולכן k >= 411.
- **שורת מפתח:**
```
(מערך JSON של 411 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a4_clique.py` (030e52a), דרך `json.dump(... clique_{name.split()[0]}_{len(best)}.json)`. התוכן זהה בבית ל-`clique_v2_411.json` (קלט v2 comp1): אותה קליקה בדיוק.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 411. אומת בנפרד ב-`a4_verify.py` ("clique size 411 pairs 84255 failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 27. AO3: `clique_v2+B_heb_day_31.json` (sha256 `05eee0c60683…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2+B_heb_day_31.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_heb_day_31.json), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2+B_heb_day_31.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 31 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2+B_heb_day. כל זוג דורש שני מצבים שונים, ולכן k >= 31.
- **שורת מפתח:**
```
(מערך JSON של 31 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 31. אומת בנפרד ב-`a6_verify_cal_out.txt` ("failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 28. AO3: `clique_v2+B_heb_month_no(Nisan=1)_45.json` (sha256 `67b555719c6b…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2+B_heb_month_no(Nisan=1)_45.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_heb_month_no%28Nisan%3D1%29_45.json), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2+B_heb_month_no(Nisan=1)_45.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 45 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2+B_heb_month_no(Nisan=1). כל זוג דורש שני מצבים שונים, ולכן k >= 45.
- **שורת מפתח:**
```
(מערך JSON של 45 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 45. אומת בנפרד ב-`a6_verify_cal_out.txt` ("failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 29. AO3: `clique_v2+B_leap_258.json` (sha256 `999802d64d77…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2+B_leap_258.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_leap_258.json), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2+B_leap_258.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 258 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2+B_leap. כל זוג דורש שני מצבים שונים, ולכן k >= 258.
- **שורת מפתח:**
```
(מערך JSON של 258 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 258. אומת בנפרד ב-`a6_verify_cal_out.txt` ("failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 30. AO3: `clique_v2+B_metonic_year_48.json` (sha256 `cbabc36c72e8…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2+B_metonic_year_48.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_metonic_year_48.json), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2+B_metonic_year_48.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 48 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2+B_metonic_year. כל זוג דורש שני מצבים שונים, ולכן k >= 48.
- **שורת מפתח:**
```
(מערך JSON של 48 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 48. אומת בנפרד ב-`a6_verify_cal_out.txt` ("failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 31. AO3: `clique_v2+B_rosh_hashana_weekday_190.json` (sha256 `b28ce8b7502a…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2+B_rosh_hashana_weekday_190.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_rosh_hashana_weekday_190.json), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2+B_rosh_hashana_weekday_190.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 190 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2+B_rosh_hashana_weekday. כל זוג דורש שני מצבים שונים, ולכן k >= 190.
- **שורת מפתח:**
```
(מערך JSON של 190 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 190. אומת בנפרד ב-`a6_verify_cal_out.txt` ("failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 32. AO3: `clique_v2+B_year_kind_211.json` (sha256 `157bb942733b…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2+B_year_kind_211.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_year_kind_211.json), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2+B_year_kind_211.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 211 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2+B_year_kind. כל זוג דורש שני מצבים שונים, ולכן k >= 211.
- **שורת מפתח:**
```
(מערך JSON של 211 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 211. אומת בנפרד ב-`a6_verify_cal_out.txt` ("failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 33. AO3: `clique_v2+B_year_length_145.json` (sha256 `722b4e6e075e…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2+B_year_length_145.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_year_length_145.json), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2+B_year_length_145.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 145 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2+B_year_length. כל זוג דורש שני מצבים שונים, ולכן k >= 145.
- **שורת מפתח:**
```
(מערך JSON של 145 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a5_open.py` (efff515), שקורא ל-`run()` של `a4_clique.py`. ב-030e52a הקבצים האלה ריקים (0 בתים), כי `a5_open.py` הישן החליף את `json.dump` בפונקציה ריקה. הקומיט efff515 ("fill CAL clique files (were empty)") מילא אותם.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 145. אומת בנפרד ב-`a6_verify_cal_out.txt` ("failed 0").
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 34. AO3: `clique_v2_408.json` (sha256 `f44515010dd6…`)

**מיקומים:**
- [Mor:robot/automata/out/clique_v2_408.json](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/out/clique_v2_408.json), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/out/clique_v2_408.json`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** תעודת הקליקה עצמה: רשימה של 408 אינדקסי מעבר t ב-S11, שבזוגות אינם תואמים, לקלט v2 קנוני. כל זוג דורש שני מצבים שונים, ולכן k >= 408.
- **שורת מפתח:**
```
(מערך JSON של 408 מספרים שלמים; אין בו טקסט)
```
- **סקריפט מפיק וקלטים:** `a4_clique.py` (030e52a), דרך `json.dump(... clique_{name.split()[0]}_{len(best)}.json)`.
- **מדידה:** ישירה: זה הנתון שממנו נובע החסם k >= 408. אומת בנפרד ב-`verified=True` בתוך a4_clique (אין בדיקה חיצונית ל-408).
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בקובץ אף ביטוי, רק מספרים. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 35. AO4: `k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf` (sha256 `fd9fb99b6ead…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor/blob/547b082c82ea49fc90a6edfe49ce89a9a1b9c4d1/unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz) → `k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf`, נכנס ב-`547b082` (2026-12-01, "10: real-repetition tests, boundary/interior, operators per transition type (affine, LCG, ")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/dc03d69c0486_k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz`.
- **מה הוא מחשב:** נוסחת DIMACS של שאלת K=13 עם קלט v2+B_metonic_year. זו גרסה קטועה: snapshot שנלקח לפני שהכתיבה של ה-gz הסתיימה.
- **שורת מפתח:**
```
p cnf 82654 736399
```
- **סקריפט מפיק וקלטים:** `t4_cal13.py v2 full on on cadical153 B_metonic_year proof` (runcal.sh). הגרסה המלאה (blob `ad6ccd0f`, 2,475,335 בתים) נכנסה ב-5989940, 22 שניות מאוחר יותר, והיא ברשימה של Claude.
- **מדידה:** ישירה (הנוסחה שה-UNSAT שלה נבדק). הגרסה הקטועה מוכיחה שהכותרת זהה לשורה בלוג ("vars=82654 clauses=736399"), אבל אי אפשר להריץ עליה בודק. נפרסו 8,804,187 בתים לפני ה-EOF.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: Claude לא פתח את ה-gz הקטוע (EOFError), ולכן לא ראה את כותרת ה-DIMACS. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 36. AO5: `k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat` (sha256 `518e733d1d0c…`)

**מיקומים:**
- [Mor:unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor/blob/1a3a0339c60900980359a42f071e619bbdcd4aa1/unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz) → `k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat`, נכנס ב-`1a3a033` (2026-11-30, "Calendar-parameter k=13: B_year_kind result")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 3 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor:Kim:corpus/recovered/Mor/_history/0fbc78053d07_k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz`.
- **מה הוא מחשב:** הוכחת DRAT של K=13 עם v2+B_year_kind. גרסה קטועה: נכנסה ב-1a3a033 בזמן שהכתיבה עוד רצה.
- **שורת מפתח:**
```
(שורות למות DRAT בלבד; אין טקסט)
```
- **סקריפט מפיק וקלטים:** `t4_cal13.py ... B_year_kind proof`. הגרסה המלאה (blob `f136295c`, 12,938,347 בתים) נכנסה ב-547b082, והיא ברשימה של Claude. היא נבדקה ב-out_check.txt ("lemmas checked (RUP): 623573").
- **מדידה:** ישירה (תעודת UNSAT), אבל הגרסה הקטועה לא ניתנת לבדיקה. הערכה שלה היא תיעודית: היא מראה את מצב הקובץ באמצע הריצה. נפרסו 5,692,291 בתים.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: gz קטוע, ו-`.drat` שבתוכו לא נפתח. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 37. AO6: `RESULTS.txt` (sha256 `f72fe7f81db3…`)

**מיקומים:**
- [Mor:kim3/tests/RESULTS.txt](https://github.com/beautiti/Mor/blob/38d7b1f8af34ee2c68aade23722768324130b98e/kim3/tests/RESULTS.txt), נכנס ב-`38d7b1f` (2026-12-10, "kim3: M2 envelope, Phi-domain test, corpus audit scanner and its output")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 1 ענפים בשרת: `Mor:Kim3`. בנתיב המקורי הוא קיים ב-`Mor:Kim3`.
- **מה הוא מחשב:** פלט pytest של kim3 (36 בדיקות). 4 מהן בודקות את `kim3/sat.py`, שמזהה מכונת Mealy עם n מצבים מתוך עקבות: ביקורת על מכונה שתולה, UNSAT מוצלב (pysat מול DPLL מול brute force), מינימום מצבים (UNSAT ב-1 ו-SAT ב-2), ופלט כפוי.
- **שורת מפתח:**
```
kim3/tests/test_sat.py::test_minimal_states_unsat_then_sat PASSED        [ 50%]
============================== 36 passed in 2.24s ==============================
```
- **סקריפט מפיק וקלטים:** `pytest` על `kim3/tests/` (38d7b1f).
- **מדידה:** עקיפה: בודק את כלי המדידה (`kim3/sat.py`) על מכונות סינתטיות, לא על הנתונים.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "regex hit only ... planted, unsat": אין `k=n` בשורה. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: planted,unsat`)

## 38. AO6: `RESULTS.txt` (sha256 `681a2bfe0185…`)

**מיקומים:**
- [Mor:kim3/tests/RESULTS.txt](https://github.com/beautiti/Mor/blob/da02014415dd3b9acdcf787dd14f2e66f76bf9d2/kim3/tests/RESULTS.txt), נכנס ב-`da02014` (2026-12-10, "kim3: executable layer — combinadics/mixed radix, DP space counts, skew product, H-polytop")

- **✍️:** לא
- **נמחק:** גרסה שהוחלפה: ב-Kim3 הקובץ הוחלף ב-38d7b1f. הקומיט da02014 נמצא בענף Kim3.
- **מה הוא מחשב:** הגרסה הקודמת של RESULTS.txt (34 בדיקות). היא הוחלפה ב-38d7b1f באותו ענף.
- **שורת מפתח:**
```
============================== 34 passed in 1.90s ==============================
```
- **סקריפט מפיק וקלטים:** `pytest` על `kim3/tests/` (da02014).
- **מדידה:** עקיפה, כמו בגרסה החדשה.
- **למה הסריקה הראשונה פספסה:** הוחרג באותו כלל. (הסטטוס אצל Claude: `EXCLUDED regex hit only, no run line, no automaton output: planted,unsat`)

## 39. AS1: `test_sat.py` (sha256 `2564b1c2d5a1…`)

**מיקומים:**
- [Mor:kim3/tests/test_sat.py](https://github.com/beautiti/Mor/blob/da02014415dd3b9acdcf787dd14f2e66f76bf9d2/kim3/tests/test_sat.py), נכנס ב-`da02014` (2026-12-10, "kim3: executable layer — combinadics/mixed radix, DP space counts, skew product, H-polytop")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 1 ענפים בשרת: `Mor:Kim3`. בנתיב המקורי הוא קיים ב-`Mor:Kim3`.
- **מה הוא מחשב:** בדיקות היחידה של קידוד ה-SAT ב-`kim3/sat.py`: מכונות Mealy שתולות עם 3 מצבים (חייבות SAT ושחזור), עקבות סותרים (חייבים UNSAT), ומינימום מצבים.
- **שורת מפתח:**
```
r1 = sat.identify(tr, 1, I, O)
    r2 = sat.identify(tr, 2, I, O)
    assert r1["verdict"] == "UNSAT" and r1["brute_checked"]
```
- **סקריפט מפיק וקלטים:** — (סקריפט; הפלט שלו הוא RESULTS.txt)
- **מדידה:** עקיפה: מאמת את הכלי שסופר מצבים.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "machine-state regex hit only (no solver ...)": הסקריפט מייבא `kim3.sat`, ולא את `pysat` ישירות. (הסטטוס אצל Claude: `EXCLUDED machine-state regex hit only (no solver, no automaton construct): planted,sat,un`)

## 40. AS1: `a2_mealy.py` (sha256 `10630354a16a…`)

**מיקומים:**
- [Mor:robot/automata/code/a2_mealy.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a2_mealy.py), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/code/a2_mealy.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** קידוד SAT (pysat, CaDiCaL153) של מכונת Mealy שחוזה את C_{t+1}, עם בלוקי AP1 (h>=7), איפוס q0 או התחלה חופשית, קלט v0 או v2, ו-cls קנוני או comp1. עם `PROOF=<prefix>` הוא כותב `.cnf` ו-`.drat`. יש בו `assert len(canon)==1749`.
- **שורת מפתח:**
```
(הקוד) PROOF=<prefix> → <prefix>.cnf / <prefix>.drat
```
- **סקריפט מפיק וקלטים:** — (סקריפט). מפיק את a2_k13_proof.txt ו-a2_v2_canon_free.txt. בסבב 2 הרצתי אותו מחדש, וקיבלתי פלט זהה בבית לשחזור של המתאם. ראו (E).
- **מדידה:** ישירה (הכלי שמודד את K).
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 41. AS2: `reproduce_fast.sh` (sha256 `6b750eca7010…`)

**מיקומים:**
- [Mor:step1749_rebuild/reproduce_fast.sh](https://github.com/beautiti/Mor/blob/02e7b49e95f1a9648cf0cff39462ecc6a4b53e06/step1749_rebuild/reproduce_fast.sh), נכנס ב-`02e7b49` (2026-11-29, "Test 3 results and control; reproduction script, guide, input hashes and manifest")
- [Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/reproduce_fast.sh](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/reproduce_fast.sh), נכנס ב-`d4b43e2` (2026-12-01, "Save agents' working materials: scoped corpus, scratch extracts, run transcripts")

- **✍️:** ✍️ כן: ה-sha256 רשום ב-`Mor:step1749_rebuild/MANIFEST.sha256`
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 12 ענפים בשרת: `Mor99:copies`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`, `Mor:claude/charming-lamport-c9gm0d`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l` ועוד 4. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor99:copies:claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/reproduce_fast.sh`. הוסר מ-Mor: ענף ה-PR (refs/pull) שהקומיט שלו הובא לפי SHA; אינו בקצה של ענף שמור בקומיט `f60ba15` ("move all 882 files to branch 'copies' (all bit-identical to "); הוסר מ-Mor99:claude/three-agents-system-analysis-23x08h בקומיט `3da600b` ("move 1517 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** סקריפט שחזור: מריץ מחדש 9 סקריפטים מהירים, ביניהם `T4_mealy.py --control` (מכונה שתולה), ומשווה כל פלט שורה-שורה לפלט שבקומיט.
- **שורת מפתח:**
```
run out_T4_control.txt     T4_mealy.py --control
```
- **סקריפט מפיק וקלטים:** — (driver). הפלט שלו הוא שורות IDENTICAL/DIFFERENT, שלא נשמרו בקומיט.
- **מדידה:** עקיפה: מוודא שפלט ביקורת המצבים של T4 ניתן לשחזור. הוא לא מודד מצבים בעצמו.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "machine-state regex hit only (no solver ...)": ה-driver קורא לפייתון ולא לבינארי של solver. (הסטטוס אצל Claude: `EXCLUDED machine-state regex hit only (no solver, no automaton construct): solver`)

## 42. AS3: `e5528ad65158_c8_rupcheck.c` (sha256 `40b10213b999…`)

**מיקומים:**
- [Mor:archive/mor/Kim2/corpus/recovered/Mor99/_history/e5528ad65158_c8_rupcheck.c](https://github.com/beautiti/Mor/blob/c8bf8af6736482710c3d9a9a56170be83b34af67/archive/mor/Kim2/corpus/recovered/Mor99/_history/e5528ad65158_c8_rupcheck.c), נכנס ב-`c8bf8af` (2026-12-10, "Kim3 step 0: add missing branch Kim2 to archive; record completeness check")
- [Mor99:angel/Tomi1/computations/c8_rupcheck.c](https://github.com/beautiti/Mor99/blob/aefd34101ca609e5c1df0c1f674eafe47cf13c1d/angel/Tomi1/computations/c8_rupcheck.c), נכנס ב-`aefd341` (2026-12-01, "Tomi1 completion work in progress (snapshot while agent runs)")

- **✍️:** לא
- **נמחק:** חלקי. במקור (Mor99:angel/Tomi1, aefd341) זו גרסה שהוחלפה ב-84893db. העותק בארכיון של Kim2 (c8bf8af) קיים בקצה Kim. Mor99:c8_rupcheck.c @ aefd341: לא בקצה של אף ענף (גרסה שהוחלפה או ענף שנמחק)
- **מה הוא מחשב:** בודק DRUP עצמאי (RUP בלבד, מחיקות מתעלמים מהן), גרסה 1. ההבדל מגרסה 2: למה שהיא יחידה ברמה העליונה לא מופצת כראוי.
- **שורת מפתח:**
```
/* tomi1 c8_rupcheck.c: independent DRUP checker (RUP only, deletions ignored).
```
- **סקריפט מפיק וקלטים:** — (קוד מקור C). הגרסה הוחלפה ב-84893db באותו ענף (Mor99:Titi).
- **מדידה:** עקיפה: מכשיר אימות.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "file type .c not a script or computation output": `ms_classify.py` מכיר רק `.py/.sh/.ipynb` כסקריפטים. (הסטטוס אצל Claude: `EXCLUDED file type .c not a script or computation output`)

## 43. AS3: `c8_rupcheck.c` (sha256 `998a55c60a88…`)

**מיקומים:**
- [Mor:archive/mor/Kim2/corpus/recovered/Mor99/origin__Titi/angel/Tomi1/computations/c8_rupcheck.c](https://github.com/beautiti/Mor/blob/c8bf8af6736482710c3d9a9a56170be83b34af67/archive/mor/Kim2/corpus/recovered/Mor99/origin__Titi/angel/Tomi1/computations/c8_rupcheck.c), נכנס ב-`c8bf8af` (2026-12-10, "Kim3 step 0: add missing branch Kim2 to archive; record completeness check")
- [Mor99:angel/Tomi1/computations/c8_rupcheck.c](https://github.com/beautiti/Mor99/blob/84893db9bd6ab5ff6f44c569d3b19e1ca5cf245f/angel/Tomi1/computations/c8_rupcheck.c), נכנס ב-`84893db` (2026-12-01, "Tomi1 completion work in progress (snapshot while agent runs)")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 4 ענפים בשרת: `Mor99:Titi`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`. בנתיב המקורי הוא קיים ב-`Mor99:Titi`, `Mor:Kim3`.
- **מה הוא מחשב:** c8_rupcheck.c גרסה 2 ("lemmas that are unit at top level are propagated"). זה הבודק ש-a2_k13_proof.txt השתמש בו, וגם אני והמתאם בסבב 2.
- **שורת מפתח:**
```
/* tomi1 c8_rupcheck.c (v2: lemmas that are unit at top level are propagated): independent DRUP checker (RUP only, deletions ignored).
```
- **סקריפט מפיק וקלטים:** — (קוד מקור C)
- **מדידה:** עקיפה: מכשיר אימות. בלעדיו ה-UNSAT ב-K=13 של AP1 לא מאומת.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "file type .c not a script or computation output": `ms_classify.py` מכיר רק `.py/.sh/.ipynb` כסקריפטים. (הסטטוס אצל Claude: `EXCLUDED file type .c not a script or computation output`)

## 44. AS3: `rupcheck.c` (sha256 `3e23658c4cdc…`)

**מיקומים:**
- [Mor:unified_units/T4_rerun/checker/rupcheck.c](https://github.com/beautiti/Mor/blob/6ff98ac9ee0c1ad4c031d7107e9ccb93acfd8405/unified_units/T4_rerun/checker/rupcheck.c), נכנס ב-`6ff98ac` (2026-11-30, "08: T4 k=13 exact spec runs, DRAT proofs and independent RUP checker (no-SB check pending)")
- [Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/rupcheck.c](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/rupcheck.c), נכנס ב-`d4b43e2` (2026-12-01, "Save agents' working materials: scoped corpus, scratch extracts, run transcripts")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 12 ענפים בשרת: `Mor99:copies`, `Mor:Kim`, `Mor:Kim2`, `Mor:Kim3`, `Mor:claude/charming-lamport-c9gm0d`, `Mor:claude/modest-cray-17n6ig`, `Mor:claude/s1-s11-full-recovery-verification-kfc7lq`, `Mor:claude/upbeat-archimedes-lhx59l` ועוד 4. בנתיב המקורי הוא כבר לא קיים בשום קצה. הוא שרד רק כעותק, למשל `Mor99:copies:claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/rupcheck.c`. הוסר מ-Mor:claude/serene-meitner-ufbwlj בקומיט `bf868e2` ("move 905 bit-identical files to branch 'copies'"); הוסר מ-Mor99:claude/three-agents-system-analysis-23x08h בקומיט `3da600b` ("move 1517 bit-identical files to branch 'copies'")
- **מה הוא מחשב:** בודק RUP קדימה, עצמאי, של T4 ("written for this session"). למות RAT נדחות.
- **שורת מפתח:**
```
/* Independent forward RUP checker for a DIMACS CNF + DRAT proof (written for this session).
```
- **סקריפט מפיק וקלטים:** — (קוד מקור C). מפיק את out_check_k13.txt ואת out_check.txt של CAL.
- **מדידה:** עקיפה: מכשיר אימות.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "file type .c not a script or computation output": `ms_classify.py` מכיר רק `.py/.sh/.ipynb` כסקריפטים. (הסטטוס אצל Claude: `EXCLUDED file type .c not a script or computation output`)

## 45. AS4: `mealy_test.py` (sha256 `299a2555e440…`)

**מיקומים:**
- [Mor:kim2_code/mealy_test.py](https://github.com/beautiti/Mor/blob/525fdeb9b63fd09c9f000e0eef36050940b035be/kim2_code/mealy_test.py), נכנס ב-`525fdeb` (2026-12-10, "kim2_code/mealy_test.py: the automaton framework tested against the raw records")

- **✍️:** לא
- **נמחק:** גרסה שהוחלפה: ב-Kim הקובץ הוחלף בגרסה 2560803. הקומיט 525fdeb עצמו נמצא בענפים Kim ו-Kim2.
- **מה הוא מחשב:** mealy_test.py גרסה 1 (525fdeb). בודק אם delta: Q x Sigma -> Q היא פונקציה כש-Q = Omega_r, לכל אלפבית קלט. גרסה 2 (2560803, ברשימה של Claude) הוסיפה את החסמים של B13.
- **שורת מפתח:**
```
Reported per alphabet: the number of (q, a) pairs carrying more than one successor. Zero means delta is a function on that alphabet
```
- **סקריפט מפיק וקלטים:** — (סקריפט). הוחלף באותו ענף Kim ב-2560803.
- **מדידה:** ישירה: סותר מכונת Mealy עם Q ו-Sigma נתונים.
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "machine-state regex hit only". Claude כלל רק את הגרסה המאוחרת. (הסטטוס אצל Claude: `EXCLUDED machine-state regex hit only (no solver, no automaton construct):`)

## 46. AS4: `regularity_test.py` (sha256 `65c7841e10c3…`)

**מיקומים:**
- [Mor:kim2_code/regularity_test.py](https://github.com/beautiti/Mor/blob/e30db8e92bd92503a947bbac4b943b589ba6e228/kim2_code/regularity_test.py), נכנס ב-`e30db8e` (2026-12-10, "kim2_code/regularity_test.py: two yes/no questions, verified from the raw file")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 2 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`. בנתיב המקורי הוא קיים ב-`Mor:Kim`, `Mor:Kim2`.
- **מה הוא מחשב:** הסקריפט של regularity_test.out (Q1 מצבי סיכום, Q2 בסיס k).
- **שורת מפתח:**
```
Q2  Can the reset-time rule be computed by an automaton reading t in base k
    (Thue-Morse style), or is it something else - primality, say?
```
- **סקריפט מפיק וקלטים:** — (סקריפט)
- **מדידה:** מעורבת. ראו (C).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "machine-state regex hit only". (הסטטוס אצל Claude: `EXCLUDED machine-state regex hit only (no solver, no automaton construct):`)

## 47. AS4: `yes_no_verify.py` (sha256 `61f86365b1b7…`)

**מיקומים:**
- [Mor:kim2_code/yes_no_verify.py](https://github.com/beautiti/Mor/blob/4f713aef9d1eb9a65291dc83147cb237858b4760/kim2_code/yes_no_verify.py), נכנס ב-`4f713ae` (2026-12-11, "Kim2: bit-by-bit verification of the two yes/no questions, and a retraction")

- **✍️:** לא
- **נמחק:** לא. התוכן (אותו blob) קיים בקצה של 2 ענפים בשרת: `Mor:Kim`, `Mor:Kim2`. בנתיב המקורי הוא קיים ב-`Mor:Kim`, `Mor:Kim2`.
- **מה הוא מחשב:** הסקריפט של yes_no_verify.out.
- **שורת מפתח:**
```
chk('Q1.40 reader-states-used', len(seen), 4556, 'הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים; כולם מתוך Omega x 7 סופי')
```
- **סקריפט מפיק וקלטים:** — (סקריפט)
- **מדידה:** מעורבת. ראו (C).
- **למה הסריקה הראשונה פספסה:** הוחרג בכלל "machine-state regex hit only". (הסטטוס אצל Claude: `EXCLUDED machine-state regex hit only (no solver, no automaton construct):`)

## 48. AS4: `a3_checks.py` (sha256 `a3e63bdd3afb…`)

**מיקומים:**
- [Mor:robot/automata/code/a3_checks.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a3_checks.py), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/code/a3_checks.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** הסקריפט של a3_checks_out.txt.
- **שורת מפתח:**
```
(2) description length per titi2 L_max = 2000 bits for a Mealy machine: k*|Sigma|*(log2 k + log2 7) (+ free start: (B-1)*log2 k).
```
- **סקריפט מפיק וקלטים:** — (סקריפט)
- **מדידה:** (1) ישירה, (2) עקיפה.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 49. AS4: `a4_clique.py` (sha256 `d4f659a019f4…`)

**מיקומים:**
- [Mor:robot/automata/code/a4_clique.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a4_clique.py), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_030e52a_superseded/robot/automata/code/a4_clique.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** a4_clique.py גרסה 1 (030e52a). כותב JSON לנתיב היחסי `../out/`.
- **שורת מפתח:**
```
whatever the start state of each block -> the clique size is a lower bound on k for the free-start (Def 9.1) model.
```
- **סקריפט מפיק וקלטים:** — (סקריפט). מפיק את a4_clique_out.txt, clique_v0_411.json, clique_v2_411.json ו-clique_v2_408.json.
- **מדידה:** ישירה (חסם תחתון).
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 50. AS4: `a4_clique.py` (sha256 `9e6520a35c24…`)

**מיקומים:**
- [Mor:robot/automata/code/a4_clique.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a4_clique.py), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/code/a4_clique.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** a4_clique.py גרסה 2 (efff515). השינוי היחיד: נתיב הפלט מחושב מ-`__file__`.
- **שורת מפתח:**
```
json.dump([int(steps[v]) for v in best],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out',...
```
- **סקריפט מפיק וקלטים:** — (סקריפט)
- **מדידה:** ישירה.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 51. AS4: `a4_verify.py` (sha256 `7c8b4335dbfd…`)

**מיקומים:**
- [Mor:robot/automata/code/a4_verify.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a4_verify.py), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/code/a4_verify.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** בדיקה עצמאית של קליקת v0: לכל זוג, הליכה קדימה בשני הבלוקים עם קלט זהה עד שהפלט נפרד.
- **שורת מפתח:**
```
print('clique size',len(Q),'pairs',len(Q)*(len(Q)-1)//2,'failed',bad,...)
```
- **סקריפט מפיק וקלטים:** — (סקריפט). הפלט שלו הוא השורה "clique size 411 pairs 84255 failed 0" שבתוך a4_clique_out.txt.
- **מדידה:** ישירה (אימות של חסם תחתון).
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. בנוסף, אין בו ביטוי. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 52. AS4: `a5_open.py` (sha256 `434c5d76659f…`)

**מיקומים:**
- [Mor:robot/automata/code/a5_open.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a5_open.py), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/code/a5_open.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** a5_open.py גרסה 2 (efff515): כותב את קובצי הקליקה של CAL.
- **שורת מפתח:**
```
# (clique files are written by run(), one per parameter)
```
- **סקריפט מפיק וקלטים:** — (סקריפט). מפיק את a5_open_out.txt ואת 7 קובצי clique_v2+B_*.json.
- **מדידה:** sh-3 ישירה, sh-2 עקיפה.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 53. AS4: `a5_open.py` (sha256 `af0094e641f3…`)

**מיקומים:**
- [Mor:robot/automata/code/a5_open.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a5_open.py), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_030e52a_superseded/robot/automata/code/a5_open.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** a5_open.py גרסה 1 (030e52a): `json.dump` מוחלף ב-no-op, ולכן קובצי הקליקה של CAL נשארו ריקים.
- **שורת מפתח:**
```
src=src.replace("json.dump(","(lambda *a,**k:None)(")
```
- **סקריפט מפיק וקלטים:** — (סקריפט)
- **מדידה:** sh-3 ישירה, sh-2 עקיפה.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 54. AS4: `a6_verify_cal.py` (sha256 `98ada99200b9…`)

**מיקומים:**
- [Mor:robot/automata/code/a6_verify_cal.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a6_verify_cal.py), נכנס ב-`efff515` (2026-12-03, "robot/automata: fill CAL clique files (were empty), fix output paths, add independent veri")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/code/a6_verify_cal.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** הסקריפט של a6_verify_cal_out.txt.
- **שורת מפתח:**
```
Any pair where the inputs diverge or a block ends first = FAIL.
```
- **סקריפט מפיק וקלטים:** — (סקריפט)
- **מדידה:** ישירה (אימות).
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

## 55. AS4: `a_inputs.py` (sha256 `a21a1200a31d…`)

**מיקומים:**
- [Mor:robot/automata/code/a_inputs.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a_inputs.py), נכנס ב-`030e52a` (2026-12-03, "robot/automata: synthesis of the 77 automata files against titi2")

- **✍️:** לא
- **נמחק:** כן. הקומיט נמצא רק בענף `Titi` של Mor, שנמחק מהשרת. הוא לא מוזג לאף ענף שקיים היום, והובא לפי SHA (refs/agentsha). **עדכון אחרי הדחיפה של המתאם:** הקומיט `dcab7ab` (merge מסוג `-s ours` ב-Kim) הפך את 030e52a ו-efff515 לנגישים מ-Kim. עותק משוחזר: `Mor:Kim:Kiki2/restore/Titi_efff515/robot/automata/code/a_inputs.py`. בנתיב המקורי `robot/automata/` הקובץ עדיין לא קיים בשום קצה.
- **מה הוא מחשב:** הסקריפט של a_inputs_out.txt.
- **שורת מפתח:**
```
Prints: class-rule agreement, phi convention, week anchor, AP1 block starts, and the reset-to-q0 conflict
```
- **סקריפט מפיק וקלטים:** — (סקריפט)
- **מדידה:** בעיקר עקיפה. ההתנגשות ב-q0 ישירה.
- **למה הסריקה הראשונה פספסה:** לא היה מועמד: הסריקה של Claude קראה רק ענפים קיימים, והקומיטים `030e52a`/`efff515` נמצאים רק בענף `Titi` של Mor שנמחק. (הסטטוס אצל Claude: `NOT_CANDIDATE`)

