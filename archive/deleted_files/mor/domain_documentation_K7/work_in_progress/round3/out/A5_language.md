# A5: פרק השפה (סבב 3, b01)

1. "אני מאשר: אשתמש רק בשפה ובפורמליזם של שלושת התחומים (מערכות דינמיות בדידות; פוליטופים קמורים, גאומטריה בדידה ונקודות סריג; אופטימיזציה קומבינטורית ואלגוריתמים), ללא תיאור ביצוע טכני."
2. "אני מאשר: האובייקט הוא S11 (משנית S1–S11), N=37, K=7, k_6=6, 𝒟={(x,C)}, x=(x_1<…<x_6)∈{1..37}^6, C∈{1..7}, |𝒟|=7·C(37,6)=16,273,488, Q=36·Δ_7, ו-abc הוא איבר יחד עם QWERTY."
3. "אני מאשר: לא אציג מידע על K=31 או K=36 בגוף הדוח. ממצא כזה יתויג ויוצג רק בטבלת האובייקטים האחרים."
4. "אני מאשר: לא אעבוד מהזיכרון, ואפעל רק לפי המסננים שבקובץ SP/v2/filters.py."
5. "אני מאשר: לא אחשב, לא אבדוק נכונות ולא אמחק שורה."

**מקור:** `git show <sha>:<path>` לפי SP/v3/frozen_shas.tsv. ארבעת הענפים חולקים בסיס משותף (analysis_scripts, investigation3/6/7, discrete_combinatorial_system, examiner_*). כל אחד מהם מוסיף תיקייה ייחודית, ובה עוסק הפרק:
- determined-hamilton-qg6l05 (6dcc52a) → `research_mapping/`
- festive-brown-05zgwx (263a250) → `s11_alphabet/`
- mathematical-spaces-dynamics-22ca8g (035618d) → `investigation8_time_coupling/`
- admiring-babbage-6frgmj (a72c552) → `master_synthesis/`

**הערת כתיב כללית.** המאגר כותב "שריג" (ש) לצד "סריג" (ס), "ממד" ולא "מימד", ומשתמש במקף העברי "־" (U+05BE), למשל "אי־הרחבה", "אי־שוויונות". התבניות ב־filters.py מצפות ל־"-" ול־"סריג"/"מימד", ולכן חלק מהכינויים שלהלן נכנסו למילון.

---

## 1. admiring-babbage-6frgmj (`master_synthesis/`)

### DS
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| DS-M7 / DS-K4 | "אי־הרחבה ב־L₁ (משפט 7): ‖Δy‖₁ ≤ ‖Δx‖₁ + \|ΔC\|"; "L2" (למת הצעד) | MASTER_SYNTHESIS.md:95; 02_CHECKLIST.md:52, 68, 126 |
| DS-M7 | "איזומטריה בתוך תא", "איזומטריה בתא, 829/829", "משפט «5.1»", "L3" | MASTER_SYNTHESIS.md:96, 263, 266; 02_CHECKLIST.md:53, 127 |
| DS-K4 | "non-expansive on all of D x D (Theorem 7)"; "violations 0 of 1455" (L4) | outputs/cells_affine_output.txt:11; outputs/recompute_S11_output.txt:13 |
| DS-M6 | "ערכים סינגולריים זהים בכל התאים … 2 sin(kπ/16)"; "singular values"; "יחס ההרחבה ב־L₂ (על m)"; "L2 expansion ratio" | MASTER_SYNTHESIS.md:98, 100; outputs/cells_affine_output.txt:1–8; tools/cells_affine.py:3 |
| DS-C5 | "‖y − y′‖₁ = ‖x − x′‖₁ + \|C − C′\|"; "Δ = (‖Δx‖₁ + \|ΔC\|) − ‖Δy‖₁" | outputs/cells_affine_output.txt:9; MASTER_SYNTHESIS.md:168 |
| DS-C1 | "כלל המעבר" (פתוח), "חוק מעבר", "f(z_t) = z_{t+1}" | MASTER_SYNTHESIS.md:299; 02_CHECKLIST.md:132; 04_BRANCH_BY_BRANCH.md:161, 397 |
| DS-C2 / DS-K2 | "m_{n+1} ∈ S"; "שדה האפשרויות"; "מרחב המועמדים" | MASTER_SYNTHESIS.md:234, 240, 295, 306; 02_CHECKLIST.md:102, 135 |
| DS-C3 | "D_eff(E2..E7)" | 05_S11_FILE_COVERAGE.md:23 |
| DS-C4 | "מסלול" (מסלול השריג, "חוקי המרחב, לא חוקי המסלול"), "מסלול חסום בסימפלקס" | MASTER_SYNTHESIS.md:105, 210; 04_BRANCH_BY_BRANCH.md:95 |
| DS-M3 | "מחזוריות", "transient + period ≥ 1,748", "p_{t+L} = p_t", "אין מסלול סגור", "תת־מסלולים סגורים" | 04_BRANCH_BY_BRANCH.md:61, 129, 325; 05_S11_FILE_COVERAGE.md:33, 70 |
| DS-K1 | "יוצאים מ־W" | 05_S11_FILE_COVERAGE.md:65 |

