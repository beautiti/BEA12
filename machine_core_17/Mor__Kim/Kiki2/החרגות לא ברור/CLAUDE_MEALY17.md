# מכונת Mealy: 17 הפריטים שהוחרגו — ראיות מהקבצים (Claude)

**שיטה.** חילצתי את כל ה-blobs של שני המאגרים, מכל הענפים, גם בקצה וגם בהיסטוריה: Mor 8,555 ו-Mor99 2,965 (`git rev-list --all --objects`). פרסתי gzip, ‏zip, ‏tar, ‏docx, ‏xlsx ו-PDF ל-8,843 קבצים. על כל זה הרצתי חיפוש לכל פריט, ואז פתחתי את הקבצים עצמם.
**הפעם נפתחו גם הקבצים הבינאריים** (טבלה בסוף): ‏ELF, ‏pyc, ‏npy, ‏bin, ‏xlsx, ‏png ו-pickle.
בכל ראיה מופיעים מאגר, קומיט, נתיב, ‏blob והשורה המצוטטת.

**ההגדרה שנתת:** ‏M = (Q, Σ, Γ, δ, λ, q₀). הפלט משתנה באותו מחזור שבו השתנה הקלט. מכונת Mealy דורשת פחות מצבים ממכונת Moore מקבילה, כי חלק מהמידע מקודד במעברים.
**ההגדרה הזו כתובה במאגר כמעט מילה במילה:**
> `Machine M = (Q, I, O, q0, δ, λ), Q = {0..n−1}, q0 = 0, δ: Q×I → Q, λ: Q×I → O (single-valued, total). Observations: traces (i_1..i_T, o_1..o_T) from q0.`
> — ‏Mor `da02014` ‏`kim3/sat.py` שורה 4 (blob ‏865e3cb3)

> `delta: Q x Sigma -> Q ... lambda: Q x Sigma -> Gamma ... with Q = Omega_r (the recorded state)`
> — ‏Mor `2560803` ‏`kim2_code/mealy_test.out` (blob ‏9b139970) ובקוד שלידו

---

## 1. הגרף
- **J2 — גרף המעברים על המצבים המשותפים:**
  > `directed transition graph on joint states: vertices 1748 ; edges 1747 ; max out-degree 1 ; max in-degree 1 ; simple directed path: True ; b0 = 1 ; b1 = 0`

  — ‏Mor ‏`branch_docs/Mor/simplx/simplx/joint/outputs/joint_check.txt` (מופיע ב-`Kiki2/agent/tree/code/build_tree.py:293`)
- **X1 A2 — הומולוגיית מסלולים של גרף המצב המלא:**
  > `beta0 = 1, beta1 = 0 (dim Omega_2 = 0)`

  — ‏Mor ‏`Kiki2/laws_review/main/src/evidence_outputs/X1_unified.txt:4`
- **SMF:** ‏`C ≤ x₄` (חוק M4 ב-S11) "מסביר מדוע בגרף המעברים של j קיימים 4 קודקודים בלבד (j ∈ {0,1,2,3}) מתוך 7". המקור: ‏`Kiki2/agent/laws_review/src/SMF.md:401`.
- **הקריאה:** כל קודקוד בגרף המעברים הוא מצב, וכל קשת היא אות קלט ופלט. הגרף הוא שביל פשוט אחד, בלי מחזור. לכן ב-S11 אין שני מצבים מלאים זהים.

## 2. הגלאי
- **גלאי טאוטולוגיות (R3.1 / A4).** כל טענה מורצת גם על רצף ביקורת דטרמיניסטי באותו מרחב, ‏`z_c(t) = (7919·t + z₀) mod |D|`. טענה שמתקיימת גם על הביקורת היא תכונה של המרחב.
  — ‏Mor ‏`examiner_recomputation/CHECKLIST.md:345` ו-`REPORT_investigation2_review.md:53`, וגם ב-docx ‏`domain_documentation_K7/interim_report/דוח_הגדרות_פורמליות_ונוסחאות_מלאות.docx` (blob ‏c6142873)
