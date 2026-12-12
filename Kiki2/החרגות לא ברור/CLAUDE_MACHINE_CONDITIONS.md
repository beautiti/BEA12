# התנאים לקיום המכונה: מתמר Mealy דטרמיניסטי במכפלה מעוותת מעל SFT (Claude)

## 0. הבהרה

**המכונה היא אחת: מתמר Mealy דטרמיניסטי במכפלה מעוותת מעל תת-הזזה מסוג סופי.**
- **תורת הבקרה המפקחת** (Ramadge–Wonham) ו**דינמיקה סימבולית** אינן מכונות. הן מסגרות תאורטיות, כלומר ענפים מתמטיים, שמגדירות חוקים ותכונות שחלים על מכונות.
- **סגירות לרישא ואי-חסימה** הן תכונות של שפה.
- סעיפים 2 ו-3 מראים איך המושגים של שתי המסגרות **מתממשים במכונה הזו**.

**מקורות הראיות:**
- **[ת]** = מאושר מתיעוד קיים בתיקייה שלנו (`Kiki2/החרגות לא ברור/`). לא חיפשתי את זה מחדש, רק אספתי. הקבצים: ‏`CLAUDE_MAIN.md`, ‏`CLAUDE_MEALY17.md`, ‏`AGENT_MEALY17.md`, ‏`AGENT_SKEW_MEALY.md`, ‏`CLAUDE_MACHINE_NAME.md` ו-`AGENT_MACHINE_NAME.md`.
- **[ח]** = חושב מחדש על הנתון הגולמי. הסקריפטים והפלטים נמצאים ב-`Kiki2/laws_review/main/recompute/`.
- **[פ]** = פלט גולמי מהמאגר. לכל ראיה מצוינים נתיב ושורה.
- **[ד]** = נלקח מדוח, ולא אומת מול סקריפט או פלט.

יומן הכיסוי (מה נקרא במלואו, מה חלקית ומה רק נפתח) נמצא בסעיף 5.

---

## 1. המכונה

### 1.1 הבסיס: תת-הזזה מסוג סופי (SFT) ‏X
| ראיה | מקור |
|---|---|
| ‏C: כל 49 הזוגות מופיעים, המינימום הוא 23. ‏λ_max = 7 ו-h_top = ln 7 = 1.9459. הערך העצמי השני של P הוא 0.0602 | [ח] ‏`sft_check.txt` שורה 1 |
| ‏h: ‏hSet = {2,3,4,5,7,9,11,21,33,39}. נצפו 26 מתוך 100 זוגות, ולכן **74 זוגות אסורים**. ‏5→5 = 0 | [ח] ‏`sft_check.txt` שורה 2; ‏[פ] ‏`verify_rerun_Kim2.txt` V026 |
| ‏Bas, כלומר המשטרים של הבסיס: ‏`forbidden 2-words: [] ; forbidden 3-words: 6 of 27`. ‏`det(I - zA) = 1 − 3z`. ‏entropy log2 = 1.584963 → order-2: 1.237141 | [פ] ‏`A7_skew_product_output.txt` שורות 47–52 |
| מילת הבסיס: ‏`k=1: 3 of 3 … k=2: 9 of 9 … k=3: 25 of 27 … k=7: 211 of 2187` ו-`minimal forbidden words (length ≤ 7): 123` | [פ] ‏`identity_log.txt` שורות 183–190 (Mor ‏`branch_docs/Mor/upbeat-brown-osjnq5/system_identity/`, blob ‏084db93c) |
| גרף הבסיס: ‏`edge-shift entropy of the base graph (0/1 adjacency): λ = 2.562017, log λ = 0.940795 nats`. ‏22 תאים ו-44 קשתות, ‏`GLMY dim H0, H1 = [1, 15]` | [פ] ‏`identity_log.txt` שורות 223 ו-227; ‏A7 שורה 54 |

