# A3 – פרק השפה (סבב 3, b01)

אני מאשר: אשתמש רק בשפה ובפורמליזם של שלושת התחומים (מערכות דינמיות בדידות; פוליטופים קמורים, גאומטריה בדידה ונקודות סריג; אופטימיזציה קומבינטורית ואלגוריתמים), ללא תיאור ביצוע טכני.
אני מאשר: האובייקט הוא S11 (משנית S1–S11), N=37, K=7, k_6=6, 𝒟={(x,C)}, x=(x_1<…<x_6)∈{1..37}^6, C∈{1..7}, |𝒟|=7·C(37,6)=16,273,488, Q=36·Δ_7, ו-abc הוא איבר יחד עם QWERTY.
אני מאשר: לא אציג מידע על K=31 או K=36 בגוף הדוח. ממצא כזה יתויג ויוצג רק בטבלת האובייקטים האחרים.
אני מאשר: לא אעבוד מהזיכרון, ואפעל רק לפי המסננים שבקובץ SP/v2/filters.py.
אני מאשר: לא אחשב, לא אבדוק נכונות ולא אמחק שורה.

כל ההפניות הן `קובץ:שורה` ב-sha הקפוא של הענף (SP/v3/frozen_shas.tsv). ענפים:
- **B2** = `claude/branch2-scientific-protocol-6m3gms` @ e569520c
- **UD** = `claude/upbeat-davinci-lmgylr` @ 9e91e1cb
- **DE** = `claude/dazzling-edison-5c0ijv` @ 8515047a
- **SX** = `simplx` @ 1b6a7925

הערה על האובייקט, כפי שהענפים עצמם כותבים אותו:
- B2, ‏REPORT_DIRECTION: המצב s(d) = (x, Abc) על D, ‏|D| = 16,273,488 (`branch2_direction_report/build_direction_disposition.py:2`, `REPORT_DIRECTION.md:184`). כלומר 𝒟 = {(x,C)}.
- B2, ‏s11_corrected / s11_questions: ‏"D = {s ∈ ℤ≥0⁷ : Σs = 31} × {1, …, 7}" (`s11_corrected/PROTOCOL_ORDERED.md:4`, `s11_corrected/s11_corrected_analysis.py:1`). זה הקידוד 31Δ_6×{1..7}. ב-`PROTOCOL_PER_QUESTION.md:1` נוסף גם הגורם {שלישי, שבת}.
- UD, ‏DE ו-SX: ‏"D = Δ × [7] × W" (`simplx/code/s04_lattice_closure.py:68` ב-DE וב-SX; `simplx/CHECKLISTS.md:9` בשלושתם). כלומר 31Δ_6×{1..7}×{שלישי, שבת}.

---

## 1. B2 – claude/branch2-scientific-protocol-6m3gms