- **גלאי מכונה שתולה (בקרת שיטה).** הקידוד מקבל פלט של מכונה ידועה בת 3 מצבים ומוצא אותה ב-k = 3 ולא ב-k = 2. ב-T4 ‏`--control` התוצאה היא UNSAT ב-k = 2, ‏SAT ב-k = 3, "כפויים 0/348".
  — ‏xlsx בינארי ‏`robot/audit77/copies63_categories.xlsx` (Mor `5127de3`, blob ‏617399ac), קטגוריה K02
- **אותה בקרה בפלט ה-clique:**
  > `CONTROL planted 3-state, start=q0: ... clique lower bound on k = 3 (verified=True)`

  — ‏`Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt:4` (Mor `5e49652`)
- **plant A / plant B:**
  > `Data-generation side of plant A (not the detector)`

  — ‏Mor99 ‏`.../step1749_rebuild/P_plantA_ranks.py:2`. יש שם גלאי נפרד מצד הייצור, ו-plant_B אטום ("sealed").

## 3. טבלת המעברים
- **טבלת מעברים אחת וטבלת פלט אחת לכל הבלוקים:**
  > `One machine (one transition table T and one output table O) shared by all blocks ... the 7 gap transitions (h >= 7) carry no constraint (memory is erased there)`

  — ‏`a2_mealy.py` (Mor `5e49652`, ‏`Kiki2/restore/Titi_efff515/robot/automata/code/a2_mealy.py`)
- **טבלאות מדויקות של מצבים ומעברים:** ‏`time_layer_v2` (‏ccb6433, ‏B = 10,000), וטבלאות מעברים לפי יום בשבוע (b99f1f7).
  — ‏Mor99 ‏`Titi/angel/inventory/Mor__claude__simplex-merge-identity-iilny6__COMMITS.txt:28` ו-`...stoic-cannon...COMMITS.txt:20`
- **טבלת המעברים לכל n:** ‏`h_{n+1}, φ_n, φ_{n+1}, v_n, L1, L2²`.
  — ‏`verify_claims_output.txt:78` (מצוטט ב-`interim_report/01_DS.md:1375`)

## 4. טרנספורמציה Moore ↔ Mealy: האם המידע במעברים חוסך מצבים?
**כאן יש ראיה ישירה לטענה שלך.** הספירה היא של זוגות בלוקים עם אותה קידומת קלט ופלט שונה, במעבר מ-Moore אוטונומי (בלי קלט) ל-Mealy עם קלט לוח:

| משטר | Mealy, קלט = לוח (day,h) | Moore אוטונומי (בלי קלט) |
|---|---|---|
| S7 | **0** | 3 |
| S8 | **0** | 1 |
| S9 | **0** | 3 |
| S11 | **6** | 15 |
| S3–S6 | 3, 1, 1, 1 | 3, 1, 1, 1 |

— ‏Mor99 `4470898` ‏`angel33/limit/computations/07_reset_conflict.out` שורות 1–25 (blob ‏2cd6b28b)

- **הקריאה:** הוספת הקלט ל-λ ול-δ (כלומר מעבר מ-Moore ל-Mealy):
  - מעלימה את הסתירה לגמרי ב-S7, ‏S8 ו-S9;
  - מורידה את S11 מ-15 זוגות ל-6.

  זה בדיוק "המידע מקודד גם במעברים".
- **חסמים מספריים:**
  - Moore אוטונומי צריך לפחות 1,749 מצבים ב-S11 (ובכל הקובץ לפחות 4,558);
  - ב-Mealy החסם הוא ‏`|Q|·|Σ| ≥ 1,749`;
  - B13 עם ‏Σ = (φ_{n+1}, h_n) נותן ל-S11 חסם תחתון של **7** וחסם עליון של 1,748.

  — ‏`FINAL_FINDINGS.md` שורות 147, ‏231, ‏275 (Mor `7495165`), ו-`kim2_code/mealy_test.out` שורות M51S11 ו-M531
- **המכונה האוטונומית המינימלית המדויקת:** ‏S1 = 168, ‏S2 = 2, ‏S10 = 218.
  — ‏`07_reset_conflict.out` שורות 27–29

## 5. אופטימיזציה (מזעור)
- **סריקת k ב-SAT עם תעודות.** ‏k ≤ 12 יוצא UNSAT. ב-k = 13 יש תעודות DRAT:
  > `v0 ... K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=16 clauses=565228 -> UNSAT ... lemmas checked (RUP): 330518 VERIFIED`

  ‏v2 עם 412,002 lemmas קיבל גם הוא VERIFIED.
  — ‏`a2_k13_proof.txt` (Mor `5e49652`)
