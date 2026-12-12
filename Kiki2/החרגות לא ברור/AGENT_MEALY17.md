# מכונת Mealy: 17 הפריטים שהוחרגו. ראיות מהמאגרים (סוכן, סבב 7)

**ההיקף:** שני המאגרים, Mor ו-Mor99. נסרקו כל הרפים, כל ההיסטוריה (`git rev-list --all --reflog --objects`) וכל הקבצים שנמחקו.
- **נסרקו 11,304 בלובים:** ‏8,339 ב-Mor ו-2,965 ב-Mor99.
- **קבצים בינאריים:** נפתחו בתוך הקונטיינרים zip, ‏gz, ‏tar, ‏xlsx ו-docx. נקראו כותרות npy, נקראו פירוקי pickle (בלי לפרוק אותם בפועל), ונקראו חלקי הטקסט של קובצי png.
- **פריסה מלאה:** בסבב השני חולצו במלואם קובצי PDF (באמצעות pdftotext), קובצי DRAT, כותרות CNF וערכי npy.

**הכלים והפלטים** נמצאים ב-`Kiki2/agent/mealy17/`:
- `code/scan.py`, ‏`code/open_binaries.py` ו-`code/summarize.py`.
- `out/hits.tsv` (‏11,393 התאמות), ‏`out/binaries.tsv`, ‏`out/binaries_deep.tsv` ו-`out/pdf_hits.tsv`.

**מה לא נפתח:** תיקיות המתאם (`Kiki2/tree/`, ‏`Kiki2/tree_compare/`, ‏`Kiki2/laws_review/main/`, ‏`Kiki2/החרגות…` חוץ מהקבצים שלי, ו-`Kiki2/out/`) לא נסרקו ולא נפתחו.

**שיטה:** החיפוש היה לפי תוכן, לא לפי שם קובץ. לכל פריט נבחרו המקורות הראשוניים, כלומר קוד ופלט, ונקראו במלואם. הציטוטים כאן מועתקים מילה במילה, עם מספר השורה.

רשימת המקורות [M1]…[M27], עם קומיט, בלוב וקישור קבוע, מופיעה בסוף המסמך. סימון כמו `[M3:L36]` פירושו שורה 36 במקור M3.

---

## 0. ההגדרה עצמה: מכונת Mealy כשישייה, פלט באותו צעד, Mealy מול Moore

**הרכיבים מופיעים בטבלה מפורשת** ב-[M12:L611–619]:
- "Γ (פלט) | זוהה: Γ = D"
- "Q (מצבים) | … מוגדר: (m, j) ∈ Im Ψ ⊂ 36Δ₇ × {0..6}"
- "Σ (קלט) | … מוגדר כמועמד: (φ_n, φ_{n+1}, ⌊h/7⌋)"
- "δ (מעבר) | … חלקי: רכיב הבסיס זוהה (φ⁺ = φ + h mod 7 …). רכיב הסיב לא זוהה"
- "q₀ … m₀ = (1, 4, 11, 2, 2, 5, 5, 6), j₀ = 1, ב-2011-03-05"
- "F (מצבים מקבלים) | — | לא רלוונטי: המערכת מפיקה רצף … זה מתאים למודל Moore/Mealy (פלט), לא ל-DFA מקבל"

**δ ו-λ כזוג:** ‏[M7:L102] מגדיר "δ_A, λ_A | כלל המעבר ופונקציית הפלט של האוטומט, `q_{n+1} = δ_A(q_n, σ^A_n)` ו-`s_{n+1} = λ_A(q_n, σ^A_n)`. יחד הם הפירוק של Θ".

**פלט באותו צעד:** בכל מכונות ה-Mealy שהורצו, הקלט והפלט נושאים את אותו אינדקס זמן.
- ‏[M1:L2]: "קלט = חוק הזמן של הרשומה הבאה (סוג היום, h). פלט = C של הרשומה הבאה".
- ‏[M6]: ‏"Mealy, קלט (φ_{n+1},h_n,מחלקה_{n+1}), פלט C_{n+1}".
- ‏[M10:L1]: "v0 (phi_n,h_{n+1})", כלומר קלט h_{n+1} עם פלט C_{n+1}.

