# מיפוי 14 הקבצים המקוריים של Titi לקטגוריות לפי התוכן בפועל

**מה זה:** 14 מתוך 77 הקבצים אינם עותקים. הם נכתבו ב-Titi עצמו: 7 ב-`angel/Tomi1/computations/` (c8_*) ו-7 ב-`angel/Tomi2/computations/` (t2_c1*).
- בסיווג Titi הקודם כל ה-14 סווגו B01.
- כל קובץ נקרא במלואו. הקודים זהים לאלה של [COPIES63_CATEGORIES.md](COPIES63_CATEGORIES.md) כשהתוכן מאותו סוג. K14 ו-K15 חדשים.

**גרסאות מכונה:** [titi14_categories.xlsx](titi14_categories.xlsx) ו-[titi14_categories.tsv](titi14_categories.tsv).

## 1. הקטגוריות

| קוד | קבוצה | קטגוריה | תיאור | קבצים |
|---|---|---|---|---|
| K02 | אוטומטים | ביקורת שיטה: מכונה שתולה | הקידוד מקבל פלט של מכונה ידועה בת 3 מצבים ובודק שהיא נמצאת ב-k = 3 ולא ב-k = 2 | 2 |
| K05 | אימות | בודק RUP עצמאי לתעודות DRAT | קוד C ובינארי שבודקים שכל lemma נובע ב-RUP ושנגזר הסעיף הריק; מחיקות לא נבדקות | 2 |
| K14 | אוטומטים | מכונת Mealy על C עם איפוס זיכרון בבלוקים | SAT (CaDiCaL): מכונה אחת (T, O) לכל הבלוקים; מעבר פער לא מאולץ; בתחילת בלוק המצב הוא q₀ (איפוס) או מצב שרירותי (התחלה חופשית); קלט v0 = (φ, h) או v2 = לוח B (יום→יום, h, cls); פלט C_{n+1} | 8 |
| K15 | אוטומטים | עדות ישירה: הצעד הראשון אחרי כל איפוס | ללא פותר: רשימת הקלט והפלט של הצעד הראשון והשני בכל אחד מ-8 בלוקי S11 (פער h ≥ 7) | 2 |

**ההבדל מה-63:** בכל 63 העותקים חיפוש המכונה רץ על מסלול רציף אחד בלי איפוס (K01, K03, K04, K07). כל 14 הקבצים כאן מחלקים את המסלול לבלוקים לפי פער h ≥ 7, ‏h > 7 או חילוף משטר.

## 2. כל הקבצים