### PG
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| PG-C1 | "P₁₂₈ = conv(S)", "ייצוגי V ו־H", "conv(Φ(D))" | MASTER_SYNTHESIS.md:62, 65; 02_CHECKLIST.md:24; 04_BRANCH_BY_BRANCH.md:523 |
| PG-M1 | "וקטור f", "f-vector", "f₀ − f₁ + …" | MASTER_SYNTHESIS.md:66, 67; 02_CHECKLIST.md:25; outputs/space_closure_output.txt:2 |
| PG-M2 | "אוילר–פואנקרה", "Euler-Poincare for a 7-polytope", "χ = −5,978" (קומפלקס הרשומות) | MASTER_SYNTHESIS.md:67, 320; outputs/space_closure_output.txt:4 |
| PG-M3 | "dim F(m)", "ממד הפאה המינימלית = 7 − rank", "T(m)", "\|F(m_n)\|", "d(m) = 7 − rank" | MASTER_SYNTHESIS.md:77; 02_CHECKLIST.md:33; tools/recompute_S11.py:77; 04_BRANCH_BY_BRANCH.md:526 |
| PG-M5 | "Q ∩ Λ", "נקודות השריג של Q", "נקודות שריג", "lattice points" | MASTER_SYNTHESIS.md:45, 71, 137; 02_CHECKLIST.md:19 |
| PG-M6 / PG-M7 | "ארהרט", "פולינום ארהרט L(t) ווקטור h*", "h*₁ = \|S\| − 8", "(−1)^7 L(−1) = h*_7" | MASTER_SYNTHESIS.md:70, 133–135; 02_CHECKLIST.md:26; outputs/space_closure_output.txt:26–28 |
| PG-K4 | "Ehrhart: sum h* = normalized volume" | outputs/space_closure_output.txt:26–27 |
| PG-C5 | "טריאנגולציית pulling", "2,915 סימפלקסים", "פאות נושאות" (carrier faces) | MASTER_SYNTHESIS.md:69, 76, 132, 165; outputs/space_closure_output.txt:23 |
| PG-K3 | "פסאודו־יריעה, דרגת כיסוי 1", "נפח מנורמל … = Σ\|det\|" | MASTER_SYNTHESIS.md:69, 136; 04_BRANCH_BY_BRANCH.md:548 |
| PG-K2 | "קמירות שריגית S = P₁₂₈ ∩ Λ", "conv(S) ∩ ℤ⁸ = S", "התמונה קמורה סריגית", "Im m קמור סריגית" | MASTER_SYNTHESIS.md:68, 321; 04_BRANCH_BY_BRANCH.md:420, 587 |
| PG-K1 | "כל 128 האי־שוויונות פאות … כל רכס בדיוק בשתי פאות" | 04_BRANCH_BY_BRANCH.md:453 |
| PG-C6 | "ספירה ממצה על 32,224,114 נקודות", "ℤ⁸", "C(43,7)" | MASTER_SYNTHESIS.md:45, 68; 04_BRANCH_BY_BRANCH.md:548 |
| PG-C2 | "סריג הפאות 𝓛(P₁₂₈)" | 02_CHECKLIST.md:30 |

### CO
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| CO-M3 | "פאה הדוקה", "tight facet", "\|F(m_n)\| (tight facets)" | MASTER_SYNTHESIS.md:78; outputs/space_closure_output.txt:22; outputs/recompute_S11_output.txt:15 |
| CO-C3 | "Σ\|det\|", "Bareiss", "exact determinant" | MASTER_SYNTHESIS.md:69; 02_CHECKLIST.md:116; tools/space_closure.py:115 |
| CO-C1 | "(F(m_n), F(m_n+1))", "מרחק הפאות d_P" | outputs/recompute_S11_output.txt:31; 04_BRANCH_BY_BRANCH.md:526 |
| CO-K3 | "Erdős–Szekeres", "C(43,7) = …", "ספירה כפולה" | 04_BRANCH_BY_BRANCH.md:199, 415, 418 |