### 1.2 הליבה החישובית: מתמר Mealy דטרמיניסטי ‏M
| ראיה | מקור |
|---|---|
| ‏`Machine M = (Q, I, O, q0, δ, λ), Q = {0..n−1}, q0 = 0, δ: Q×I → Q, λ: Q×I → O (single-valued, total)` | [ת] ‏`kim3/sat.py` שורה 4 |
| ‏`lambda: Q x Sigma -> Gamma` / ‏`lambda = C_n+1 is single-valued on S3` / ‏`(φ, h, month, day) … |Sigma| 1731 … delta IS a function` | [ת] ‏`kim2_code/mealy_test.out` שורות 9 ו-14–17 |
| דטרמיניזם: ‏`directed transition graph on joint states: vertices 1748 ; edges 1747 ; max out-degree 1 ; max in-degree 1 ; simple directed path: True`. כשהמונה השנתי במצב יש 0 פיצולים | [ת] ‏`joint_check.txt` (J2); ‏`r5_checks_out.txt` |
| גודל הזיכרון הסופי: ‏B13 נותן ל-S11 חסם תחתון 7 וחסם עליון 1,748. ‏clique: ‏k ≥ 411. ‏k = 13 יוצא UNSAT עם DRAT ‏VERIFIED (330,518 ו-412,002 lemmas) | [ת] ‏`mealy_test.out` M51S11; ‏`a4_clique_out.txt`; ‏`a2_k13_proof.txt` |

### 1.3 החיבור: המכפלה המעוותת ‏T על X × Q
| ראיה | מקור |
|---|---|
| ‏`skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}` | [פ] A7 שורה 13 |
| ‏`|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22` ו-`|F| = 16273488 ; |X| = |B| x |F| = 1139144160` | [פ] A7 שורות 11–12 |
| המונח אצל הבעלים: ‏"מכפלה מעוותת, skew product"; ‏"בסיס = השעון, סיב = המרחב"; ‏"מכונה סופית עם קלט זמן (Mealy)" | [ת] ‏`examiner_review/WORK_PROTOCOL_TIME.md` שורות 94, ‏156 ו-157 |
| המידע במעברים: זוגות בלוקים עם אותה קידומת קלט ופלט שונה. ב-S11 ‏15 בלי קלט ו-6 עם קלט לוח; ב-S7, ‏S8 ו-S9 ‏3, ‏1 ו-3 בלי קלט, ו-0 עם קלט | [ת] Mor99 ‏`angel33/limit/computations/07_reset_conflict.out` |

### 1.4 איך המאורעות מתקיימים בתוך המכונה

**ברמת הצעד הבודד (מאורע אטומי):** צעד אחד הוא ‏(q, a) → (δ(q,a), λ(q,a)).
| ראיה | מקור |
|---|---|
| האות של צעד: ‏`(2, 2, 1) = (phi_n, phi_n+1, h//7)`. הפלט: ‏C_{n+1} | [ת] ‏`mealy_test.out` M203 |
| כל צעד הוא וקטור ב-A6: ‏`r1: steps 1137 ; distinct delta s 1137 ; sum(delta s) = 0 on 1137`. אותו דבר ב-r2 ‏(447) וב-r3 ‏(164) | [פ] A7 שורות 22–24 |
| ‏Z1: ‏`phi_{n+1} == phi_n + h_n (mod 7)` מתקיים ב-4,557 מתוך 4,557 | [ח] ‏`verify_rerun_Kim2.txt` V014 |
| נומינלי מול מוזז: ‏`nominal / shifted transitions, S11 | (1283, 465)`. בכל המשטרים: ‏(3775, 772) | [ח] V020–V021 |

**ברמת המסלול (מאורע דינמי והיסטורי):**
| ראיה | מקור |
|---|---|
| המסלול ב-S11 הוא שביל פשוט אחד של 1,748 קודקודים (J2) | [ת] |
| בלוקי זיכרון: ‏`S11 memory block sizes (sorted) | [1, 1, 48, 80, 82, 191, 345, 1001]`. מעברי הפער: ‏`[(1000, 39), (1001, 7), (1049, 33), (1394, 21), (1585, 9), (1586, 7), (1668, 11)]` | [ח] V056–V057 |
| אירועי מסלול: ‏`Jan-1 events … 31`, ‏`regime changes 10`, ‏`breaks … 15`, ‏`combined segments 26` | [ח] V050–V054 |
| אירועי 1 בינואר בתקופת המונה השנתי: ‏`id == 100*(yy)+ord: matches of 1610` | [ח] V048 |

