# Kiki: קריאה מעמיקה של הסקריפטים והפלטים מחיפוש R112

**על מה זה עונה:**
- פונקציית הבחירה והמשקלים (P5);
- מבנה וקטור המשקלים;
- איזומטריה וכיווץ;
- זוגות התאים (j_n, j_{n+1}) ו-I_j (P10);
- פונקציית המעבר.

**המכונה שאליה משווים:** מתמר Mealy דטרמיניסטי במכפלה מעוותת מעל תת-הזזה מסוג סופי, עם בקרה מפקחת ודינמיקה סימבולית. נקודת הייחוס היא Kiki: `ANSWERS.md` ו-`JOURNAL.md`, רשומות R000–R118.

**כללי הקריאה:**
- כל קובץ נקרא מתוך ה-blob שלו ב-git (`git cat-file -p`), מהשורה הראשונה עד האחרונה. כשקטע של טבלה נבדק בדיקה מכנית ולא שורה אחרי שורה, זה מצוין ליד הקובץ.
- "בדיקת ריצה" פירושה: כל פקודת הדפסה בקוד מופיעה בפלט; הפלט לא קטוע; וכשהסקריפט מדפיס sha256 של הקלט, ה-hash הושווה ל-blob במאגר.
- המספרים מצוטטים מן הפלטים כלשונם. **אין פרשנות.** כשאני מוסיף היסק משלי, הוא מסומן [היסק].

**מקרא הסיווג. ארבעת הסוגים לא מתערבבים:**

| סוג | פירוש |
|---|---|
| **ראיה** | מדידה ישירה שהפלט מדווח עליה כתקפה על כל האוכלוסייה שנבדקה |
| **ראיה תומכת** | אותו גודל שוחזר בסקריפט אחר, עצמאי, עם אותה תוצאה |
| **ראיה שלילית** | כישלון שנמדד: הפלט מדווח שהצורה שנבדקה אינה מתקיימת |
| **העדר ראיה** | אין בפלט מדידה שמכריעה. למשל, אין הקשרים חוזרים, או שהביקורת נכשלה והתוצאה לא דווחה |

**מצב העבודה:**
- נושאים 2 ו-4: הושלמו (סבב R115), בסעיפים 1–5.
- נושא 3: הושלם (סבב R117), בסעיף 6.
- נושאים 5 ו-1: בהמשך, ייכתבו כאן תחת אותו מבנה.

---

## 1. הקבצים שנקראו

### נושא 2: מבנה וקטור המשקלים

| קובץ (נתיב ב-Kim) | blob | שורות | בדיקת ריצה |
|---|---|---|---|
| `corpus/recovered/…/simplx/decisions/decisions_package/d07_weight_vector_name.py` | 47fd47f | 16 | ה-sha256 שלו תואם ל-`MANIFEST.sha256` של `simplx/decisions` |
| `…/decisions_package/dlib.py` (הטוען) | — | 123 | ה-sha256 תואם |
| `branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/outputs/d07_weight_vector_name.txt` | ad7fab8 | 7 | **ה-sha256 תואם ל-MANIFEST:** הפלט הוא הפלט של הקוד הזה בדיוק. 7 שורות ל-6 קריאות `print`, כולל שורה ריקה |

**הערה:** ב-MANIFEST תואמים כל 10 הסקריפטים, ‏`dlib.py`, ‏`run_all.sh` וכל 10 הפלטים. רק `DECISIONS.md` שונה מה-MANIFEST, כלומר נערך אחריו.

### נושא 4: זוגות תאים (j_n, j_{n+1}) / ‏I_j