### DS – מערכות דינמיות בדידות
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| DS-M1 (f(A) ⊆ A) | "f צריכה לקיים f(D) ⊆ D"; ‏"F(D) ⊆ D" | REPORT_DIRECTION.md:49; s11_corrected/PROTOCOL_ORDERED.md:30 |
| DS-M1 | ‏"μ = 38 − x נשאר בתוך 1..37" | branch2_direction_report/direction_disposition_2287.csv:991 |
| DS-M3 (מחזוריות) | "מבנה המחזורים של f על D"; ‏"פירוק למחזורים"; ‏"מחזור נמדד במדויק" | REPORT_DIRECTION.md:51, 93, 123 |
| DS-M3 | "max pre-period"; ‏"max period"; ‏"maps phi:[7]->[7]" | branch2_direction_report/facts_symmetry_operators.py:73 |
| DS-M3 | "M (המחזור המרבי) = ⌊span/2⌋" | spec_v3/SPEC_v3.md:62 |
| DS-M3 | "Exact minimal period of the gap word and of Abc" | spec_v2/SPEC_v2_CHECKS.md:656 |
| DS-M4 (נקודת שבת) | "fixed points f(z)=z" | direction_disposition_2287.csv:508 |
| DS-M5 (צמידות) | "מוסכמת קידוד: … φ∘f∘φ⁻¹" | s11_corrected/PROTOCOL_PER_QUESTION.md:301 |
| DS-M6 (ליפשיץ) | "M_inc singular values" | direction_disposition_2287.csv:1258 |
| DS-C1 (כלל המעבר) | "state-to-state transition function"; ‏"f: V->V" | branch2_direction_report/build_direction_disposition.py:2 |
| DS-C1 | "פונקציית המעבר" | s11_corrected/PROTOCOL_PER_QUESTION.md:34 |
| DS-C1 | "s⁺ = A·s + b" (אפיני מעל ℤ על s) | s11_corrected/PROTOCOL_PER_QUESTION.md:62 |
| DS-C1 | "x_{t+1} = a x_t + b over Z_37 (AGL(1,37))"; ‏"x_{t+1} = (x_t meet u) join v" | spec_v2/SPEC_v2_CHECKS.md:702, 725 |
| DS-C3 (תחום מותר) | "D_eff"; ‏"Delta_eff" | direction_disposition_2287.csv:1073–1077 |
| DS-C4 (איטרציות) | "עקביות של איטרציות f^a∘f^b = f^(a+b)"; ‏"דגימה לא אחידה של מסלול" | REPORT_DIRECTION.md:96, 58 |
| DS-C4 | "largest orbit of (S7 on s) x (S7 or AGL(1,7) on c)" | facts_symmetry_operators.py:61 |
| DS-C6 (ליאפונוב / שימור) | "קבוצות רמה וחוקי שימור"; ‏"φ(s(d′)) = φ(s(d)) + δ" | s11_corrected/PROTOCOL_ORDERED.md:31 |
| DS-C6 | "חוק שימור דינמי: φ∘f = φ" | s11_corrected/PROTOCOL_PER_QUESTION.md:346 |
| DS-C6 | "קבוצת רמה: L = φ⁻¹(a) ⊊ D" | s11_corrected/PROTOCOL_PER_QUESTION.md:77 |
| DS-C6 | "level sets L = phi^{-1}(v)" | s11_questions/s11_operator_tests.py:4 |
| DS-C6 | "identities vs conservation laws" | facts_symmetry_operators.py:1 |
| DS-K1 | "בדיקה ש־F(D) ⊆ D" | s11_corrected/PROTOCOL_ORDERED.md:30 |
| DS-K2 | "exact membership test"; ‏"Every S11 record lies in D" | spec_v2/SPEC_v2_CHECKS.md:400, 411 |
| שונות DS | "הגרף הפונקציונלי"; ‏"דרגת יציאה 1"; ‏"דרגת כניסה 1"; ‏"הפיכות" | REPORT_DIRECTION.md:73, 77, 178 |

### PG – פוליטופים, גאומטריה בדידה, נקודות סריג
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| PG-M5 (נקודות סריג) | "Delta = lattice points of 6-simplex {g in Z^7: g>=0, sum g = 31}" | direction_disposition_2287.csv:90 |
| PG-M5 | "simplex lattice points"; ‏"S7 acts on slack coordinates: maps the lattice-point set onto itself" | facts_symmetry_operators.py:10, 16 |
| PG-M5 | "simplex_lattice_points" | s11_questions/s11_questions_space.py:23 |
| PG-M5 / PG-M6 | "Ehrhart: lattice points L(t) = C(t+6,6); L(31) = C(37,6)" | spec_v2/SPEC_v2_CHECKS.md:334 |
| PG-M6 | "נוסחת ארהארט לסימפלקס" (כתיב "ארהארט") | direction_disposition_2287.csv:897 |
| PG-M6 | "Continuous volume 31^6/6! is NOT a size of the system"; ‏"נפח הסימפלקס 31^6/6!" | spec_v2/SPEC_v2_CHECKS.md:334; direction_disposition_2287.csv:960 |
| PG-C1 | "H-representation Hx <= b (7 rows)" | direction_disposition_2287.csv:123 |
| PG-C1 / PG-M1 | "exactly 7 vertices; each is a lattice point of Delta" | direction_disposition_2287.csv:126 |
| PG-C5 | "שריג הסימפלקס"; ‏"symmetry group of the simplex" | s11_corrected/PROTOCOL_PER_QUESTION.md:1; facts_symmetry_operators.py:1 |
| PG-C6 | "closed form + exhaustive enumeration"; ‏"exhaustive enumeration" | spec_v2/SPEC_v2_CHECKS.md:227; branch2_protocol_review/verify_report_claims.py:3 |
| PG-C6 | "במנייה מלאה" | REPORT_DIRECTION.md:184 |

