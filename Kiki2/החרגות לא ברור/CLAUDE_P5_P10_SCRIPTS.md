# P5 ו-P10: מה כל סקריפט מחשב, ומה יצא בפלט שלו (Claude)

**קריאה:**
- כל פלט שמופיע כאן נקרא בסבב הזה, ישירות מה-blob במאגר. השורות מצוטטות מילולית.
- **"נקרא במלואו"** פירושו: מהשורה הראשונה ועד האחרונה.
- **"חלקי"** פירושו: רק השורות שמצוינות.

## נושא 2: מבנה וקטור המשקלים
| קובץ | מה מחושב | מה יצא בפלט | קריאה |
|---|---|---|---|
| Mor ‏`branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/outputs/d07_weight_vector_name.txt` | הטיפוס של וקטור המשקלים | ‏"DECISION: they are different objects (a vector in (Z/m)^7 and a scalar in Z/7) … The weight vector is written a = (a_0..a_6): c' = (a^T s + alpha c + beta) mod 7 and sum a_i s_i == k (mod m)". המרחב: ‏7^7 = 823,543 וקטורים כש-m = 7 | מלא (7 שורות) |
| mor99 ‏`Titi/investigation8_v4/out/08_hulls.json` | קמורות לכל φ ולכל מחלקת מעבר: קודקודים, נפח כשבר של P_128, ‏Hausdorff | למשל φ = 2: ‏n = 757, ‏402 קודקודים, ‏vol 18,321,030,219/33,693,524,850; ‏`P_vertices_in_E: 0` | חלקי (500 התווים הראשונים של כל מפתח) |
| ‏`Kiki2/laws_review/main/recompute/deleted_outputs_Mor.txt` | רשימת פלטים שנמחקו | ‏`d07_weight_vector_name.txt`, ‏`W1_identify.txt`, ‏`W2_weighted.txt` מופיעים ברשימה | grep בלבד |

## נושא 3: איזומטריה וכיווץ על כל המעברים
| קובץ | מה מחושב | מה יצא בפלט | קריאה |
|---|---|---|---|
| Mor ‏`master_synthesis/outputs/recompute_S11_output.txt` (admiring-babbage) | חישוב מחדש של S11 מקובץ ה-xlsx הגולמי | ‏`[R4] Psi^-1(m_n, j_n) = (x_n, C_n): 1749 of 1749`; ‏`[R5] fibre sizes f_n: {1: 746, 2: 638, 3: 308, 4: 56, 5: 1}`; ‏`[R8] L4 … violations 0 of 1455`; ‏`[S6] Delta >= 0 at all steps: True`; ‏`[S7] L3: steps with j_n = j_n+1: 829 ; of them with Delta = 0 (isometry): 829`; ‏`[S9] … 1528626 pairs … violations … 0`; ‏`[JL] S11 ledger: 17 PASS of 17`; ‏`[X1] … rows equal to this recomputation in (m, j, f): 1749` | מלא (51 שורות) |
| Mor ‏`master_synthesis/outputs/cells_affine_output.txt` | ‏A_j = Dm·P_j לכל תא | ‏`b_j = [-1,0,0,0,0,0,0,37]`. הערכים הסינגולריים זהים ב-7 התאים, ‏`= 2 sin(k pi / 16)`. ‏`[A8] inside a cell j … ||y − y'||_1 = ||x − x'||_1 + |C − C'| exactly (L1 isometry …)`. ‏`[A10] … in L1 on y it is non-expansive on all of D x D (Theorem 7)` | מלא (11 שורות) |
| Mor ‏`simplex_identity/rejected/time_layer_S11_output.txt` | שכבת הזמן של S11 | ‏`Phi, Psi, pi validated on all 1749 observations`. ‏`[2C] rho <= 1 at all steps: True ; isometries (Delta_n = 0): 1236 ; strict contractions … 512`. לפי זוג תאים: ‏(0,0) ‏657/657, ‏(1,1) ‏158/158, ‏(2,2) ‏14/14, ו-(3,2) ‏3/3 איזומטריות. ‏`conv(E_phi) ⊆ P_128 … True` לכל φ | חלקי: שורות 1–171 מתוך 352 |
| Mor ‏`robot/code/iso.py` | אי-הרחבה ב-L1 ואיזומטריה כש-j נשמר, בזוגות עוקבים ובכל הזוגות | (הפלט: V110 ו-V111, ‏`expansions 0 of 1528626`, ‏721,354/721,354) | הסקריפט מלא (15 שורות) |
| Mor ‏`simplx/structure/outputs/G1_C_structure.txt` | המבנה של C | ‏`ordered pairs (C_t, C_t+1) that occur: 49 of 49 ; equal to the full product {1..7}^2: True`; ‏D7: ‏14 | מלא (9 שורות) |
| Mor ‏`simplx/structure/outputs/G2_h_structure.txt` | המבנה של h | ‏`identity phase(t+1) = phase(t) + h_{t+1} (mod 7) on all 1748 transitions: True`; ‏`nominal h = {4, -4 mod 7}: True`; ‏`sigma^2 = id on {3,4}`; ‏`transitions with h_t in {3,4} and h_{t+1} = sigma(h_t) … 1103 of 1748` | מלא (13 שורות) |
| mor99 ‏`Titi/investigation8_v6/out/05_theta.json` | מופעי אילוצי Θ לפי (מחלקה, ‏j_n) | ‏`n_instances 1660`, ‏`n_consistent 80`; סיכום הסוגים: ‏facet 45, ‏face 29, ‏order j 4, ‏f 1, ‏stratum 1 | חלקי (summary ומופע ראשון) |

