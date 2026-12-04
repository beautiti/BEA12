# עץ 2 · Γ (D1): אבני דרך שאינן רלוונטיות עוד

לכל פריט: מה נטען, למה זה כבר לא בתוקף (שגוי, הוחלף, מודל שסותר את A1a, נפסל בביקורת, הוצג בחוזקה יתרה), ומה מחליף אותו.

## מ.1 חישובים שדורשים חישוב מחדש

- **Γ-31** [הוחלף חלקית · שגוי חלקית (T1)] המחלקות של 𝓗, ‏𝓒, ‏𝓔 ב-4_time_layer_v6 §4.10 כוללות את 7 מעברי האיפוס של S11. ההגדרות תקינות; המספרים (1,043,821…10,590,561; מינימום 80; 217 הדרות) צריכים חישוב מחדש בלי המעברים האלה.  
  מקור: [`06_LAWS_DEFINITIONS_S.md:735`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L735), [`06_LAWS_DEFINITIONS_S.md:729`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L729), [`06_LAWS_DEFINITIONS_S.md:733`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L733)  
  בדיקות: נכשל בבדיקה A1 של §13

## מ.2 מודלים שסותרים את A1a

- **Γ-32** [הוחלף · שגוי לפי A1a] Path₁₇₄₉ כמסלול אחד (β₀ = 1) — שגוי. לפי A1a ‏β₀ = 8: שישה שבילים ושני צמתים בודדים.  
  מקור: [`06_LAWS_DEFINITIONS_S.md:823`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L823)  
  בדיקות: נכשל בבדיקה A1
