# עץ 1 · Γ (D1): מידע רלוונטי ועדכני

כל צומת מחולק לשלושה ענפים: **ידוע**, **נשלל**, **פתוח**. כל ממצא מגובה בציטוט מילולי שנבדק אוטומטית מול השורה המצוטטת בענף `titi3`. מספר הממצא (Γ-nn) זהה בעץ ובטבלה `GAMMA_LEDGER.tsv`.

## Γ.1 הגדרה, קלט ופלט

- **ידוע**
  - **Γ-01** [הגדרה · נקבע] s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω_{r(t_{n+1})}. הצורה המפורשת של Γ לא נקבעה; החוקים §3–§9 הם הגבולות שבתוכם היא פועלת.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:646`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L646), [`SYSTEM_MAP_FORMAL.md:379`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L379)
  - **Γ-02** [הגדרה · נקבע] הפלט הוא s_{n+1} = (x_{n+1}, C_{n+1}) יחד. הקלט: H_n (1 עד 1,001 רשומות ב-S11) ו-t_{n+1}, ודרכו φ, h, משבצת, מחלקה, hd_{n+1}, week, r. פירוק אפשרי לאוטומט: q_{n+1} = δ_A(q_n, σ^A_n), s_{n+1} = λ_A(q_n, σ^A_n), עם q מתאפס ב-A1a.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:655`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L655), [`06_LAWS_DEFINITIONS_S.md:651`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L651)

## Γ.2 מה אינו Γ: זהויות ומבנה סטטי