### CO – אופטימיזציה קומבינטורית ואלגוריתמים
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| CO-M2 | "שמורות: מרחב האפס של φ(s(d)) − φ(s(d′)) = c·(d − d′)" | REPORT_DIRECTION.md:183 |
| CO-M3 (slack) | "slack(X)"; ‏"s >= 0 with sum s = 31" | facts_symmetry_operators.py:7, 9 |
| CO-M3 | "slack map Delta -> {g>=0, sum=31}"; ‏"slack of row j of Hx<=b equals g'_j" | direction_disposition_2287.csv:92, 124 |
| CO-M3 | "S = A_gap·x + b_slack"; ‏"from_slack(slack(A)) = A" | direction_disposition_2287.csv:810, 159 |
| CO-M3 | "slack L1" | spec_v2/SPEC_v2_CHECKS.md:794 |
| CO-M3 | "7-subset with a marked element: slack over 8 parts, sum N-7" | s11_corrected/facts/d_weekday_facts.py:21 |
| CO-C3 | "Det(X_coord[0:7, 0:7])"; ‏"דטרמיננטה 41,688 של תת־מטריצה 7×7" | direction_disposition_2287.csv:871, 956 |
| CO-K3 | "|Delta| = C(37,6)"; ‏"|D| = 7*C(37,6)" | direction_disposition_2287.csv:168–169 |
| CO-K3 | "counting bound: at most 2^-10 of all sequences in D^n" | spec_v2/build_spec.py:11 |
| CO-K3 | "distinct states on an orbit <= max pre-period + lcm(periods)" | facts_symmetry_operators.py:74 |
| CO-K3 | "log₂ C(37,6) = [קוד ל־j] + log₂ C(6,j) + log₂ C(31,6−j)" | spec_v2/SPEC_v2.md:97 |

---

## 2. UD – claude/upbeat-davinci-lmgylr

### DS
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| DS-C1 | "פונקציית המעבר ו־w" | simplx/CHECKLISTS.md:49 |
| DS-C1 | "polynomial ("affine of degree d") transition laws, d = 1..7"; ‏"a law of degree <= d … reproduces ALL n observed transitions" | simplx/s04_affine_degrees.py:1, 15 |
| DS-C1 | "calendar identity w' = w + (day gap) mod 7 … on every transition" | simplx/s03_weekday.py:4 |
| DS-C3 / DS-K1 | "cross-boundary transitions whose target is NOT in the domain of the source regime" | simplx/s01_regimes.py:108 |
| DS-M3 | "8.3 מחזוריות של f: האם מצב כלשהו חוזר במסלול הנצפה של S11" | simplx/CHECKLISTS.md:85 |
| DS-M3 / DS-C4 | "Promotion, Rowmotion ושיקוף" | simplx/CHECKLISTS.md:80 |
| DS-C4 | "הומומסיה, כלומר ממוצע לאורך מסלול מול ממוצע גלובלי"; ‏"אם אין מסלול סגור שנצפה" | simplx/CHECKLISTS.md:87, 89 |
| DS-C6 | "בלבול בין אילוץ לחוק שימור … חוק שימור הוא h(f(p)) = h(p)" | simplx/CHECKLISTS.md:128 |
| DS-C6 | "קבוצת רמה ואי־קביעות: |L| מדויק בספירה" | simplx/CHECKLISTS.md:95–96 |
| DS-M5 | "מורפיזם, כלומר שימור (תכונה של f ולא של המרחב)"; ‏"הומומורפיזם של שריגים" | simplx/CHECKLISTS.md:54, 56 |

### PG
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| PG-M5 | "נקודות השריג של הסימפלקס, כלומר וקטור המרווחים s" (כתיב "שריג") | simplx/CHECKLISTS.md:9 |
| PG-M3 / CO-M3 | "שפת הסימפלקס: כמה מצבים נצפו על כל פאה s_i = 0" | simplx/CHECKLISTS.md:38 |
| PG-M3 | "boundary (faces s_i = 0) occupancy"; ‏"face = {s{i}=0}" | simplx/s02_space_S11.py:6, 79 |
| PG-M1 / PG-C1 | "affine dimension of Delta (7 vertices 31*e_i, in Z^7)" | simplx/s02_space_S11.py:54 |
| PG-C6 | "|Delta| by enumeration … C(37,6) … C(31+6,6)" | simplx/s02_space_S11.py:27 |
| PG-M5 | "number of points {t in Z>=0^6 : sum t <= 31} = C(37,6)" | simplx/s02_space_S11.py:43 |
| PG-M5 | "observed S11 states by number of zero gaps (0 = interior)" | simplx/s02_space_S11.py:82 |