**Mealy מול Moore:**
- **השוואה ישירה, קלט לוח שנה מול בלי קלט** (מכונה אוטונומית, שבה הפלט נקבע מהמצב בלבד): ‏[M3] בפרק "== input = calendar (day,h) ==" מול "== input = no input (autonomous) ==". מספר זוגות הבלוקים הסותרים:

  | משטר | קלט לוח שנה | בלי קלט |
  |---|---|---|
  | S7 | 0 | 3 |
  | S8 | 0 | 1 |
  | S9 | 0 | 3 |
  | S11 | 6 | 15 |

- **גדלים מדויקים של המכונה האוטונומית** [M3, שורות 27–29]: "exact minimal autonomous machine size = 168 / 2 / 218" (S1, ‏S2 ו-S10).
- **הצהרת המטרה** [M13:L157]: "מכונה סופית עם קלט זמן (Mealy) | … זיהויה המדויק הוא Myhill–Nerode".

---

## 1. הגרף
- **[M16] (בינארי, PDF):** שורות 1452–1453 בפלט של pdftotext: "גרפי מעבר: j (חסר 3→3); מחלקה (9/9); f (17 קשתות); פאה מינימלית (133 צמתים, 424 קשתות, קשיר היטב)".
- **[M16] שורות 2301–2303:** "גרף פאות: 133 צמתים, 424 קשתות … היחס אינו פונקציה (מבין 60 מקורות שחוזרים, ל-5 יעד יחיד)".
- **[M7:L401]:** "בגרף המעברים של j קיימים 4 קודקודים בלבד (j ∈ {0,1,2,3}) מתוך 7 אפשריים".
- **[M7:L987]:** "בנייה של גרף דה-ברוין עצמו לא נמצאה. הקרוב ביותר הם גרפי Rauzy ב-investigation6".
- **[M17:L54], גרף הבסיס של המכפלה המוטה:** "directed path homology of the base digraph on the 22 occupied base points: (dim H0, dim H1) = (1, 15)".

## 2. הגלאי
המילה "גלאי" מופיעה במאגרים רק במובן של **גלאי טאוטולוגיות**. אין במאגרים גלאי רצפים במובן של מכונה סופית.
- **הגדרה** [M15:L94–95]: ‏"R3.1: גלאי טאוטולוגיות [ספירה מלאה]", עם רצף הביקורת "`z_c(t) = (7919·t + z_0) mod |D|`".
- **מה הגלאי עושה:** הוא מריץ כל טענה גם על רצף הביקורת, ומסווג אותה כ"תכונת מרחב" אם היא מתקיימת על שני הרצפים.
- **התוצאה:** ‏7 טענות סווגו כתכונות מרחב (sumG_eq_36_all, ‏sumS_eq_31_all ועוד), ו-4 טענות סווגו כתכונות נתונים: Q_max ‏(24 מול 27), ‏y_min ‏(11 מול 13), ‏rowsum_min ‏(39 מול 38), ‏E4_Q_le_23_count ‏(1748 מול 1747).
- **הקשר ל-Mealy:** הבקרות "CONTROL planted 3-state machine" ב-[M8] וב-[M10] ממלאות תפקיד דומה, כי הן בודקות שהצינור מזהה מכונה מושתלת. ‏[M8]: "minimal consistent machine: k = 3". ‏[M10:L4–5]: "clique lower bound on k = 3".