- **ידוע**
  - **Γ-03** [עובדה (שלילית-מתודולוגית) · מחושב] L1–L4, ‏ΔC ≡ Δz (mod 7), ‏j ≤ 3, שביל פשוט/β₁ = 0, ‏P₁₂₈, A₇, קונוסים, הדרה ו-SNF הם זהויות של הקידוד או מבנה סטטי של Ω_r. הם לא מצמצמים את קבוצת המועמדים (כל 10,898,616 הנקודות נשארות), ואסור להציג אותם כממצא על Γ.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:671`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L671)  
    בדיקות: תואם §13 בדיקה Γ (מבנה סטטי כמחולל)
  - **Γ-04** [עובדה (שלילית-מתודולוגית) · מחושב] חוקי השימור SH1–SH4, גודל הקובץ הדחוס (985 בתים), המתאמים −0.47/−0.70 בהפרשים, וסימטריית סכומי השורות נובעים מהגדרת הקידודים ומ-D, ואינם מידע על המנוע הדינמי.  
    מקור: [`SYSTEM_MAP_FORMAL.md:716`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L716), [`SYSTEM_MAP_FORMAL.md:713`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L713), [`SYSTEM_MAP_FORMAL.md:714`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L714)  
    הערה: הציטוט מסמן את סוף הרשימה בסעיף §17.2; הרשימה המלאה בשורות שלפניו

## Γ.3 אי-אוטונומיות ותלות בזיכרון

- **ידוע**
  - **Γ-05** [עובדה · מחושב] 5 ערכי x חוזרים בקובץ, וכל החמישה עם המשך שונה. לכן אין העתקה f: D → D ואין העתקה אוטונומית מסדר ראשון על x; חוק המעבר לא-אוטונומי או בעל זיכרון.  
    מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:18`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L18), [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:19`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L19), [`06_LAWS_DEFINITIONS_S.md:673`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L673)  
    בדיקות: עצמאי ממוסכמות הזמן: טענה על חזרות x בלבד
  - **Γ-42** [עובדה · מחושב] מספר ערכי x שעוברים מרשומה לרשומה (|x_n ∩ x_{n+1}|) קרוב לייחוס של המרחב (Σ 36/N_A) בכל סוגי המעברים: 'none' 1,538 מול 1,491.7; 'W' 2,738 מול 2,689.1; 'Y' 29 מול 23.1; 'G' 11 מול 14.0; 'B' 8 מול 9.0.  
    מקור: [`r1_reset_tests_out.txt:15`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r1_reset_tests_out.txt#L15), [`r1_reset_tests_out.txt:16`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r1_reset_tests_out.txt#L16), [`r1_reset_tests_out.txt:17`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r1_reset_tests_out.txt#L17), [`r1_reset_tests_out.txt:18`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r1_reset_tests_out.txt#L18), [`r1_reset_tests_out.txt:19`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r1_reset_tests_out.txt#L19)  
    בדיקות: על S1–S11 כולם  
    הערה: ההגדרות בסקריפט r1_reset_tests.py (Mor99 33479fe, שורות 2, 11–18): B = חילוף משטר; G = מרווח ארוך (h ≥ 14 ב-S1–S7, h ≥ 7 ב-S8–S11); Y = 1 בינואר לפני 1999-08-31; W = תחילת שבוע עברי בגרסה B (השבוע מתחיל בשבת). כל מעבר מקבל את הסוג הראשון שמתקיים, בסדר B, G, Y, W. תיקון: בגרסה הקודמת כתבתי שהסקריפט חסר. הוא חסר רק בעותק שב-titi3

## Γ.4 משפחות העתקה שנשללו

- **נשלל / הוכח שלילית**
  - **Γ-06** [נשלל · מחושב] תשע משפחות נשללו (DEFINITIONS §10): תמורת ערכים לפי מפתח (C_n, h_n, slot, id mod 7); אותו דבר על x ∪ {C}; תמורת פערים π ∈ Sym₇; ‏g_{n+1} = A·g_n + b מעל ℚ; ‏C_{n+1} ≡ aC_n + ch_n + e (mod K); רקורסיה ליניארית מעל GF(p); ‏y ≡ at + b (mod M); ‏y = F(N_A, t mod m); ‏C_{n+1} = f(C_n, h_n, slot).  
    מקור: [`06_LAWS_DEFINITIONS_S.md:688`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L688), [`DEFINITIONS_AND_FORMULAS.md:217`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/DEFINITIONS_AND_FORMULAS.md#L217)
  - **Γ-07** [נשלל · מחושב] עם איפוס בכל פער: בכל 6 הבלוקים של S11 עם ≥ 6 רשומות, ובכל המערכת: 20 מתוך 23 המקטעים עם ≥ 6 רשומות, מתוך 26 המקטעים המשולבים (משטר + הפסקה) של S1–S11 — אין LCG, אין QCG (M > 2), אין אפינית מעל GF(2), אין אפינית על m מעל ℚ/GF(7)/GF(37), והסיבוכיות הליניארית של C היא ⌈n/2⌉. כוח הזיהוי הוכח בבקרות שתולות.  
    מקור: [`TOMI1_REPORT_POSITIVE.md:221`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md#L221), [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:45`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L45), [`TOMI1_REPORT_POSITIVE.md:235`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md#L235)  
    בדיקות: עומד ב-A1a (חיתוך בלוקים); עומד ב-R (לפי משטר); אוכלוסיות: S11 = 6 מתוך 8 בלוקי זיכרון (אלה עם ≥ 6 רשומות); מערכת = 23 מתוך 26 מקטעים משולבים
  - **Γ-08** [נשלל · מחושב] מכפלות מעוותות ומערכות פונקציות איטרטיביות: לכל מחלקת זמן b = (יום, יום, ⌊h/7⌋), לכל cls ולכל C_n — אין תמורה של [37] על x, אין אפינית על m, אין תמורת קואורדינטות של m; ‏C_{n+1} = F^{h_n}(C_n) עם F ∈ S₇ מסביר לכל היותר 293/1,748; ‏j_{n+1} אינו פונקציה של (j_n, לוח) או (j_n, C_n, לוח).  
    מקור: [`TOMI1_REPORT_POSITIVE.md:226`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md#L226), [`TOMI1_REPORT_POSITIVE.md:234`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md#L234)  
    בדיקות: נבדק על S11 כולו בלי חיתוך בלוקים (Tomi1 3ב); לא נבדק מחדש בתוך בלוקים  
    הערה: שלילה של פונקציה חסרת זיכרון לא תלויה באיפוס (N22), ולכן עומדת גם תחת A1a
  - **Γ-09** [נשלל · מחושב] אופרטורים אוטונומיים על 𝒳: ‏Rowmotion, ‏Promotion, ‏Dih₃₇ (0/1,748), ‏Sym₇ ושיקופי A₆ (מקסימום 1/1,748), יחסים ליניאריים מעל F_p ל-16 ראשוניים, מחזוריות טהורה (0 זוגות לכל lag ≤ 1,748); ‏295,724 חוקים אוטונומיים והיטלים בלי אף אחד ללא סתירה.  
    מקור: [`SYSTEM_MAP_FORMAL.md:791`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L791), [`SYSTEM_MAP_FORMAL.md:793`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L793), [`SYSTEM_MAP_FORMAL.md:795`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L795), [`TOMI1_REPORT_POSITIVE.md:240`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md#L240), [`06_LAWS_DEFINITIONS_S.md:692`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L692)  
    בדיקות: נבדק על 1,748 המעברים כולל 7 חוצי-בלוק; תוצאה של 0 התאמות נשארת 0 גם בתוך בלוקים  
    הערה: כל אופרטור אוטונומי נפסל מראש כי D1 דורש קלט זמן
  - **Γ-10** [נשלל · מוכח] ההעתקות חסרות הזיכרון (תועלת argmax על N_J1, 12 כללי בחירה בסיב, מפתחות לוח מחזוריים, id mod q) נשללות גם במודל עם איפוס בפערים, כי איפוס לא משנה פונקציה חסרת זיכרון.  
    מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:47`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L47)
  - **Γ-11** [משפט · מוכח] משפט הצמצום (N23): שלילה של משפחה על S11 שוללת כל חוק על S1–S11 שהפרמטרים שלו קבועים בתוך S11, גם אם הם משתנים בין משטרים. מחליף את הנוסח המחמיר של Tomi1 (V01).  
    מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:48`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L48), [`06_LAWS_DEFINITIONS_S.md:690`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L690)

## Γ.5 אוטומטים ומכונות Mealy

- **ידוע**
  - **Γ-14** [החלטה · הכרעה] קו ה-Mealy נסגר ב-k ≥ 19: מכונה עם k = 17 וקלט של 15 סמלים היא 1,758 ביט, k = 18 היא 1,884 ביט, ו-k ≥ 19 חורג מ-L_max. הרצה חוזרת של k = 17 עם התחלה חופשית מותרת.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:770`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L770), [`06_LAWS_DEFINITIONS_S.md:768`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L768)  
    הערה: הציטוט מסמן את סוף טבלת §10.8; שורת אורך התיאור בטבלה שמעליו
  - **Γ-15** [עובדה · הוכח] הצפנה: התצורה 'מצב = מונה id, פלט = E_k(id)' מתיישבת עם כל הנתונים ואי אפשר להפריך אותה בלי האלגוריתם.  
    מקור: [`LIMIT_RUN2_REPORT.md:92`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/limit/run2/LIMIT_RUN2_REPORT.md#L92), [`18_SUMMARY_EPISTEMIC.md:61`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor/serene-meitner-ufbwlj/unified_units/18_SUMMARY_EPISTEMIC.md#L61)  
    הערה: גבול אפיסטמי: מגדיר מה אינו ניתן להכרעה מהנתונים
  - **Γ-47** [עובדה (היסטוריה) · מתועד] 06 נכתב (7add95c, ‏2026-12-03 20:17) כשעתיים וחצי אחרי AUDIT_77 (8de8d24, 17:43), ולא שילב את פסקי הביקורת. ניסיון לצמצם את N17 לקלט שנבדק (5062a24) בוטל אחרי 5 דקות (7527854). לפי 06_LOG הסיבה הייתה תהליכית, 'בוצע בלי אימות ובלי אישורך', ולא דחייה של התוכן.  
    מקור: [`06_LOG.md:35`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LOG.md#L35)  
    הערה: תאריכי הקומיטים מתוך git log של titi3
- **נשלל / הוכח שלילית**
  - **Γ-12** [נשלל (בהסתייגות) · פותר (k ≤ 16 בשני הקלטים; k = 17 רק ב-v2), עם הסתייגות ביקורת] אין מתמר Mealy על C שמתחיל כל בלוק (8 בלוקים, h ≥ 7) במצב שרירותי עם k ≤ 16 מצבים, בקלט (φ, h) ובקלט לוח B. ‏k ≤ 13 עם תעודות DRAT; 14–17 על ידי הפותר; ‏k = 17 בקלט (φ, h) לא הוכרע.  
    מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:43`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L43), [`06_LAWS_DEFINITIONS_S.md:765`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L765)  
    בדיקות: AUDIT_77: t2_c1b_mealy_freestart.py = חלקי (Z3: hd_{n+1} חסר בקלט; CLS: מחלקה לפי comp1; Ω: הפלט C מנותק מ-x)  
    הערה: ראו Γ-29 (הסתירה בין §10.8 ל-AUDIT_77) ו-Γ-30 (מה השלילה כן מוכיחה)
  - **Γ-13** [נשלל · מוכח] מתמר שמחליף טבלה בגבול משטר: אינו קיים עם k ≤ 13 מצבים ב-S11 (תעודת DRAT בלי שבירת סימטריה מכסה כל מצב התחלה).  
    מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:44`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L44)  
    בדיקות: אותו קלט כמו Γ-12; אותה הסתייגות Z3/CLS
- **פתוח**
  - **Γ-29** [סתירה פתוחה · —] מסמך החוקים §10.8 מציג את N17/N18 כ-[מחושב] בלי הסתייגות, ואילו AUDIT_77 פוסל את החישובים שמאחוריהם: t2_c1_mealy_reset.py ו-t2_c1c_mealy_all.py = פסול; t2_c1b_mealy_freestart.py ו-t2_c1d (k 14–17) = חלקי. הסיבות: hd_{n+1} חסר בקלט (Z3), מחלקה לפי comp1 ולא הכלל הקנוני (CLS), איפוס ל-q₀ יחיד מתעלם מ-ρ_beg ∈ H_n (A1), והפלט C מנותק מ-x (Ω).  
    מקור: [`06_LAWS_DEFINITIONS_S.md:765`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L765), [`audit_matrix.tsv:10`](https://github.com/beautiti/Mor/blob/titi3/robot/audit77/audit_matrix.tsv#L10), [`audit_matrix.tsv:11`](https://github.com/beautiti/Mor/blob/titi3/robot/audit77/audit_matrix.tsv#L11), [`06_LAWS_DEFINITIONS_S.md:761`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L761)  
    הערה: שורש הסתירה (בדיקה מול הקוד ב-Mor99 6f40dd0): N17 הוא משפט נכון על מודל שסותר את A1a. ארבע תחילות בלוק עם אותו קלט (6, 3) נותנות C = 3, 1, 6, 6, ולכן המודל UNSAT לכל k (גם k = 30, ב-1 שנייה). N18 הוא חיפוש אמיתי (A1 = PASS במטריצה), אבל על קלט מצומצם. ראו Γ-46 ו-Γ-47
  - **Γ-30** [הסקה · C (הסקה שלי, טעונה אישור)] שתי הסתייגויות של AUDIT_77 על N18 אינן מבטלות את השלילה: (א) 'C מנותק מ-x': מכונה עם k מצבים שמפיקה את (x, C) מפיקה גם את ההטלה C באותו קלט; (ב) constr = off: זו הקלה (פחות אילוצים), ו-UNSAT של הבעיה המוקלת גורר UNSAT של הבעיה המלאה. לכן N18 שולל מכונה על s המלא, באותו קלט. מה שלא עובר: קלט עשיר יותר (hd_{n+1}, מחלקה קנונית) יכול להפוך את הבעיה ל-SAT, ולכן N18 לא שולל מכונה בקלט המלא (Γ-27). N17 לא שולל כלום על Γ, כי איפוס ל-q₀ סותר את ρ_beg ∈ H_n.  
    מקור: [`AUDIT_77.md:48`](https://github.com/beautiti/Mor/blob/titi3/robot/audit77/AUDIT_77.md#L48)  
    הערה: הסקה שלי, מסומנת לבדיקתך. יש בענף עוד שלוש הסקות שלי [C]: Γ-23, Γ-45, Γ-46

## Γ.6 מגבלת אורך התיאור

- **ידוע**
  - **Γ-16** [החלטה · הכרעה] אין חזרה על מצב, ולכן כל טבלת חיפוש 'מסבירה'. ‏L_max = 2,000 ביט לתיאור מודל, כולל כל פרמטר. ‏log₂|Ω_S11| = 23.9505 ביט לרשומה, ‏41,698 ביט ל-1,741 המעברים. קריטריון: L(M) + L(נתונים|M) < L(נתונים) − δ, עם δ מכיול הזזות מעגליות.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:697`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L697), [`06_LAWS_DEFINITIONS_S.md:696`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L696)
  - **Γ-17** [עובדה · מחושב] מספרי הבסיס לאורך התיאור לכל המערכת: Σ log₂|Ω_n| = 116,590.6 ביט, ‏Σ log₂ K = 18,426.1 ביט.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:770`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L770)

## Γ.7 הנוסחה המועמדת

- **ידוע**
  - **Γ-20** [עובדה · מחושב] תחת כיול של 1,748 הזזות מעגליות, האילוצים של Θ (217 הדרות, 4 קונוסים, 2 הפרדות) לא עוברים את קו הבסיס המבני.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:733`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L733), [`STATUS.md:27`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/final_decisions/STATUS.md#L27), [`STATUS.md:28`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/final_decisions/STATUS.md#L28)  
    בדיקות: מחלקות 𝓗/𝓒/𝓔 כוללות 7 מעברי איפוס (T1) — ראו Γ-31
- **פתוח**
  - **Γ-18** [השערה · מועמדת, לא נבדקה] x_{n+1} = I_{j_n}(x_n) אם j נשמר; אחרת arg extr של Ψ_Θ על מרחקי L₁ ו-|Δrank| להיסטוריה, בתוך A(H_n, t_{n+1}). ל-I_{j_n} ול-Ψ_Θ אין במאגר הגדרה סגורה; w_k, λ ו-extr פתוחים לכיול.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:724`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L724)
  - **Γ-19** [סתירה פתוחה · פתוח (P9)] בתנאי (rank(x) mod K_r) + 1 ≤ x₄ של A(H_n, t): עם z הוא בדיוק M4 ומתקיים ב-1,749/1,749; עם rank, כפי שנכתב, הוא מתקיים רק ב-1,747/1,749 ואינו M4. ‏ΣΔg = 0 ו-ΣΔm = 0 בנוסחה הן זהויות ולא מצמצמות.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:727`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L727), [`06_LAWS_DEFINITIONS_S.md:1043`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L1043)
  - **Γ-21** [תוכנית · הכרעת בעלים] שתי חלופות לסגירת המשקולות: לקסיקוגרפית בלי פרמטרים (j מותנה → נורמת צעד למחלקה ומרחק לפאות → אין חזרה ב-H_n → z מינימלי), או LP. סדר: קודם לקסיקוגרפית בתוך 6 הבלוקים הלא-טריוויאליים של S11; המדד הוא דירוג המצב האמיתי בין המועמדים.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:735`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L735)  
    הערה: הציטוט מסמן את הפסקה שלפני החלופות

## Γ.8 צמצום קבוצת המועמדים

- **ידוע**
  - **Γ-22** [עובדה · מחושב (מאגר)] ב-1,709 מתוך 1,748 המעברים אין צמצום מעבר ל-ImΦ (10,898,616); הצמצום חל רק על 39 מעברים, והמינימום הוא 80 מועמדים (קונוס Mon→Sat). במחלקות הזמן הגדולות אין הפרדה, קונוס אמיתי או פאה אוניברסלית — קונוס הצעדים הוא כל V₀.  
    מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:55`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L55), [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:53`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L53)  
    בדיקות: האוכלוסייה היא ImΦ לפני M4 ו-M2 (הערת §10.3); חישוב כולל 7 מעברי איפוס
  - **Γ-23** [עובדה · מחושב] גרף j בתוך הבלוקים: הקשת 3→3 חסרה (15 קשתות, לא משתנה בחיתוך בלוקים). זו תכונה אמפירית של המסלול, לא נגזרת מ-M4, ולכן אילוץ אפשרי על Γ.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:814`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L814), [`SYSTEM_MAP_FORMAL.md:514`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L514)  
    הערה: ההבחנה 'לא נגזרת מ-M4' היא הסקה שלי [C]: M4 נותן j ≤ 3 בלבד