---

## 2. determined-hamilton-qg6l05 (`research_mapping/`)

### DS
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| DS-C1 | "recurrence" (שם התחום recurrence_ordinal: "ניתוח חזרות ודפוסים סודרים"), "transition rules" | scripts/taxonomy.py:4, 42, 89; data/domain_summary.csv:21 |
| DS-C4 | "מסלול במרחב מצבים סופי, העתקה f מ־D ל־D … מסלולים ומחזורים", "orbit", "trajectory" | scripts/taxonomy.py:38–40 |
| DS-M3 | "מחזורים" (בתיאור התחום) | scripts/taxonomy.py:39 |
| DS-M1 | "סגורה תחת הכלה" (קומפלקס) | topology/DEFINITIONS.md:12 |
| DS-C3 | "פונקציה מציינת χ_D" | scripts/taxonomy.py:47 |

### PG
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| PG-C1 | "conv(S)", "Convex hulls" | verification/verify_hull_convS.py:8; scripts/taxonomy.py:82 |
| PG-K1 / PG-M4 | "facet-defining … affine rank 6", "ridges not in exactly two listed facets", "כל רכס נמצא בבדיוק שתי פאות עליונות" | verification/verify_hull_convS.py:8, 81, 93; verification/HULL_CONVS_REVIEW.md:22 |
| PG-K2 | "lattice-convexity of S: conv(S) cap Z^8 = S" | verification/verify_hull_convS.py:15 |
| PG-M5 / PG-C6 | "Lattice points … 36*Delta_7 cap Z^8", "full enumeration (C(43,7) points)", "lattice-point enumeration", "נקודות שריג בסימפלקס המנופח" | verification/verify_hull_convS.py:14–15; scripts/taxonomy.py:14, 23 |
| PG-M1 / PG-M2 | "f-וקטור (f₀…f₅)", "מאפיין אוילר χ = Σ(−1)^k f_k = Σ(−1)^k β_k", "f-vector of conv(S) … Euler-Poincare" | topology/TOPOLOGY_REPORT.md:85; topology/DEFINITIONS.md:33; verification/hull_convS_rerun_output.txt:218 |
| PG-M6 | "פולינום ארהרט" (בתיאור התחום) | scripts/taxonomy.py:22–23 |
| PG-M3 | "אי־שוויונות הדוקים" (כתיב "אי-שוויונות"), "rank of tight normals" | scripts/taxonomy.py:23; verification/verify_hull_convS.py:94 |
| PG-C5 / PG-K3 | "pulling triangulation: 2915 simplices", "normalized volume 7!*vol", "קומפלקס סימפליציאלי מופשט" | verification/hull_convS_rerun_output.txt:220–221; topology/DEFINITIONS.md:11 |
| PG-C2 | "face lattice", "ridge" | verification/hull_convS_rerun_output.txt:221; verification/verify_hull_convS.py:9 |

### CO
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| CO-K2 | "all listed vertices are in S" | verification/verify_hull_convS.py:100 |
| CO-M3 | "slack" (מונח באשכול) | reports/CLUSTERS.md:50 |

---

## 3. festive-brown-05zgwx (`s11_alphabet/`)
(התיקייה עוסקת ברובה ב־s ∈ 31Δ₆ וב־(s, C); לפי סעיף 1 אלה מתויגים "אובייקט אחר". כאן מתועדת השפה בלבד.)

### DS
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| DS-C1 | "כלל מעבר F", "חוק המעבר" | CORRECTIONS.md:9; AUDIT_V21_CRITIQUE.md:17 |
| DS-C6 / CO-M2 | "חוק שימור, או אינווריאנט", "first integral", "conservation law" | LAW_DEFINITION.md:8, 14; V8_sum36_question_output.txt:13 |
| DS-M1 / DS-K1 | "forward-invariant", "leaving K", "אינה סגורה תחת המעברים: 243 מתוך 1,640 יוצאים ממנה", "Δ אינו סגור תחת הצעד" | V1_verdicts.py:117; DECISIONS_LOG.md:20; README.md:122 |
| DS-M4 | "fixed transitions m+ = m" | V19_dynamics_in_36D7.py:26 |
| DS-C4 | "מסלול פשוט אחד, בלי חזרות ובלי מעגלים", "orbit" | README.md:50 |
| DS-M3 | "מחזוריות", "פאזה מחזורית" | CORRECTIONS.md:9; ANSWERS_STANDARD.md:65 |