- **S10 ב-Mealy:** ‏k = 1..12 כולם UNSAT. ב-k = 12 היו 4,560 משתנים ו-58,037 פסוקיות, בזמן 45.2 שניות.
  — ‏Mor99 ‏`angel33/limit/computations/05_mealy_S10.out`
- **חסם clique:** ‏`clique lower bound on k = 411 (verified=True)`. מכונה עם k = 411 צריכה 75,561 ביט, מול L_max = 2,000.
  — ‏`a4_clique_out.txt:1,7`
- **עידון הקלט בפרמטר עברי אחד:** החסם יורד ל-258, ‏211, ‏190, ‏145, ‏48, ‏45 ו-31.
  — ‏`a5_open_out.txt` (sh-3)
- **סיכום לכל משטר:**
  > `UNSAT lines: 164 = k-independent reset conflict 100 + counting bound 23 + informative 41`

  — ‏Mor `758ccb6` ‏`Kiki/out/mealy_decompose.out`
- **מה הקובץ עצמו כותב** (ראיה כתובה, לא היסק שלי): "**אלגוריתם מזעור DFA של Hopcroft או של Moore לא הורץ** באף ענף". המזעור נעשה תמיד ב-SAT או בחסמים.
  — ‏`Kiki2/agent/laws_review/src/SMF.md:997` (§19.9)

## 6. תלות הפלט: λ: Q×Σ → Γ באותו מחזור
- **λ חד-ערכית על S3:**
  > `--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c` / `lambda = C_n+1 is single-valued on S3 | got 1` / `lambda = Delta x ... single-valued` / `lambda = Delta C ... single-valued`

  — ‏`kim2_code/mealy_test.out` שורות 14–17
- **הקלט והפלט באותו צעד:** הקלט בצעד t הוא ‏`(phi_t, h_{t+1})` והפלט הוא ‏`C_{t+1}`. כלומר הפלט של הצעד נקבע ממצב הצעד ומאות הקלט של אותו צעד. זו הגדרת Mealy שנתת.
  — ‏`a2_mealy.py` (v0), ו-`e0428d4b8ed4`: ‏`a_t = (phi_t, Delta_(t+1)), output o_t = C_(t+1)`
- **δ כפונקציה, לפי אלפבית הקלט:**

  | אלפבית Σ | ‏\|Σ\| | תוצאה |
  |---|---|---|
  | בלי קלט | 1 | ‏REFUTED, ‏S3:1 |
  | ‏h_n | 15 | ‏REFUTED |
  | ‏φ_{n+1} | 7 | ‏REFUTED |
  | ‏(φ_n, φ_{n+1}) | 28 | ‏REFUTED |
  | ‏c | 38 | ‏REFUTED |
  | ‏(φ, h, month, day) | 1,731 | **delta IS a function** |
  | ‏t_n | 4,547 | **delta IS a function** |

  — ‏`mealy_test.out` שורות M1

## 7. מעגל לוגי (חומרה)
- **הקידוד הבוליאני של המכונה הוא מעגל CNF:**
  - משתני one-hot ‏`X(t,q)`, ‏`T(q,b,p)` ו-`O(q,b,c)`;
  - בדיוק-אחד לכל (t), לכל (q,a) ולכל פלט.

  — ‏`a2_mealy.py:3`, ו-`kim3/sat.py` ("Exactly-one ... at-least-one clause + pairwise at-most-one")
- **בודק RUP בחומרה (קוד מכונה):** שלושה קבצי ELF בינאריים. מחרוזות שפתחתי מתוכם:
  - `FAIL: lemma %ld not RUP`
  - `VERIFIED: the empty clause is derived -> UNSATISFIABLE`
  - `NOT VERIFIED: proof ended without deriving the empty clause`
  - `GCC: (Ubuntu 13.3.0...) rupcheck.c`

  (טבלת הבינאריים, שורות 1–3)

## 8. המצבים (Q)
- **Q = Ω_r**, המצב הרשום. אין משטר מעורב.
  — ‏`mealy_test.out` שורה 2