**מאורעות גליליים (Cylinder Sets):** הגליל [w] הוא קבוצת כל הרצפים שמתחילים במילה w.
| ראיה | מקור |
|---|---|
| מספר הגלילים הלא-ריקים באורך k של מילת המשטרים: ‏3, ‏9, ‏25, ‏58, ‏97, ‏147 ו-211, מתוך ‏3^k | [פ] ‏`identity_log.txt` שורות 183–189 |
| הגליל של רישא בתוך Δ, כלומר ‏completions(prefix): ‏`example chain row 1 (2, 7, 15, 25, 29, 37): [2324784, 324632, 27405, 1540, 66, 8, 1]`. גודל הגליל של רישא שמסתיימת ב-x_k הוא ‏binom(37−x_k, 6−k) | [פ] Mor ‏`analysis_scripts/expected_logs/math_axioms.txt` שורה 32; ‏SYSTEM_MAP_FORMAL שורות 381 ו-1033 |

### 1.5 סרט קלט אינסופי עם חוקי תחביר, ומעבד פנימי בעל זיכרון סופי
- **סרט הקלט, ‏X (SFT):** אות הקלט היא ‏Σ = (φ_{n+1}, h_n). חוקי התחביר הם המילים האסורות של סעיף 1.1. ציר הזמן הוא ספירת הימים: ‏`t = date.toordinal()`, ו-`(t-1) mod 7 == date.weekday()` ב-4,558 מתוך 4,558 ([ח] V010–V011). ‏φ_n = t mod 7 ב-4,558 מתוך 4,558 (V017).
- **הזזת יחס הזהב (Golden Mean Shift):** השלד הדומיננטי של תבניות השבוע הוא '1000100' ↔ '1010100':
  > `threshold 100 : states 2 ['1000100', '1010100'] ; lambda_max 1.618034 ; h_top (nats) 0.4812`

  ‏det(I−zA) = 1−z−z². מקורות: [ח] ‏`sft_check.txt`; ‏[ת] ‏`W2_weighted.txt` שורה 106.
- **המעבד הפנימי, ‏M:** סעיף 1.2. הזיכרון סופי: ‏7 ≤ k ≤ 1,748 (B13), ‏k ≥ 411 (clique).
- **המכפלה המעוותת, ‏X × Q:** סעיף 1.3. ‏|X| = 70 × 16,273,488.
- **שני עותקים מקבילים של עולם הקלט X:** מה שמצאתי במאגר הוא בקרת ההזזות, כלומר עותק של ציר הזמן מוזז מול אותו סיב:
  > "בקרת ההזזות מבודדת את הזיווג לזמן בלבד, והיא מגיעה לאותה מסקנה. גדלי ה-'trans' קבועים מבנית תחת הזזה"

  — ‏[פ] ‏`corpus/recovered/Mor/_history/5c819b96217d_report.py` שורה 93. פלט הבדיקה: Mor99 ‏`Titi/investigation8_v5_audit/out/14_feedback_caseC.json`, שבו ‏`"FEEDBACK: sum_phi_n L1 dist j_n by phi_n+1": observed 42614, min 16850, max 79344, status inside`.
  ‏`report.py` שורה 90: ‏"כל מכפלה מוטה Θ על ℤ₇ × D היא מערכת אוטונומית במרחב המורחב, ולהפך".
- **פעולת המתמר:** קלט ‏(φ_t, h_{t+1}), פלט ‏C_{t+1}, ‏"One machine (one transition table T and one output table O) shared by all blocks". מקור: [ת] ‏`a2_mealy.py`.
- **ה"עיוות":** מפת הסיב תלויה בנקודת הבסיס, ‏`F_r, r = regime of b_{t+1}` (A7 שורה 13). המשטר נקבע כ-1-block מתאי הבסיס: ‏`R1 = {(0,3),(4,4)} ; R2 = {(phi,2)} ; R3 = all other occupied cells`. מקור: [פ] ‏`identity_log.txt` שורות 97–99.
- **קידום הזמן (σ):** ‏`phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)`. מקורות: [פ] A7; ‏[ח] V014.