### PG
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| PG-C1 | "V-representation", "H-representation", "הקמור של d+1 נקודות" | V17_36D7_criteria_output.txt:1; ANSWER_36D7_STANDARD.md:16 |
| PG-C2 | "סריג הפאות של סימפלקס הוא הסריג הבוליאני", "Boolean lattice B_8" | ANSWER_36D7_STANDARD.md:40; V17_36D7_criteria_output.txt:4 |
| PG-M5 / PG-M6 | "L(P;t) := \|tP ∩ ℤⁿ\|", "L(36) = 32,224,114", "נקודות השריג Q ∩ ℤ⁸", "נקודות שריג" | ANSWER_36D7_STANDARD.md:50, 57; IDENTITY_36D7.md:28; ANSWER_SIMPLEX_STANDARD.md:21 |
| PG-M7 | "h*", "h*-vector" | ANSWER_36D7_STANDARD.md:51; V15_ambient_invariants.py:4 |
| PG-M2 | "מאפיין אוילר של Q הוא 1" | ANSWER_36D7_STANDARD.md:69 |
| PG-M3 | "ממד הפאה", "נקודות לפי ממד הפאה שבה הן נמצאות" | ANSWER_36D7_STANDARD.md:57; IDENTITY_FINAL_SIMPLEX.md:41 |
| PG-K2 | "lattice-convex (I = conv(I) cap Z^n)" | V17_36D7_criteria_output.txt:10 |
| PG-C6 / CO-K3 | "\|36Δ₇\| = C(43,7) = 32,224,114" | IDENTITY_36D7.md:20 |
| (A₆ / A₇) | "שריג השורשים A₆" | README.md:74 |

### CO
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| CO-M4 | "שקול באופן אוניימודולרי", "שקילות אוניימודולרית", "unimodular equivalence" | ANSWER_36D7_STANDARD.md:51, 54; V15_ambient_invariants.py:5 |
| CO-C3 | "דטרמיננטה 1" | ANSWER_36D7_STANDARD.md:54 |
| CO-M3 | "הפאות s_i = 0" | README.md:70 |
| CO-K1 | "מעברים t → t+1" | SUMMARY_GEOMETRIC_IDENTITY.md:7 |

---

## 4. mathematical-spaces-dynamics-22ca8g (`investigation8_time_coupling/`)

### DS
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| DS-M5 / DS-K3 | "Ψ = (Φ, j) … π(m, j) = m, ולכן π∘Ψ = Φ" | report.py:52 |
| DS-M6 | "ρ_n: ‖Δm‖₂ / ‖Δu‖₂", "ערכים סינגולריים של A_j" | v3_geometric/report3.py:64, 135 |
| DS-C4 | "סדרת המצבים", "המסלול בלי זמן" | SPEC.md:39; v3_geometric/SPEC_v3.md:40 |
| DS-M3 | "מודולציה מחזורית", "הזזות מחזוריות" | SPEC.md:33; report.py:94 |

### PG
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| PG-C1 | "P₁₂₈ := conv(Φ(D))", "P₁₂₈ := conv(S)" | SPEC.md:11; report.py:57 |
| PG-M1 / PG-M2 | "וקטור f … ומאפיין אוילר" | report.py:59 |
| PG-C5 | "טריאנגולציית משיכה בסדר לקסיקוגרפי", "2,915 סימפלקסים", "פאה נושאת יחידה בטריאנגולציה" | v3_geometric/SPEC_v3.md:18; report.py:61, 67 |
| PG-K3 | "הנפח המנורמל 7!·Vol" | report.py:62 |
| PG-K2 / PG-M5 | "S = P₁₂₈ ∩ Λ … נקודות סריג בפוליטופ", "S = P ∩ Λ" | report.py:63; v3_geometric/SPEC_v3.md:19 |
| PG-M3 | "T(m): קבוצת הפאות ההדוקות. d(m) = 7 − rank(A_{T(m)}) הוא ממד הפאה המינימלית", "פאה מינימלית F(m)" | v3_geometric/SPEC_v3.md:20–21; lib.py:85 |
| PG-C2 | "face lattice, f-vector, Euler" | p128.py:106 |