## 3. טבלת המעברים
- **[M11:L98–107], מטריצות מעבר j_n → j_{n+1} לכל h:** למשל "at h_n+1=3 (n=737), j in [0, 1, 2, 3]: [[269, 154, 28, 8], [131, 64, 12, 3], [31, 21, 6, 1], [5, 4, 0, 0]]".
- **[M11:L5], הטבלאות המלאות:** "transitions (1748 rows: v_n, h_n+1, phi_n, phi_n+1, (j_n, j_n+1), rho, Delta)".
- **[M11:L49], מעברי מחלקה:** "transitions class_n -> class_n+1 … [[385, 286, 148], …".
- **[M4], ‏04_maps.out, שורה 1:** "transitions: all 4557 within segment 4547 within block 4530".
- **טבלת המעבר כמשתנה בבעיית SAT** [M1:L24]: ‏`D=lambda q,u,q2` הוא δ(q,u)=q2, ו-`L=lambda q,u,o` הוא λ(q,u)=o. התוכן של הטבלה הוא מה שנפתר.

## 4. טרנספורמציה (Moore ↔ Mealy)
- **הניסוח כשאלה** במקור: ‏[M27] (הודעת משתמשת 0007, שורה 19) "מנגנון עם זיכרון פנימי … מכונת Moore או Mealy; מצב נסתר".
- **הטבלה ב-[M12:L619]** מסווגת את המערכת כ-"Moore/Mealy (פלט), לא DFA מקבל".
- **ההשוואה שבוצעה בפועל** היא Mealy עם קלט מול מכונה אוטונומית (סעיף 0, ‏[M3]). זו השוואה בין מכונה שהפלט שלה תלוי בקלט לבין מכונה שבה הפלט נקבע מהמצב בלבד.
- **בנייה מפורשת לא נמצאה:** קוד שבונה מכונת Moore מתוך מכונת Mealy, או להפך, לא נמצא בשום קובץ. התבניות שנבדקו: `moore.{0,40}mealy`, ‏`mealy.{0,40}moore`, ‏`מור..מילי`, ‏`טרנספורמציה`.

## 5. אופטימיזציה (מזעור)
**המכונה המינימלית חושבה כבעיית SAT, לא באלגוריתם מזעור.**
- ‏[M7:L999]: "אלגוריתם מזעור DFA של Hopcroft או של Moore לא הורץ באף ענף. ההופעות של "Hopcroft" בקוד הן Hopcroft–Karp … המכונה המינימלית חושבה … בעיית SAT (Z3 או CaDiCaL), או חסמים".

**תוצאות:**
- **[M2], ‏S11:** ‏"RESULT S11: no machine with k <= 20 states (all UNSAT, solver)", על "blocks 6, output steps 1741, inputs 15, output alphabet 7".
- **[M2b], ‏S2:** ‏"RESULT S2: minimal k = 2".
- **[M2c], ‏S1:** הריצה נקטעה. השורה האחרונה היא "k=14: UNSAT … time=698.8s".
- **[M8], ‏T4:** ‏"(phi_t, Delta) -> C_(t+1) … k = 12: unsat … k = 13: unknown (1218s)".
- **[M9], ‏k=13 עם שבירת סימטריה:** "UNSAT in 17s", ובמקור הבדיקה "VERIFIED: the empty clause is derived". יש בו 352,131 למות RUP.
- **[M6], ‏B13:** ב-S1 "[מוכח] מינימום מדויק 168 מצבים לסדרה של 169 פלטים" (preperiod 149, ‏period 19). ב-S2 ‏"מינימום מדויק 2". ב-S11 "חסם תחתון 7, עליון 1748".
- **[M10:L1], חסם קליקה:** "clique lower bound on k = 411 (verified=True)". השורה ממשיכה: "machine with k=411, |Sigma|=16 needs 75,561 bits … S11 in-block data 41,706". כלומר מכונה בגודל הזה ארוכה יותר מהנתונים עצמם.

## 6. תלות הפלט (λ: Q × Σ → Γ)
- **λ תלוי במצב ובקלט:** ‏[M1:L40] ‏`cl.append([-S(r,t,q),L(q,Ui[u],o)])  # output`. הפלט o קשור לזוג (q,u).
- **השפעת הקלט על הזיכרון הדרוש** [M4], שורות 12–22: k* כאשר הפלט C_{n+1} מוסבר מ-C בלבד, מול k* כאשר מוסיפים את לוח השנה.
  - ‏"S8 C only: k*=4 … |with calendar: k*=3" (שורה 19).
  - בשאר המשטרים k* זהה, למשל "S11 C only: k*=8 … with calendar: k*=8" (שורה 22).
