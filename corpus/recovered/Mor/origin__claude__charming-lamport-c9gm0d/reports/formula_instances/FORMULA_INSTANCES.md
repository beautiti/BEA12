# 14 הנוסחאות: איפה כל אחת מהן נמצאת בחומר שלך

**מה נעשה:** לכל אחת מ-14 התבניות נמצא המופע הקונקרטי שלה במאגר Mor (נסרקו כל 20 הענפים) ובקובצי truth_v2. המופע נקבע לפי התוכן ולא לפי השם.

**כללים:**
- לא בוצע חישוב חדש. התוצאות מועתקות מקובצי הפלט שבמאגר.
- אוכלוסייה מצוינת לכל מופע.
- מקום שבו המקור עצמו מערבב משטרים מסומן ⚠.
- ענף ברירת המחדל לכל הנתיבים: `claude/charming-lamport-c9gm0d`.

## 1 ו-12. מעבר מצב עם קלט: x_{t+1} = F(x_t, u_t), s' = δ(s, σ)
| המופע אצלך | האסימונים | איפה | אוכלוסייה |
|---|---|---|---|
| **P-001 / P114 / P140:** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`T: D × 𝓑 → D`. במקור: "מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט" | X_n = (x, C), u_n = (φ_n, Δ_{n+1}), T, D, 𝓑 | `branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md:177`; `unified_units/01_POSITIVE_UNITS_v2.md:570, 1082` | S11 (D = 𝒟_7) |
| **עדכון מצב בכלי 4:** ‏`S_{t+1} = δ(S_t, u_t)` | S_t (מצב פנימי), u_t (הקשר לוח השנה) | `…/step1749_rebuild/PREREG_P.md:7`; `TOOL4_FORMAL.md:31` | S11, ‏1748 מעברים |
| **נסיגה בקטלוג:** Z1 / Z2 / D2: ‏`φ_{n+1} = (φ_n + h_{n+1}) mod 7` | φ_n = x, h = u | TRUTH.json | כל משטר בנפרד, למשל S11 ‏1748/1748 |

## 2 ו-13. זמן רציף: dx/dt = f(x(t)), x(t₀) = x₀
| המופע אצלך | איפה |
|---|---|
| זמן רציף על אותו מרחב מצבים (הסימפלקס הבדיד): Moran כגרסה בזמן רציף של Wright–Fisher | `branch_docs/Mor/youthful-lamport-vkt3vv/literature_review_time/REVIEW.md:53, 56` |
| Mrozek ו-Wanner: מערכת בזמן רציף על הפוליטופ לכל שדה וקטורי קומבינטורי | אותו קובץ, `REVIEW.md:63–64` |
| מסקנת הסקירה: על אותו מרחב מופיעים גם זמן בדיד וגם זמן רציף, והזמן נקבע בבניית המודל | `REVIEW.md:111, 114`; `domain_documentation_K7/interim_report/02_PG.md:460, 1717` |
| מערכת דינמית = מרחב מצבים + זמן + חוק התפתחות, "הזמן בדיד או רציף" (Katok–Hasselblatt) | `interim_report/01_DS.md:2215–2217`; `REVIEW.md:47` |