## Γ.9 סטטיסטיקות היסטוריה (העבודה הבאה)

- **ידוע**
  - **Γ-40** [עובדה (שלילית) · מחושב] בתוך המרחב החוקי F(m_n) (גודל 16,057,545–16,222,857), מרחק הצעד L₁(m_{n+1}, m_n) והמרחק ממרכז הכובד של F מתפלגים אחיד בעשירונים ([182, 180, 165, 166, 179, 168, 165, 178, 173, 192] מול 174.8). התנהגות השפה ניטרלית: מתוך 929 צעדים שנוגעים בפאה, 711 חוזרים פנימה, מול 718.8 בייחוס הנפחי. כלומר אורך הצעד ונגיעה בפאות לא מבחינים בין המצב האמיתי למצב אקראי מ-F.  
    מקור: [`f1_f4_out.txt:24`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f1_f4_out.txt#L24), [`f1_f4_out.txt:33`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f1_f4_out.txt#L33), [`SYSTEM_MAP_FORMAL.md:507`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L507), [`SYSTEM_MAP_FORMAL.md:531`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L531), [`f1_f4_out.txt:18`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f1_f4_out.txt#L18), [`f1_f4_out.txt:23`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f1_f4_out.txt#L23)  
    בדיקות: F נבנה עם מעטפת שנקראה מאותן 1,749 רשומות (in-sample, כפי שהפלט עצמו מציין בשורה 19); 1,748 הצעדים כוללים 7 מעברי איפוס
  - **Γ-41** [עובדה (שלילית) · מחושב] מבחן walk-forward ראשון על סטטיסטיקות היסטוריה כבר בוצע (titi2, f5): 669 תכונות חלון (W1–W50, U10–U100) על 10 יעדים; 29,979 כללים מועמדים, 15,510 עברו את שליש הבדיקה. בבקרה עם LAG = 400 (תכונות מרשומה i−400) עברו 15,528 מתוך 29,761. לכן הכללים האלה לא נושאים מידע על הרשומה הבאה.  
    מקור: [`f5_out.txt:5`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f5_out.txt#L5), [`f5_control_lag400_out.txt:6`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f5_control_lag400_out.txt#L6), [`f5_control_lag400_out.txt:3`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f5_control_lag400_out.txt#L3), [`REPORT.md:52`](https://github.com/beautiti/Mor/blob/titi3/branch_reports/3_titi2/REPORT.md#L52), [`f5_out.txt:3`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f5_out.txt#L3), [`f5_out.txt:22`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/s11_feasible/computations/f5_out.txt#L22)  
    בדיקות: החלוקה לאימון ובדיקה לפי אינדקס (50–1164 / 1165–1747), לא לפי בלוקי A1a; בקרת LAG = 400 כמו בפרוטוקול §10.9  
    הערה: חשוב למניעת כפילות מחקר: Γ-25 (סטטיסטיקות S(H_n)) כבר נוסה בצורת כללי סף על חלונות, והתוצאה שלילית. מה שעוד לא נוסה: walk-forward בתוך כל בלוק, וסטטיסטיקות מ-beg(n) ולא מחלון קבוע
- **פתוח**
  - **Γ-25** [תוכנית · הכרעה] לא בודקים שוב העתקה מ-n ל-n+1 (נשללה; Q-A, 317,682 מפתחות). בודקים S(H_n) מ-beg(n): מצבים שבוקרו, 233 מוני שימוש, סכומי Δg, מרחקי L₁ ו-|Δrank|, חיתוכים. פרוטוקול walk-forward בתוך בלוק, בקרות מבלוק אחר ו-LAG = 400; קודם S11, אחר כך S9–S10, אחר כך סוג I.  
    מקור: [`06_LAWS_DEFINITIONS_S.md:748`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L748), [`06_LAWS_DEFINITIONS_S.md:751`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L751), [`06_LAWS_DEFINITIONS_S.md:756`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L756)  
    הערה: ראו Γ-41: גרסה ראשונה של המבחן (כללי סף על חלונות, walk-forward לפי אינדקס) כבר בוצעה, והתוצאה שלילית

## Γ.10 מה עדיין לא נבדק

- **פתוח**
  - **Γ-26** [שאלה פתוחה · פתוח] לא נבדקו: הומומורפיזמים לא-אפיניים (פולינומיים); פעולת חבורה כללית על הסימפלקס; אפימורפיזם של המצב כולו למנה; העתקות בין משטרים (Ω_{S_i} → Ω_{S_j}).  
    מקור: [`DEFINITIONS_AND_FORMULAS.md:220`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/DEFINITIONS_AND_FORMULAS.md#L220), [`06_LAWS_DEFINITIONS_S.md:688`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L688)
  - **Γ-27** [שאלה פתוחה · פתוח] Mealy עם קלט זמן מלא (כולל hd_{n+1} ומחלקת השבוע העברי הקנונית) לא נבדק. כל ריצות ה-SAT השתמשו בקלט (φ, h) או בלוח B.  
    מקור: [`audit_matrix.tsv:11`](https://github.com/beautiti/Mor/blob/titi3/robot/audit77/audit_matrix.tsv#L11)  
    הערה: נגזר מ-AUDIT_77 (בדיקות Z3 ו-CLS נכשלו); ההסקה שזה הפער היחיד שנשאר היא שלי [C], ראו Γ-30
  - **Γ-28** [שאלה פתוחה · פתוח] הגודל המינימלי המדויק של מצב חבוי לא חושב (רק חסמים תחתונים, ראו Γ-33). מתמר Mealy עם k = 17 בקלט (φ, h) לא הוכרע.  
    מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:43`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L43)