- **הגדלת Q ל-(s, H_n):** אין סתירות (`conflicts 0`), אבל זה עולה 520 מצבים שונים ל-521 רשומות ב-S3. במילים של הקובץ: "memorization, not a finite-state machine".
  — ‏M300 ו-M301
- **מצבים שונים ב-S11:** ‏`distinct states (x,C,w): 1749; distinct x: 1749; distinct (x,C): 1749`.
  — ‏`Kiki2/agent/tree/TREE.md:476`
- **ב-S3:** ‏`i=517,518 same state | True; same input letter c | True; different successor` (M200–M202).
  לפי חוק המונה A1b, ‏S3 נמצא בתקופת המונה השנתי, ‏id = 100·yy + ord, והמעבר 8152→8201 הוא איפוס של 1 בינואר. כשהמונה בתוך המצב, אין זוג כזה.

## 9. שקילות של שפות ותרגומים
- **B10, קוציאנט Myhill–Nerode:**
  > `What the corpus proves is B10: the Myhill-Nerode quotient on the observed data is the identity, i.e. no state merging`

  — ‏`mealy_test.out` שורה M531 (Mor `2560803`)
- **אי-שקילות תרגומים בין בלוקים:** ‏"same input prefix but different output". אלה זוגות בלוקים שהתרגום שלהם שונה על אותה מילת קלט. ב-S11 עם קלט לוח יש 6 זוגות: ‏(0,2), ‏(0,6), ‏(0,7), ‏(2,6), ‏(2,7), ‏(6,7).
  — ‏`07_reset_conflict.out` שורה 12
- **שקילות ייצוגים (צמידות):** ‏x, ‏G, ‏S, ‏λ_k = x_k − k, ‏rank ו-z = 7·rank + (ABC − 1) הם ייצוגים שקולים של אותו מצב.
  — ‏`FINAL_FINDINGS.md:178,180` (AG-03, ‏R2-23)

## 10. q₀
- **איפוס ל-q₀ בכל בלוק נשלל לכל k.** אלה 100 שורות UNSAT שאינן תלויות ב-k:
  > `שני בלוקים מתחילים ב-q₀ עם אותה קידומת קלט ופלט שונה. במקרה כזה כל k הוא UNSAT`

  — ‏Mor ‏`Kiki/ANSWERS.md:102`; ‏`mealy_decompose.out`; ‏N17 ב-`06_LAWS.md:765`
- **השוואת שני אופני האיפוס ב-k = 13:** החלופה היא התחלה חופשית, ‏`reset=free`. בקידוד הזה k = 13 יוצא UNSAT עם תעודת DRAT מאומתת (פריט 5).
  ב-07, עם קלט לוח, יש ב-S11 שישה זוגות סותרים לאיפוס ל-q₀.
- **הצעד הראשון אחרי כל איפוס, עדות ישירה ללא פותר:** קטגוריה K15 ב-`robot/audit77/titi14_categories.xlsx` (blob ‏914054b8). בלוקי AP1: ‏`[0, 1001, 1002, 1050, 1395, 1586, 1587, 1669]`, עם ‏`h: [39, 7, 33, 21, 9, 7, 11]`.
  — ‏`a_inputs_out.txt` סעיף 4

## 11. מחרוזת קלט w באורך n ומחרוזת הפלט λ̂(q₀, w)
- **ההגדרה בקוד:** ‏`traces (i_1..i_T, o_1..o_T) from q0`, עם המשתנים ‏`s[t,0,0]` ו-`s[t,j,q] ∧ d[q,a_j,q'] → s[t,j+1,q']`, ‏`s[t,j,q] → w[q,a_j,o_j]`. זו בדיוק ההרחבה λ̂.
  מדיניות האימות שם: ‏`SAT → the model is decoded into (δ, λ) and REPLAYED on every trace`.
  — ‏`kim3/sat.py` שורות 4–17
- **אורכים בפועל:**
  - S11: ‏|w| = 1,748 צעדים, ו-1,741 צעדים בתוך בלוקים (‏`steps=1741`);
  - S10: ‏220;
  - S1: ‏169 פלטים.