### 1.6 המפעל הפיזי, השפה החוקית והממשק
| רכיב | ראיה | מקור |
|---|---|---|
| **המפעל הפיזי כמרחב הזזה מלא** | ‏`|Omega0| = 37^7 = 94,931,877,133; bits = 36.466174`. ‏D = {x ∈ Ω0 : P1 ∧ P2 ∧ P3}, ‏`|D| = 16,273,488` | [פ] Mor ‏`discrete_combinatorial_system/sources/zip_A_scripts_14/scripts_14/expected_logs/math_structure.txt` שורה 37; ‏math_axioms ‏G-SHAPE |
| **השפה החוקית כ-SFT** | סעיף 1.1. במרחב המצבים: ‏`|Omega_S11| (M1-M4, x6 holes {12,14}) | 16211398` | [ח] V084 |
| **מסכת הרשאות (Control Pattern)** | מצבים מותרים: ‏`|D_S11 after M4| 16263286`, ‏`|Omega_S11| 16211398`. מהלכים מותרים מכל רשומה: ‏`local degrees of freedom (unit moves staying in Delta) per row: min 4, max 12`. ימים חסומים: ‏`Z3: records in S6-S11 / records on a festival | (3404, 0)`. מעברים חסומים: ‏74 זוגות ב-h | [ח] V082, ‏V084, ‏V027; ‏[פ] math_axioms ‏AX2-LOCAL |
| **אכיפת חוקי ה-SFT** (הממשק בין המתמר ל-SFT) | ‏`base points with one next step: 14 of 22`; ‏`base points b_t that determine the next regime: 12 of 22`; גניבת משבצת: ‏`1000101 -> {'0000100': 6}`, ‏`0100101 -> {'0000100': 3}` | [פ] A7 שורות 14 ו-33; ‏[ח] ‏`sft_check.txt` |
| **עדכון הזיכרון וקידום הזמן (T)** | איפוס הזיכרון כאשר h ≥ 7: ‏`the 7 gap transitions (h >= 7) carry no constraint (memory is erased there)`. ‏`S11 transitions inside block / crossing | (1741, 7)` | [ת] ‏`a2_mealy.py`; ‏[ח] V058 |
| **העיוות δ(q, x₀)** | ‏D(q,u,q2), ‏L(q,u,o) בקידוד ה-SAT; ‏δ(q,a) = q′ | [ת] ‏`05_mealy.py` שורה 24; ‏`kim3/sat.py` שורות 9–11 |
| **ההזזה σ(x)** | ‏Z1 ב-4,557 מתוך 4,557; מפת הבסיס ב-A7 שורה 13 | [ח] V014; ‏[פ] A7 |
| **מניעת קיפאון (Non-blocking)** | ‏`[PASS] AX3-NESTED | no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion`; ‏`nesting identity`; ‏`rest forced. Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}` | [פ] math_axioms שורות 28–32 |
| **מורכבות הבקרה (אנטרופיה טופולוגית)** | ‏C: ‏ln 7 = 1.9459. ‏Bas: ‏1.584963 → 1.237141 ביט. שבוע: ‏λ = 4.931672, ‏1.5957 נאטס. שלד: ‏0.4812 נאטס. גרף הבסיס: ‏0.940795 נאטס. מכונה עם k = 411: ‏75,561 ביט, מול L_max = 2,000 | [ח] ‏`sft_check.txt`; ‏[פ] A7 ו-identity_log; ‏[ת] ‏`a4_clique_out.txt` |
| **Mealy וה-SFT** | אות הקלט של M היא אות של ה-SFT. הקלט מהלוח מוריד את הסתירות מ-15 ל-6. ‏δ היא פונקציה עם הקלט (φ, h, month, day) | [ת] ‏07; ‏`mealy_test.out` |

---