| # | קוד | קובץ | תיקייה | סוג | מופק על ידי | משטר איפוס | מה הקובץ עושה או מראה | מצב הרצה | קישור |
|---|---|---|---|---|---|---|---|---|---|
| 1 | K02 | c8_control.py | Tomi1/computations | קוד | — | S11 (ללא איפוס), S11_reset (q₀), S11_free (מצב התחלה תלוי בלוק) | מחליף את C ב-S11 בפלט של מכונה שתולה בת 3 מצבים (קלט v0) ומריץ את c8_mealy ב-k = 2, 3 | יש פלט תואם | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_control.py) |
| 2 | K02 | c8_control_out.txt | Tomi1/computations | פלט / לוג | c8_control.py | כמו בקוד | בכל 3 המצבים: k = 2 UNSAT, ‏k = 3 SAT; סימולציה: 1748/1748 (S11), ‏1741/1741 (S11_reset, ‏S11_free) | — | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_control_out.txt) |
| 3 | K05 | c8_rupcheck | Tomi1/computations | בינארי | c8_rupcheck.c | — | ELF x86-64; המחרוזות שלו ("lemma falsified at top level", ‏"formula refuted at top level") קיימות רק ב-c8_rupcheck.c | — | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_rupcheck) |
| 4 | K05 | c8_rupcheck.c | Tomi1/computations | קוד | — | — | גרסה v2 של בודק RUP: lemma שהוא unit ברמה העליונה מופץ. קוד שונה מ-checker/rupcheck.c של serene-meitner, ואינו עותק | מקור הבינארי c8_rupcheck; אין במאגר פלט בדיקה שלו | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_rupcheck.c) |
| 5 | K14 | c8_mealy.py | Tomi1/computations | קוד | — | מצבים: global (אין איפוס); per_segment_reset (q₀ בכל חילוף משטר); seg:Sx; S11; S11_reset (q₀ בכל h ≥ 7); S11_reset:i (בלוק אחד); S11_free / per_segment_free (מצב שרירותי) | מקודד את השאלה "האם יש מכונת Mealy עם k מצבים" על רשימת בלוקים, עם שבירת סימטריה לפי הופעה ראשונה; בודק פתרון SAT בסימולציה; ב-UNSAT עם proof כותב cnf/drat. נתונים: עמודות date, segment, Abc ו-cls מקובץ t6 (רק ל-S11). h מחושב בין רשומות עוקבות | אין במאגר קובץ פלט של הרצה ישירה ואין קובצי cnf/drat שלו; משמש כספרייה ל-c8_control ול-c8_reset_first_steps | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_mealy.py) |
| 6 | K14 | t2_c1_c1b_out.txt | Tomi2/computations | פלט / לוג | t2_c1_mealy_reset.py + t2_c1b_mealy_freestart.py | q₀ וגם התחלה חופשית | k = 13, ‏8 בלוקים, 1,741 צעדים מאולצים: reset v0/v2 UNSAT; ‏freestart v0/v2 UNSAT, עם שבירת סימטריה ובלעדיה; כולל את קלט ההתחלה של כל בלוק | — | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1_c1b_out.txt) |
| 7 | K14 | t2_c1_mealy_reset.py | Tomi2/computations | קוד | — | q₀ בכל אחד מ-8 בלוקים (h ≥ 7) | הקידוד של t4_exact13 עם שני שינויים: q₀ בתחילת כל בלוק, ו-7 מעברי הפער לא מאולצים. אילוצי Adm והקפאה אופציונליים (CONSTR). נתונים: 06_records_full.csv (מחלקת comp1, ‏phi לפי isoweekday) | יש פלט תואם (t2_c1_c1b_out) | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1_mealy_reset.py) |
| 8 | K14 | t2_c1b_mealy_freestart.py | Tomi2/computations | קוד | — | מצב שרירותי בתחילת כל בלוק; רק t = 0 מסומן q₀ | זהה ל-t2_c1_mealy_reset.py חוץ משלוש שורות: אילוץ ההתחלה, הסימולציה ושם הפלט | יש פלט תואם (t2_c1_c1b_out) | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1b_mealy_freestart.py) |
| 9 | K14 | t2_c1c_mealy_all.py | Tomi2/computations | קוד | — | RESET ∈ {q0, free} × GAPS ∈ {h ≥ 7: ‏8 בלוקים, ‏h > 7: ‏6 בלוקים} | כל הצירופים, ומצב planted: מכונה שתולה בת 3 מצבים עם אותו כלל איפוס (T = (q + b) mod 3, ‏O = (2q + b) mod 7). בלי אילוצי Adm | יש פלט תואם (t2_c1c_out, ‏t2_c1d_out) | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1c_mealy_all.py) |
| 10 | K14 | t2_c1c_out.txt | Tomi2/computations | פלט / לוג | t2_c1c_mealy_all.py | q₀ וגם התחלה חופשית; h ≥ 7 וגם h > 7 | 8 שורות בקרה שתולה (k = 3 SAT, ‏k = 2 UNSAT) ו-6 שורות על הנתונים: q₀ ב-k = 13 וב-k = 30, והתחלה חופשית ב-k = 13 עם h > 7. כולן UNSAT | — | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1c_out.txt) |
| 11 | K14 | t2_c1d_out_k14_17.txt | Tomi2/computations | פלט / לוג | t2_c1c_mealy_all.py | התחלה חופשית, h ≥ 7 | k = 14–16: ‏UNSAT ב-v0 וב-v2. ‏k = 17: ב-v2 UNSAT (1,163 שניות), ב-v0 TIMEOUT של 1,200 שניות (לא הוכרע) | — | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1d_out_k14_17.txt) |
| 12 | K14 | t2_c1e_out_k17_v0_notimeout.txt | Tomi2/computations | פלט / לוג | t2_c1c_mealy_all.py (לפי שם הקובץ) | התחלה חופשית, h ≥ 7 | שורה אחת: הודעה שההרצה החוזרת של v0, ‏k = 17, ללא מגבלת זמן התחילה ב-2026-12-01 16:17:26 UTC. אין בקובץ תוצאה | הריצה התחילה; אין תוצאה | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1e_out_k17_v0_notimeout.txt) |
| 13 | K15 | c8_reset_first_steps.py | Tomi1/computations | קוד | — | S11_reset | מדפיס לכל בלוק את התאריך שבו הוא מתחיל, את הקלט והפלט C של הצעד הראשון ואת הצעד השני, ב-v0 וב-v2 | יש פלט תואם | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_reset_first_steps.py) |
| 14 | K15 | c8_reset_first_steps_out.txt | Tomi1/computations | פלט / לוג | c8_reset_first_steps.py | S11_reset | 8 בלוקים, 2 מהם (2020-04-25, ‏2025-06-21) של רשומה אחת. 4 בלוקים (2011-03-05, ‏2020-05-02, ‏2025-06-28, ‏2026-03-07) מתחילים באותו קלט (Sat, 3) ב-v0 ובאותו קלט (Sat, Tue, 3, regular) ב-v2, עם פלט C = 3, 1, 6, 6. לכן אין מכונה שמתאפסת ל-q₀ בשום k | — | [Mor99](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_reset_first_steps_out.txt) |