- **[M5:L2–10], השפעת האלפבית על החסם:**

  | קלט | פלט | קליקה |
  |---|---|---|
  | (seg,φ_{n+1}) | C_{n+1} | 519 |
  | (seg,φ_{n+1},h_n) | C_{n+1} | 504 |
  | (seg,φ_{n+1},h_n,cls_{n+1}) | C_{n+1} | 504 |
  | (seg,φ_{n+1}) | (x,C)_{n+1} | 760 |

- **השפעת הקלט על הסתירות:** ‏[M3], קלט מול בלי קלט (סעיף 0).

## 7. מעגל לוגי (חומרה)
לא נמצא קובץ שמממש מעגל לוגי. התבניות שנבדקו: `flip-flop`, ‏`logic circuit`, ‏`logic gate`, ‏`combinational`, ‏`sequential circuit`, ‏`מעגל לוגי`, ‏`hardware`, ‏`חומרה`, ‏`FPGA`, ‏`verilog`, ‏`VHDL`. ההתאמות ל"חומרה" הן במובן של חומרת מבחן או מכונת הרצה. ראו גם פריט 15, ‏GF(2).

## 8. המצבים (Q)
- **הגדרה:** ‏[M12:L615] "Q (מצבים) | … (m, j) ∈ Im Ψ ⊂ 36Δ₇ × {0..6}, או S_n = (m_n, j_n, f_n)".
- **מרחב הסיב** [M17:L12]: ‏"|F| = … = 16273488".
- **הקובץ הבינארי [M23]**, ‏`minslack_D.npy`, מכסה את כל מרחב הסיב: "shape (16273488,) dtype int32 min 0 max 3", עם ההתפלגות {0: 8679084, 1: 6802767, 2: 766885, 3: 24752}.
- **גודל המכונה, חסמים:**
  - קליקה 411 [M10];
  - קליקה 519 ו-760 על כל 4,558 הרשומות [M5];
  - מדויק: 168 ב-S1 ו-2 ב-S2 [M6], ו-218 ב-S10 [M3];
  - ב-S11, בטווח k ≤ 20 אין פתרון [M2];
  - ‏k=13 הוא UNSAT מאומת [M9].
- **כל המצבים שונים זה מזה** [M17], שורה 9: "distinct X_t: 1749 / 1749".

## 9. שקילות של שפות או תרגומים
לא נמצא קובץ שבודק שקילות בין שתי מכונות או בין שני תרגומים. התבניות שנבדקו: `language equivalen`, ‏`equivalent (machines|automata|transducers)`, ‏`שקילות (שפות|תרגומים)`, ‏`(translation|trace) equivalen`, ‏`bisimul`. ההתאמה היחידה היא שורה בקטלוג MSC 2020 ‏(68Q85).

## 10. q₀
- **איפוס ל-q₀ בתחילת כל בלוק:** ‏[M1:L36] ‏`cl.append([S(r,0,0)])  # reset to q0 at block start`. בשורה 1: "עם איפוס למצב q0 בתחילת כל בלוק (פער = משבצת ריקה, או גבול משטר)".
- **איפוס בכל בלוק נשלל:** ‏[M5:L3] "reset-at-each-block variant: incompatible pairs among the 25 block starts = 21 -> NO machine of ANY size with this input resets at every block".
- **התחלה ב-q0 מול התחלה חופשית** [M10:L4–5]: ‏"CONTROL planted 3-state, start=q0 … start=free".
- **q₀ כנתון** [M12:L618]: ‏"m₀ = (1, 4, 11, 2, 2, 5, 5, 6), j₀ = 1, ב-2011-03-05 … לא כמצב התחלתי של מנגנון".

## 11. מחרוזת קלט w באורך n, ומחרוזת הפלט λ̂(q₀, w)
**הסימון λ̂ לא מופיע** בשום קובץ פרויקט. ההתאמות לתבניות `λ̂`, ‏`\hat\lambda`, ‏`extended output`, ‏`output string`, ‏`מחרוזת פלט` ו-`|w|=n` היו בטקסטים ספרותיים בלבד.