### CO
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| CO-M4 | "W unimodular (m x m)" | simplx/lib.py:267 |
| CO-C3 | "Invariant factors of an integer matrix (Smith normal form diagonal)" | simplx/lib.py:265 |
| CO-C3 | "HNF of the difference lattice {e_i - e_0}" | simplx/s02_space_S11.py:58 |
| CO-K3 | "אסור … מודל הסתברותי … כל טענה נבחנת באלגברה מדויקת: … ספירה מדויקת, או דוגמה נגדית" | simplx/CHECKLISTS.md:11 |

---

## 3. DE – claude/dazzling-edison-5c0ijv

### DS
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| DS-C1 | "A discrete dynamical system is a triple (T, D, F): … transition F: D -> D" | simplx/code/q00_boundaries.py:2 |
| DS-C1 | "מושא המחקר הוא פונקציית המעבר f: D → D" | simplx/answers/ANSWERS_STRUCTURE.md:38 |
| DS-C1 | "polynomial MAP p_{t+1} = F(p_t) fitted per target coordinate" | simplx/audit/audit_inventory.py:154 |
| DS-C1 | "S11: חוק מעבר פולינומי מעל ℚ, מעלה 2 מול מעלה 3"; ‏"אין חוק מעבר פולינומי מדויק ממעלה ≤ 3" | simplx/deg23/REPORT_deg23.md:1, 50 |
| DS-C1 | "מעלות 3–7 לא נבדקו כאן כחוק מעבר" | simplx/decisions/DECISIONS.md:26 |
| DS-C1 / DS-K1 | "הצורה f(s,C,w) = (f_s, f_C, w̄)"; ‏"460 מעברים יוצאים מ־W, ושם f אינה מוגדרת" | simplx/REPORT.md:66 |
| DS-M3 | "מחזורים באורך קבוע: … אין אף זוג (t, L) עם p_(t+L) = p_t" | simplx/REPORT.md:148 |
| DS-M3 | "F^37 = id on all of Delta" | simplx/code/c04_homomesy.py:73 |
| DS-M3 | "smallest period P <= n/2 of the weekday sequence" | simplx/code/s03_time_claims.py:55 |
| DS-C4 | "Row orbit lengths"; ‏"lcm (order) divides 6+b"; ‏"Row^k (k = 1..37)" | simplx/code/c03_promotion.py:95; simplx/REPORT.md:145 |
| DS-C4 | "המסלול הנצפה p₁ → p₂ → … → p₁₇₄₉"; ‏"אין מסלול סגור" | simplx/answers/ANSWERS_STRUCTURE.md:40, 54 |
| DS-C4 | "homomesy: the average of a statistic g over EVERY orbit of f" | simplx/code/c04_homomesy.py:1 |
| DS-M5 / DS-K3 | "orbit-length multiset Row … vs Pro … (conjugate maps must agree)" | simplx/code/c03_promotion.py:99 |
| DS-M5 | "the factor '{1..7}' is NOT the same object in S11 and in S1,S3..S8" | simplx/code/s02_spaces.py:81 |
| DS-C6 | "weighted conservation law: sum_i a_i (v_i(t+1) - v_i(t)) == k (mod m)" | simplx/code/c02_modular.py:3 |
| DS-C6 | "Phi(p_{t+1}) - Phi(p_t) = k … (weighted conservation / constant drift)" | simplx/code/c01_poly.py:5 |
| DS-C6 | "K2 level set & indeterminacy: … the set L(p) of successors it allows" | simplx/code/c05_criteria.py:4 |
| DS-C6 | "שמורות סקלריות של המסלול"; ‏"היעדר שמורה סקלרית איננו היעדר חוק מעבר" | simplx/audit/AUDIT_REPORT.md:114, 82 |
| DS-K1 | "R2 images inside Delta x [7]: … holds by construction" | simplx/code/q09_closure.py:36 |
| DS-K1 | "boundary transitions: is the image … inside D_s? is the preimage inside D_{s+1}?" | simplx/code/s02_spaces.py:112 |