- **Γ-33** [הוחלף · תקף רק למודל שנבדק] חסם תחתון של 519 מצבים (פלט C) ו-760 (פלט מלא) למכונת Mealy על כל 4,558 הרשומות כרצף אחד. המודל לא חותך בלוקים ומערבב 11 משטרים, ולכן החסם אינו חל על Γ כפי שהיא מוגדרת היום.  
  מקור: [`LIMIT_RUN2_REPORT.md:76`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/limit/run2/LIMIT_RUN2_REPORT.md#L76), [`LIMIT_RUN2_REPORT.md:78`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/limit/run2/LIMIT_RUN2_REPORT.md#L78), [`LIMIT_RUN2_REPORT.md:74`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/limit/run2/LIMIT_RUN2_REPORT.md#L74)  
  בדיקות: נכשל ב-A1 וב-R
- **Γ-34** [הוחלף · פסול (AUDIT_77)] מכונה שמתאפסת למצב התחלה יחיד בכל בלוק 'מופרכת לכל מספר מצבים' (N17; גם LIMIT run2 עם הדוגמה 1972-01-04 / 1979-01-02). ההפרכה נכונה למודל, אבל המודל מתעלם מ-ρ_beg ∈ H_n, ולכן אינו שולל את Γ.  
  מקור: [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:42`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L42), [`LIMIT_RUN2_REPORT.md:80`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/limit/run2/LIMIT_RUN2_REPORT.md#L80), [`audit_matrix.tsv:10`](https://github.com/beautiti/Mor/blob/titi3/robot/audit77/audit_matrix.tsv#L10), [`r1_reset_tests_out.txt:3`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r1_reset_tests_out.txt#L3)  
  בדיקות: נכשל ב-A1 (הגדרה 9.1)
- **Γ-35** [ערבוב אוכלוסיות · שגוי לאוכלוסייה שצוינה (B: חושב מחדש)] שורה 391 (§12, ממצאי הבעלים שהועתקו מילה במילה) קובעת שכל הפסקה של h ≥ 7 'מחלקת את S_{11} ל-16 בלוקים'. שורה 394 חוזרת על '16 הבלוקים'. האוכלוסייה שצוינה היא S11. עליה כל כלל נותן 7 הפסקות ו-8 בלוקים. המספר 16 נכון רק לאוכלוסייה אחרת: כל המערכת (4,558 רשומות), עם סף שתלוי במשטר (h ≥ 14 ב-S1–S7, h ≥ 7 ב-S8–S11). שם יש 15 הפסקות בתוך משטרים ולכן 16 בלוקי זמן, ועם 10 חילופי המשטר 26 מקטעים משולבים. לכן אין כאן שתי טענות נכונות על אוכלוסיות שונות: המספר של המערכת הוצמד ל-S11. titi2 כבר תיקן את זה בהערה (שורה 147).  
  מקור: [`SYSTEM_MAP_FORMAL.md:391`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L391), [`SYSTEM_MAP_FORMAL.md:394`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L394), [`SYSTEM_MAP_FORMAL.md:147`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L147), [`06_LAWS_DEFINITIONS_S.md:630`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L630), [`06_LAWS_DEFINITIONS_S.md:631`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L631), [`06_LAWS_DEFINITIONS_S.md:632`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L632)  
  בדיקות: חישוב חוזר שלי מ-titi2 angel33/claude/out/records.csv: בכלל A1a, מערכת = 15 הפסקות בתוך משטר (16 בלוקים), 26 מקטעים משולבים, S11 = 7 הפסקות (8 בלוקים). בכלל אחיד h ≥ 7 על כל המערכת: 1,611 הפסקות, כי ב-S1–S7 מרווח של 7 ימים הוא שגרה. גם בכלל הזה S11 = 8  
  הערה: §12 הוא טקסט של הבעלים. נתונים גולמיים קודמים לו בסדר הסמכות, ו-06 §9.3 (גם הוא בניסוח הבעלים) מבחין בעצמו בין 16 למערכת לבין 8 ל-S11
- **Γ-43** [הוחלף · הוחלף] מבחני serene-meitner (T4 = Mealy, ‏LCG, ‏QCG, ‏GF(2), ‏P2) רצו ברצף אחד על 1,748 המעברים, בלי חלוקה לבלוקים ובלי אתחול בכל בלוק. הוחלפו במבחנים בכל בלוק (Tomi1 3א.1 / P171) ובמתמר בבלוקים (Tomi2 N18).  
  מקור: [`18_SUMMARY_EPISTEMIC.md:73`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor/serene-meitner-ufbwlj/unified_units/18_SUMMARY_EPISTEMIC.md#L73), [`TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md:44`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md#L44), [`18_SUMMARY_EPISTEMIC.md:43`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor/serene-meitner-ufbwlj/unified_units/18_SUMMARY_EPISTEMIC.md#L43), [`TOMI1_REPORT_POSITIVE.md:221`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md#L221)  
  בדיקות: נכשל ב-A1  
  הערה: תעודת k ≤ 13 של serene-meitner עצמה נשארת תקפה כשלילה על הרצף המלא, ותואמת את N18
- **Γ-44** [תוקן · תוקן] 'בדיוק 5 פערים' ב-S11. יש 7 מעברי איפוס (h ≥ 7) ו-8 בלוקים: 1,001 / 1 / 48 / 345 / 191 / 1 / 82 / 80. ה-5 הם המעברים עם h > 7 בלבד.  
  מקור: [`TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md:43`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md#L43)

## מ.3 קבצים שנפסלו בביקורת

- **Γ-36** [פסול · פסול (AUDIT_77)] c8_mealy.py של Tomi1: מכונה אחת ל-11 משטרים (R), איפוס רק בחילוף משטר (A1), קלט בלי hd ובלי מחלקה (Z3, CLS), ו-C מנותק מ-x. גם 50 מתוך 63 קובצי האוטומטים בקורפוס three_agents נפסלו (עיוורון לציר הזמן, רציפות בלי איפוס, ניתוק C מ-x).  
  מקור: [`audit_matrix.tsv:4`](https://github.com/beautiti/Mor/blob/titi3/robot/audit77/audit_matrix.tsv#L4)  
  בדיקות: נכשל ב-Z3, CLS, R, A1, Ω

## מ.4 טענות שהוצגו בחוזקה יתרה

- **Γ-24** [הופרך · הופרך (E7, E23)] 'דחייה גאומטרית' כמנגנון של Γ (cos ממוצע −0.459 בין צעדים עוקבים). הקוסינוס לא תלוי ברציפות: הייחוס המבני למצבים בלתי תלויים הוא −0.5 בדיוק, ובין רשומות רחוקות (L = 200) הוא −0.4696, כמעט כמו ב-L = 1 (−0.4659). אי-ההתרחבות ב-L₁ היא זהות. הפרשנות הורדה מהסינתזה (D-4).  
  מקור: [`SYSTEM_MAP_FORMAL.md:393`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md#L393), [`r2_reset_dynamics_out.txt:12`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r2_reset_dynamics_out.txt#L12), [`r2b_reference_out.txt:1`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r2b_reference_out.txt#L1), [`r2b_reference_out.txt:4`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/reset/computations/r2b_reference_out.txt#L4), [`06_LAWS_DEFINITIONS_S.md:1006`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L1006), [`06_LAWS_DEFINITIONS_S.md:1027`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L1027)  
  בדיקות: נכשל בבדיקה Γ (זהות או מבנה סטטי מוצגים כמחולל)
- **Γ-37** [הוחלש · תוקן] 'C ≤ x₄ ב-1,749/1,749' כממצא חזק: ב-1,743 רשומות זה מתקיים אוטומטית (x₄ ≥ 7 ≥ C); החסם נושא מידע רק ב-6 רשומות ב-S11 ומוציא 0.06% מ-Ω.  
  מקור: [`LIMIT_RUN2_REPORT.md:158`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/titi2/angel33/limit/run2/LIMIT_RUN2_REPORT.md#L158)
- **Γ-38** [תוקן · תוקן] המספרים 23.955 ביט ו-41,706 ביט (robot 04 ג.1) חושבו על D_S11 אחרי M4 ולא על Ω_S11. הערכים הנכונים 23.9505 ו-41,698; ההחלטה L_max = 2,000 לא משתנה.  
  מקור: [`06_LAWS_DEFINITIONS_S.md:696`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L696)
- **Γ-45** [הוחלש · לא מתועד / לא עבר כיול] הכרעות הצימוד לזמן Θ (A / B / C / NOT A, ‏investigation8 v2–v6, ‏MASTER, ‏comparison) נשענות על כללי ספירה מול ערבוב או הזזות, ולפי Tomi1 אינן מתועדות. v6 עצמו מסייג: ההכרעה 'C' נכונה רק ביחס לכלל כפי שנוסח, שלא מבחין בין הדרה שנכפית מגודל המדגם לבין הגבלה מבנית. מה שנשאר: 4 קונוסים ו-2 הפרדות בתעודת LP, אבל בכיול של final_decisions גם הם לא חורגים מקו הבסיס (Γ-20).  
  מקור: [`TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md:78`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md#L78), [`REPORT.md:61`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/investigation8_v6/REPORT.md#L61)  
  הערה: הקישור בין סייג v6 לבין תוצאת הכיול הוא הסקה שלי [C]: הכיול נעשה על 217 ההדרות של 4_time_layer_v6, לא על 326 האילוצים של v6
- **Γ-46** [שגיאת העתקה · שגוי (06 §10.8)] ב-06 §10.8 מעמד השלילה של N18 שודרג בהעתקה. (1) 'k ≤ 13 הופרך עם תעודות DRAT': ב-Tomi2 לא הופקו תעודות DRAT לריצות האלה. תעודת ה-DRAT ל-k ≤ 13 שייכת למתמר על הרצף הרציף בלי בלוקים (U08, ‏serene-meitner T4), והיא לא מכסה התחלה חופשית בכל בלוק. (2) '14–17 הופרכו על ידי הפותר': k = 17 הופרך רק בקלט לוח B (v2); בקלט (φ, h) הוא לא הוכרע. (3) N17 [מוכח] ו-N18 [פותר] אוחדו תחת כותרת אחת '[מחושב]', וההבחנה של Tomi2 בין המעמדות אבדה.  
  מקור: [`06_LAWS_DEFINITIONS_S.md:765`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L765), [`TOMI2_RUN_RECORD.md:29`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_RUN_RECORD.md#L29), [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:42`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L42), [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:43`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L43), [`TOMI2_REPORT2_POSITIVE_ADDITIONS.md:44`](https://github.com/beautiti/Mor/blob/titi3/branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md#L44)  
  הערה: מקור הבלבול, לפי הסקה שלי [C]: N19 בשורה 44 משתמש בצדק בתעודת U08. 06 כנראה העביר את התעודה הזו גם ל-N18

## מ.5 החלטות שסגרו כיוון

- **Γ-39** [נסגר · הכרעה] d_P (מרחק בגרף הצלעות של P₁₂₈) לא מריצים על S11: קוטר 3, ו-1,669 מתוך 1,748 מעברים במרחק 0.  
  מקור: [`06_LAWS_DEFINITIONS_S.md:803`](https://github.com/beautiti/Mor/blob/titi3/robot/06_LAWS_DEFINITIONS_S.md#L803)