**העיקרון עצמו ממומש ונבדק:**
- **הניסוח** [M3], שורה 1 של `07_reset_conflict.py`: "אם שני בלוקים באותו משטר מקבלים אותה מילת קלט (לוח) מתחילתם, הם חייבים לתת אותה מילת פלט. סתירה כזאת שוללת מכונת Mealy עם איפוס בכל גודל k (הוכחה לוגית)".
- **התוצאה:** ב-S11 נמצאו 6 זוגות סותרים עם קלט לוח שנה, ו-15 בלי קלט.
- **בבעיית ה-SAT** [M1:L36–43]: אילוץ הפלט בכל צעד t של הבלוק r מקודד λ̂(q₀, w_r) = הפלט הנצפה, כאשר w_r היא מילת הקלט של הבלוק.

## 12. התווית על הקשת היא מהצורה a / b
- **h כתווית קשת** [M14:L43]: "לכן h הוא תווית של הקשת t−1 → t, ולא קואורדינטה של הצומת".
- **[M14:L46]:** "המצב המשותף: x_t = (s_t, C_t, p_t) ∈ Δ(31,7) × [7] × ℤ/7. גודל המרחב הוא 113,914,416. התווית h_t יושבת על הקשת".
- **הצורה a/b עצמה:** הקשת q →(u/o) δ(q,u) מקודדת במשתנים `D(q,u,q2)` ו-`L(q,u,o)` [M1:L24]. בכל SAT שהוחזר (S2, ובקרה עם k=3) יש תווית קלט/פלט לכל קשת.
- **הדפסה בכתיב `a/b` לא נמצאה.** התבניות שנבדקו: `a/b`, ‏`input/output label`, ‏`edge label`, ‏`arc label`, ‏`\w/\w ->`. ההתאמות הן שברים, למשל α = a/b.

## 13. שקילות, ‏P₀
**חלוקת Moore P₀ לא חושבה** ([M7:L999], סעיף 5). המקבילה שחושבה היא יחס אי-התאימות בין מיקומים:
- **הגדרה** [M26:L1–4] (‏a4_clique.py): "Two positions are incompatible if, reading the same inputs from both …, the outputs differ at some step. Pairwise-incompatible positions need distinct states in ANY machine".
- **[M10:L1]:** ‏"incompatible pairs 421488" מתוך 1,741 מיקומים.
- **[M5:L2]:** ‏"incompatible pairs=925735".
- **פירוש:** זוג שאינו תואם הוא זוג מצבים שאינם שקולים בשום מכונה עקבית.
- **התבניות שנבדקו ל-P₀ עצמה:** `P₀`, ‏`P_0`, ‏`0-equivalen`, ‏`equivalent states`, ‏`מצבים שקולים`. ההתאמה היחידה היא "P0: חלוקה אופטימלית עם uniform_cost", שאינה קשורה.

## 14. k-שקילות, ‏P_k
**האלגוריתם האיטרטיבי של P_k לא הורץ** [M7:L999].

**עומק ההפרדה בין זוגות כן נמדד**, כלומר ה-k שבו שני מצבים נפרדים:
- **[M26b] ‏(a4_verify.py), שורות 13–18:** הלולאה `while True: … if out(s+d)!=out(u+d): depth.append(d)` סופרת כמה צעדי קלט משותף עוברים עד שהפלט נבדל.
- **[M10:L6]:** "clique size 411 pairs 84255 failed 0 | separating depth: max 5 mean 0.16".
- **פירוש:** כל 84,255 הזוגות בקליקה נפרדים תוך 6 צעדים לכל היותר. הם נפרדים כבר בשלב P_6 של עידון, וברובם כבר בצעד הראשון.
- **k* (זיכרון סופי)** [M4:L12–22]: למשל "S11 C only: k*=8, contexts=1699, repeated contexts=0".