### PG
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| PG-M5 | "Δ הוא קבוצת נקודות השריג של הסימפלקס 31·Δ₆: קוסט של סריג השורשים A₆" | simplx/REPORT.md:80 |
| PG-M5 | "Δ = {s ∈ ℤ≥0⁷ : s₀ + … + s₆ = 31} … נקודות השריג של הסימפלקס המנופח 31·Δ₆" | simplx/answers/ANSWERS_STRUCTURE.md:26 |
| PG-M5 | "D = Delta x [7] x W. Only Delta carries simplex lattice points" | simplx/code/s04_lattice_closure.py:68 |
| PG-M5 | "lattice points {s in Z>=0^7 : sum s = N-K} enumerated" | simplx/coords/k02_space.py:44 |
| PG-M3 | "z = number of nonzero coordinates | … C(7,z)*C(30,z-1) | face dimension z-1" | simplx/code/s04_lattice_closure.py:26 |
| PG-M3 / CO-M3 | "נקודות על כל פאה s_i = 0: 376,992 לכל i"; ‏"על שפת הסימפלקס: 1,304 מצבים" | simplx/answers/ANSWERS_STRUCTURE.md:68, 94 |
| PG-M1 / PG-C1 | "קודקודים: 7 (הנקודות 31·e_i)" | simplx/answers/ANSWERS_STRUCTURE.md:66 |
| PG-C1 | "a k-simplex is the convex hull of k+1 affinely independent points"; ‏"convex combination of that factor's vertices" | simplx/coords/k04_simplex.py:2, 7 |
| PG-C5 | "the week factor alone {(3,4),(4,3)}: … it IS a 1-simplex" | simplx/coords/k04_simplex.py:75 |
| PG-C5 | "D = שני עותקים זרים של L(6,31) × שרשרת(7)" | simplx/REPORT.md:82 |
| PG-K2 | "Delta is a set of INTEGER points: Delta subset Z^7 subset Q^7" | simplx/decisions/d04_Q.py:2 |

### CO
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| CO-M3 | "התנהגות f על פאות השפה s_i = 0"; ‏"behaviour of f at the boundary faces s_i = 0" | simplx/audit/AUDIT_REPORT.md:74; simplx/audit/audit_inventory.py:158 |
| CO-M3 | "וקטור המרווחים s" | simplx/CHECKLISTS.md:9 |
| CO-C1 | "גרף הצעדים s → s + e_i − e_j"; ‏"move graph s -> s+e_i-e_j" | simplx/REPORT.md:80; simplx/code/q08_lattice.py:21 |
| CO-C3 | "Exact determinant of a square integer matrix (Bareiss)" | simplx/code/alg.py:132 |
| CO-C3 | "Invariant factors d_1 | d_2 | … (via determinantal divisors of a lattice basis)"; ‏"Smith normal form over Z" | simplx/code/alg.py:153, 1 |
| CO-C3 | "det(Gram) = … (covolume^2 of A6 in its hyperplane; equals 7)" | simplx/code/s04_lattice_closure.py:19 |
| CO-C3 | "תעודות Bareiss: הדטרמיננטה שונה מאפס" | simplx/deg23/REPORT_deg23.md:31 |
| CO-K3 | "interior points (all s_i >= 1) = C(30,6)"; ‏"formula 21*C(36,6)" | simplx/code/s04_lattice_closure.py:33, 32 |
| CO-K3 | "|Δ| = C(37,6) = 2,324,784" | simplx/answers/ANSWERS_STRUCTURE.md:64 |
| CO-K3 | "Delta <-> 6-subsets of Z/37: distinct subsets … = C(37,6)" | simplx/decisions/d03_mod_L31.py:32 |

---

## 4. SX – simplx

תיקיית `simplx/` ב-SX חופפת ברובה לזו של DE. ‏DE מכילה 80 קבצים נוספים או שונים, למשל `deg23/`, ‏`weighted/`, ‏`structure/`, ‏`unified/`, ‏`foundations/`. ‏ההפניות למטה נבדקו ב-SX עצמו.