## 2. תורת הבקרה המפקחת: איך המושגים מתממשים במכונה
| מושג | המימוש במכונה, עם ראיה | מקור |
|---|---|---|
| **המפעל, G** | המכונה עצמה על ‏D = Δ × [7]: ‏`full structure D = Delta x {1..7}: 7 parallel layers, |D| = 16,273,488`. המרחב הגולמי: ‏Ω0 = 37^7 | [פ] math_axioms ‏G-SHAPE; ‏math_structure שורה 37 |
| **אלפבית האירועים, Σ** | אותיות הזמן (φ, h), עם 10 ערכי h. מחלקות הרשומה: ‏`regular/replaced/added, all | (4163, 198, 197)`. מעברים: ‏`nominal / shifted (3775, 772)`. ‏`Jan-1 events 31`, ‏`regime changes 10`, ‏`breaks 15` | [ח] V020, ‏V026, ‏V033 ו-V050–V052 |
| **‏Σ_c (אירועים בני-שליטה)** | אירועים עם יותר מהמשך אחד: ב-8 מתוך 22 נקודות בסיס יש יותר מצעד הבא אחד (A7 שורה 14). מעברים מוזזים: ‏772, ומתוכם ב-S11 ‏465, בחלוקה ‏`regular, added, replaced = (233, 144, 88)` | [פ] A7; ‏[ח] V021 ו-V044 |
| **‏Σ_uc (אירועים בלתי-נשלטים)** | חוק הזמן ‏φ_{n+1} = φ_n + h_n (4,557 מתוך 4,557). אירועי 1 בינואר (31). איפוס כאשר h ≥ 7. ‏`the_rule`: ‏"הכלל קורא רק (t_n,t_{n+1},r) ומייצר 26 בלוקים PASS" | [ח] V014 ו-V050; ‏[פ] Mor ‏`kim2_code/the_rule.out` שורה 4 |
| **אירועים כפויים** | גניבת משבצת 9/9. ‏14 מתוך 22 נקודות בסיס עם צעד הבא יחיד. ‏12 מתוך 22 קובעות את המשטר הבא. ‏"rest forced" בחמש שורות. המילה '121' בלתי אפשרית לפי חוק הבסיס | [ח]; ‏[פ] A7, ‏math_axioms ו-identity_log שורה 245 |
| **המפרט, K** | השפה החוקית: ‏Ω_S11 (M1–M4) עם 16,211,398 מצבים, וחוקי ה-SFT של סעיף 1.1. ‏M1: ‏`k <= x_k <= N_A-6+k, all records 4558`. ‏M3: ‏`1 <= C <= K` ב-4,558. ‏M4: ‏`smallest k with C <= x_k … S11: 4` | [ח] V070, ‏V071, ‏V076 ו-V084 |
| **המפקח, S** | המיפוי מנקודת בסיס לקבוצת ההמשכים המותרים: 14 מתוך 22 יחידים (A7), ‏`base points … determine the next regime: 12 of 22`, ו-0 רשומות בימי חג ב-S6–S11 (3,404 רשומות) | [פ] A7 שורות 14 ו-33; ‏[ח] V027 |
| **דוח חיפוש** | מפקח S כאוטומט נפרד, שמוגדר בקוד ומחשב ‏γ(s) ⊆ Σ_c, לא נמצא בחיפוש לפי האובייקט בסקריפטים ובפלטים של שני המאגרים. הקבצים בשם `SUPERVISOR_LOG.md` (angel33, ‏Titi/angel) הם יומני עבודה, לא אוטומט | סריקה: ‏`obj_hits.txt` (scratchpad) |