הערה עובדתית: התוכן הזה (חוק התפתחות בזמן רציף) קיים בחומר. הכתיב המילולי `dx/dt` עצמו לא כתוב באף קובץ באף אחד מ-20 הענפים. בדקתי את הצורות dx/dt, ẋ, ‏\frac{d, ‏d/dt ו-x(t₀).

## 3 ו-14. כלל בחירה: x_{t+1} = argmin_{c ∈ M_t} Φ(c, x_t, t)
| המופע אצלך | האסימונים | איפה | אוכלוסייה ותוצאה במקור |
|---|---|---|---|
| **כלל בחירה:** ‏`y_{t+1} = g(S_{t+1}, u_t, 𝓜_t) ∈ 𝓜_t`, וגם ‏`z_{t+1} = g(S_{t+1}, u_t, 𝓜_t)` | 𝓜_t = M_t, ‏g = כלל הבחירה | `PREREG_P.md:8`; `TOOL4_FORMAL.md:32` | S11 |
| **קבוצת המועמדים:** ‏`𝓜_t = 𝒟 ∖ {X_t}`, ובנוסף ‏`N_J1`, ‏`N_J2` | M_t | `PREREG_P.md:31`; `PREREG_T1-T5.md:15–17` | S11 |
| **מספר המועמדים החוקיים המזערי:** `"min_legal_candidates_M_t": 51965` | \|M_t\| | `…/contract_2026/spec_frozen.json:13` | S11 |
| **argmin במילים מפורשות:** "בכל עלה כלל בחירה מהצורה **argmin** או argmax של ציון מעל N_D; שוויון נשבר לפי ה-z הקטן ביותר". יש 15 ציונים, ובהם `(z − z_t) mod N` | Φ = הציון (15 ציונים, כל אחד ב-min וב-max), ‏c ∈ N_D | `PREREG_T1-T5.md:41–46` | S11: ‏"covered by at least one of the 30 rules: 0 of 1746" (`out_T3_rules.txt`) |
| **שבירת שוויון:** `"tie_breaking_rule": "argmin_canonical_index_r"` | r = אינדקס קנוני | `spec_frozen.json:25` | S11 |
| **בחירה גלויה (GARP):** "אם יש בגרף מעגל, אין שום פונקציה f(·, c) שמסבירה את הבחירות" | f, ‏c = מחלקת (φ_t, Δ) | `PREREG_T1-T5.md:26–27` | S11: ‏22 מחלקות, 14 עם מעגל, 1740 מתוך 1748 צעדים בתוך מעגלים (`out_T1_garp.txt`) |

## 4, 5 ו-6. צעד מודולרי: s_{t+1} = (s_t + Δ(s_t)) mod K
שלוש השורות זהות ברשימה שלך. בחומר יש שלושה מופעים של התבנית, על שלושה משתנים שונים. השיוך של מופע לכל אחד מהמספרים 4, 5 ו-6 הוא שלי.
| # | המופע אצלך | s, ‏Δ, ‏K | איפה | אוכלוסייה |
|---|---|---|---|---|
| 4 | `φ_{n+1} = (φ_n + h_{n+1}) mod 7` (Z2) | s = φ, ‏Δ = h, ‏K = 7 | `unified_units/05_UNIT_MAP_ALL_INFORMATION.md:58`; TRUTH.json MEA-54c6216b | כל משטר בנפרד, למשל S11 ‏1748/1748 |
| 5 | `T_can(x, Abc) = (sort((x mod N_A) + 1), (Abc mod K) + 1)` | s = Abc = C, ‏Δ = 1, ‏K = K_r | `branch_docs/Mor/R1-blind/R1/outputs/15.6.txt:5` | לפי משטר (K_r) |
| 6 | `z_{t+1} = (z_t + J_t) mod N`, כאשר ‏`J_t = z_{t+1} − z_t (mod N)`; ‏`T_can(z) = (z + 1) mod 16,273,488` | s = z, ‏Δ = J_t או 1, ‏K = N = \|𝒟_7\| | `TOOL4_FORMAL.md:35`; `R1-blind/R2/T1_definitions/AGENT_INSTRUCTIONS.md:72`; `analysis_scripts/math_compute/compute_all_output.txt:128` | S11 (K = 7) |

## 7. פונקציה לפי מקרים: g(s,c) = g₁(s) אם P(s,c), ‏g₂(s) אחרת
| המופע אצלך | P ‏/ g₁ ‏/ g₂ | איפה | אוכלוסייה |
|---|---|---|---|
| **נוסחת המיפוי המותנה:** ‏`z = K·rank + (Abc − 1)`, עם K = 49 במשטר המוקדם ו-K = 7 במשטר המודרני | P = התאריך בתוך המשטר, ‏g₁ = מיפוי עם K = 49, ‏g₂ = מיפוי עם K = 7 | `analysis_scripts/full_4558/pasted_KEY_piecewise_model_toolbox_outputs.md:13–14, 21, 25`; `TOOL4_FORMAL.md:20` | ⚠ המקור מאגד 2,045 שורות "K = 49" ו-1,662 שורות "K = 7" ולא מפריד לפי S1..S11 |
| **עץ החלטות:** "תנאים כלשהם על הלוח ועל המצב, ובכל עלה argmin או argmax" | P = תנאי על הלוח, ‏g₁ ו-g₂ = כללי העלים | `PREREG_T1-T5.md:41` | S11 |
| **כלל השער G1/G2:** הדרה נכנסת להכרעה רק אם G1 (אילוץ גאומטרי) או G2 | P = תנאי G1 או G2 | `2026-12-01/working_materials/agent_transcripts/agent1_transcript.jsonl:94` | S11 |
| **G1:** ‏`m_{n+1} = g(m_n, c_n, cls_{n+1}, 𝒞_{n+1})`, כלומר g שתלויה במחלקה | c = cls | `unified_units/05_UNIT_MAP_ALL_INFORMATION.md:99` | — |

## 8. הגדרת הדטרמיניזם: (y₁ = f(x) ∧ y₂ = f(x)) ⇒ y₁ = y₂
| המופע אצלך | איפה | אוכלוסייה |
|---|---|---|
| "מצב התחלה זהה וקלט זהה **חייבים לתת פלט זהה**". זה הכלל עצמו, והוא משמש בהוכחה של N17 | `branch_reports/2_Titi/MATH_REPORT.md:25` | S11: ‏4 בלוקים, קלט (6, 3), פלטים 3, 1, 6, 6 |
| "**מערכת היא זוג (X, f) עם f: X → X**" (ההודעה שלך) | `MOR_complete_export…/user_messages/0006.txt:14` | — |
| "**משפט שובך היונים על P:** לכל f: P → P **דטרמיניסטית**, כל מסלול…" (P-113) | `mapping/duplicates/raw/weak_usage.tsv:2182` (AGENT1_POSITIVE_FINDINGS:613) | — |
| "Ψ חד-חד-ערכית" (T1), ו"ההתאמה x ↔ s חד-חד-ערכית" (A4) | `mor99:master_synthesis/MASTER_SYNTHESIS.md:251`; `domain_documentation_K7/interim_report/04_other_objects.md:421` | SPACE ‏/ SYS-2505 |

## 9. אוטומט דטרמיניסטי: δ: S × Σ → S
| המופע אצלך | איפה | אוכלוסייה |
|---|---|---|
| "**אוטומט דטרמיניסטי הוא δ: Q×Σ → Q**" (ההודעה שלך) | `user_messages/0006.txt:20` | — |
| `δ_A: Q × Σ → Q`, ‏`q_{n+1} = δ_A(q_n, σ)`, ופלט λ_A (MEA-4cbb49f6, ‏MEA-e5987612, ‏MEA-c38d701e) | truth_v2 `MEANING_POPULATION_PAIRS.tsv` | — |
| "שקולה למתמר Mealy" (P140) | `TOMI1_REPORT_POSITIVE.md:177` | S11 |
| N17: אין Mealy על C שמתאפס ל-q₀ בכל פער, לשום k | `branch_reports/2_Titi/MATH_REPORT.md:25` | S11 |

## 10. לא-דטרמיניזם או מרקוב: δ: S × Σ → 𝒫(S), ‏P(s′ \| s)
| המופע אצלך | איפה | אוכלוסייה |
|---|---|---|
| "**אוטומט לא דטרמיניסטי הוא δ: Q×Σ → P(Q)**" (ההודעה שלך) | `user_messages/0006.txt:20` | — |
| `THETA: Θ ↦ 𝒫(D)` | `branch_docs/Mor/branch2-scientific-protocol-6m3gms/spec_v3/SPEC_v3.md:41` | — |
| "המערכת **אינה מרקובית מסדר 1**… s_{n+1} = Γ(H_n, t_{n+1}) תלוי בכל ההיסטוריה H_n" | `branch_docs/Mor99/titi2/angel33/formal_map/SYSTEM_MAP_FORMAL.md:411` | — |
| "p(d′) = F(p(d), …), ‏F: D × T × T → D; **לא מניחים תכונת מרקוב**" | `s11_corrected/PROTOCOL_PER_QUESTION.md:43` | S11 |

## 11. פונקציה: y = f(x)
| המופע אצלך | איפה | אוכלוסייה |
|---|---|---|
| "**פונקציית המעבר היא העתקה F: D → D**… s(d+h) = F^h(s(d))" | `branch_docs/Mor/branch2-scientific-protocol-6m3gms/branch2_direction_report/REPORT_DIRECTION.md:51` | S11 |
| `(X, f)`, ‏`f: X → X`, ‏`x_{t+1} = f(x_t)` | `user_messages/0006.txt:14` | — |
| "(D, F) עם F: D → D; F לא ידוע (חוקים מסדר ראשון הופרכו, N5–N7)" | `domain_filter_documentation/agents/G4_claims.md:75` | S11 |
| כל הפונקציות הקונקרטיות מהקטלוג: φ = t mod 7, ‏Φ, ‏Ψ, ‏τ, ‏j, ‏μ, ‏σ, ‏T_can ועוד | `reports/deterministic_catalog/DETERMINISTIC_CATALOG.tsv` | לפי משטר |