### DS
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| DS-M3 | "מחזורים באורך קבוע: מופרך … p_(t+L) = p_t" | simplx/REPORT.md:148 |
| DS-M3 | "pairs (t, L), 1 <= L <= n-1, with p_(t+L) = p_t" | simplx/code/c03_promotion.py:155 |
| DS-C4 / DS-M3 | "Rowmotion: מופרך … אורכי מסלול [37]" | simplx/REPORT.md:145 |
| DS-M5 | "AW: affine reflections of the A6 lattice: r_{ij,k}(s) = s - (s_i - s_j - k)(e_i - e_j)" | simplx/code/c03_promotion.py:12 |
| DS-M5 | "שיקוף אפיני: מופרך. מבין 5040 האוטומורפיזמים של סריג Δ" | simplx/REPORT.md:147 |
| DS-C4 | "homomesy: the average of a statistic g over EVERY orbit of f"; ‏"its orbit is known only along the observed segment" | simplx/code/c04_homomesy.py:1, 5 |
| DS-C6 | "weighted conservation law" | simplx/code/c02_modular.py:3 |
| DS-C6 | "TAUTOLOGY vs LAW" | simplx/code/c02_modular.py:6 |
| DS-C6 | "Phi(p_{t+1}) - Phi(p_t) = k" | simplx/code/c01_poly.py:5 |
| DS-C6 | "K2 level set & indeterminacy"; ‏"weighted conservation sum a_i s_i == k (mod m)" | simplx/code/c05_criteria.py:4, 95 |
| DS-C1 | "מעלות 3–7 לא נבדקו כאן כחוק מעבר" | simplx/decisions/DECISIONS.md:26 |

### PG
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| PG-M5 | "Δ הוא קבוצת נקודות השריג של הסימפלקס 31·Δ₆" | simplx/REPORT.md:80; simplx/code/q08_lattice.py:40 |
| PG-M5 | "Δ = {s ∈ ℤ≥0⁷ : s₀ + … + s₆ = 31}" | simplx/answers/ANSWERS_STRUCTURE.md:26 |
| PG-M5 | "ι_Z: s ∈ ℤ⁷ … Δ ⊂ ℤ≥0⁷" | simplx/answers/ANSWERS_STRUCTURE.md:101 |
| PG-M1 / PG-C1 | "קודקודים: 7 (הנקודות 31·e_i)" | simplx/answers/ANSWERS_STRUCTURE.md:66 |
| PG-M3 | "face dimension z-1" | simplx/code/s04_lattice_closure.py:26 |
| PG-M5 | "ℤ≥0⁷ (Σ = 31) × [7]" | simplx/decisions/DECISIONS.md:9 |
| (S1–S8) | "s ∈ ℤ≥0⁸ (או g ∈ ℤ>0⁸)", ‏"c ∈ ℤ₈": מידות של משטרים S1–S8 (אובייקט אחר) | simplx/answers/ANSWERS_STRUCTURE.md:32 |

### CO
| מסנן | איך המאגר כותב אותו | קובץ:שורה |
|---|---|---|
| CO-C3 | "Exact determinant … (Bareiss)"; ‏"Smith normal form over Z"; ‏"Hermite basis and Smith invariants" | simplx/code/alg.py:132, 1, 105 |
| CO-C3 | "det(Gram) … equals 7" | simplx/code/s04_lattice_closure.py:19 |
| CO-K3 | "interior points (all s_i >= 1) = C(30,6)" | simplx/code/s04_lattice_closure.py:33 |
| CO-C1 | "גרף הצעדים s → s + e_i − e_j" | simplx/code/q08_lattice.py:41 |

---