- **λ̂ של הקואורדינטה Abc אינה מחזורית בסוף:** ‏`μ+λ = 1,746 > 7` (AU-06), וגם בפריט DV-01.
  — ‏`FINAL_FINDINGS.md:48,196`

## 12. התווית a / b על הקשת
- **האות ב-S3:** ‏`the letter | (2, 2, 1) = (phi_n, phi_n+1, h//7), h = 7 for both steps`. ‏a = (2,2,1) ‏/ b = C_{n+1}, ושני הצעדים 517 ו-518 נושאים אותה תווית a.
  — ‏`mealy_test.out` M203
- **בקוד:** ‏`w[q,a,y] λ(q,a) = y` ו-`d[q,a,q'] δ(q,a) = q'`. כל קשת q →(a/y)→ q′.
  — ‏`kim3/sat.py:9-11`
- **האלפבית בפועל:** ב-S11 ‏`symbols=16` (v0) ו-`17` (v2). בתוך הקליקה, האות הראשונה היא ‏`('Sat','3')` בכל 411 המיקומים. הפלטים מתפלגים כך: ‏`{'2':67,'1':55,'4':58,'7':53,'5':62,'3':59,'6':57}`.
  — ‏`a4_clique_out.txt:7`

## 13. שקילות, P₀
- **P₀ היא החלוקה הראשונה לפי הפלט.** ב-B13 החסם התחתון הוא ‏`max_sigma #outputs`, כלומר מספר המחלקות של P₀ על אות אחת:

  | משטר | חסם תחתון | חסם עליון |
  |---|---|---|
  | S1 | 38 | 169 |
  | S2 | 2 | 2 |
  | S3 | 39 | 520 |
  | S4 | 40 | 229 |
  | S5 | 42 | 229 |
  | S6 | 41 | 146 |
  | S7 | 49 | 353 |
  | S8 | 45 | 383 |
  | S9 | 10 | 548 |
  | S10 | 8 | 220 |
  | S11 | **7** | 1,748 |

  — ‏`mealy_test.out` M51S1–M51S11, ו-M521: ‏`reproduced 11/11 exactly, with Sigma = (phi_n+1, h_n) alone`
- **ההגדרה בקורפוס:** ‏`Mealy: |Q|·|Σ| ≥ 1,749` (R2-13).

## 14. ‏k-שקילות, P_k
- **עומק ההפרדה:** ‏`clique size 411 pairs 84255 failed 0 | separating depth: max 5 mean 0.16`.
  כל זוג מיקומים בקליקה מופרד ע"י מילת קלט באורך 5 לכל היותר. לכן החלוקה P_k מתייצבת עד k = 5: ‏P₅ = P₆ על המיקומים הנצפים.
  — ‏`a4_clique_out.txt:6` (Mor `5e49652`, blob ‏8ac407ab)
- **עידון צבעים, שהוא P_k של הגרף:**
  - ‏`Aut(P₁₂₈) = {id}` (207 מחלקות);
  - Δ: ‏186 מחלקות; D: ‏192.

  — ‏`06_LAWS.md:788`; ‏R1-blind ‏`report_marked.md:400–404`
- **זיכרון מינימלי לכל היטל**, כלומר k* שבו וקטור ההשהיה קובע את הצעד: ‏g1..g7 = 6, 7, 7, 7, 7, 8, 7 (DV-01).
  — ‏`FINAL_FINDINGS.md:196`
- **P_k בקורפוס כסכום חלקי:** ‏`P_k(s) = s₀+…+s_{k−1}`, ‏`x_k = k + P_k(s)`. זה סדר המכפלה, ו-meet/join נלקחים כ-min/max של P_k.
  — ‏Mor ‏`corpus/recovered/Mor/_history/34b3f17ff50d_PROTOCOL_PER_QUESTION.md:34-36`

## 15. הקצאת מצבים (state assignment), כולל הקבצים הבינאריים
- **הקצאה one-hot:** ‏`one-hot X(t,q), T(q,b,p), O(q,b,c); ... SB = first appearance`. שבירת הסימטריה היא לפי הופעה ראשונה, וזו הקצאה קנונית של מספרי המצבים.
  — ‏`a2_mealy.py:3`; ‏`e0428d4b8ed4`: ‏`States q in 0..k-1, start q = 0. SAT encoding (one-hot)`