## נושא 4: זוגות תאים (j_n, j_{n+1}) ו-I_j
| קובץ | מה מחושב | מה יצא בפלט | קריאה |
|---|---|---|---|
| ‏`time_layer_S11_output.txt` ‏[2C] | ‏T(h) על זוגות התאים | ‏`T(h=all) … [[657, 327, 74, 15], [325, 158, 35, 7], [77, 33, 14, 2], [14, 7, 3, 0]]` | חלקי, כנ"ל |
| ‏`recompute_S11_output.txt` ‏[S10]–[S11] | מעברי תאים ומעברי סיבים | זהים ל-[2C]; ‏(f_n, f_{n+1}): ‏(1,1) = 303 | מלא |
| Mor ‏`unified_units/EXT/out_exact_spec_p2p1.md` ו-`out_p2fiber.md` | הסיב החוקי ובחירה בתוכו | ‏`f_valid ≥ 2: 1002`. ביקורת מושתלת: Sat ‏344/344 ו-80/80, ‏Tue ‏373/373 ו-81/81, ‏"עברה (100%)" | חלקי (כותרות ושורות מודגשות) |
| Mor ‏`unified_units/LOCKED/out_p1_locked.md` ו-`EXT/out_p1cycle.md` | מפתחות לוח מחזוריים (63 צירופים) ל-cls ולמטרות | ‏"הביקורות: כולן עברו". ‏"מפתחות עם 0 סתירות: אין" | חלקי |
| mor99 ‏`titi2/angel33/limit/run2/computations/04_transfer_n_to_n1.out` | יחסים מדויקים בין רשומות עוקבות, ב-4,547 מעברים | ‏`j_{n+1}==j_n … 'S11': 829, 'ALL': 1407`; ‏`nominal only (seg,φ_n)->(φ_{n+1},h): (15, 0, 15)` (0 סתירות). מוצגות בו גם משפחות התמורות ‏σ_key ומספרי ההפרות שלהן | מלא (72 שורות) |

## נושא 5: פונקציית המעבר
| קובץ | מה מחושב | מה יצא בפלט | קריאה |
|---|---|---|---|
| Mor ‏`simplex_identity/claims_check/verify_claims_output.txt` | אימות של 37 טענות | ‏`SUMMARY: 37 claims checked ; 36 MATCH ; 1 MISMATCH`; ‏`[1.1] L* = … = 20`; ‏`[7.2] I((phi_n, h_n+1); S_n+1) = H(phi_n, h_n+1) = 2.2865` | חלקי (שורות MATCH וסיכום) |