## 3. דינמיקה סימבולית: איך המושגים מתממשים במכונה
| מושג | המימוש במכונה, עם ראיה | מקור |
|---|---|---|
| **האלפבית 𝒜** | ‏C ∈ {1..7}; ‏h ∈ hSet (10 ערכים); המשטרים {r1, r2, r3}; תאי הבסיס, 22 תפוסים מתוך 70 | [ח]; ‏[פ] A7 |
| **הזזה מלאה ‏𝒜^ℕ** | ‏C: כל 49 הזוגות מופיעים, ‏det(I−zA) = 1−7z, כלומר full 7-shift. המשטרים: ‏`forbidden 2-words: []`. המרחב הגולמי: ‏Ω0 = 37^7 | [ח]; ‏[ת] W2 שורות 34–35; ‏[פ] A7 שורה 47 |
| **העתקת ההזזה σ** | מפת הבסיס ‏b_t → b_{t+1}. ‏Z1 ב-4,557 מתוך 4,557 | [פ] A7 שורה 13; ‏[ח] V014 |
| **תת-הזזה X** | ‏h עם 74 זוגות אסורים; המשטרים עם 6 שלשות אסורות; מילת הבסיס עם 123 מילים אסורות; תבניות השבוע, ‏48 מעברים פעילים מתוך 169 | [ח]; ‏[פ] |
| **מילים אסורות 𝓕** | ‏`('r1','r2','r1'), ('r1','r2','r3'), ('r1','r3','r1'), ('r2','r1','r2'), ('r3','r2','r1'), ('r3','r2','r3')`; ‏`'121', '313', '1131', '1222', …` (123 מילים). **רק '121' בלתי אפשרית לפי חוק הבסיס. 122 המילים האחרות "realisable by the base law and are absent from this realisation only"** (סעיף 6, צורה ג) | [פ] A7 שורה 49; ‏identity_log שורות 190 ו-245–247 |
| **קודי הזזה (Sliding Block Codes)** | **שתי הגדרות משטר במאגר, והן לא מתלכדות (סעיף 6, צורה א).** לפי identity_log, 1-block מתאי הבסיס למשטרים: ‏`R1 = {(0,3),(4,4)} ; R2 = {(phi,2)} ; R3 = all other occupied cells`. ‏C כקוד של z: ‏`z mod K == C-1, all records 4558`. ‏rank ו-z: ‏`records.csv rank and z agree with recomputation 4558` | [פ] identity_log שורות 97–99; ‏[ח] V104 ו-V106 |
| **אנטרופיה טופולוגית** | ‏ln 7 = 1.9459 (C); ‏1.584963 → 1.237141 ביט (משטרים); ‏0.940795 נאטס (גרף הבסיס); ‏1.5957 נאטס (שבוע); ‏0.4812 נאטס = ln φ (שלד) | [ח]; ‏[פ] |
| **[ד]** | קצב הגידול של ציר הזמן לפי ניתוח התחדשות: ‏1.2207 ליום (0.1995 נאטס/יום) בשלד הנומינלי {3,4}, ו-1.5702 ליום (0.4512 נאטס/יום) ב-hSet המלא | ‏SMF:846. **לא אומת מול סקריפט או פלט** |

---

## 4. תנאי הקיום, בתמצית
1. **X הוא SFT.** יש מילים אסורות סופיות ב-h (74 זוגות), במשטרים (6 שלשות) ובמילת הבסיס (123 מילים). ‏C היא full 7-shift. השלד השבועי הוא golden mean.
2. **M הוא Mealy דטרמיניסטי עם זיכרון סופי.** ‏λ חד-ערכית; ‏δ היא פונקציה עם הקלט; ‏7 ≤ k ≤ 1,748 ו-k ≥ 411.
3. **T היא מכפלה מעוותת.** ‏T(b, q) = (σ(b), δ(q, b)). חוק הבסיס מתקיים ב-1,748 מתוך 1,748 הצעדים, ומפת הסיב היא F_r לפי הבסיס.
4. **אי-חסימה.** ‏AX3-NESTED: ‏"no dead ends", ‏binom(37−x_k, 6−k) ≥ 1.
5. **אכיפה.** יש אירועים כפויים (9/9, ‏14/22, ‏12/22, ‏"rest forced", ‏'121'). מסכת ההרשאות היא Ω_S11, יחד עם הימים החסומים (3,404 רשומות, 0 בחגים).

---

## 5. יומן כיסוי: מה נקרא, ובאיזו מידה

**נקרא במלואו, מתחילתו ועד סופו:**
| קובץ | אורך |
|---|---|
| ‏`Kiki2/laws_review/main/recompute/verify_rerun_Kim2.txt` (הרצה מחדש של סקריפט ה-verify) | 118 שורות |
| ‏`recompute/sft_check.py` ו-`sft_check.txt` | — |
| ‏`Kiki2/laws_review/main/src/evidence_outputs/A7_skew_product_output.txt` | 54 שורות |
| Mor99 ‏`angel33/limit/computations/07_reset_conflict.out` | 30 שורות |
| ‏`Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt` | 7 שורות |
| ‏`.../out/a2_k13_proof.txt` | — |
| ‏`Kiki/out/mealy_decompose.out` | — |
| Mor99 ‏`angel33/limit/computations/05_mealy_S10.out` | — |
| ‏`kim2_code/mealy_test.out` (2560803) | 43 שורות |
| ‏`robot/audit77/copies63_categories.xlsx` ו-`titi14_categories.xlsx` (גיליונות הקטגוריות) | — |