- **הקצאת קוד למצב הרשום:**
  - ‏colex ‏`rank 0..2,324,783`;
  - ‏`z = 7·rank + (ABC−1)`, בטווח 0..16,273,487.

  ‏CRV-03 מראה שהקצאה שונה (lex) נותנת מספרים אחרים לגמרי: ‏`[4,568,814, 2,078,463, 248,101]` מול ‏`[4,777,071, 3,722,637, 5,790,330]`.
  — ‏`FINAL_FINDINGS.md:180,186`
- **ראיות מהבינאריים:**
  - **`minslack_D.npy`** (Mor ‏dcb3503, ‏archive/deleted_files, ‏65 MB): ‏int32 באורך **16,273,488**, כלומר ערך לכל מצב ב-D. הטווח 0..3, וההתפלגות: 0: 8,679,084; ‏1: 6,802,767; ‏2: 766,885; ‏3: 24,752.
  - **`slack.npy`** (Mor ‏51edfdf, ‏`corpus/recovered/Mor/_history/39d83fd20851_slack.npy`): ‏int64 בצורה (1749, 128), כלומר רשומה × פאה של P₁₂₈. **77 פאות** הדוקות לפחות פעם אחת, וזה תואם בדיוק את "77 מתוך 128 פאות" ב-`06_LAWS.md:788`. ‏929 רשומות נמצאות על פאה אחת לפחות. מספר הפאות הדוקות לרשומה: לכל היותר 16, בממוצע 0.96.
  - **`codec_out/*.bin`** (‏stoic-cannon): קידוד בינארי של 328 השורות. ‏`data_colex.bin` ו-`data_lex.bin` הם 985 בתים כל אחד, ו-`canonical.bin` הוא 2,296 בתים. ‏`verify_codec.py` מפענח אותם חזרה ומשווה.

## 16. תקלות סינכרוניות
- **אי-סנכרון בין שני סיווגים של אותן רשומות:**
  > `unified vs canonical differ: 22`

  ‏21 מתוך 22 הרשומות נופלות ביום חמישי, ואחת ביום שישי (2012-07-27). דוגמאות: ‏`('2012-08-02','Thu','added','replaced')`, ‏`('2026-04-23','Thu','added','replaced')`. ספירת המחלקות: ‏canonical ‏`replaced 82 / added 150`, מול ‏unified ‏`88 / 144`.
  — ‏`Kiki2/restore/Titi_efff515/robot/automata/out/a_inputs_out.txt` סעיף 2
  **ההשפעה על המכונה:** החסם יורד מ-k ≥ 411 (comp1) ל-k ≥ 408 (canonical cls). זה שינוי של 3 מצבים בגלל התקלה הזו (`a4_clique_out.txt:2-3`).
- **תקלת מסכה (mask bug) בפלטים שהוחלפו:**
  - ‏`out_T1b_lp_SUPERSEDED_mask_bug.txt`, ‏`out_T3_control_SUPERSEDED_mask_bug.txt`, ‏`out_T3_rules_SUPERSEDED_mask_bug.txt`;
  - ‏`T3_checkpoint_SUPERSEDED_mask_bug.jsonl` (בינארי ndjson, ‏864,748 בתים).

  — ‏Mor ‏blob ‏fe0c9cbd שורות 81–83
- **ריצות שנקטעו:** ‏"limit runs interrupted by machine restart" (titi2 0009), ו-"Control run lag 400 interrupted" (0056). הקובץ ‏`f5_control_lag400_out.txt` ריק (0 בתים, ‏inode/x-empty).
  — ‏`Kiki2/agent/laws_review/LAWS_REVIEW.md:233`
- **פגם בנתון הגולמי:** ‏id 8316 (S4, ‏1983-04-19) אינו עולה ממש, ו-P2 מופר שם. ‏CSV flags מחמיצים אותו.
  — ‏`FINAL_FINDINGS.md:255`
- **מעבר הפער (h ≥ 7) נשאר לא מאולץ:** ‏`gap steps unconstrained`. בנקודה הזו הזיכרון מתאפס, כלומר זה סנכרון מחדש של המכונה (AP1).
  — ‏`a2_mealy.py`