| קובץ | blob | שורות | בדיקת ריצה |
|---|---|---|---|
| `…/master_synthesis/tools/recompute_S11.py` → `branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/outputs/recompute_S11_output.txt` | ad5de25 → 9e372c7 | 178 → 51 | **כל התגיות קיימות:** IN×4, ‏R0–R14, ‏S1–S12, ‏F1, ‏J01–J17, ‏JL, ‏X1. **הקלט אומת מול ה-hash המודפס:** נתונים 92ef2eb4… = blob cd3e22b4 (236,785 ב'); תעודה 955447d6… = `…/geometric_study/1_hull_certificate.json`; ‏v6.txt 372bcfd5… = blob 72d330a6, באורך 5,824 שורות |
| `…/master_synthesis/tools/cells_affine.py` → `…/outputs/cells_affine_output.txt` | f488508 → 1ea6778 | 50 → 11 | 11 קריאות `out()`, ו-11 שורות A0–A10. **A8 ו-A10 הן משפטים קבועים בקוד, לא חישוב** |
| `investigation8_v4/code/13_cells_fibers_rho.py` → `Mor99:Titi/investigation8_v4/out/13_cells_fibers_rho.json` | 9f75a1c → 0632d64 | 41 → 2,915 | כל 14 המפתחות של המילון קיימים. מטריצות המחלקות מסתכמות ל-1,748 (סיכמתי בעצמי) |
| `titi2/angel33/limit/run2/computations/04_transfer_n_to_n1.py` → `branch_docs/Mor99/titi2/angel33/limit/run2/computations/04_transfer_n_to_n1.out` | c9e13ff → b4672ab | 127 → 72 | מסתיים ב-`DONE exit=0`. כל הסעיפים A, ‏D, ‏E, ‏B ו-C הודפסו |
| `unified_units/LOCKED/p1_locked.py` → `branch_docs/Mor/serene-meitner-ufbwlj/unified_units/LOCKED/out_p1_locked.md`, ‏`ctrl_p1.txt` | 07fdd7c → 29e3a9b, ‏4791ed5 | 31 → 195 | ‏63 צירופים × 3 מטרות = 189 שורות (שורות 6–194). ‏`ctrl_p1.txt` = `True` |
| `unified_units/EXT/p1cycle.py` → `…/EXT/out_p1cycle.md`, ‏`ctrl_p1cycle.txt` | f9fe580 → 6300d40, ‏51a0910 | 36 → 199 | ‏189 שורות. הבקרה: `{'P1-cycle': True}`. **זו גרסה מוקדמת של p1_locked** |
| `unified_units/CAL_params/cal_fd.py` → `…/CAL_params/out_cal_fd.md` | 346e92f → 99085eb | 87 → 238 | ‏36 מפתחות × 6 מטרות = 216 שורות (10–225), ועוד 4 שורות של סעיף B (235–238). הקלט `SRC` נמצא בנתיב `/tmp` של סשן אחר |
| `unified_units/EXT/exact_spec_p2p1.py` → `…/EXT/out_exact_spec_p2p1.md` | 8a50408 → 1152051 | 99 → 222 | חלק P2: שורות 1–25. חלק P1: ‏189 שורות. **שורות 41–214 נבדקו מכנית** (עמודת הסתירות > 0 בכל 174), ולא שורה אחרי שורה |
| `…/EXT/out_exact_spec_p3.md` (הסקריפט `exact_spec_p3.py` לא נמצא ברשימת החיפוש) | cc8dc9e | 33 | הפלט נקרא במלואו |
| `unified_units/T4_rerun/hidden.py` → `…/T4_rerun/out_hidden.txt` | f4a3f7d → 3116813 | 27 → 30 | ‏4 × 6 = 24 שורות, ועוד 3 שורות סיכום |
| `mapping/np13/hidden_15.py` → `hidden_15_out.txt` | 3c32f69 → f45744d | 28 → 30 | אותו קוד על 15 רשומות בלבד ("ONLY these changes (mine)"). **בדיקת כלי, לא תוצאה על S11** |
| `unified_units/REPEATS/repeats.py` → `…/REPEATS/out_repeats.md` | b426696 → 76b0cd3 | 188 → 331 | ‏P1: ‏9 × 6 × 5 = 270 שורות (11–280), כולן נקראו. ‏P2–P3 במלואם. 4 הביקורות החיוביות זוהו |
| `Beni1/inputs/duplicates_27199f9/scripts/spec.py` | 68112d8 | 675 | **אינו חישוב על המכונה.** הכותרת: "CURATED meaning rules (mine, auditor)", כלומר מילון ביטויים רגולריים למשמעויות של מונחים. לא נקרא מעבר לזיהוי הזה |

**מה לא הורץ מחדש, ולמה:** אף סקריפט בנושאים 2 ו-4 לא נמצא בלי פלט. לכל אחד יש פלט שלם שתואם לקוד.

---

## 2. חלק א: ראיות וראיות תומכות

### 2.1 ראיות

**R1. אוכלוסיית S11** (`recompute_S11_output.txt`):
- שורה 6: "`[R1] S11 = records dated 2011-03-05 .. 2026-11-07 : N = 1749`"
- שורה 8: "`[R3] distinct m: 1749 of 1749 ; distinct (x, C): 1749 ; distinct x: 1749`"

**R2. ‏Ψ⁻¹ משחזר את המצב** (`recompute_S11_output.txt` שורה 9): "`[R4] Psi^-1(m_n, j_n) = (x_n, C_n): 1749 of 1749`"

**R3. חוק הבסיס φ** (`recompute_S11_output.txt` שורה 24): "`[S5] h_n+1 ≡ phi_n+1 - phi_n (mod 7) for all 1748 steps: True`"
- זה אותו חוק כמו ZT1 ב-`ANSWERS.md` §3. כאן הוא חושב מחדש ב-S11. ב-Kiki הוא מצוטט מן המפרט.

**R4. אי-הרחבה ב-L1 על כל המעברים ועל כל הזוגות** (`recompute_S11_output.txt`):
- שורה 25: "`[S6] consecutive steps: Delta = (||dx||_1 + |dC|) - ||dy||_1 >= 0 at all steps: True ; Delta distribution {0: 1236, 2: 244, 4: 124, 6: 84, 8: 50, 10: 9, 12: 1}`"
- שורה 28: "`[S9] L2 on all pairs of S11: 1528626 pairs (= N(N-1)/2 = 1528626) ; violations of ||dy||_1 <= ||dx||_1 + |dC| : 0`"
- **החוק חל על כל 1,748 המעברים.** החלוקה ל-829 ול-919 שבסעיף הבא היא חלוקה של הבדיקה לפי j, ואינה חלק מהחוק:
  - שורה 26: "`[S7] L3: steps with j_n = j_n+1: 829 ; of them with Delta = 0 (isometry): 829 ; by cell: {0: 657, 1: 158, 2: 14}`"
  - שורה 27: "`[S8] steps with j_n != j_n+1: 919 ; of them Delta = 0: 407 ; Delta > 0: 512`"

**R5. איזומטריה בתוך תא, כמבנה אלגברי** (`cells_affine_output.txt`):
- שורה 8: "`[A7] singular values identical for all 7 cells: True ; they equal 2 sin(k pi / 16), k = 1..7: True`"
- שורה 9 (משפט קבוע בקוד): "`[A8] inside a cell j, y = P_j u is a fixed coordinate permutation, hence ||y - y'||_1 = ||x - x'||_1 + |C - C'| exactly`"

**R6. מטריצת המעברים בין תאים** (`recompute_S11_output.txt` שורה 29):
"`[S10] cell transitions (j_n, j_n+1): {(0, 0): 657, (0, 1): 327, (0, 2): 74, (0, 3): 15, (1, 0): 325, (1, 1): 158, (1, 2): 35, (1, 3): 7, (2, 0): 77, (2, 1): 33, (2, 2): 14, (2, 3): 2, (3, 0): 14, (3, 1): 7, (3, 2): 3}`"
- שורה 11: "`[R6] cells j_n: {0: 1073, 1: 526, 2: 126, 3: 24}`"
- ב-`13_cells_fibers_rho.json` יש מעבר יחיד שאינו מופיע: `"TRANS_absent_j_transitions": [{"a":3,"b":3,"row_steps":24,"states_with_b":24}]`.

**R7. הסיב** (`recompute_S11_output.txt`):
- שורה 10: "`[R5] fibre sizes f_n: {1: 746, 2: 638, 3: 308, 4: 56, 5: 1}`"
- שורה 12: "`[R7] C in x (m in S_dup): 294 ; of these with f = 1: 294`"

**R8. העוקב האמיתי נמצא בסיב התקף בכל 1,748 המעברים** (`exact_spec_p2p1.py` שורה 37: `assert ch in keep`). הפלט נכתב, כלומר ה-assert עבר בכל המעברים. מתוך `out_exact_spec_p2p1.md`:
- שורה 9: "`D_bounded 1; ‏j 0; ‏TOOL4 0.`"
- שורות 12–13: "`| שפה (294) | 294 | 0 | 0 | 0 | 0 |`" ו-"`| פנים (1,454) | 452 | 637 | 308 | 57 | 0 |`"
- שורה 14: "`מעברים עם f_valid ≥ 2: 1002.`"
- **המשמעות:** ב-746 מעברים (294 + 452) יש בסיב התקף מועמד יחיד. ב-1,002 מעברים יש לפחות שניים.

**R9. מבנה וקטור המשקלים** (`d07_weight_vector_name.txt`):
- שורה 3: "`if the weekday were used as the weight on every coordinate, w^T s = w * sum(s) = 31*w on all states: True -> the formula would no longer depend on s at all`"
- שורות 6–7: "`DECISION: they are different objects (a vector in (Z/m)^7 and a scalar in Z/7) … The weight vector is written a = (a_0..a_6): c' = (a^T s + alpha c + beta) mod 7 and sum a_i s_i == k (mod m).`"
- **מה d07 קובע:** את הטיפוס של וקטור המשקלים ואת שמו. **הוא לא מחשב ערך** של a או של w_k (ראו העדר ראיה, §3.2).

### 2.2 ראיות תומכות (שחזור עצמאי)

**RT1. ‏`13_cells_fibers_rho.json` משחזר את recompute_S11:**
- `j_counts` [1073,526,126,24,0,0,0] = R6;
- `j_transitions_all` זהה ל-S10;
- `f_counts` {"1":746,"2":638,"3":308,"4":56,"5":1} = R5;
- `f1_C_in_x` [294,294] = R7.

**RT2. ‏`04_transfer_n_to_n1.out` שורה 8:** "`j_{n+1}==j_n : {… 'S11': 829, 'ALL': 1407}`". זה אותו 829 כמו S7 של recompute_S11.

**RT3. ‏`recompute_S11_output.txt`:**
- שורה 51: "`[X1] v6 states table rows 1749 ; rows equal to this recomputation in (m, j, f): 1749`";
- שורה 50: "`[JL] S11 ledger: 17 PASS of 17`".

**RT4. ‏`out_repeats.md`:**
- שורה 287: "`שפה→שפה 53; שפה→פנים 241; פנים→שפה 241; פנים→פנים 1213.`"
- שורה 289: "`k=1: 189, k=2: 84, k=3: 19, k=4: 2`" (ברשומות השפה, המקום k שבו C = x_k)

---

## 3. חלק ב: ראיות שליליות (הפרכות מן הפלטים) והעדר ראיה

### 3.1 ראיות שליליות

**N1. כלל בחירה לקסיקוגרפי בתוך הסיב התקף לא נמצא** (`out_exact_spec_p2p1.md`):
- **מה נבדק:** 132 כללים מסוג min או max על z′, ‏ℓ₁, ‏ℓ∞, ‏|x′∩x_n|, ‏j′ ו-C′−C_n, ב-1,002 מעברים עם 2 מועמדים ומעלה.
- **הביקורת עברה.** שורות 6–8: "`באימון 344/344, במבחן 80/80`", "`באימון 373/373, במבחן 81/81`", "`עברה (100%)`".
- **התוצאה על המבחן:**
  - שורה 18: "`| Sat | 157/344 | 45.6 | 36/80 | 45.0 | max ℓ₁ ואז min z′ |`"
  - שורה 19: "`| Tue | 185/373 | 49.6 | 33/81 | 40.7 | min ∣x′∩x_n∣ ואז max ℓ₁ |`"
  - שורות 23–25, לפי cls: ‏added 4/17 (23.5), ‏regular 54/131 (41.2), ‏replaced 4/12 (33.3).

**N2. מפתחות לוח מחזוריים לא קובעים את j_{n+1}, את I_edge ואת I_ΔC=0** (`out_p1_locked.md`):
- **מה נבדק:** 63 צירופים × 3 מטרות.
- שורה 195: "`**הביקורות:** כולן עברו. **מפתחות עם 0 סתירות:** אין.`"
- דוגמה, שורה 194: "`| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 356 | 260 (1419) | 201 | עברה |`"
- אותה תוצאה בגרסה המוקדמת, `out_p1cycle.md` שורה 199.

**N3. פרמטרי הלוח העברי לא קובעים את C_{n+1}, ‏ΔC, ‏j_{n+1}, ‏Q, ‏Y ו-m** (`out_cal_fd.md`):
- **תלות פונקציונלית.** שורה 227: "`**מפתחות שקובעים מטרה, כלומר עם הקשרים חוזרים ו־0 סתירות:** 0.`"
- **נוסחה אפינית ב-27 מקדמים.** שורות 235–238: "`| C_{n+1} = Σ aᵢ·pᵢ + b | **אין פתרון** | **אין פתרון** | 22 / 25 |`". כך גם ל-ΔC, ל-j_{n+1} ול-Q_{n+1}.

**N4. מפתח לוח יחד עם חלק מהמצב לא קובע את המעבר** (`out_repeats.md`):
- **מה נבדק:** 9 מפתחות לוח × (—, ‏C_n, ‏j_n, ‏(C_n, j_n), שפה_n, ‏(C_n, שפה_n)), מול C_{n+1}, ‏ΔC mod 7, ‏j_{n+1}, שפה_{n+1} ו-f_{n+1}.
- שורה 282: "`**מפתחות שקובעים מטרה:** 0.`"
- הביקורת זוהתה, שורה 283: "`0 סתירות מתוך 67 הקשרים חוזרים, כלומר **זוהתה כקובעת**`".

**N5. אין אופרטור אפיני m_{n+1} = A·m_n + b** (`out_repeats.md`):
- **מה נבדק:** מעל ℚ, ‏GF(7) ו-GF(37), ב-8 קבוצות.
- שורה 306: "`| כל 1,748 | 1748 | אין | אין | אין |`"
- הביקורת זוהתה, שורה 307: "`זוהה כקיים`".

**N6. אין LCG על z, על rank colex ועל rank lex** (`out_repeats.md`):
- שורה 322: "`| כל 1,748 | אין | אין | אין | אין | אין |`"
- שורות 328–330: "`gcd = 1`" בשלושתם.
- הביקורת שוחזרה, שורה 331: "`gcd = 6974352 (M = 2324784). שוחזר.`"
- **גם `out_exact_spec_p3.md`:** ‏LCG לפי gcd של רביעיות, "`| all | 1748 | 1 | אין |`". ב-GF(2) לפי Berlekamp–Massey, "`| all | 1748 | 24 | אין |`", ושם הביקורות Xorshift24 ו-LFSR24 שוחזרו.

**N7. מונים רצים (added, replaced) לא קובעים את המטרות** (`out_hidden.txt`):
- שורה 4: "`| מונים (a,r) | C_{n+1} | 233 | 229 | 225 |`"
- שורה 25: "`| מונים + C_n + מחלקה + cls | j_{n+1} | 1348 | 228 | 152 |`"
- בכל 24 השורות "סותרים" > 0.

**N8. תלות פונקציונלית ומשפחות תמורה על כל 4,547 המעברים של S1–S11** (`04_transfer_n_to_n1.out`):
- שורות 39–40: "`tested (input subset, output) combinations: 4147`" ו-"`combinations with 0 contradicting keys: 0`"
- שורה 56: "`family T_[none] on x (6-set): same-key pairs=2048061 violating=1355783 regimes refuted=11/11`"
- **כל 16 המשפחות מופרכות:** ב-10/11 או 11/11 משטרים, וב-7/7.
- שורות 26–28: x שחוזר באותו משטר → "`equal successors: False`" (ב-S3, ‏S9 ו-S10).

**N9. ב-L2 המיפוי אינו לא-מרחיב** (`cells_affine_output.txt` שורה 10):
"`[A9] S11, all 1,528,626 pairs: max ||m - m'||_2 / ||u - u'||_2 within the same cell = 1.939072 ; across different cells = 1.924091`"
- זו הפרכה של אי-הרחבה **ב-L2 בלבד**. אין בה סתירה ל-R4, כי R4 מודד ב-L1.

### 3.2 העדר ראיה

- **E1. ערכי וקטור המשקלים a / w_k ו-λ:** אף פלט בנושאים 2 ו-4 לא מחשב אותם. ‏d07 קובע רק טיפוס ושם.
- **E2. מפתחות שבהם כל הקשר ייחודי:** אי אפשר להכריע בהם.
  - `out_cal_fd.md` שורה 228: "`**מפתחות שאי אפשר להכריע בהם, כלומר 0 הקשרים חוזרים:** 18`" (כל 11 הפרמטרים, ‏+C_n, ‏+מחלקת B).
- **E3. מחולל קונגרואנטי ריבועי:** הביקורת נכשלה, ולכן התוצאה לא דווחה. `out_exact_spec_p3.md` שורה 19: "`**נכשלה לפי הקריטריון שלך (שחזור מלא), ולכן התוצאה של P3-ext.2 על S11 לא מדווחת**`".
- **E4. בחירה בתוך הסיב בכלל שאינו לקסיקוגרפי** (כלומר לא min/max על 6 התכונות): לא נבדקה בקבצים האלה.

---

## 4. קבצים שנפסלו על ידי בעלת הנתונים (רשימה בלבד, לא משמשים כראיה)

**המקור:** ‏`branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/rejected/REJECTED.md`:
- שורה 1: "`# קבצים שנפסלו על ידי בעלת הנתונים`"
- שורה 3: "`אין להשתמש בקבצים בתיקייה הזו כבסיס לתוצאות.`"
- שורה 7: "`הוסיפו כלים שאינם במפרט: MI, ‏TE, ‏RQA, ‏dCor … בדיקות חוק פונקציונלי. ההכרעה נשענה כולה על מבחנים סטטיסטיים.`"

**ו-`archive_superseded/README.md`:**
- שורה 3: "`כל מה שבתיקייה הזו הוחלף על ידי `geometric_study/`, ואין להשתמש בו.`"
- שורה 9: "`המחקר בתוקף: `geometric_study/`.`"

**ה-blobs ברשימת החיפוש שחלה עליהם הפסילה:**

| קובץ | blobs |
|---|---|
| `time_layer_S11.py` | 63afe0e; ‏`_history`: beeb2fb, ‏60006f8, ‏c24505b |
| `time_layer_S11_output.txt` | e3305ba; ‏`_history`: 28b9e7a |
| `time_layer_config.json` | 418c750; ‏`_history`: f58e1ea |

---

## 5. השוואה ל-Kiki, ותיקונים

**התאמות:**
- ‏R3 (‏φ) מתיישב עם ZT1 ב-`ANSWERS.md` §3.
- ‏N8 (`04_transfer`) נמצא באותה תיקייה כמו `05_mealy` ו-`07_reset_conflict` (‏R104): `titi2/angel33/limit`.

**תיקון ל-R113 (‏`JOURNAL.md`):**
- **השורה שציטטה את `…/rejected/time_layer_S11_output.txt`** (‏(0,0) 657/657, ‏(3,2) 3/3, ‏FALSIFIED) **מצטטת קובץ שנפסל על ידי בעלת הנתונים** (§4). הציטוט הזה לא משמש כראיה.
  - ספירות המעברים לפי (j_n, j_{n+1}) מופיעות בקובץ בתוקף `recompute_S11_output.txt` S10 (‏R6 כאן).
  - ‏`recompute_S11` מודד איזומטריה לפי תא רק לזוגות j_n = j_{n+1} (S7) ובסך הכול לזוגות j_n ≠ j_{n+1} (S8). את הספירה לפי זוג תאים שונים, כמו (0,1) ‏160/327, הוא לא מדפיס.
- **`4_time_layer_v6.txt` קיים בשתי גרסאות:**
  - blob 72d330a6, באורך 5,824 שורות. זו הגרסה ש-`recompute_S11` בדק מולה ב-X1.
  - blob f65a8d2f, באורך 6,159 שורות. זה העותק ב-`branch_docs/…/geometric_study/`, שצוטט ב-R113.
  - ההשוואה בין השתיים נעשתה בנושא 3: ראו §6.6.

**פער בחיפוש של R112:**
- `selection_search.py` לא כלל קבצי `.md`. כמה סקריפטים כותבים את הפלט שלהם כ-`.md`: ‏`out_p1_locked.md`, ‏`out_p1cycle.md`, ‏`out_cal_fd.md`, ‏`out_exact_spec_p2p1.md` ו-`out_repeats.md`.
- בנוסף, `hidden_15_out.txt` לא נמצא ברשימה.
- כל אלה אותרו לפי שם, ב-`git rev-list --all --objects`.

---

## 6. נושא 3: איזומטריה, כיווץ ופונקציית המעבר Θ (סבב R117)

### 6.1 הקבצים שנקראו

| קובץ (נתיב ב-Kim) | blob | שורות | בדיקת ריצה |
|---|---|---|---|
| `robot/verify.py` → `robot/verify_out.txt` (ו-`verify_rerun_Kim2.txt`) | 8e74b3d → c5eec99 (‏6685f3d) | 330 → 118 | שורה 118: "`SUMMARY \| failures \| 0`". כל מזהי V שבקוד מופיעים בפלט. ההרצה החוזרת זהה, פרט לשורת נתיב הקלט (אותו sha ‏fd6e00da) |
| `geometric_study/4_time_layer_v6.py` (ו-`.patched` ‏0d8a11a: אותו קוד ועוד 2 שומרים לקבצים חסרים) → `branch_docs/Mor/simplex-merge-identity-iilny6/geometric_study/4_time_layer_v6.txt` | 3307dd4 → **f65a8d2** | 653 → 6,159 | שורה 1: ה-sha של config ‏ab04b649 (= `geometric_study/config.json` החי) וה-sha של הנתונים 92ef2eb4 (= blob ‏cd3e22b4). השורה האחרונה של הדוח: "`total time 591s`". הדוח בשורות 1–2008. הטבלאות (states מ-2010, transitions מ-3762, face_transitions אחריהן) נבדקו מכנית. **כל השורות נקראו; רשימות זוגות ארוכות נבדקו מכנית**, כמפורט בגוף הסעיף |
| `…/geometric_study/5_dynamics_checks.txt` | 4d0694a | 13 | שורה 1: הקלט הוא v6 עם sha ‏a6d17199 = blob ‏f65a8d2 (החי). ‏6 קריאות `log`, ולולאת D2 מדפיסה 8 שורות: סך הכול 13 |
| `…/geometric_study/6_layer_checks.py` → `…/geometric_study/6_layer_checks.txt` | 53825a7 → 00f7f67 | 185 → 49 | שורה 1: הנתונים 92ef2eb4 והתעודה 955447d6. השורה האחרונה: "`total time 35s`". ‏"`[Z] identities: 19 ; holding: 19 ; failing: 0`" |
| `…/geometric_study/7_policy_checks.txt` | 138e5a1 | 27 | הקלט: v6 עם sha ‏a6d17199 (החי) |
| `robot/code/iso.py` → `robot/out/iso_out.txt` | b956cf9 → 41c3138 | 15 → 2 | 2 קריאות `print`, ו-2 שורות פלט. **הפלט לא היה ברשימת R112.** אותר לפי שם |
| `investigation8_v6/code/05_theta.py` → `branch_docs/Mor99/Titi/investigation8_v6/out/05_theta.json` | fa37dee → b94d898 | 41 → JSON | ‏`n_instances` 1660 = סכום כל המופעים (949+419+206+80+6), ו-`n_consistent` 80 |
| `investigation8_v6/code/06_decision.py` → `…/investigation8_v6/out/06_decision.json`, ‏`config_v6.json` | 7142a8d → 5854d22, ‏ac841b9 | 38 → JSON | 326 רשומות ב-`entering`, שוות לסכום `entering_by_source_scope_type_kind` |
| `simplx/structure/G1_C_structure.py` → `…/outputs/G1_C_structure.txt` | a0c3901 → fdad8ac | 49 → 9 | ‏9 קריאות `print`, ו-9 שורות |
| `simplx/structure/G2_h_structure.py` → `…/outputs/G2_h_structure.txt` | 7c62ca3 → a073828 | 58 → 13 | ‏13 קריאות `print`, ו-13 שורות |
| `angel33/claude/code/algebraic_maps.py` → `…/claude/out/algebraic_maps.json` | f409a56 → 18b5272 | 52 → 382 | כל המשטרים ו-`D_boundaries` קיימים. ‏S2: "`too small (n=3)`" |
| `limit/maps3/code/b_maps.py` → `…/maps3/out/B/B_S11.json` (ו-B_S1, ‏B_S3–B_S10) | e6da428 → 61c1d46 | 315 → 313 | B7–B21 קיימים בקובץ S11 |
| `limit/maps4/code/u_misc.py` → `…/maps4/out/misc/misc_S1.json` | 8a516fe → 492c3a3 | 109 → 207 | **הפלט שברשימה הוא של S1 בלבד** |
| `system_report/code/04_data.py` → `branch_docs/Mor99/Titi/system_report/out/04_data.json` | 5a80af2 → db0113f | 140 → 942 | כל המפתחות שבקוד קיימים |

**מה לא הורץ מחדש, ולמה:** לכל סקריפט בנושא 3 נמצא פלט שלם, ולכן לא הורץ דבר.

**נרשמו ולא נקראו לעומק:**
- **החלטה לפי Σ_N** (ביקורת פרמוטציות, שבעלת הנתונים דחתה): `investigation8_v5_audit/agent_code/11_cells_fibers_rho.py` (‏e75a083), ‏`config_v5.json` (‏6548cba). שורת הקוד: "`loader + Sigma_N evaluator`". ב-v6 עצמו: "`[4.0] Sigma_N is OUTSIDE the decision of v6`".
- **SUPERSEDED לפי כלל §0 של `ANSWERS.md`** (קיימים רק תחת `_history/`): ‏0fb20bd ‏lib.py, ‏a7c8851 ‏run.py, ‏7403d6e ‏results.json, ‏086eaf2 ‏config.json (investigation8), ‏3d5c8bd ‏time_layer_v5.py, ‏49b4e40 ‏4_time_layer.txt, ‏6bef93c ‏time_layer_v2.py.
- **אינם חישוב על המכונה** (מילון או רישום): `filters.py`, ‏`qmatrix.py`, ‏`A6_dictionary.json`, ‏`dictionary_forms.json`, ‏`tree_nodes.json`.
- **ביקורות הזזה מחזורית** (`ctrl_*_shifts`, ‏`better_than_all_shifts`) ב-`algebraic_maps.json` וב-`B_S11.json`: מצוטטות כאן רק כחלק מהשורה. אינן משמשות כראיה.

### 6.2 חלק א: ראיות

**R10. חוקי הבסיס L1–L4 חלים, ואינם מצמצמים את קבוצת המועמדים** (v6 ‏[4.10]):
- "`[4.10] L4 verified on all 16273488 pairs (x, C) of D: f = 1 when C in x, f >= j + 1 otherwise`"
- "`[4.10] L1 (v in A_7) holds for all 1748 steps ; L2 and L3 verified for every n = 0..1747 against all 16273488 pairs (x', C') of D: 0 violations`"
- "`[4.10] candidates for m_n+1 after L1-L4, for every n: all 10898616 points of S (each m' in S has a representation satisfying L1-L4) -> L1-L4 do not reduce the candidate set`"

**R11. ההכרעה של v6: Θ מצמצם את המועמדים מעבר ל-L1–L4** (v6 ‏[4.10]–[4.11]):
- "`[4.11] constraints meeting the threshold, holding in 100% of the class and in every valid sub-segment: 223`". זה 2 הפרדות + 4 קונוסים + 217 הדרות.
- ההפרדות: "`Mon->Sat,w=0 | Thu->Tue,w=0 M= 18`" ו-"`Thu->Tue,w=0 | Sat->Mon,w=0 M= 18`", כל אחת עם a ו-b שלמים.
- הקונוסים: "`Mon->Sat,w=0 M= 9 … 20 inequalities, 0 equations ; violated by 1723 other steps`"; ‏"`Thu->Tue,w=0 M= 9 … 28 inequalities … violated by 1734`"; ‏"`Sat->Mon,w=0 M= 9 … 7 inequalities … violated by 987`"; ‏"`Sat->Thu,w=0 M= 12 … 7 inequalities … violated by 857`".
- "`[4.11] order-only constraints (j, f, C in x): 40 ; lattice constraints (m, v, P_128, hulls): 183`" ו-"`[4.11] j_n enters a listed constraint: True`"
- "`[4.11] time classes carrying the constraints: [... 10 classes] ; their w values: [0]`"
- **118 שורות "Theta reduction"**, וכולן מסתיימות ב-"`(actual m_n+1 always among them)`". למשל: "`Theta reduction cone class Mon->Sat,w=0 transitions 9 : candidates for m_n+1 80 .. 628272 of 10898616`".
- "`[4.11] DECISION: NOT CASE A - Theta reduces the candidates for m_n+1 beyond L1-L4 (listed above) ; case B vs case C: B and C are not separable on these constraints: every constraint is indexed by (phi_n, phi_n+1) with w = 0, where h is a function of (phi_n, phi_n+1) ; the classes with w >= 1 that could separate them are below the threshold`"
- **הגדרת המקרים** ב-`config.json` (‏ab04b649), ‏`section_4.decision`: "`coupling (case B/C) iff at least one time-dependent geometric constraint exists that meets the size condition … ; otherwise case A`"

**R12. Θ בהינתן (מחלקת זמן, j_n): הדרות של ערכי סדר** (`investigation8_v6/out/05_theta.json`):
- `"n_instances": 1660`, ‏`"n_consistent": 80`; ‏`summary`: ‏`{"exclusion|lattice|face": 29, "exclusion|lattice|facet": 45, "exclusion|order|f": 1, "exclusion|order|j": 4, "exclusion|order|stratum": 1}`.
- **ההדרות מסוג סדר** (n = מעברי ההקשר; other = מעברים של חלקים אחרים, עם אותו j_n, שמגיעים לערך):
  - `(Tue->Thu|0, j_n=1)`: ‏j_{n+1}=3 לא מתקבל; n=57, ‏other=7, ‏7 תת-מקטעים תקפים.
  - `(Thu->Sat|0, j_n=1)`: ‏j_{n+1}=2 לא מתקבל; n=34, ‏other=35, ‏6 תת-מקטעים.
  - `(Thu->Sat|0, j_n=2)`: ‏j_{n+1}=2 לא מתקבל (other=14); ‏j_{n+1}=3 לא מתקבל (other=2); ‏stratum r=4 ו-f=4 לא מתקבלים (other=5); n=15, ‏3 תת-מקטעים.
- `exclusive_item` עקבי: 0.

**R13. ‏investigation8_v6: הכרעה "C"** (`06_decision.json`, ‏`config_v6.json`):
- ב-config: "`case_A: no entering constraint`", ‏"`case_B: entering constraints only in B scopes (state, arrival, Theta)`", ‏"`case_C: an entering constraint in C_feedback (the departure state constrains the next time coordinate)`".
- ‏`C_feedback`: "`departure states m_n grouped by the next time coordinate (phi_{n+1}, floor(h/7)) within the same phi_n`".
- `"verdict": "C"`, ‏326 אילוצים נכנסים. ‏`C_feedback`: ‏57 מסוג סריג ו-11 מסוג סדר. ‏`"no_separation_entering": true`, ‏`"no_cone_entering": true`.
- **אילוצי הסדר ב-C_feedback:**
  - `Sat->other`, ‏n=44, ‏`exclusion`: ‏j=2, ‏j=3, ‏f=4 ו-stratum r=4 לא מתקבלים.
  - `Sat->Tue|0`, ‏n=712, ‏`exclusive_item`: אותם ארבעה ערכים.
  - `Thu->other`, ‏n=14, ‏`exclusion`: ‏f=4, ‏stratum r=4 ו-j=3.
- קוד ההכרעה (`06_decision.py` שורה 25): "`verdict = "A" if not enter else ("C" if "C_feedback" in scopes else "B")`"

**R14. חוק השעון והפיצול לפי w** (v6 ‏[4.1]):
- "`[4.1] identity h_n+1 = (phi_n+1 - phi_n) mod 7 + 7 floor(h_n+1/7) verified for all 1748 transitions ; for h < 7, h is a function of (phi_n, phi_n+1) ; transitions with h >= 7: 7`"
- "`[4.1] (item 9.4) transitions with h >= 7: 7 ; of them with Delta = 0: 6`". היוצא מן הכלל: "`n=1000 2020-03-17 -> 2020-04-25 h=39 Tue->Sat w=5 Delta=2`".
- ספירות ב-Z7×Z7: "`Sat->Tue 712 | 712, Tue->Sat 573 | 571, Tue->Thu 151 | 151, Thu->Sat 151 | 150, Sun->Tue 36 | 36, Tue->Sun 34 | 34, Sat->Wed 21 | 21, Wed->Sat 21 | 21, Sat->Thu 12 | 12, Thu->Tue 10 | 9, Sat->Mon 9 | 9, Mon->Sat 9 …`"
- `G2_h_structure.txt`: "`identity phase(t+1) = phase(t) + h_{t+1} (mod 7) on all 1748 transitions: True`" ו-"`value set of h: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39]`".

**R15. ‏j, ‏f ו-[C ∈ x] תלויים רק בסדר** (v6 ‏[4.2b]):
- "`[4.2b] g(v) = v^2 order-only: j unchanged True, f unchanged True, [C in x] unchanged True (all 1749 states) ; lattice: sum m = 1368 (not 36), m changed at 1749/1749 states, m in P_128 at 0/1749`". אותו דבר עבור 2^v, ‏v+50[v>18] ו-v+100[v>7].

**R16. הכיסוי של הפוליטופ וזהויות הסגירה** (`6_layer_checks.txt`):
- "`[Z] identities: 19 ; holding: 19 ; failing: 0`". למשל: "`[Z03] |S| = C(37,7) - C(30,7) + 7 C(36,5) = number of distinct m 10898616 = 10898616 : HOLDS`"; ‏"`[Z19] |S11 cap S_dup| = #{n : C_n in x_n} 294 = 294 : HOLDS`".
- "`[I2] colour refinement on the vertex-facet incidence of P_128: 207 colour classes for 207 elements ; discrete: True -> … Aut(P_128) (affine lattice automorphisms) = {id}`"
- "`[I5] … characteristic polynomials of A_j^T A_j equal for all 7 cells: True -> identical singular values (exact)`"
- "`[III2] facets of P_128 tight at >= 1 state of S11: 77 of 128 ; facets never hit: 51`"

**R17. גרפי המעבר** (`04_data.json`, ‏`transition_graphs`):
- `j`: ‏4 צמתים, ‏15 קשתות מכוונות, ‏3 לולאות עצמיות, רכיב קשיר-חזק אחד.
- `f`: ‏5 צמתים, ‏17 קשתות, רכיב קשיר-חזק אחד.
- `minimal_face`: ‏133 צמתים, ‏424 קשתות, ‏`largest_scc` 133.
- `time_axis`: ‏`regular_step_classes` ‏`["2->5|0", "5->2|0"]`, ‏`regular_steps` 1283, ‏`irregular_steps` 465. ‏(ב-04_data ‏φ = t mod 7, ו-0 = Thu; ב-v6 ‏0 = Sun.)

**R18. ‏C כמבנה** (`G1_C_structure.txt`):
- "`ALGEBRA (brute force over 5040 bijections): {'order_aut': 1, 'order_anti': 1, 'isometry': 2, 'D7': 14, 'Z7_aut': 6}`"
- "`elements where C equals one of the 6 values of S (same integer line): 294 of 1749`"
- "`ordered pairs (C_t, C_t+1) that occur: 49 of 49; equal to the full product {1..7}^2: True`"

**R19. החסם הסטטי j ≤ 3** (`B_S11.json`, ‏B17): ‏`size_A` 16263286 מתוך `size_Omega` 16273488; ‏`excluded` 10202; ‏`orbit_enters_at_record_1_and_stays: true`.

### 6.3 ראיות תומכות (שחזור עצמאי)

**RT5. ‏v6 ‏[3C] משחזר את R4** (`recompute_S11` S6–S8):
- "`rho_n <= 1 at all 1748 transitions: True ; isometries Delta_n = 0: 1236 ; strict contractions Delta_n > 0: 512`"
- **לפי (j_n, j_{n+1})** בקובץ החי: ‏(0,0) n=657 ‏Δ {0: 657}; ‏(1,1) 158 {0: 158}; ‏(2,2) 14 {0: 14}; ‏(0,1) n=327, ‏Δ=0 ב-160; ‏(1,0) n=325, ‏Δ=0 ב-170; ‏(3,2) n=3 {0: 3}.
- **אלה ספירות האיזומטריה לפי זוג תאים ש-R113 ציטט מהקובץ שנפסל. הן קיימות גם בקובץ בתוקף.**

**RT6. ‏`iso_out.txt`** (סקריפט שלישי):
- "`consecutive {'pairs': 1748, 'j_same': 829, 'iso': 1236, 'iso_and_jsame': 829, 'expansions': 0}`"
- "`all pairs (N(N-1)/2=1528626) {'pairs': 1528626, 'j_same': 721354, 'iso': 1092929, 'iso_and_jsame': 721354, 'expansions': 0}`"

**RT7. ‏`verify_out.txt`:**
- V110: "`(1528626, 0)`"; ‏V111: "`(721354, 721354)`"; ‏V112: "`(829, 829)`"; ‏V115: "`edge 3->3 present | False`".
- V113: "`S11 in-block steps: j preserved / j changed | (828, 913)`". זה בתוך בלוקים בלבד: 1741 = 1748 − 7 (V058: "`(1741, 7)`"). **הפיצול 828/913 נובע מהבדיקה, לא מהחוק.**
- `6_layer_checks.txt` ‏[II1]: "`violations ||dy||_1 > ||dx||_1 + |dC|: 0 ; pairs in the same cell j: 721354, of them with equality: 721354`"; ‏[II2]: "`829 of 1748 ; of them with equality (L3): 829`".
- `04_data.json` ‏`step_lemmas`: כל המונים `_violations` = 0; ‏`same_cell_steps` 829.

**RT8. ‏`7_policy_checks.txt` ‏[P2]** משחזר את 4 הקונוסים ואת 2 ההפרדות של R11: "`proper cones (classes with >= 9 steps): ['Mon->Sat,w=0', 'Thu->Tue,w=0', 'Sat->Mon,w=0', 'Sat->Thu,w=0'] ; separations with >= 9 steps on each side: ['Mon->Sat,w=0 | Thu->Tue,w=0', 'Thu->Tue,w=0 | Sat->Mon,w=0']`"

**RT9. התפלגות מרחקי הצעד:** ‏`5_dynamics_checks.txt` ‏[D3] "`distribution of (1/2)||v||_1: {3: 1, 4: 4, …, 30: 2}`" זהה ל-`04_data.json` ‏`consecutive_distance_distribution`, כולל "`steps that are one edge e_a - e_b of the lattice graph: 0 of 1748`".

### 6.4 חלק ב: ראיות שליליות

**N10. יחס המעבר ברמת פאה, תא או סיב אינו פונקציה** (`5_dynamics_checks.txt` ‏[D2]; ‏v6 ‏[4.4]):
- "`[D2] state carrier face input none : states occurring >= 2 times 60 ; with a unique successor 5 ; transition relation is a function: False`"
- "`[D2] state (face, j, f) input time class (phi_n, phi_n+1, floor(h/7)) : states occurring >= 2 times 173 ; with a unique successor 0 ; transition relation is a function: False`"
- בכל 8 השורות של D2: "`is a function: False`".
- v6: "`[4.4] face-transition relation F(m_n) -> F(m_n+1): 424 distinct pairs ; source faces occurring >= 2 times: 60 ; of these with a unique target face: 5 -> the relation is NOT a function`"

**N11. מחלקות היום (E_φ) אינן ניתנות להפרדה ע"י מישור-על כשיש לפחות 9 נקודות בכל צד** (v6 ‏[4.7]):
- "`[4.7] states: pairs of E_phi exact count: 6 of 21 time-induced partitions are separable by an integer hyperplane`". כל 6 הזוגות הם זוגות עם `phi=5(Fri)`, שבה n=1. ‏15 הזוגות האחרים: "`separable False`".
- "`[4.7] states: bipartitions exact count: 1 of 63`" (`{Fri} | rest`); ‏"`[4.7] steps: w>=1 vs w=0 exact count: 0 of 1`".
- ‏[4.8]: בכל מחלקת מצבים עם n ≥ 2: "`facets of P_128 containing every point: none`". הקונוסים של `Sun->Tue`, ‏`Tue->Sun`, ‏`Tue->Thu`, ‏`Tue->Sat,w=0`, ‏`Wed->Sat`, ‏`Thu->Sat,w=0`, ‏`Sat->Tue` ו-`Sat->Wed`: "`the whole space V_0 (no constraint)`".
- ‏[4.9]: "`exclusive carrier face / cell j / fibre size f items occupied by one phi-class only with >= 8 of its points: 0`".

**N12. ‏m_{n+1} אינו מתכווץ ואינו מונוטוני לאורך המסלול** (`algebraic_maps.json`, S11):
- `"B_contraction": {"steps": 1748, "increases": 827, "contraction_possible": false}`. כאן "כיווץ" פירושו ‖v_{n+1}‖₁ ≤ ‖v_n‖₁, **לא** Δ של R4.
- `"C_monotone": {"steps": 1748, "componentwise_up": 0, "componentwise_down": 0, "incomparable": 1748}`
- `"A_quotient_automata": {"partitions_tested": 875, "deterministic": 0, …}`

**N13. העתקת העוקב אינה ליפשיץ עם קבוע קטן מ-1** (`B_S11.json`):
- B8: `"L_data": "56/3"` (L1, ‏pooled); ‏`"35/2"` (L1, לפי h); ‏`"verdict": "refuted (contraction needs L<1; data L >= 35/2 in L1)"`. כאן ההשוואה היא ‖s_{n+1} − s_{n'+1}‖ מול ‖s_n − s_{n'}‖, **לא** Δ של R4.
- B11: ‏`"C"` — ‏875 חלוקות, ‏`"refuted": 875`; ‏`"j"` — ‏`"refuted": 861`, ‏`"undecidable": 14`.
- B12: סדר Gale, ‏`"comparable_pairs": 515652, "violations": 432815`.
- S1 (`misc_S1.json`, ‏U17): ‏`"pairs": 14196, "violations": 6670, "L_data": "23/3"`; ‏U15 ‏`"any_k": 0`.

**N14. ‏C אינו סגור לחיבור** (`G1_C_structure.txt`): "`+ closed on {1..7} (a+b in {1..7} for all a,b): False ; pairs with a+b outside: 28 of 49`".

### 6.5 העדר ראיה

- **E5. דטרמיניזם ברמת m:** ‏`5_dynamics_checks.txt` ‏[D1]: "`sources occurring >= 2 times: 0 ; … -> determinism at level m is neither confirmed nor refuted by one non-recurrent orbit`".
- **E6. מפתח שבו כל הקשר ייחודי:** ‏`B_S11.json` ‏B7 ו-B10: ‏`"classes": 1748`, ‏`"verdict": "undecidable: injective key"`.
- **E7. ‏B מול C ב-geometric_study v6:** "`B and C are not separable on these constraints`". המחלקות עם w ≥ 1 "`below the threshold`" (6 מחלקות; בכל אחת 1 או 2 מעברים). **ב-v6 לא הוגדר תחום `C_feedback`** (ראו §6.6).
- **E8. ‏`11_cells_fibers_rho` (investigation8 v5):** ההכרעה בו לפי Σ_N. לא נקרא כראיה (§6.1).

### 6.6 השוואה ל-Kiki, ותיקונים

**סגירת התיקון ל-R113 (R116):** ספירות האיזומטריה לפי (j_n, j_{n+1}) מופיעות בקובץ בתוקף, v6 ‏f65a8d2 סעיף [3C] (‏RT5). אלה אותן ספירות שצוטטו מהקובץ שנפסל.

**שתי הגרסאות של `4_time_layer_v6.txt`** (הושוו שורה מול שורה):

| | 72d330a (מוקדמת) | f65a8d2 (בתוקף) |
|---|---|---|
| sha של config | c844ff99 | ab04b649 (= `geometric_study/config.json`) |
| כלל הסף ב-[4.9] | "`M >= 8 vectors for a cone, M >= 9 points for a separation`" | "`applied to EACH SIDE separately (owner's decision …)`", ובנוסף "`exclusion: owner's decision: exclusion enters the decision`" |
| אילוצים ב-[4.11] | 117 (‏113 הפרדות + 4 קונוסים; ‏0 אילוצי סדר) | 223 (‏2 הפרדות + 4 קונוסים + 217 הדרות; ‏40 אילוצי סדר) |
| B מול C | "`a constraint on a class with w >= 1 exists: see the list`" | "`B and C are not separable on these constraints`" |
| שורות Theta reduction | 227 | 118 |

- הטבלאות (states, ‏transitions, ‏face_transitions) **זהות בייט לבייט.** סעיפים [1]–[4.8] זהים, פרט לשורת ה-sha של config ושורת הזמן.
- ההבדל נובע מהחלטות בעלת הנתונים על הסף (commit ‏4df4eac: "threshold per side and exclusion (owner's decisions)").
- ‏recompute_S11 ‏X1 השווה לגרסה המוקדמת רק את טבלת המצבים, ולכן ההשוואה שלו תקפה גם לגרסה החיה.

**שני פלטים מאותו יום החלטות (2026-11-21), עם קבוצות תחומים שונות:**
- `geometric_study` v6 בוחן מחלקות מצבים לפי φ_n ומחלקות מעבר לפי (φ_n, φ_{n+1}, w). התוצאה: "B and C are not separable".
- `investigation8_v6` מוסיף את התחום `C_feedback` (מצבי מוצא לפי קואורדינטת הזמן הבאה). התוצאה: ‏"C" (R13).
- **שניהם מכריעים "לא A".** ההבדל ב-B/C נובע מהתחום שנבדק, ולא מסתירה בין מדידות.

**מה חדש לעומת Kiki:** ‏R10–R13 (‏L1–L4 אינם מצמצמים; Θ מצמצם; הדרות סדר של j_{n+1} בהינתן (מחלקת זמן, j_n); ההכרעה "C" ב-investigation8_v6), ‏R15, ‏N10–N13. ב-`ANSWERS.md` וב-JOURNAL עד R116 לא הופיעו ההכרעה ולא ההדרות.

**פער נוסף בחיפוש של R112:** ‏`robot/out/iso_out.txt` לא היה ברשימה. אותר לפי שם.