### CO
| מסנן | איך המאגר כותב | קובץ:שורה |
|---|---|---|
| CO-C1 | "skeleton distances", "d_P" | run.py:4; lib.py |
| CO-M3 | "פאות הדוקות", "\|F(m_n)\|" | report.py:143; run.py:99 |
| CO-K2 | "vertices_subset_of_S", "קודקודים, וכולם ב־S" | p128.py:104; report.py:58 |
| CO-C3 | "Bareiss", "determinant" | p128.py:142 |

---

## 5. הפניות לכינויי המילון (A5_dictionary.json)
| filter_id | כינוי | קובץ:שורה (ענף) |
|---|---|---|
| DS-M6 | ערכים סינגולריים | master_synthesis/MASTER_SYNTHESIS.md:98 (AB); investigation8_time_coupling/v3_geometric/report3.py:135 (MS) |
| DS-M6 | יחס ההרחבה ב־L₂ | master_synthesis/MASTER_SYNTHESIS.md:100 (AB) |
| DS-M6 | ‖Δm‖₂ / ‖Δu‖₂ | investigation8_time_coupling/v3_geometric/report3.py:64 (MS) |
| DS-M7 | אי־הרחבה ב־L₁; אי־הרחבה | master_synthesis/MASTER_SYNTHESIS.md:95; 02_CHECKLIST.md:52 (AB) |
| DS-K4 | אי־הרחבה ב־L₁ | master_synthesis/02_CHECKLIST.md:68, 126 (AB) |
| DS-C1 | כלל המעבר | master_synthesis/MASTER_SYNTHESIS.md:299 (AB) |
| DS-C1 | כלל מעבר F | s11_alphabet/CORRECTIONS.md:9 (FB) |
| DS-C2 | שדה האפשרויות | master_synthesis/MASTER_SYNTHESIS.md:306 (AB) |
| DS-C2 | מרחב המועמדים | master_synthesis/MASTER_SYNTHESIS.md:240, 295 (AB) |
| DS-M3 | מסלול סגור | master_synthesis/04_BRANCH_BY_BRANCH.md:129 (AB) |
| DS-M3 | תת־מסלולים סגורים | master_synthesis/05_S11_FILE_COVERAGE.md:33 (AB) |
| PG-M1 | וקטור f | master_synthesis/MASTER_SYNTHESIS.md:66 (AB); investigation8_time_coupling/report.py:59 (MS) |
| PG-M1 | f-וקטור | research_mapping/topology/TOPOLOGY_REPORT.md:85 (DH) |
| PG-M3 | ממד הפאה המינימלית | investigation8_time_coupling/v3_geometric/SPEC_v3.md:20 (MS) |
| PG-M3 | ממד הפאה | s11_alphabet/ANSWER_36D7_STANDARD.md:57 (FB) |
| PG-M3 | פאה מינימלית | investigation8_time_coupling/v3_geometric/SPEC_v3.md:21 (MS) |
| PG-M5 | נקודות השריג | master_synthesis/MASTER_SYNTHESIS.md:45 (AB); s11_alphabet/IDENTITY_36D7.md:28 (FB) |
| PG-M5 | נקודות שריג | master_synthesis/MASTER_SYNTHESIS.md:71 (AB); s11_alphabet/ANSWER_SIMPLEX_STANDARD.md:21 (FB) |
| PG-C1 | ייצוגי V ו־H | master_synthesis/MASTER_SYNTHESIS.md:65 (AB) |
| PG-C5 | פאות נושאות | master_synthesis/MASTER_SYNTHESIS.md:76 (AB) |
| PG-C5 | פאה נושאת | investigation8_time_coupling/report.py:67 (MS) |
| PG-C6 | ספירה ממצה | master_synthesis/MASTER_SYNTHESIS.md:68 (AB) |
| PG-K1 | כל רכס בדיוק בשתי פאות; כל 128 האי־שוויונות פאות | master_synthesis/04_BRANCH_BY_BRANCH.md:453 (AB) |
| PG-K2 | קמורה סריגית | master_synthesis/04_BRANCH_BY_BRANCH.md:420 (AB) |
| PG-K2 | קמור סריגית | master_synthesis/04_BRANCH_BY_BRANCH.md:587 (AB) |
| PG-K3 | נפח מנורמל; דרגת כיסוי 1; פסאודו־יריעה | master_synthesis/MASTER_SYNTHESIS.md:69 (AB) |
| CO-M3 | פאה הדוקה | master_synthesis/MASTER_SYNTHESIS.md:78 (AB) |