**נקרא חלקית:**
| קובץ | השורות שנקראו |
|---|---|
| ‏`analysis_scripts/expected_logs/math_axioms.txt` | 1–60 מתוך 98 (G-SHAPE, ‏AX1–AX4, ‏L1, ‏L2 חלקי) |
| ‏`identity_log.txt` | 95–100, ‏178–191, ‏218–228 ו-245–247, מתוך 251 |
| ‏`kim3/sat.py` | 1–17 |
| ‏`a5_open_out.txt` | 1–21 |
| ‏`a_inputs_out.txt` | סעיפים 1–4 |
| ‏`5c819b96217d_report.py` | 86–96 |
| ‏`14_feedback_caseC.json` | ההתחלה (1,200 תווים) |
| ‏`kim2_code/the_rule.out` | שורה 4 |
| ‏`discrete_combinatorial_system/.../math_structure.txt` | שורה 37 |
| ‏`06_LAWS.md` | שורות 395, ‏765, ‏788 ו-975 |
| ‏`SMF.md` | שורות 381, ‏401, ‏840–846, ‏859–860, ‏997 ו-1033 |
| ‏`WORK_PROTOCOL_TIME.md` | 94, ‏156 ו-157 |

**נפתח בלבד** (תוכן בינארי או מחרוזות; פירוט ב-`CLAUDE_MEALY17.md`): 3 קבצי ELF של rupcheck, ‏5 קבצי pyc, ‏2 קבצי npy, ‏6 קבצי bin, ‏png ו-docx.

**מאושר מתיעוד קיים בלי חיפוש חוזר [ת]:** ‏`joint_check.txt` (J2), ‏`r5_checks_out.txt`, ‏`W2_weighted.txt` (שורות 10, ‏34–35, ‏50, ‏76, ‏80 ו-106, כפי שתועדו ב-`AGENT_MACHINE_NAME.md`), ‏`05_mealy.py` שורה 24, ‏`a2_mealy.py`, ‏`kim3/sat.py`, ‏`WORK_PROTOCOL_TIME.md`.

**החיפוש החדש בסבב הזה, לפי האובייקט** (ולא רק לפי המונח): מסכות ומצבים מותרים, נומינלי ומוזז, קודי בלוק, גלילים וספירות k-block, מפרט ושפה חוקית, מפקח, אירועים כפויים, שני עותקים או זיווג, והזזה מלאה. החיפוש נעשה על כל קובצי ה-py, ‏txt, ‏out, ‏log, ‏json, ‏tsv ו-csv בשני המאגרים, בכל הענפים ובהיסטוריה. התוצאות נשמרו ב-`obj_hits.txt` (scratchpad).

---

## 6. צורות לא סגורות: ממצאים שקראתי, ולא הצגתי בגרסה הראשונה של המסמך
הממצאים כאן מופיעים בפלטים שקראתי. לא הכנסתי אותם לגרסה הראשונה של המסמך, ובחלק מהמקומות הצגתי את התמונה כאילו היא סגורה.

**א. המשטר אינו פונקציה של נקודת הבסיס.**
> `is the regime a function of the base point (phi, h)? base points carrying more than one regime: 7 of 22 -> {(4, 4): ['r1', 'r2', 'r3'], (0, 3): ['r1', 'r2'], (1, 4): ['r2', 'r3'], (4, 3): ['r2', 'r3'], (0, 2): ['r2', 'r3'], (2, 2): ['r2', 'r3'], (4, 2): ['r2', 'r3']}`
> `-> the regime needs the week context (number of elements in the week, empty neighbour) in addition to (phi, h)`

מקור: [פ] A7 שורות 20–21.
- זה עומד מול identity_log שורה 98, שבה המשטר מוגדר כ-1-block על (φ,h): ‏"a rule on (phi_t,h_t) only".
- במאגר יש שתי הגדרות משטר: לפי הקשר שבועי (A7), ולפי תא בסיס (identity_log). הקוד מ-1 בלוק קיים רק לפי ההגדרה השנייה.