## 17. השהיות תגובה
- **h, ההשהיה בין רשומות, היא חלק מאות הקלט:** ‏Σ = (φ_{n+1}, h_n). כאשר ‏h ≥ 7 הזיכרון נמחק (AP1).
  ההשהיות בתחילת הבלוקים ב-S11: ‏39, ‏7, ‏33, ‏21, ‏9, ‏7 ו-11 ימים.
  — ‏`a_inputs_out.txt` סעיף 4
- **תגובה בהשהיה של צעד אחד:** ‏`cos(lag 1) = −0.459`. בכל lag גדול יותר ‏|cos| < 0.02. לפי Δt: ‏dt ≤ 4 נותן −0.36 עד −0.48, ו-dt ≥ 6 נותן בערך 0.
  — ‏Mor99 ‏`Titi/investigation8_v4/LOG.md:78` ו-`SUMMARY.md:121`
- **השהיה כמבנה במודל:** ‏V3 – "הכלל בהשהיה 3 בכל צעד חמישי: ‏x_t = sort(σ(x_{t−3}))"; ‏I2 – "האם וקטור ההשהיה קובע את π(s_{n+1}) באופן חד-ערכי ... k* המינימלי ללא סתירות".
  — ‏docx ‏`דוח_ביניים_ממופה_לפי_מסננים.docx` (blob ‏9f155377)
- **השהיות במזעור:**
  - עומק הפרדה מרבי 5 (פריט 14);
  - זיכרון מינימלי של 6 עד 8 צעדים לכל היטל (DV-01);
  - ההקפאות ‏ΔC = 0 הן 232 מעברים: ‏184 מתוך 1,283 נומינליים ו-48 מתוך 465 מוזזים.
  — ‏`FINAL_SYNTHESIS.md:85`

---

## טבלת הקבצים הבינאריים שנפתחו (69 נתיבים ייחודיים)