## 15. הקצאת מצבים (קידוד)
- **קידוד בינארי עם one-hot** [M4b:L164] (‏04_maps.py): `# GF(2) indicator: bits of X in [1..N] plus one-hot C in [1..K]`. הבדיקה היא האם המעבר אפיני מעל GF(2) על וקטור הקידוד.
- **התוצאות** [M4:L72–83]:
  - "S1: dim_in=79, transitions=169, rank[V|1]=76, rank[V|1|V']=151 -> NO SOLUTION";
  - "S2 … -> SOLVABLE";
  - "S11: dim_in=45, transitions=1741, rank[V|1]=43, rank[V|1|V']=85 -> NO SOLUTION".
- **קידוד SAT מסוג one-hot:** ‏[M1] ‏`exactly1([S(r,t,q) for q in range(k)])`, משתנה אחד לכל מצב. אותו קידוד נמצא בקובצי ה-CNF הבינאריים [M24], למשל "p cnf 51454 578839".

## 16. תקלות סינכרוניות
לא נמצא קובץ פרויקט. התבניות שנבדקו: `glitch`, ‏`hazard`, ‏`race condition`, ‏`metastab`, ‏`synchronous fault`, ‏`תקלות סינכרוניות`, ‏`clock skew`, ‏`setup time`, ‏`hold time`. ההתאמות הן טקסט ספרותי ו-"moral hazard" ‏(MSC).

## 17. השהיות תגובה
- **מימד השהיה k*** [M4:L12–22]:

  | משטר | k* |
  |---|---|
  | S1 | 4 |
  | S3 | 5 |
  | S4 | 3 |
  | S5 | 3 |
  | S6 | 3 |
  | S7 | 3 |
  | S8 | 4, ועם לוח שנה 3 |
  | S9 | 6 |
  | S10 | 5 |
  | S11 | 8 |

  בכולם "repeated contexts=0".
- **ההגדרה במסמכים:** ‏[M25] ‏(02_GAP_UNITS.md:L119) "מימד ההשהיה k* וזיכרון סופי: נוסחו כבדיקה, בלי ערך סופי על המצב המלא. [לא חושב]". הערך על C חושב ב-[M4].
- **אין השהיה בין קלט לפלט:** הפלט C_{n+1} באותו אינדקס כמו הקלט (סעיף 0).

---

## טבלת הקבצים הבינאריים שנפתחו

**סך הכול:** כ-950 בלובים בינאריים ייחודיים, ועוד 177 רשומות של קבצים מקוננים. הכלים: `out/binaries.tsv` ו-`out/binaries_deep.tsv`.