**ב. מפת הסיב אינה פונקציה של הפלט.**
> `(b) delta s is a function of C_t: cells with a single delta s 0 of 7 ; of (C_t, C_{t+1}): 7 of 48 (cells with >= 2 steps: 41, all of them carry several delta s: True)`

מקור: [פ] A7.
> `(r,C_{t-1},C_t,phi_t,h_t): groups of size >= 2: 205, of which single-valued: 0 ; singletons: 116`

מקור: [פ] identity_log שורה 244. בנוסף: ‏`all 1,748 step vectors are distinct` (שורה 241).

**ג. רוב המילים האסורות אינן כפויות על ידי החוק.**
> `minimal forbidden words (≤7) that are IMPOSSIBLE in the full base Z/7 x H under the base law: ['121']`
> `the remaining 122 minimal forbidden words are realisable by the base law and are absent from this realisation only`
> `base-cell pairs (a,b) on occupied cells allowed by the law: 104 ; used: 44 ; allowed but unused: 60 ; used but not allowed: 0`

מקור: [פ] identity_log שורות 245–248. הפלט עצמו קובע את הסטטוס הזה לכל מילה, ואני מעביר אותו כפי שנכתב.

**ד. הדטרמיניזם של δ: אילו אלפביתים סוגרים אותו ואילו לא.**
- ‏`a = (phi_n, phi_n+1, h_n) | conflicts 1 | |Sigma| 38 | REFUTED {'S3': 1}`
- ‏`a = (phi, h, month, day) | conflicts 0 | |Sigma| 1731 | delta IS a function`
- ‏`a = t_n (not finite) | conflicts 0 | |Sigma| 4547`

מקור: [פ] ‏`mealy_test.out`.
- בגרסה הראשונה הבאתי רק את השורה עם 1,731.
- מה שלא ציינתי: בגודל האלפבית הזה יש 1,731 אותיות על פני 1,747 מעברים. גם המסקנה ההפוכה מופיעה בפלט: ‏`Q = (s, H_n): conflicts 0` (M300).

**ה. גם עם קלט לוח השנה, הסתירות לא נסגרות.**
> `input = calendar (day,h)`: ‏`S3 … 3`, ‏`S4 … 1`, ‏`S5 … 1`, ‏`S6 … 1`, ‏`S11: blocks 8; … different output: 6 [(0, 2, 1), (0, 6, 1), (0, 7, 1), (2, 6, 1), (2, 7, 1), (6, 7, 2)]`

מקור: [פ] ‏`07_reset_conflict.out`.
- בגרסה הראשונה כתבתי רק "15→6". נשארות 12 סתירות עם קלט לוח השנה: ‏3 ב-S3, ‏1 ב-S4, ‏1 ב-S5, ‏1 ב-S6 ו-6 ב-S11.
- ב-S1, ‏S2 ו-S10: ‏`exact minimal autonomous machine size = 168 / 2 / 218`.

**ו. החסם על אורך התיאור.**
> `counters -> C_{n+1} : contexts 209, repeated 205, contradictory 201`
> `v2+B_leap: … clique lower bound on k = 258 (verified=True)` / `B_leap |Sigma|= 31 admissible k <= 10`

מקור: [פ] ‏`a5_open_out.txt`.
- גם קלט עברי מוסיף לא מקטין את חסם ה-clique מתחת ל-k = 258.
- לפי L_max = 2000, ה-k המותר הוא לכל היותר 10.
- גם עבור k ≥ 411: אורך התיאור הוא 75,561 ביט, מול L_max = 2,000 (‏`a4_clique_out.txt`).

**ז. מסלולי זהות שאינם תואמים.**
- ‏V037: ‏`comp1 vs canonical differ (33, 22)`.
- ‏TABLE-M2: חורים לפי משטר.

מקור: [ח] ‏`verify_rerun_Kim2.txt`.

**ח. מבנה מעגלי בגרף הבסיס:** ‏`GLMY … base graph (1,15)`. מקור: [פ] A7 שורה 54.

**ט. כיסוי חסר:** שורות 61–98 של `math_axioms.txt` (L2-WINDOWS והלאה) לא נקראו.