## 3. עובדות שעלו מהקריאה

1. **c8_mealy.py לא הורץ ישירות.** אין במאגר פלט של הרצה ישירה שלו, ואין קובצי cnf/drat שלו. הוא משמש רק כספרייה לבקרה ולרשימת הצעדים הראשונים. הדוחות של Tomi1 (`TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md` G3.3 ו-§3א, ‏`TOMI1_RUN_RECORD.md` שורה 27) כותבים שמתמר עם איפוס "לא נבדק — אין פותר SAT", ולא מזכירים את קובצי c8.
2. **השלילה של איפוס ל-q₀ לא תלויה בפותר.** היא נובעת ישירות מ-`c8_reset_first_steps_out.txt`: אותו קלט ראשון בתחילת 4 בלוקים, עם 3 ערכי C שונים. אותה עדות מופיעה ב-`t2_c1_c1b_out.txt` (מעברים 0, 1002, 1587, 1669).
3. **התחלה חופשית לא נשללה לכל k.** היא נשללה עד k = 16 בשני הקלטים, ועד k = 17 רק בקלט v2. בקלט v0 ב-k = 17 לא הוכרע: היה TIMEOUT, וההרצה החוזרת (`t2_c1e`) תיעדה רק את ההתחלה שלה.
4. **Tomi2 קורא את 06_records_full.csv.** בקובץ הזה המחלקה היא comp1 (1517/88/144), שונה מהקובץ הקנוני ב-22 רשומות, ו-phi מחושב לפי isoweekday. זה משפיע על הסמל ב-v2 (שבו cls הוא חלק מהקלט). ב-v0 הסמל אינו כולל cls.
5. **c8_rupcheck.c אינו עותק של בודק ה-RUP מ-serene-meitner.** זו גרסה אחרת שמפיצה lemma-ים שהם unit ברמה העליונה. אין במאגר פלט של בדיקה שהוא ביצע.