| # | סוג | blob | נתיב (דוגמה) | מה יש בפנים |
|---|---|---|---|---|
| 1 | ELF ‏x86-64 | 8e41be35 | Mor99 ‏`Titi/angel/Tomi1/computations/c8_rupcheck` | בודק RUP. מחרוזות: `FAIL: lemma %ld not RUP`, `VERIFIED: lemma falsified at top level -> UNSATISFIABLE` |
| 2 | ELF | 853a404c | Mor99 ‏`angel/Tomi1/computations/c8_rupcheck` | גרסה שנייה, שונה בבית 25. ‏`VERIFIED: unit lemmas give top-level conflict` |
| 3 | ELF | 0676069b | Mor ‏`branch_docs/Mor/serene-meitner-ufbwlj/unified_units/T4_rerun/checker/rupcheck` | ‏`rupcheck.c`, ‏GCC 13.3.0. ‏`NOT VERIFIED: proof ended without deriving the empty clause` |
| 4 | pyc | 49dc8076 | ‏`angel33/limit/run2/computations/__pycache__` (common.py) | פונקציות: `nominal_slots, transitions, is_nominal, is_break, blocks, week_key, classify, conflicts` — מקור ‏`stage2_colex_formal.csv` |
| 5 | pyc | 1b010107 | ‏`investigation8_v6/code/common.cpython-313.pyc` | ‏`affdim, irank, separate, in_hull, cone_proper` |
| 6 | pyc | 6cbe3a4b | ‏`investigation8_v5_audit/rerun/code/08_hulls_barycenter` | "For every phi: E_phi, conv(E_phi) relative to P_128 ... P-facets touched, barycenter" |
| 7 | pyc | 21cf0f1f | ‏`final_decisions/calibration/circular_shift` | ‏`open_halfspace, sep, excl_count` |
| 8 | pyc | 3bc915a1 | ‏`master_synthesis/code/mark` | ‏`mark` |
| 9 | npy | 079870b6 | Mor ‏`archive/deleted_files/mor/step1749_analysis/minslack_D.npy` | ‏int32 ‏(16,273,488), ערכים 0..3 (פריט 15) |
| 10 | npy | 39d83fd2 | Mor ‏`corpus/recovered/Mor/_history/39d83fd20851_slack.npy` | ‏int64 ‏(1749,128), ‏77 פאות הדוקות, ‏929 רשומות על פאה |
| 11–16 | bin | cbb6714b, e3cbbabc, 96c5bec9, 780a95a8, acb78e66, 2b765a5e | ‏`mapping/recompute/codec_out/{file_order,sorted}/{canonical,data_colex,data_lex}.bin` | קידוד 328 השורות: 2,296 / 985 / 985 בתים |
| 17 | pstats (marshal) | 26ebb9b1 | ‏`C_scratchpad_files/prof...` | פרופיל ריצה (`<method 'find' of 'bytearray'>`) |
| 18 | pickle | abd78586 | ‏`system_identity_package/package/work/m.p...` | ‏pandas DataFrame. נקרא בכותרת בלבד, לא הוטען, כי טעינת pickle מריצה קוד |
| 19 | bin | 56a6051c | ‏`complete_export/A_conversation.../she...` | בית אחד: `1` |
| 20–25 | xlsx | 0473ca75, df69f2d4, 02baf0c0, 029e8605, 617399ac, 914054b8 | ‏`order_statistics_7`, ‏`C1`, ‏`interim_report`, ‏`constraints_D_G`, ‏`copies63_categories`, ‏`titi14_categories` | ‏copies63: ‏40 קובצי אוטומטים בקטגוריות K01–K13 (Mealy T4/Z3, ‏k = 13 DRAT, ‏rupcheck, לוח עברי, מתמר τ_n). ‏titi14: ‏K02, ‏K05, ‏K14 (Mealy עם איפוס בבלוקים), ‏K15 (הצעד הראשון אחרי איפוס). ‏C1: ‏174 בדיקות Excel מול Python |
| 26–37 | png | 79d0e764 ועוד 10, ‏0bab474c | ‏`topology/diagrams/S*_rips.png`, ‏`investigation6/results/S11_recurrence_plot.png` | דיאגרמות Rips לכל משטר, ותרשים חזרות של S11 |
| 38–44 | ndjson | 0bceed80, efade404, bb6f285e, be35c12c, 843a83d1, 2877c6f1 | תמלילי סוכנים 1–3, ‏`T3_checkpoint(_SUPERSEDED_mask_bug).jsonl`, ‏`C1_validate_checkpoint.jsonl` | ‏checkpoint של T3. הגרסה המוחלפת היא תקלת mask (פריט 16) |
| 45–46 | pbm (תוכן טקסט) | c19c4538, 4d0a5fd4 | ‏`expected_logs/constraints.txt`, ‏`raw/dump1.txt` | טקסט שזוהה בטעות כתמונה |
| 47 | ריק | e69de29b | ‏`f5_control_lag400_out.txt`, ‏`S11_stage3_output.txt` | ‏0 בתים |
| — | docx (49) | למשל 300a1001, 5a5b24bb, c6142873, 9f155377 | ‏`REPORT_2026.docx`, ‏`FINAL_REPORT.docx`, דוחות ‏K7 | נפרסו כולם. הקטעים על Mealy, ‏Moore, ‏q₀, השהיה וגלאי מצוטטים בפריטים 2, 4 ו-17 |

## מה חדש כאן לעומת התשובות הקודמות שלי
1. **ראיה ישירה ל"Mealy חוסך מצבים":** קלט הלוח מוריד את הסתירות מ-15 ל-6 ב-S11, ומ-3/1/3 ל-0 ב-S7, ‏S8 ו-S9 (07, שורות 1–25).
2. **P₀:** החסם התחתון של B13 שווה בדיוק למספר מחלקות הפלט, ‏7 ב-S11.
3. **P_k:** עומק ההפרדה המרבי הוא 5, על 84,255 זוגות.
4. **תקלת סנכרון:** ‏22 רשומות, ‏21 מהן ביום חמישי, מסווגות שונה בשני הסיווגים. התקלה מזיזה את החסם מ-411 ל-408.
5. **בינאריים:**
   - `slack.npy` מאשר את 77 הפאות ישירות מהמערך;
   - `minslack_D.npy` נותן ערך לכל 16,273,488 המצבים;
   - שלושה בודקי RUP נפתחו.
6. **הגדרת המכונה כשישייה כתובה ב-`kim3/sat.py`.** הצירוף "שישייה סדורה" ב-SYSTEM_MAP_FORMAL מתייחס לרשומה ‏ρ_n, לא למכונה.