| סוג | בלובים ייחודיים | איך נפתח | מה בפנים (דוגמאות עם ערכים) |
|---|---|---|---|
| ‏`.drat.gz` | 14 | חולץ במלואו (open_binaries.py) | ‏`T4_rerun/k13_v2_full_constr-on_sb-on_cadical153.drat.gz`: ‏873,833 שורות הוכחה, 520,945 מחיקות, 352,888 למות, שורה אחרונה `0` (פסוקית ריקה, ‏UNSAT). ‏`CAL_params/k13_B_heb_day…drat.gz`: ‏6,698,691 שורות. ‏`Kiki2/restore/k13_v2_free_canon.drat.gz`: ‏1,056,946 שורות, אחרונה `0` |
| ‏`.cnf.gz` | 14 | חולץ, כותרת | ‏`p cnf 51454 578839` (k=13 v2), ‏`p cnf 28457 480670` (בלי שבירת סימטריה), ‏`p cnf 96434 805988` ‏(B_heb_day) |
| ‏`.npy` | 2 | ‏numpy, ‏allow_pickle=False | ‏`minslack_D.npy`: ‏(16,273,488,) int32, ערכים 0–3. ‏`slack.npy`: ‏(1749, 128), ערכים 0–908 |
| ‏`.npz` | 3 | ‏zip ואחריו כותרת npy | ‏`05_permutations.npz`: ‏full (999, 1749), ‏block0–3 (999, 437/438). ‏`embeddings_bge_m3.npz`: ‏(1699, 1024) f2 |
| ‏`.pkl` | 1 | ‏pickletools, פירוק בלבד | ‏`m.pkl`: ‏411,575 בתים, ‏pandas DataFrame, ‏70 מחרוזות |
| ‏`.pdf` | 37 | ‏pdftotext וחיפוש תבניות | ‏`ALL_REPORTS.pdf` (פריט 1: גרף 133 צמתים ו-424 קשתות). ‏`batch9…/REPORT.pdf` שורה 117: "האם המעבר מצב → מצב הבא הוא פונקציה … אוטומט דטרמיניסטי (Hopcroft, Motwani, Ullman)" |
| ‏`.png` | 12 | ממדים וחלקי טקסט | ‏`S*_rips.png` ‏572×572, ‏Matplotlib, בלי טקסט נוסף |
| ‏`.xlsx` | 7 | ‏zip ו-XML | ‏`jspreadsheet.xlsx`, ‏`C1.xlsx`, ‏`order_statistics_7.xlsx` |
| ‏`.docx` | 36 | ‏zip ו-XML | נסרקו בחיפוש תבניות |
| ‏`.zip` | 85 | כל הקבצים בפנים, רקורסיבית | ‏`EXPORT_Kiki2_all_files.zip` ‏(153), ‏`MOR_complete_export…zip` ‏(1,077), ‏`angel33_package.zip` (שבו `05_mealy.py`, ‏`07_reset_conflict.py`) |
| ‏`.tar.gz` | 3 | ‏tar, רקורסיבית | ‏`blind_audit.tar.gz` ‏(66), ‏`Beni1_bundle.tar.gz` ‏(111), ‏`formulas14_bundle.tar.gz` ‏(81) |
| ‏`.csv.gz`, ‏`.tsv.gz` | 722 | ‏gunzip | ‏`angel33/limit/out/qa/S*/chunk*.csv.gz` ועוד |
| ‏`.pyc`, ‏`.bin`, ‏`rupcheck` | 12 | מספר קסם וגודל | ‏`common.cpython-313.pyc`, ‏`data_colex.bin` ‏(985 בתים), ‏`rupcheck` (קובץ הרצה) |
| ‏`.sqlite` | 0 | — | לא נמצא בשום רף |

---

## מקורות

