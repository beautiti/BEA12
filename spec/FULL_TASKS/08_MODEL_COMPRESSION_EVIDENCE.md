# 08 · מה הפלטים מראים על מודלים שנבדקו, ומה הם אינם מראים, עם קישורים לאימות

> **תיקון (2026-12-13).** בגרסה הקודמת הכותרת והמסקנה היו "המכונה משננת ולא מחשבת". **זו הייתה טענה שגויה ומטעה.** הפלטים כאן עוסקים ב**מודלים שהחוקרים התאימו לנתונים**: מכונות Mealy, קוראים, טבלאות זיכרון וכללי בחירה. הם מראים שבמשפחות שנבדקו **לא נמצא מודל שקצר מהנתונים**, ושהתאמות "מושלמות" נשענו על הקשרים ייחודיים. זו טענה על **המודלים ועל הנתונים**. היא לא טענה על **המערכת**. מנתונים שאינם ניתנים לדחיסה במשפחה נתונה אי אפשר להסיק שהמנגנון שיצר אותם הוא טבלת שינון: מנגנון מחשב, למשל מחולל עם seed, יכול לייצר בדיוק נתונים כאלה. בכל הקורפוס יש משפט "משנן, לא מחשב" אחד בלבד (שורה 17), והוא עוסק ב-DFA שמקבל 15 זמני איפוס. הטבלאות למטה נשארות כראיות במובן המצומצם הזה בלבד.

כל ציטוט כאן הועתק מהקובץ עצמו במאגר `beautiti/Mor` ולא מהזיכרון שלי. הוא נבדק ב-`git show <commit>:<path>` בתאריך 2026-12-13.

הקישורים קבועים: הם מצביעים ל-commit, לא לענף, ולכן התוכן שבהם לא ישתנה.
- `Kim` = commit `f21596295e4a2640e06ada95c2a878c0f7c37424`
- `Kim2` = commit `026b65c5e9dc5065f38406099ab988cb288f9443`