## נושא 1: פונקציית הבחירה והמשקלים (הסקריפטים הבולטים)
| קובץ | מה מחושב | מה יצא בפלט | קריאה |
|---|---|---|---|
| Mor ‏`kim3/argmin.py` | ‏argmin עם שבירת שוויון לפי סדר מלא, כך שהאופטימיזציה הופכת לפונקציה חד-ערכית ("Spec §8") | ספרייה, אין פלט | מלא (41 שורות) |
| ‏`step1749_rebuild/out_T3_control.txt` | ביקורת מושתלת ל-T3 | שלוש מטרות מושתלות: ‏`rule reports selection: True` ×3 | מלא |
| ‏`step1749_rebuild/out_T3_rules.txt` | ‏30 כללי argmin/argmax של מרחק בודד | ‏`transitions covered by at least one of the 30 rules: train 0 of 1398 ; test 0 of 348` | מלא |
| ‏`step1749_rebuild/out_P1_selection_plantA.txt` / ‏`_real.txt` | אותם 30 כללים לפי משפחה, ערך וחלון, ב-MDL | ‏plantA: ‏18 צעדים, ‏903 השערות עם רווח חיובי. ‏real: ‏0 ו-0 | מלא / חלקי (20 שורות) |
| ‏`step1749_rebuild/out_T1_garp.txt` | מחזורי העדפה נגלית, לפי סביבה ומחלקה | ‏`X_(t+1) in N(x_t) on 1748 of 1748`. ביקורת: ‏`planted optimiser … cycles 0`. מחלקות (φ_t, Δ) עם מחזור: ‏14 מתוך 14 | מלא (37 שורות) |
| ‏`step1749_rebuild/out_T1b_lp.txt`; Mor ‏`unified_units/T4_rerun/log_t1b_B.txt` | מטרה ליניארית בשיטת LP | ‏`|S_bounded mask| = 16,211,398`; ‏`N_J1 coverage: 1231 of 1748`. ‏`exit=124` | מלא |
| ‏`step1749_rebuild/out_T2_enum.txt` | ביטויים בגודל עד 5 (216,994), לכל מטרה | למשל x_{t+1,1}: ‏244/1398 באימון ו-74/348 במבחן | מלא (16 שורות) |
| Mor ‏`simplx/decisions/outputs/d10_law_with_exceptions.txt` | חוק אפיני או ממעלה 2 עם חריגים | ‏`target w … LAW WITH EXCEPTIONS: True` (‏1,285/1,748 אפיני, ‏1,472/1,748 ממעלה 2) | מלא (31 שורות) |
| Mor ‏`unified_units/T4_rerun/hidden.py` | מונים (added, replaced) כמצב נסתר מול 6 מטרות | הסקריפט נקרא; את הפלט לא פתחתי | סקריפט מלא |
| Mor ‏`R1-blind/breaks_dependence/check_uniform_dependence_output.txt` | התלות של N_A ו-K בשבר | ‏`שברים: 10 | זהים לעמודת segment בקובץ: True`. ‏P1 ו-P2: ‏True בכל השברים שנקראו | חלקי (35 שורות מתוך 77) |
| Mor ‏`s11_questions/s11_operator_tests_output.txt` | ‏T1 level sets ב-MDL | ‏`hypotheses_R 1270720`; ‏`candidate_functions 2415` | חלקי (25 שורות מתוך 158) |

**לא נפתחו בסבב הזה:**
- הסקריפטים `t1b_B.py`, ‏`P1_selection.py`, ‏`T1_garp.py`, ‏`T2_enum.py`, ‏`T3_rules.py`, ‏`05_theta.py`, ‏`08_hulls.py`, ‏`cells_affine.py`, ‏`recompute_S11.py`, ‏`time_layer_S11.py`, ‏`p1_locked.py`, ‏`p1cycle.py`, ‏`exact_spec_p2p1.py`, ‏`04_transfer_n_to_n1.py`, ‏`verify_claims.py`, ‏`check_uniform_dependence.py`, ‏`s11_operator_tests.py`, ‏`d07_*.py`, ‏`d10_*.py`, ‏`G1_*.py` ו-`G2_*.py`. נקראו הפלטים שלהם בלבד.
- `filters.py` ו-`spec.py`: כותרות בלבד. אלה כלי סיווג טקסט ולא חישוב של P5 או P10.