| # | מאגר | קומיט | נתיב | בלוב |
|---|---|---|---|---|
| M1 | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/05_mealy.py) | angel33/limit/computations/05_mealy.py | 5b46f708 |
| M2 | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/05_mealy_S11.out) | …/05_mealy_S11.out | 44b48234 |
| M2b | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/05_mealy_S2.out) | …/05_mealy_S2.out | 90268aeb |
| M2c | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/05_mealy_S1.out) | …/05_mealy_S1.out | 7120c7b9 |
| M3 | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/07_reset_conflict.out) | …/07_reset_conflict.out (+ .py f6398318) | 2cd6b28b |
| M4 | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/04_maps.out) | …/04_maps.out | 14047cab |
| M4b | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/04_maps.py) | …/04_maps.py | 2dd63cdf |
| M5 | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/run2/computations/06_hidden_state.out) | angel33/limit/run2/computations/06_hidden_state.out | d7883960 |
| M6 | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/maps3/out/items/B13.json) | angel33/limit/maps3/out/items/B13.json | 15f4039d |
| M7 | Mor99 | [33479fe9](https://github.com/beautiti/Mor99/blob/33479fe9ade53177f6d7ff272fe97531ba0ac9b2/angel33/formal_map/SYSTEM_MAP_FORMAL.md) | angel33/formal_map/SYSTEM_MAP_FORMAL.md | b59a0595 |
| M8 | Mor | [6e02a9d2](https://github.com/beautiti/Mor/blob/6e02a9d2ad0f612035bcbda3e3ef1ac0afb207e9/step1749_rebuild/out_T4_mealy.txt) | step1749_rebuild/out_T4_mealy.txt (+ out_T4_control.txt 2bfb0a2e) | 0574813d |
| M9 | Mor | [95715cf7](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/T4_rerun/checker/out_check_k13.txt) | unified_units/T4_rerun/checker/out_check_k13.txt (+ log_k13_exact.txt 3a494097) | f3ca06d5 |
| M10 | Mor | [efff515c](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a4_clique_out.txt) | robot/automata/out/a4_clique_out.txt | 8ac407ab |
| M11 | Mor | [9a14cdfe](https://github.com/beautiti/Mor/blob/9a14cdfe82294e26fd1e512bc960c89a4865fe0f/geometric_study/4_time_layer_v6.txt) | geometric_study/4_time_layer_v6.txt | f65a8d2f |
| M12 | Mor | [0b19be85](https://github.com/beautiti/Mor/blob/0b19be85fb00f198ef9a675f61c6b48441f3ec8c/branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/04_BRANCH_BY_BRANCH.md) | branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/04_BRANCH_BY_BRANCH.md | 2ccc6d59 |
| M13 | Mor | [61ac2c46](https://github.com/beautiti/Mor/blob/61ac2c468f2a13eb46614c688690e3b86d71bca6/examiner_review/WORK_PROTOCOL_TIME.md) | examiner_review/WORK_PROTOCOL_TIME.md | c1c1f083 |
| M14 | Mor | [0b19be85](https://github.com/beautiti/Mor/blob/0b19be85fb00f198ef9a675f61c6b48441f3ec8c/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/README.md) | branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/README.md | 31d64d47 |
| M15 | Mor | [885c8796](https://github.com/beautiti/Mor/blob/885c87961d99a40680ff5462dc0998a32fb6df03/examiner_recomputation/REPORT_investigation2_review.md) | examiner_recomputation/REPORT_investigation2_review.md | 33a4666a |
| M16 | Mor | [2da89f43](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/exports/pdf/ALL_REPORTS.pdf) | branch_docs/Mor99/Titi/exports/pdf/ALL_REPORTS.pdf (בינארי) | 9bf0cf8c |
| M17 | Mor | [2da89f43](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt) | branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt | 4fb7ef97 |
| M23 | Mor | [dcb35030](https://github.com/beautiti/Mor/blob/dcb35030125fd8b72350162a1c32272f1b511df4/archive/deleted_files/mor/step1749_analysis/minslack_D.npy) | archive/deleted_files/mor/step1749_analysis/minslack_D.npy (בינארי) | 079870b6 |
| M24 | Mor | [dcb35030](https://github.com/beautiti/Mor/blob/dcb35030125fd8b72350162a1c32272f1b511df4/archive/mor/claude__serene-meitner-ufbwlj/unified_units/T4_rerun/k13_v2_full_constr-on_sb-on_cadical153.drat.gz) | archive/mor/claude__serene-meitner-ufbwlj/unified_units/T4_rerun/*.drat.gz, *.cnf.gz (בינארי) | 3fc1d7ac |
| M25 | Mor | [0b19be85](https://github.com/beautiti/Mor/blob/0b19be85fb00f198ef9a675f61c6b48441f3ec8c/branch_docs/Mor/serene-meitner-ufbwlj/unified_units/02_GAP_UNITS.md) | branch_docs/Mor/serene-meitner-ufbwlj/unified_units/02_GAP_UNITS.md | 8d77b82e |
| M26 | Mor | [efff515c](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a4_clique.py) | robot/automata/code/a4_clique.py | dac17767 |
| M26b | Mor | [efff515c](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a4_verify.py) | robot/automata/code/a4_verify.py | ae79dd1b |
| M27 | Mor | [79d8b647](https://github.com/beautiti/Mor/blob/79d8b6470433fee0d620828e21569c8cdca97a05/MOR_complete_export_all_scripts_and_outputs.zip) | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/A_conversation_message_by_message/user_messages/0007.txt | afd260a5 |

התשובה למכפלה המוטה, עם מיפוי 17 הפריטים עליה, נמצאת בקובץ הנפרד `AGENT_SKEW_MEALY.md`.