`L####` מפנה לשורה בטקסט שהדבקת: [spec/pasted/PASTED_2026-12-12.txt](https://github.com/beautiti/Mor/blob/3473e750363d4c6674c2030c76236f350010a442/spec/pasted/PASTED_2026-12-12.txt).

---

## 0. ההגדרה שבקורפוס, ועל מה היא חלה

ההגדרה לקוחה מהקורפוס עצמו, ולא ממני. [PREREG_T1-T5.md:52](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/PREREG_T1-T5.md#L52) (L522):

> אורך התיאור של המכונה … חייב להיות קטן מאורך הנתונים … **מכונה שאינה קצרה מהנתונים היא שינון.**

ההגדרה הזו חלה על **מכונה מועמדת שמותאמת לנתונים** (כלל ההכרעה של Test4). היא לא חלה על המערכת שיצרה את הנתונים.

כל טענה להלן נבדקה מול אחד משלושה סימנים:
- **(א) אורך התיאור:** המכונה ארוכה מהנתונים, או ארוכה מ-L_max.
- **(ב) הקשרים ייחודיים:** "0 סתירות" מתקבל רק כי כל הקשר מופיע פעם אחת. לכן לא נבדק שום כלל.
- **(ג) הכללה:** הצלחה על האימון, ואפס הצלחות על המבחן.

---

## 1. שכבת הערכים (x, C): לא נמצא מודל דוחס במשפחות שנבדקו

| # | הראיה, מילה במילה | קישור | סימן | מה היא מראה |
|---|---|---|---|---|
| 1 | `machine with k=411, |Sigma|=16 needs 75,561 bits (L_max 2,000; S11 in-block data 41,706)` | [a4_clique_out.txt#L7](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt#L7) (L948) | א | בקלט (φ, h) מכונת Mealy ב-GMR11 צריכה לפחות 411 מצבים. התיאור שלה, 75,561 ביט, ארוך פי 1.8 מהנתונים עצמם (41,706 ביט) ופי כ-38 מ-L_max. לפי ההגדרה ב-§0, זה שינון |
| 2 | `clique lower bound on k = 411 (verified=True)` ו-`clique size 411 pairs 84255 failed 0` | [a4#L1](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt#L1), [a4#L6](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt#L6) (L942) | א | החסם הזה לא תלוי בפותר SAT: נבדקו כל 84,255 הזוגות בקליקה. **ביקורת:** מכונה שתולה בת 3 מצבים נותנת חסם 3 ([a4#L4](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt#L4)–[L5](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt#L5)), כלומר הכלי לא מנפח את החסם |
| 3 | `S1: single block, 169 outputs; exact minimal autonomous machine size = 168` ו-`S10: … 220 outputs; … = 218` | [07_reset_conflict.out#L27](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out#L27)–[L29](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out#L29) (L1051, ‏L1053) | א | המכונה המינימלית המדויקת צריכה כמעט מצב לכל פלט: 168 מצבים ל-169 פלטים, 218 ל-220. מכונה כזו היא רשימה של הפלטים |
| 4 | `S11 C only: k*=8, contexts=1699, repeated contexts=0` | [04_maps.out#L22](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor99/titi2/angel33/limit/computations/04_maps.out#L22) (L3095) | ב | עומק הזיכרון k\* = 8 "עובד" רק כי באורך 8 כל אחד מ-1,699 ההקשרים מופיע פעם אחת. "0 סתירות" הוא תוצאה של ייחודיות, לא כלל. אותו דבר קורה בכל משטר (שורות 13–22) |
| 5 | `(x,C)+input contexts 4547 ; contexts with more than one successor (splits): 0` | [r5_checks_out.txt#L10](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/agent/tree/out/r5_checks_out.txt#L10) (L3094) | ב | יש 4,547 הקשרים ל-4,547 מעברים. כל הקשר מופיע פעם אחת, ולכן "δ היא פונקציה" נכון באופן ריק |
| 6 | `reader-states-used : 4556 | הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים` | [yes_no_verify.out#L6](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/yes_no_verify.out#L6) (L1331) | ב | הקורא משתמש במצב נפרד לכמעט כל מעבר: 4,556 מצבים ל-4,557 מעברים. "0 שגיאות" ([#L7](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/yes_no_verify.out#L7)) לא אומר שיש כאן חישוב |
| 7 | `(x_n, phi_n, Delta)  1498  0  0  0` (הקשרים באימון, סתירות, הקשרים שנמצאו במבחן, נכונים במבחן) | [out_11_transducer.txt#L24](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_analysis/out_11_transducer.txt#L24)–[L25](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_analysis/out_11_transducer.txt#L25) (L1291) | ב+ג | המקרה הקלאסי של שינון: 0 סתירות באימון, כי כל הקשר ייחודי. במבחן אף הקשר לא חוזר, ולכן אין אף ניבוי. במפתחות שכן חוזרים, (φ, Δ), יש 13 סתירות מתוך 19 ו-0 ניבויים נכונים ([#L22](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_analysis/out_11_transducer.txt#L22)) |
| 8 | `patterns occurring once: 468`, מתוך 775 דפוסים | [out_11#L18](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_analysis/out_11_transducer.txt#L18) (L1285) | ב | ‏60% מדפוסי המקור של x_{n+1} מופיעים פעם אחת בלבד |
| 9 | `r1: steps 1137 ; distinct delta s 1137` (וכך גם ב-r2 וב-r3) | [A7_skew_product_output.txt#L22](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt#L22)–[L24](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt#L24) (L151) | ב | כל 1,748 וקטורי הצעד שונים זה מזה. ב-10_identity כתוב: "every group of size ≥ 2 is multi-valued; single-valued groups are exactly singletons" ([10_identity.txt#L241](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/branch_docs/Mor/upbeat-brown-osjnq5/system_identity/package/outputs/10_identity.txt#L241), ‏L883). כלומר אין קבוצה עם צעד משותף, וכל כלל "חד-ערכי" שנמצא הוא טבלה של יחידים |
| 10 | `test steps predicted 1, correct 0` | [out_T1b_lp.txt#L1](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/out_T1b_lp.txt#L1) (L2824) | ג | ‏LP על משקלי הבחירה: ניבוי אחד במבחן, והוא שגוי |
| 11 | `steps where at least one of the 30 rules selects the truth (r = 0): 0` ו-`… with positive net gain: 0` | [out_P1_selection_real.txt#L2](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/out_P1_selection_real.txt#L2)–[L3](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/out_P1_selection_real.txt#L3) (L690) | א+ג | אף כלל בחירה לא בוחר את העוקב האמיתי בשום צעד, ואף השערה מתוך 29,186 לא מקצרת את התיאור. **ביקורת:** על כלל שתול נמצאו 903 השערות עם רווח, כך שהכלי מסוגל למצוא מבנה כשהוא קיים |
| 12 | `positive net gain: 0`, על 33,660 ועל 224,272 השערות | [out_P2_projection_real.txt#L3](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/out_P2_projection_real.txt#L3), [#L18](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/out_P2_projection_real.txt#L18) (L696–L697) | א | אין עדכון מצב מותנה-לוח שדוחס את C_{t+1} או את j_{t+1} |
| 13 | `[z] single generator for the whole system … G= 1` | [04_maps.out#L25](https://github.com/beautiti/Mor/blob/026b65c5e9dc5065f38406099ab988cb288f9443/branch_docs/Mor99/titi2/angel33/limit/computations/04_maps.out#L25) | — | לפי הקריאה המקובלת של שיטת ה-GCD לשחזור LCG, ‏G = 1 אומר שאין מודולוס גדול מ-1 שבו z_{n+1} = a·z_n + c. לכן אין מחולל מונה פשוט. **הסתייגות:** הקובץ לא מסביר את G במילים. זו הפרשנות שלי לשיטה, וצריך לאמת אותה בקוד `04_maps.py` |

---

## 2. שכבת הזמן: נמצאו מודלים דוחסים, חוץ מנקודות האיפוס

בשכבה הזו נמצאו מודלים קצרים מהנתונים:

| # | הראיה, מילה במילה | קישור | מה היא מראה |
|---|---|---|---|
| 14 | `Z1 phi_{n+1} = phi_n + h_n (mod 7): a 7-state counter | got (4547, 4547)` | [regularity_test.out#L8](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/regularity_test.out#L8) (L1335) | ‏φ מחושב במונה בן 7 מצבים, על כל 4,547 המעברים. זה חישוב, לא שינון |
| 15 | `PASS T200 functional-on-time : 1 | 67 מחלקות קלט-זמן, בכל אחת פלט יחיד` ו-`T210 blocks-from-time-only : 26` | [the_rule.out#L2](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/the_rule.out#L2)–[L4](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/the_rule.out#L4) (L1346, ‏L1357) | 67 מחלקות זמן ל-4,557 מעברים: הכלל דוחס, כי כל מחלקה חוזרת פעמים רבות, והוא משחזר את 26 הבלוקים |
| 16 | `on-nominal-grid : 4163 | 4163/4558 = 91.3% על השריג הנומינלי; השאר הזזות` ו-`השריג = מחלקת שאריות mod 7 … k-אוטומטי` | [yes_no_verify.out#L16](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/yes_no_verify.out#L16)–[L17](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/yes_no_verify.out#L17) | ‏91.3% מהתאריכים מחושבים משריג mod 7 |
| 17 | **החריג:** `dfa-states : 173 | אך הוא בן 173 מצבים ל-15 מספרים: הוא משנן, לא מחשב` | [yes_no_verify.out#L14](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/kim2_code/yes_no_verify.out#L14) (L1333) | זה המשפט המילולי "משנן, לא מחשב" בקורפוס. הוא נאמר על **15 זמני האיפוס** בלבד: DFA בבסיס 2 שמקבל אותם צריך 173 מצבים. זמני האיפוס משוננים, לא השכבה כולה |

---

## 3. מסקנה, וגבולות הראיה

- **מוכח בפלטים:**
  - בשכבת הערכים (x, C), בכל מחלקת המודלים שנבדקה, אין מכונה שקצרה מהנתונים:
    - מכונת Mealy עם קלט זמן (שורות 1–2);
    - מכונה אוטונומית (שורה 3);
    - זיכרון של C (שורה 4);
    - כללי בחירה ומשקלים (שורות 10–11);
    - עדכון מותנה-לוח (שורה 12);
    - מחולל אפיני (שורה 13).

    כל "התאמה מלאה" שנמצאה נשענת על הקשרים ייחודיים (שורות 4–9). לפי §0 **המודלים המותאמים** האלה הם שינון. זה **לא** אומר שהמערכת משננת.
  - בשכבת הזמן נמצאו מודלים דוחסים ל-φ, לבלוקים ולשריג (שורות 14–16). ל-15 זמני האיפוס, ה-DFA שנבדק אינו דוחס (שורה 17).
- **לא נובע מהפלטים:** שהמערכת "משננת". אי-דחיסות יחסית למשפחה של מודלים אומרת שהמודלים במשפחה הזו לא תופסים את הנתונים. היא לא אומרת איך הנתונים נוצרו.
- **לא מוכח:** שאין מכונה מחשבת **מחוץ** למחלקות האלה, למשל עם קלט אחר או עם חלון ארוך מ-2. הראיה שלילית ויחסית למה שנבדק. היא לא הוכחה על כל המכונות האפשריות.
- **תיקון לתשובה קודמת שלי:** כתבתי שהזוג id 8151/8152 ב-GMR3 מפריך מעבר דטרמיניסטי. ב-[r5_checks_out.txt#L4](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/agent/tree/out/r5_checks_out.txt#L4)–[L11](https://github.com/beautiti/Mor/blob/f21596295e4a2640e06ada95c2a878c0f7c37424/Kiki2/agent/tree/out/r5_checks_out.txt#L11) מתברר שהסתירה נעלמת כשמוסיפים לקלט את דגל ה-1 בינואר (A1b): ‏`splits: 0`. אבל לפי שורה 5, גם זה נכון רק באופן ריק, כי כל הקשר ייחודי.

## 4. איך לאמת בעצמך

כל קישור פותח את השורה המדויקת ב-GitHub. אפשר לאמת גם משורת הפקודה, למשל:

```bash
git -C Mor show f21596295e4a2640e06ada95c2a878c0f7c37424:Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt | sed -n 7p
```

```bash
git -C Mor show 026b65c5e9dc5065f38406099ab988cb288f9443:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_analysis/out_11_transducer.txt | sed -n 20,26p
```

הקישורים מאמתים שהפלט אומר את מה שמצוטט כאן. הם לא מאמתים שהפלט נכון. זו משימה נפרדת: המשימות N6, ‏N7, ‏N10 ו-N12 ב-`06_TASKS.md` מחשבות את הערכים מחדש מהנתונים הגולמיים.