## 5. מקור כל כינוי במילון (A3_dictionary.json)
| filter_id | כינוי | קובץ:שורה (ענף) |
|---|---|---|
| DS-M1 | f(D) ⊆ D; ‏F(D) ⊆ D | REPORT_DIRECTION.md:49; PROTOCOL_ORDERED.md:30 (B2) |
| DS-M3 | p_(t+L) = p_t | simplx/REPORT.md:148 (DE, SX) |
| DS-M3 | F^37 = id | simplx/code/c04_homomesy.py:73 (DE) |
| DS-M3 | lcm (order) divides | simplx/code/c03_promotion.py:95 (DE) |
| DS-M4 | f(z)=z | direction_disposition_2287.csv:508 (B2) |
| DS-M5 | conjugate maps must agree | simplx/code/c03_promotion.py:99 (DE) |
| DS-K3 | conjugate maps must agree | simplx/code/c03_promotion.py:99 (DE) |
| DS-C1 | פונקציית המעבר | PROTOCOL_PER_QUESTION.md:34 (B2); CHECKLISTS.md:49 (UD) |
| DS-C1 | f: D → D; ‏F: D -> D | ANSWERS_STRUCTURE.md:38; q00_boundaries.py:2 (DE) |
| DS-C1 | s⁺ = A·s + b | PROTOCOL_PER_QUESTION.md:62 (B2) |
| DS-C1 | transition laws | simplx/s04_affine_degrees.py:1 (UD) |
| DS-C1 | חוק מעבר פולינומי | simplx/deg23/REPORT_deg23.md:1 (DE) |
| DS-C4 | Row^k; ‏Pro^k | simplx/REPORT.md:145–146 (DE) |
| DS-C4 | f^a∘f^b = f^(a+b) | REPORT_DIRECTION.md:96 (B2) |
| DS-C4 | אין מסלול סגור | ANSWERS_STRUCTURE.md:54 (DE) |
| DS-C6 | קבוצת רמה; ‏קבוצות רמה; ‏level set; ‏level sets | PROTOCOL_PER_QUESTION.md:77; PROTOCOL_ORDERED.md:31; s11_operator_tests.py:4 (B2); c05_criteria.py:4 (DE) |
| DS-C6 | φ∘f = φ | PROTOCOL_PER_QUESTION.md:346 (B2) |
| DS-C6 | h(f(p)) = h(p) | simplx/CHECKLISTS.md:128 (UD) |
| DS-C6 | חוק שימור דינמי | PROTOCOL_PER_QUESTION.md:346 (B2) |
| DS-C6 | שמורה סקלרית; ‏שמורות סקלריות | AUDIT_REPORT.md:82, 114 (DE) |
| DS-C6 | constant drift | simplx/code/c01_poly.py:5 (DE) |
| DS-K1 | images inside Delta x [7] | simplx/code/q09_closure.py:36 (DE) |
| DS-K1 | בדיקה ש־F(D) ⊆ D | PROTOCOL_ORDERED.md:30 (B2) |
| DS-K1 | target is NOT in the domain | simplx/s01_regimes.py:108 (UD) |
| DS-K2 | Every S11 record lies in D | SPEC_v2_CHECKS.md:400 (B2) |
| PG-M3 | פאה s_i = 0; ‏boundary faces s_i = 0; ‏faces s_i = 0 | CHECKLISTS.md:38; s02_space_S11.py:6 (UD); audit_inventory.py:158 (DE) |
| PG-M3 | שפת הסימפלקס | CHECKLISTS.md:38 (UD); ANSWERS_STRUCTURE.md:94 (DE) |
| PG-M5 | נקודות השריג; ‏נקודות שריג; ‏שריג הסימפלקס; ‏31·Δ₆; ‏ℤ≥0⁷ | CHECKLISTS.md:9 (UD); REPORT.md:80 (DE); PROTOCOL_PER_QUESTION.md:1 (B2); ANSWERS_STRUCTURE.md:26 (DE) |
| PG-M6 | ארהארט | direction_disposition_2287.csv:897 (B2) |
| PG-C1 | Hx <= b; ‏Hx ≤ b | direction_disposition_2287.csv:123 (B2) |
| PG-C1 | convex combination; ‏31*e_i; ‏31·e_i | k04_simplex.py:7 (DE); s02_space_S11.py:54 (UD); ANSWERS_STRUCTURE.md:66 (DE) |
| PG-C6 | מנייה מלאה; ‏במנייה מלאה; ‏במיצוי; ‏brute force | REPORT_DIRECTION.md:184 (B2); REPORT.md:153 (DE); s04_lattice_closure.py:26 (DE) |
| CO-M3 | וקטור המרווחים; ‏from_slack; ‏slack L1 | CHECKLISTS.md:9 (UD); direction_disposition_2287.csv:159; SPEC_v2_CHECKS.md:794 (B2) |
| CO-C1 | גרף הצעדים; ‏move graph; ‏s → s + e_i − e_j | REPORT.md:80; q08_lattice.py:21 (DE) |
| CO-C3 | Smith normal form; ‏invariant factors; ‏determinantal divisors; ‏det(Gram); ‏HNF | alg.py:1, 153; s04_lattice_closure.py:19 (DE); lib.py:265; s02_space_S11.py:58 (UD) |
| CO-K3 | distinct states on an orbit <= | facts_symmetry_operators.py:74 (B2) |
