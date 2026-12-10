# דוח 5 — טבלאות: כפילויות, סתירות והכרעות, גרסאות שהוחלפו, הכרעות סותרות, כיסוי

> **אובייקט:** S11 · N=37 · K=7 · k₆=6 · |𝒟|=16,273,488 · Q=36·Δ₇ · abc הוא איבר יחד עם QWERTY · אין ממצאים על K=31 או K=36.

## א. הכרעות הרכז (שלב 5): סתירות שנותרו "אמיתיות" אחרי המיפוי

מקור כל הכרעה מצוין בעמודה הימנית: הגדרה, תיקון רשום, או בדיקה נקודתית.

| # | הסתירה | ההכרעה | מקור ההכרעה |
|---|---|---|---|
| T2-41 | תחילת S11: 03.03.2011 (GR:112) או 2011-03-05 (R:39) | **הרשומה הראשונה של S11 היא 05/03/2011, מזהה 2234.** בקובץ הגולמי אין רשומה בתאריך 03/03/2011. הרשומה הקודמת, 01/03/2011 (מזהה 2233), כוללת C=8, ולכן שייכת למשטר הקודם עם K=8. מ־2234 עד 3982 יש 1,749 רשומות, כמו בשני המקורות. "03.03.2011" הוא תווית גבול בין רשומות, לא רשומה. | בדיקה נקודתית בנתון הגולמי: Sheet1, שורות 1751–1752 בקובץ sha256 92ef2eb4…4c3a.xlsx |
| T2-42 | CHECKLIST.md: שורה 14 אומרת "בודק הכיסוי עדיין לא נבנה (Q.3)", ושורה 251 מסמנת ✔ | **המאגר עצמו כבר הכריע.** שורה 14 היא נוסח כלל הסימון, שנכתב לפני הבנייה. שורה 251 רושמת את פריט Q.3 כבנוי, והקובץ `agent2_examiner_package/final_pipeline/scripts/check_coverage.py` קיים באותו ענף (R1-blind). המצב המאוחר הוא ✔. | תיקון רשום, מאומת בקיום הקובץ |
| T2-40 | מספר הגדלים: SPEC_CONFLICT:53 אומר "49 משתנים ו־7", ו־investigation8_v4 אומר 27 גדלי סדר ו־29 תלויי-סריג | **המאגר עצמו כבר הכריע.** SPEC_CONFLICT.md שורה 54 (פריט 15) מסמן "⚠ המספרים 49 ו־7 לא תואמים את v4 (27 ו־29). הם כנראה מגרסה אחרת (v2 או v3), שלא נמסרה". v4 קיים במאגר (investigation8_v4/SUMMARY.md:144: סיווג 56 גדלים, מתוכם 27 של סדר בלבד ו־29 תלויי-סריג), ולכן הוא הגרסה התקפה. 49/7 נשאר כגרסה שאינה במאגר. | תיקון רשום + הגרסה הקיימת |

## ב. תיקונים שהמאמת העצמאי החיל על המרשם
- **מה נבדק:** 147 טענות מול קובץ ושורה. 87 מהן מרכזיות ו־60 נדגמו אקראית (seed 7).
- **התוצאה:** 0 ערכים שגויים ו־15 תיקוני שורה או קובץ. התיקונים רשומים בעמודת "קובץ:שורה" בדוחות 1–3 בתבנית "[מאמת: …]".
- **הזרקה (x,C)→Q:** חח"ע רק עם סימון המיקום (m,j). בלי הסימון יש 10,898,616 תמונות.
- **Aut:**
  - המקור הראשוני, טענה 11.6, קובע Aut(D)={id}.
  - ℤ₂×ℤ₂=⟨μ_x,μ_K⟩ היא חבורת ההעתקות, ולא חבורת אוטומורפיזמים.
  - הניסוח "חבורת אוטומורפיזם+אנטי-אוטומורפיזם = ℤ₂×ℤ₂" במקור הנגזר סותר את 11.6. הנכון הוא ℤ₂.
- **הוסר מהגוף:** M-B148, הפונקציונל T_geo. זה כיול סטטיסטי, מחוץ לשלושת התחומים.
- **שורות של Δ (x בלבד) שהועברו:** 48 שורות שהשאיר A1 ו־10 שהשאיר A2 עברו לאובייקטים אחרים (M-O) לפי כלל ההיקף.

## ג. שני מקורות, מספרים שונים: עובדות נכונות על אובייקטים או ספים שונים (תמצית)

| נושא | מקור א' | מקור ב' | מה שונה |
|---|---|---|---|
| |D_eff| | 16,202,683 | 16,242,723 | מערכת ספים: המפרט (Q≤23, 41≤Σ≤182, Abc∉{R,T,y}) מול R1 (Q≤24, 39≤Σ≤187, Abc∉{T,y}) |
| מצבי S11 שעוברים | 1,743 | 1,749 | אותן שתי מערכות ספים. ה־1,743 ב־R1/outputs/11.8 מונה את μ(S11) |
| תמונות של 𝒟 ב־Q | 16,273,488 | 10,898,616 | עם סימון המיקום j מול בלעדיו |
| Lip(Φ) | ≤1 | 2 sin(7π/16)≈1.9616 | נורמה: L₁ מול L₂ |
| ייצוג 𝒟 | 36·Δ₇ | 31Δ₆×{1..7} | קידוד אחר של אותן נקודות. הקנוני לפי המאגר הוא 36·Δ₇ (festive-brown CORRECTIONS #4) |
| T_can | (z+1) mod |𝒟|: מסלול יחיד | הזזת ערכים: 62,832 מסלולים באורך 259 | שתי העתקות שונות באותו שם |
| Aut | {id} | ℤ₂×ℤ₂ | חבורת אוטומורפיזמים מול חבורת ההעתקות ⟨μ_x,μ_K⟩ |
| ליבה K לא שמורה (243/1,640) | — | — | האובייקט הוא בסיס השעון ℤ/7×H על S1–S11, לא 𝒟 |
| קמירות שריגית של I ב־N=37 | "לא נבדק" (festive-brown) | S=P₁₂₈∩Λ מוכח (ענפים אחרים) | הבדל בכיסוי בין ענפים, לא בערך |
| הכרעת Θ | NOT A / A / B / C | — | כלל ספירה שונה וגרסה שונה (T4) |

---


# M — מיפוי חוצה-ענפים: טבלאות T1–T8

## אישורים
- "אני מאשר: אשתמש רק בשפה ובפורמליזם של שלושת התחומים כפי שהוגדרו, ללא תיאור ביצוע טכני."
- "אני מאשר: האובייקט הוא S11 (S1–S11), N=37, K=7, k_6=6, |𝒟|=16,273,488, Q=36·Δ_7; abc הוא איבר יחד עם QWERTY; לא אציג ממצאים על K=31 או K=36."
- "אני מאשר: לא אעבוד מהזיכרון; כל טענה מעוגנת בקובץ ובשורה."

## מקור והיקף
- **הקלט:** הפלטים של ששת סוכני הענפים בלבד, כלומר A1..A6_claims.tsv, ‏A1..A6_report.md ו־A1..A6_files.tsv. המטא-דאטה נלקחה מ־groups.json, ‏duplicates_by_content.tsv, ‏branch_base.tsv וממניפסטי הסוכנים. את עמודת הענפים העשרתי לפי העמודה all_branches של המניפסט.
- **הרישום המאוחד:** ‏`M_registry.tsv` מכיל **246 שורות**, שהתקבלו ממיזוג 486 טענות של הסוכנים:
  - **193 שורות גוף:** 𝒟 ו־Q=36·Δ_7 על S11, ‏S1–S11 כאוכלוסייה משנית.
  - **53 שורות מחוץ לגוף:** אובייקט אחר, קידוד אחר, אוכלוסייה אחרת, נורמה אחרת או מצב מורחב.
  - מזהי M-B### מסמנים שורות גוף, ומזהי M-O### מסמנים שורות מחוץ לגוף. העמודה merged_from מפרטת את מזהי הסוכנים שמוזגו לכל שורה.
- **כללי התחום של הרכז שהוחלו:**
  - **(א)** הגוף מכיל רק טענות על Q=36·Δ_7 ועל 𝒟, כלומר x יחד עם C, ‏abc∈QWERTY.
  - **(ב)** כל טענה שהאובייקט שלה הוא Δ של x בלבד הועברה ל־M-O. זה כולל 31·Δ_6, ‏|Δ|=C(37,6), ‏L(31), ‏Vol=31⁶/6!, ‏ΣG=36 של x לבדו, E_supp, הסריג (Δ,≤), מוביוס, μx על Δ, הפרעות ±e_k ודירוג colex של x.
    - **הערה:** בפועל היו כאלה **48 טענות של A1** ו־**10 של A2**, ולא כ־5 בלבד. A1 השאיר בגוף את כל שכבת P⊂ℝ⁶. A2 השאיר בגוף מטריקות על x שבהן abc נמדד בנפרד (d_eq), חוקי GF(p) על x/S/b, ‏Schönheim, ‏van der Waerden על ביטי השייכות, וסדר הסריג מול הזמן.
  - **(ג)** הקידוד 31Δ_6×{1..7} של 𝒟 נרשם כקידוד אחר, בשורות M-O050..M-O053. הוא אינו בגוף.
  - **(ד)** אין בגוף ממצא על K=31 או K=36 כ־K בפני עצמו.
- **סיווגים נוספים, לפי סעיף 0 בתדריך:**
  - שורות שהאוכלוסייה שלהן היא חלון W328 בלבד הועברו ל־M-O: ‏13 של A2 ו־3 של A4.
  - יחסי L₂ הועברו ל־M-O, כ"נורמה אחרת".
  - המצב המורחב 𝒟×h (|P|=4,442,662,224) הועבר ל־M-O.
  - **SYS (2,505 רשומות של 𝒟 עם K=7, כלומר pre ∪ S11):** נשארה בגוף כאוכלוסייה משנית, לפי A5. ‏A6 רשם את pre∪S11 כאובייקט אחר. ההבדל רשום ב־T2-27.

---

## T1 — כפילויות: אותו ממצא בכמה ענפים ובכמה סוכנים
**התפלגות שורות M לפי מספר הענפים שבהם התוכן מופיע:**

| ענפים | שורות |
|---|---|
| 1 | 114 |
| 2–4 | 74 |
| 5–19 | 31 |
| 20–24 | 27 |

תוכן שמופיע ב־19 עד 24 ענפים כמעט תמיד נובע מקבצים משותפים שהועתקו בין הענפים. בין הקבצים האלה: ‏`MOR_complete_export…zip`, ‏`analysis_scripts/*`, ‏`discrete_combinatorial_system/*`, ו־`R1/data/stage2_colex_formal.csv` (23 ענפים לפי duplicates_by_content). תוכן שמופיע בענף אחד הוא בדרך כלל עבודה ייחודית של הענף. דוגמאות: P₁₂₈ ב־simplex-merge-identity ו־fervent-bell, ‏s11_alphabet ב־festive-brown, ‏simplx/joint ב־simplx.

**שורות שמוזגו מ־2 סוכנים ומעלה (75 שורות).** הטבלה נגזרה מ־M_registry:

| M-id | אובייקט | ערך (מקוצר) | סוכנים | מס' ענפים | ענפים (מקוצר) |
|---|---|---|---|---|---|
| M-B001 | ¦D¦ = ¦Δ¦·¦{1..7}¦ | ‏¦D¦ = 16,273,488 [הגדרה + ספירה מלאה] | A1+A2+A3 (A1-PG-004 ; A2-001 ; A2-075 ; A3-030 ; A3-034) | 20 | 20 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B002 | Q=36·Δ_7 | L(36)=C(43,7)=32,224,114 ; interior C(35,7)=6,724,520 ; boundary 25,499,594 | A3+A4+A5+A6 (A5-004 ; A3-025 ; A4-023 ; A6-001 ; A6-002 ; A3-028) | 5 | 5 ענפים: fervent-bell-fnpcy4, festive-brown-05zgwx, merge-combinatorial-topological-identities-9u7csw, … |
| M-B003 | Q=36·Δ_7 | f-vector (8, 28, 56, 70, 56, 28, 8, 1) | A5+A6 (A5-001 ; A5-002 ; A6-003) | 3 | determined-hamilton-qg6l05, festive-brown-05zgwx, simplex-merge-identity-iilny6 |
| M-B004 | Q=36·Δ_7 ו-∂Q | χ(Q)=1 ; χ(∂Q)=2 (S^6: 2) | A5+A6 (A5-003 ; A6-004) | 2 | festive-brown-05zgwx, simplex-merge-identity-iilny6 |
| M-B008 | שכבות j של S11 מול ¦D_j¦ | מ-2011-03-05 (1,749): 1073 · 526 · 126 · 24 · 0 ; ¦D_j¦: 9,990,681 · 4,836,714 · 1,268,583 · 167,308 · 9,983 | A4+A5 (A4-035 ; A4-034 ; A5-049) | 3 | determined-hamilton-qg6l05, merge-combinatorial-topological-identities-9u7csw, upbeat-brown-osjnq5 |
| M-B010 | P₁₂₈ = conv(Φ(𝒟)) | f_vector [79, 465, 1224, 1775, 1476, 665, 128] ; n_facets 128 ; n_candidates 79 | A5+A6 (A5-017 ; A5-018 ; A6-012) | 3 | admiring-babbage-6frgmj, mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B011 | P₁₂₈ | euler_characteristic 2 ; f0 − f1 + f2 − f3 + f4 − f5 + f6 = 2 | A5+A6 (A5-019 ; A5-020 ; A6-013) | 4 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B012 | S לפי dim F(m) | stratification of S by dim F(m): {0: 79, 1: 3273, 2: 47119, 3: 307199, 4: 985695, 5: 1718866, 6: 3147665, 7: 4 | A5+A6 (A5-034 ; A5-035 ; A6-022) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B013 | פאה מינימלית של m ב-P₁₂₈ | T(m) קבוצת הפאות ההדוקות ; d(m) = 7 − rank(A_{T(m)}) ; F(m) = הקודקודים ההדוקים על כל T(m) ; לנקודה פנימית F(m | A5+A6 (A5-033 ; A5-039 ; A6-014) | 2 | mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B015 | מצבי S11 ב-P₁₂₈ | dim of minimal face distribution: {2: 6, 3: 40, 4: 117, 5: 212, 6: 554, 7: 820} ; states that are vertices of  | A5+A6 (A5-036 ; A5-050 ; A6-035) | 2 | admiring-babbage-6frgmj, fervent-bell-fnpcy4 |
| M-B016 | P₁₂₈: Aut | Aut(P₁₂₈) = {id}: צביעה יציבה דיסקרטית 207/207 ; בין 8! תמורות הקואורדינטות רק הזהות משמרת את S | A5+A6 (A5-053 ; A6-028) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B023 | Q=36·Δ_7 | לא נמצא עבור 36·Δ_7 (קיים רק C(43,7) = 32,224,114 כספירה בודדת; ארהרט/H־rep מופיעים רק לאובייקט 31·Δ_6) | A3+A4 (A3-035 ; A3-036 ; A3-037 ; A3-038 ; A3-039 ; A4-043) | 4 | epic-gauss-vc5clg, merge-combinatorial-topological-identities-9u7csw, upbeat-brown-osjnq5, youthful-lamport-vkt3vv |
| M-B025 | Q=36·Δ_7 | V: 8 vertices 36·e_i ; H: m0+…+m7=36 ; 8 facet inequalities m_i ≥ 0 (facet i = vertices except 36·e_i) ; affin | A5+A6 (A5-008 ; A6-005) | 2 | festive-brown-05zgwx, simplex-merge-identity-iilny6 |
| M-B028 | 𝒟 → 36·Δ_7×[7] | «P5. (x, C) -> (7-subset z of [43], position m): images 16273488 ; distinct images 16273488 ; injective on Del | A3+A5+A6 (A3-026 ; A5-046 ; A6-052) | 4 | determined-hamilton-qg6l05, fervent-bell-fnpcy4, simplex-merge-identity-iilny6, simplx |
| M-B029 | 𝒟 ו-Φ:𝒟→Q | ¦𝒟¦ = 7·C(37,6) = 16,273,488 ; ¦S¦=¦Φ(𝒟)¦ = C(37,7) − C(30,7) + 7·C(36,5) = 10,898,616 | A4+A5+A6 (A5-010 ; A4-024 ; A5-011 ; A6-006) | 5 | 5 ענפים: admiring-babbage-6frgmj, fervent-bell-fnpcy4, festive-brown-05zgwx, … |
| M-B030 | S ⊂ Q, תיאור פנימי | S = { m ∈ Q∩Z^8 : m0 <= 6 ; at most one of m1..m6 is 0 ; if m_t = 0 (1<=t<=6) then m0+...+m_{t-1} <= 6 } | A4+A5 (A5-013 ; A4-028 ; A5-012) | 3 | determined-hamilton-qg6l05, festive-brown-05zgwx, merge-combinatorial-topological-identities-9u7csw |
| M-B031 | סיבי π: f(m)=¦π^{-1}(m)¦ על S | f over S: {1: 6795369, 2: 2992626, 3: 959175, 4: 142100, 5: 9135, 6: 210, 7: 1} ; Psi bijective on D (¦D¦=16,2 | A4+A5+A6 (A5-042 ; A4-026 ; A6-038 ; A5-103) | 4 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, merge-combinatorial-topological-identities-9u7csw |
| M-B032 | תאי הכנסה D_j | ¦D_j¦ = {0: 9990681, 1: 4836714, 2: 1268583, 3: 167308, 4: 9983, 5: 218, 6: 1} ; sum = ¦D¦ | A4+A5+A6 (A5-043 ; A4-027 ; A6-039) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, merge-combinatorial-topological-identities-9u7csw |
| M-B033 | P₁₂₈ (V↔H) | 79 vertices, all in S ; max_violation_over_S 0 ⟹ conv(S)=conv(V) ; vertices: tight normals + sum-row rank 8 | A5+A6 (A5-024 ; A6-009) | 2 | mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B034 | P₁₂₈: משפחות פאות | F1 m_i ≥ 0: 8 ; F2 m₀ ≤ 6: 1 ; F3 Σ_{i∈I} m_i ≥ ¦I¦−1: 50 ; F4 m₀ − Σ_{i∈J}(i−1)m_i ≤ 6 − Σ_J(i−1): 31 ; F5 m₀ | A5+A6 (A6-024 ; A5-025 ; A5-106) | 3 | determined-hamilton-qg6l05, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g |
| M-B035 | P₁₂₈ | pulling triangulation, vertices pulled in lexicographic order: 2,915 simplices ; sum_normalized_volume 3369352 | A5+A6 (A5-028 ; A6-019 ; A5-105) | 4 | determined-hamilton-qg6l05, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B036 | שלד-1 של P₁₂₈ | P_128 edge graph connected, diameter 3 | A5+A6 (A5-044 ; A6-027) | 2 | fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g |
| M-B048 | Aut(Δ,≤), Aut(D) | Aut(Δ, ≤) = {id} (186 איברים בלתי-פריקים, עידון צבעים 186 מחלקות) ; Aut(D) = {id} (192 בלתי-פריקים) ; האנטי-או | A1+A2 (A1-PG-025 ; A2-050 ; A2-033 ; A2-058) | 21 | 21 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B052 | קידוד z על כל 𝒟 | decode_then_encode_mismatches_over_all_D = 0 ; decoded_x_outside_Delta = 0 ; decoded_Abc_outside_1..7 = 0 | A1+A2+A4 (A4-041 ; A1-DS-042 ; A1-DS-059 ; A4-040 ; A2-013) | 23 | 23 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B053 | 𝒟 → 36·Δ_7 בלי סימון | «P4. (x, C) -> 7-subset of [43] WITHOUT the mark: pairs 16273488 ; distinct images 10898616 ; images hit by mo | A3+A4 (A3-027 ; A4-025) | 2 | merge-combinatorial-topological-identities-9u7csw, simplx |
| M-B054 | S_dup = {m: m_i=0 לאיזה 1≤i≤6} (C∈x) | ¦S_dup¦ = 7·C(36,5) = 2638944 ; f = 1 on S_dup ; S_dup ∩ int(P_128) = ∅ (0 points without tight facet) | A2+A5+A6 (A5-041 ; A6-040 ; A6-037 ; A2-018) | 4 | admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, fervent-bell-fnpcy4 |
| M-B055 | P₁₂₈ ∩ Λ | lattice_points_P_cap_Lambda 10898616 ; S_equals_P_cap_Lambda true | A4+A5+A6 (A5-026 ; A4-029 ; A5-027 ; A6-015) | 5 | 5 ענפים: determined-hamilton-qg6l05, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, … |
| M-B058 | P₁₂₈ (128 אי-שוויונות) | every inequality facet-defining (affine rank 6 of its vertices): True ; ridges checked 1330 ; ridges not in ex | A5+A6 (A5-021 ; A5-022 ; A5-107 ; A5-108 ; A6-010 ; A6-011 ; A5-023) | 4 | determined-hamilton-qg6l05, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B059 | טריאנגולציה של P₁₂₈ | sum of ¦det¦ over 2,915 simplices = normalized volume: 33693524850 = 33693524850 | A5+A6 (A5-029 ; A5-030 ; A6-020) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B060 | P₁₂₈ (ארהרט) | interior lattice points = (-1)^7 L(-1) = h*_7: 4688720 ; sum h* = normalized volume 33693524850 ; h*_1 = L(1)  | A5+A6 (A5-031 ; A5-032 ; A6-016 ; A6-017 ; A6-018) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B064 | P מול conv(S) | P ⊋ conv(S): ל-P יש 276 קודקודים, 199 אינם שלמים וכולם מחוץ ל-conv(S) ; P אינו שלם (integral) | A5+A6 (A6-008 ; A6-078 ; A5-104) | 2 | determined-hamilton-qg6l05, simplex-merge-identity-iilny6 |
| M-B066 | אי-השוויון c ≤ y על 𝒟 | the implication fails at exactly one point of D: ((1,2,3,4,5,6),7); the break point is absent from the data | A2+A3+A4 (A4-039 ; A2-010 ; A3-032 ; A3-033) | 22 | 22 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B067 | Φ: (x,C) ↦ y, מטריקת L1 | ‖y − y'‖₁ ≤ ‖x − x'‖₁ + ¦C − C'¦ לכל שני זוגות (למת Monge) | A5+A6 (A6-043 ; A5-081) | 2 | admiring-babbage-6frgmj, simplex-merge-identity-iilny6 |
| M-B068 | Φ על תא הכנסה j (PL) | A_j = Dm P_j (8x7), b_j = [-1,0,0,0,0,0,0,37] ; singular values identical for all 7 cells = 2 sin(kπ/16), k=1. | A5+A6 (A5-079 ; A5-080 ; A6-050) | 4 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B074 | T_can על 𝒟 (קידוד z=7·rank(x)+(C−1)) | T_can(z)=(z+1) mod 16,273,488: מסלול סגור יחיד באורך L=16,273,488 (p=¦𝒟¦) | A1+A2+A4+A6 (A4-001 ; A1-DS-036 ; A2-025 ; A2-029 ; A2-034 ; A2-051 ; A2-059 ; A2-069 ; A2-071 ; A4-002 ; A6-066) | 22 | 22 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B076 | μ_x(x)=−J_rev·x+38·1₆ , μ_K(Abc)=8−Abc על 𝒟=Δ×K | mux_maps_Delta_into_Delta_failures = 0 ; mux_involution_failures = 0 ; muK_involution_failures = 0 ; mux_muK_c | A1+A2+A4 (A4-011 ; A1-DS-038 ; A1-DS-060 ; A2-057 ; A2-072 ; A4-012) | 22 | 22 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B077 | הצמדה של (μ_x,μ_K) דרך הקידוד z | z(μ_x x, μ_K a) = ¦D¦−1−(7·lex(x)+a−1): 0 כשלים על כל 𝒟 | A1+A2+A4 (A4-013 ; A1-DS-043 ; A2-049) | 21 | 21 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B080 | Lip(f) ל-f כלשהי על 𝒟 / Q | לא נמצא בקבצי A4 חישוב של sup d(f(x),f(y))/d(x,y) או טענת אי-התרחבות על 𝒟 או על 36·Δ_7 | A3+A4 (A4-021 ; A3-019 ; A3-020) | 4 | epic-gauss-vc5clg, merge-combinatorial-topological-identities-9u7csw, upbeat-brown-osjnq5, youthful-lamport-vkt3vv |
| M-B084 | f ∈ AGL(1,37) על איברי x × (S7¦AGL(1,7)) על c | «[E] element orders ... AGL(1,37) [1, 2, 3, 4, 6, 9, 12, 18, 36, 37]»; «largest orbit ... of (AGL(1,37) on ele | A3+A5 (A3-011 ; A3-012 ; A5-102) | 3 | admiring-babbage-6frgmj, branch2-scientific-protocol-6m3gms, fervent-bell-fnpcy4 |
| M-B097 | χ_D | "χ_D(x) = 1 אם ורק אם 1 ≤ Q < W < E < R < T < Y ≤ 37 וגם 1 ≤ ABC ≤ 7 ; χ_D(x) = 0 אחרת" ; "אומרת אילו שורות יכ | A2+A4 (A2-073 ; A4-038) | 22 | 22 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B098 | Δ = (‖Δx‖₁+¦ΔC¦) − ‖Δy‖₁ | Delta >= 0 at all steps: True ; distribution {0: 1236, 2: 244, 4: 124, 6: 84, 8: 50, 10: 9, 12: 1} | A5+A6 (A5-086 ; A6-045 ; A6-046) | 2 | admiring-babbage-6frgmj, simplex-merge-identity-iilny6 |
| M-B099 | צעד v_n = m_{n+1} − m_n | every v_n in A_7: 1748/1748 ; telescoping sum = m_N-1 - m_0 = [0, -3, 13, -1, 2, -2, -4, -5] ; zero vector: Fa | A5+A6 (A5-087 ; A6-062 ; A6-063) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B101 | מסלול S11 (z_t) | 1,749 מצבים, כולם שונים; ערכי z שחוזרים: 0 ; מסלולים סגורים: 0 | A1+A3+A4+A5 (A1-DS-046 ; A3-005 ; A3-006 ; A3-008 ; A4-003 ; A4-004 ; A5-069) | 21 | 21 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B102 | גרף המסלול {X_t} של S11 | 1749 vertices, 1748 edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness | A3+A4+A5 (A4-019 ; A3-010 ; A5-070) | 3 | festive-brown-05zgwx, simplx, upbeat-brown-osjnq5 |
| M-B103 | f: D → D | "קיימת העתקה f: D → D כך ש־f(z_t) = z_(t+1) לכל אחד מ־1,748 הצעדים… זו הוכחת קיום… באותה דרך אפשר לבנות העתקה  | A1+A2+A3+A4+A5+A6 (A2-052 ; A1-DS-050 ; A2-045 ; A2-055 ; A3-007 ; A4-005 ; A5-092 ; A6-059) | 23 | 23 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B104 | רקורסיה אפינית z_{t+1}=a·z_t+b mod ¦D¦ (סדר 1) ו-z | ¦D¦ = 2^4·3·7^2·11·17·37; בכל חזקת ראשוני q∈{16,3,49,11,17,37}: 0 פתרונות בבנייה, 0 בבדיקה; גם Abc mod 7: 0/49 | A2+A4 (A4-007 ; A2-037 ; A2-056) | 20 | 20 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B108 | Σgaps=36, Σslack=31, ΣA+ΣAᶜ=703, z mod 7 = c−1 | "holds on all of D ⇒ constant function on the state space; it separates no states and no orbits" (ארבע שורות) | A2+A4 (A2-074 ; A2-003 ; A2-022 ; A2-082 ; A4-051) | 22 | 22 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B110 | Lyapunov V(x_n) | לא נמצאה פונקציית ליאפונוב/פוטנציאל יורד לאורך המסלול בקבצי הענפים | A2+A3+A4+A5+A6 (A5-090 ; A3-021 ; A4-022 ; A6-069 ; A2-068) | 22 | 22 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B112 | חוק מעבר | ‏'חוק המעבר בין מצבים... לא זוהה' ; 'לא נקבע' ; לא נבדק: 'האם ABC_t משפיע על x_{t+1}' | A1+A2 (A1-DS-049 ; A2-004 ; A2-009 ; A2-080) | 20 | 20 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B119 | קבוצה מותרת A = S = P₁₂₈ ∩ Λ | האילוץ הקשיח היחיד שמצמצם את מרחב המועמדים הוא m_{n+1} ∈ S: מ-32,224,114 ל-10,898,616 ; L1–L4 מתקיימים אוטומטי | A5+A6 (A5-091 ; A5-094 ; A6-053 ; A6-054 ; A6-064) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B127 | z ↦ z+1 (colex) | "פונקציית העוקב z ↦ z+1 מוגדרת ביחידות… מחולל מפורש ודטרמיניסטי של המרחב" | A2+A4 (A2-053 ; A2-014 ; A4-049) | 21 | 21 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B128 | D_eff (מסננים E2..E7, ספי המפרט) | ¦D_eff¦ = 16,202,683 ; נדחים 70,805 ; ¦Δ_eff¦ (E4..E7) = 2,318,040 | A1+A2+A3+A4 (A1-DS-053 ; A2-012 ; A2-024 ; A2-048 ; A2-070 ; A3-031 ; A4-045) | 23 | 23 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B130 | אי-התרחבות ב-L₁: ‖Δy‖₁ ≤ ‖Δx‖₁ + ¦ΔC¦ | L2 on all pairs of S11: 1528626 pairs ; violations 0 | A5+A6 (A5-082 ; A6-044) | 2 | admiring-babbage-6frgmj, simplex-merge-identity-iilny6 |
| M-B131 | איזומטריה בתוך תא | inside a cell j, ¦¦y - y'¦¦_1 = ¦¦x - x'¦¦_1 + ¦C - C'¦ exactly ; S11: steps with j_n = j_n+1: 829, all Delta  | A5+A6 (A5-083 ; A6-048) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B135 | A = D_eff = {Phi_Total} ⊂ 𝒟 (E1–E7) | S11_pass_Phi_Total = 1743 , S11_fail_Phi_Total = 6 (E2:2, E3 pos-after:2, E4:1, E6:1, E7:3) ⇒ המסלול אינו מוכל | A2+A4 (A4-015 ; A4-016 ; A2-032) | 21 | 21 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B137 | גורם השעון ℤ/7 | phi_t = d_t mod 7 and phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps) | A4+A5+A6 (A5-058 ; A4-017 ; A5-059 ; A5-060 ; A6-087) | 4 | fervent-bell-fnpcy4, festive-brown-05zgwx, simplex-merge-identity-iilny6, upbeat-brown-osjnq5 |
| M-B143 | מנות גסות π: m ↦ פאה / j / f / (פאה,j,f) | היחס "מצב→הבא" אינו פונקציה בשום מנה: פאה 5/60, (פאה,זמן) 9/96, j 0/4, (j,זמן) 5/35, f 0/4, (f,זמן) 3/39, (פאה | A5+A6 (A6-060 ; A5-076) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B147 | מצבי S11: ¦F(m_n)¦ פאות הדוקות | ¦F(m_n)¦ distribution: {0: 820, 1: 554, 2: 212, 3: 61, 4: 63, 5: 17, 6: 6, 8: 11, 9: 3, 16: 2} ; facets tight  | A5+A6 (A5-038 ; A6-079) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B149 | - | לא נמצא בקבצי A3 על 𝒟/Q (ספירות הדוקות קיימות רק לחלון W328 ולפוליטופ x בלבד) | A3+A4+A5+A6 (A3-051 ; A3-052 ; A3-053 ; A3-054 ; A3-055 ; A4-052 ; A5-113 ; A5-114 ; A6-090) | 7 | 7 ענפים: epic-gauss-vc5clg, fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, … |
| M-B154 | דטרמיננטות | exact determinant (Bareiss, Python ints) of each pulling simplex ; vols summed = 33693524850 | A5+A6 (A5-096 ; A6-081) | 3 | fervent-bell-fnpcy4, mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B155 | מעברים בין פאות נושאות | carrier-face transitions: distinct (F(m_n), F(m_n+1)) pairs: 424 ; nodes used: 133 | A5+A6 (A5-095 ; A6-036 ; A6-083) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B156 | Q: בסיס A₇ | projection (m0..m6) on the basis e_i - e_{i+1} of A7: determinant 1 | A5+A6 (A5-097 ; A6-080) | 2 | festive-brown-05zgwx, simplex-merge-identity-iilny6 |
| M-B159 | det(X_coord[0:7,0:7]) | Det (exact integer, Bareiss) = 41688 ; float 41687.999999999345 ; 'det ≠ 0 לא אומר שהמצבים בלתי תלויים' | A1+A2 (A1-CO-067 ; A2-026 ; A2-035 ; A2-067) | 22 | 22 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B164 | קודקודי P₁₂₈ | vertices_subset_of_S true (79 קודקודים שלמים, כולם מצבים) ; every candidate is a vertex of its own hull | A5+A6 (A5-098 ; A5-099 ; A6-084) | 3 | determined-hamilton-qg6l05, mathematical-spaces-dynamics-22ca8g, simplex-merge-identity-iilny6 |
| M-B165 | F: D → D | כל מסלול של העתקה F: D → D מחזורי בסופו של דבר, טרום־מחזור + מחזור ≤ ¦D¦ = 16,273,488 | A2+A6 (A2-006 ; A2-036 ; A6-067) | 20 | 20 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B173 | קוטר L₁ על S | max d_M over S = max over vertex pairs of P_128 (convexity of the L1 norm): 32 ; S11: d_M min 3 max 30 ; singl | A5+A6 (A5-100 ; A6-061) | 3 | admiring-babbage-6frgmj, fervent-bell-fnpcy4, simplex-merge-identity-iilny6 |
| M-B175 | מונה עם נפה | "counter with sum(slack)==36: no point passes (0 of 16,273,488)" ; "counter with sieve … passing #329 = (1,2,5 | A2+A4 (A2-019 ; A4-050) | 19 | 19 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B176 | E4 בנוסחה סגורה | Q > 23 ⇔ כל 6 הערכים ב־{24..37} ⇒ C(14,6) = 3,003 ששיות, 21,021 מצבים (ספירה מלאה זהה) | A1+A4 (A1-CO-073 ; A4-047) | 22 | 22 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B181 | E3 (R ≥ Abc) | Σ_a #{x4 < a} = 10,202 ; אי-התאמה בין מוסכמות מיקום = 15,862 (בדיוק כש־R = Abc) | A1+A4 (A1-CO-077 ; A4-046) | 21 | 21 ענפים: R1-blind, admiring-babbage-6frgmj, blissful-gauss-a9wsla, … |
| M-B184 | LIS/LDS (Erdős–Szekeres) | "E1_LIS_full = 74" ; "E1_LDS_full = 79" ; "E1_product = 5846" ; "E1_forced_bound_product_at_least_n = True" ;  | A2+A4 (A2-041 ; A2-062 ; A4-048) | 19 | 19 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-B185 | אינווריאנט לולאה על המסלול | לא נמצאה הוכחת אינווריאנט-לולאה (בסיס, צעד, סיום) על מסלול S11 ב-𝒟; ה'שמורות' שנבדקו קבועות על כל 𝒟 | A4+A5 (A4-054 ; A5-117) | 19 | 19 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-O008 | x ∈ Δ ⇔ G ≥ (0,1,1,1,1,1,0) | ‏'x ∈ Δ אם ורק אם G ≥ (0,1,1,1,1,1,0)' — 7 אי-שוויונות על 7 מרווחים; אי-התאמות על כל Δ: 0 | A1+A5 (A1-PG-012 ; A1-PG-032 ; A1-PG-033 ; A5-110) | 2 | R1-blind, festive-brown-05zgwx |
| M-O037 | f (טבלת 327 הזוגות) | הטבלה f חח"ע, בלי נקודות שבת, ו־z₃₂₈ לא בתחום שלה | A2+A4 (A2-005 ; A2-020 ; A2-023 ; A4-009) | 19 | 19 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-O039 | Δz | אין מחזור ב־Δz עד אורך 163 | A2+A4 (A2-008 ; A2-021 ; A4-010) | 19 | 19 ענפים: admiring-babbage-6frgmj, blissful-gauss-a9wsla, branch2-scientific-protocol-6m3gms, … |
| M-O050 | מימד: 31Δ₆×[7] מול 36Δ₇ | מימד אפיני של נקודות הסריג: 7 ¦ 7 ; מימד טופולוגי של ההרחבה: 6 ¦ 7 ; של הקבוצה הסופית: 0 ¦ 0 | A1+A4 (A4-032 ; A1-PG-009) | 2 | R1-blind, merge-combinatorial-topological-identities-9u7csw |


---

## T2 — סתירות ופתרונן
הסוגים: **(הגדרה)** = אובייקט, נורמה, קידוד או אוכלוסייה שונים, כלומר "שני מקורות, מספרים שונים". **(תיקון/גרסה)** = תיקון או גרסה שתועדו במאגר. **(עדיין אמיתית)** = לבדיקת הרכז.

| # | סתירה | צד א' | צד ב' | פתרון | סוג |
|---|---|---|---|---|---|
| 1 | Aut של המרחב | Aut(Δ×K) ≅ Z₂×Z₂ (SUBMITTED_FINDINGS:173) | Aut(Δ,≤) = Aut(D) = {id}, האנטי-אוטומורפיזם היחיד μx×μK (M-B048); ‏S₇×Z₂ מסדר 10,080 (M-O052); ‏Aut±(Δ×K) = Z₂ (REPORT_v2 ש' 5, קובץ מבוטל) | שלוש הגדרות שונות: אוטומורפיזם של הסדר נותן {id}; אפיני על conv(D) נותן S₇×Z₂, וזה הפריזמה 31Δ_6×[7] (קידוד אחר, K=31 כהרחבה, abc כגורם נפרד); עם אנטי-אוטומורפיזמים נותן Z₂. ‏⟨μx,μK⟩ ≅ Z₂×Z₂ נכון כחבורת אינוולוציות (M-B076), ושגוי כ"כל Aut" (RC:187; BRANCH_MAPPING:665) | הגדרה + תיקון (R:882–905) |
| 2 | השם T_can | T_can(z)=(z+1) mod |𝒟|: מסלול יחיד באורך 16,273,488 (M-B074) | T_can של A1 הוא הזזה מעגלית של ערכי x: ‏T³⁷=id על Δ; על D אורך כל מסלול lcm(37,7)=259, ו־62,832 מסלולים (M-B075, M-O019) | שתי העתקות שונות בשם אחד. אובייקט: 𝒟 בשתיהן (K=7, ‏abc כלול), אבל f שונה | הגדרה |
| 3 | |D_eff| | 16,202,683 בספי המפרט: E2: Abc∉{R,T,y}, ‏E4: Q≤23, ‏E6: T−Q>4 ∧ y−W>4, ‏E7: 41..182 (M-B128) | 16,242,723 בספי R1: E2: Abc∉{T,y}, ‏E4: Q≤24, ‏E6: maxrun≤5, ‏E7: 39..187 (M-B129). שורות S11 שעוברות: 1,749 בספי R1 מול 1,743 בספי המפרט | שתי מערכות ספים, באותו 𝒟 (K=7, abc∈QWERTY), אוכלוסייה S11. איזו מערכת קנונית לא הוכרע (T4-3) | הגדרה (בחירה פתוחה) |
| 4 | E3 | ‏pos(Abc)≤4 ⟺ R≥Abc: ‏0 אי-הסכמות (tie-before) | ‏15,862 אי-הסכמות (tie-after); ב־S11 ‏1,747 מול 1,749; חריגות S11 ב־E3: ‏0 (M-B135) מול 2 (M-B135) (M-B181) | מוסכמת השוויון במיון הממוזג. R:882–905: "שקילות E3 תקפה רק במוסכמה ש־Abc לפני ערכים שווים" | הגדרה + תיקון |
| 5 | 1,743 | ‏S11 ב־Phi_Total בספי המפרט: 1,743 (M-B135) | ‏תמונות μ של S11 שעוברות Phi_Total בספי R1: 1,743 (M-B136) | אותו מספר, שתי אוכלוסיות שונות: שורות S11 מול μ(S11) | הגדרה |
| 6 | חריגות E-כללים ב־S11 | E4=1, E5=0, E7=3 (M-B135) | "E4 = 6, E5 = 4, E7 = 9" בדו"ח A2 | שני מדדים: חריגות S11 מול חריגות "פרקוונציאליות" באותה שורה (M-B135). ערכי S11 זהים | הגדרה |
| 7 | נפח הסימפלקס | 108,211.78 (SUBMITTED:14) | 887,503,681/720 = 1,232,644.0014 (M-O006); ‏37⁶/720 = 3,563,508.9 (M-O007); ‏36⁶/6! (A2 other #40) | אובייקט אחר (Δ של x, K=31 כהרחבה, abc לא כלול). 31⁶/6! הוא נפח P; ‏37⁶/720 הוא של {0≤t1≤…≤t6≤37}; ‏108,211.78 שגוי | תיקון (R:882–905; CHECK_LEDGER:944) |
| 8 | ΣG | ΣG=36 (g1=Q−1) | ΣG=38 (g1=Q, R1/tests/01.1.py:332) | מוסכמת מרווחים על x לבדו; ΣS=31 בשתיהן (RC:17–20). אובייקט אחר | הגדרה |
| 9 | "Slack Invariant Σ=31" | "Active & Verified" על 4,558 שורות (RL:357; CHECK_LEDGER:2264) | Σg′ = N_A − 6 לכל משטר (GR:61) | אוכלוסייה מעורבת S1–S11 עם K=N_A−6 משתנה; ‏31 נכון רק ל־N_A=37. אובייקט אחר | הגדרה |
| 10 | "חורים" | 0 חורים במרחב z (B2.4:19) | ערכים שלא נצפו: W {29,30,31}, T {8}, y {12,14} (R:858) | שני מושגים: כיסוי כתובות מול ערכים שנצפו | הגדרה |
| 11 | חוק המעבר | "לא נקבע" (FC:130; M-B112) | P(z_{t+1}|z_t,…) = 1/N_viable (GR:174–178; M-B124) | השני הוא אופרטור ייחוס הסתברותי על 𝒟 ולא f דטרמיניסטי | הגדרה |
| 12 | "דטרמיניסטית: כן" | REPORT_corrected §21.3–21.4 | F14.2: "כשכל הכתובות שונות תמיד קיימת פונקציה… לכן 'קיום' אינו מבחן" (M-B103); ‏0.9103 מכל הרצפים בלי חזרות (M-B133) | הקיום של f כטבלה טאוטולוגי, והדטרמיניזם לא אושש (M-B103) | תיקון (critical review :75–80) |
| 13 | ממצאים כיווניים T3, T8, T11, T13–T21 | עדיין "תקפים" ב־FINDINGS_TABLE (hopeful-darwin) | רצו על table7 בסדר זמן הפוך (F-13; N1–N2) | F-12 מחליף את F-2, F-7, T1, T14 ו־T18 | תיקון (גרסה) |
| 14 | "ΔRank mod 7 = ΔAbc mod 7" | נטען כזהות | 248/1,748 בלבד; הזהות הנכונה Δz mod 7 = ΔAbc mod 7 (M-B079) | שגיאת גרסה | תיקון |
| 15 | הגדרת המצב | 𝒟, ‏|𝒟|=16,273,488 (REPORT_DIRECTION, joint_space) | Δ×[7]×W = 32,546,976 (PROTOCOL_PER_QUESTION); ‏Δ×[7]×ℤ/7 = 113,914,416 (SPEC.md); ‏𝒟×h = 4,442,662,224 (M-O047) | מצבים מורחבים בזמן. האובייקט הבסיסי 𝒟 זהה (K=7, ‏abc כלול) | הגדרה |
| 16 | פסיקות על 2,287 שורות | direction_disposition: 1,051 OUT / 608 INVALID / 463 REPLACE / 159 INFRA / 6 KEEP | spec_v2/disposition: 725 KEEP / 152 RERUN / 477 MOVE / 670 REPLACE / 259 DROP / 4 FIX | spec_v2 מסומן "בטל" ומוחלף ב־spec_v3 | גרסה |
| 17 | תוויות W/C/S | ANSWERS_STRUCTURE:31: "W = abc, C = יום בשבוע, S = QWERTY" | C = Abc בכל שאר הקבצים | ההודעה המקורית תייגה אחרת. התדריך קובע C∈{1..7} = abc | הגדרה |
| 18 | מעברי שלישי→שבת | 571 (d_weekday_facts) | 573 (s03_time_claims) | הגדרת צעד: רק צעדים של 4 ימים מול הכול. ‏A6-087 נותן Tue→Sat 571 במחלקה ⌊h/7⌋=0, ויש 7 מעברים עם h≥7 | הגדרה |
| 19 | rank[Z,m] | 12 (V12/V13; SYS 2,505) | 11 על S11 (M-B018) | אוכלוסייה: הערך 12 נובע מרשומה אחת מ־1972 | תיקון (s11_merge REPORT:200) |
| 20 | ייצוג קנוני | 31Δ_6×[K] (IDENTITY_AND_CHARTS:76, determined-hamilton) | 36Δ_7 בלבד (CORRECTIONS #4, festive-brown:8) | הכרעת המאגר: 36Δ_7. ‏31Δ_6×{1..7} הוא קידוד אחר של אותן 16,273,488 נקודות (M-O050..053) | תיקון |
| 21 | קמירות סריגית של S ב־N=37 | "לא נבדק" (M-B057) | S = P₁₂₈ ∩ Λ (M-B055) | התעודה המאוחרת מכריעה: קמורה | גרסה |
| 22 | "S אינו קבוצת נקודות שלמות של פוליטופ קמור" / "התמונה אינה קמורה סריגית" | IDENTITY_36D7_FORMAL; s11_merge §4 | conv(S) ∩ ℤ⁸ = S (M-B055) | הוכרז שגוי (IDENTITY:452; s11_merge :198) | תיקון |
| 23 | נקודות שבת/מחזוריות | CORRECTIONS:9: "לא חושבו" | V19: 0 חזרות, 0 מעברי שבת (M-B072) | CORRECTIONS #5–#6 ביטל. רק f^{-1}(A)⊆A נשאר לא נבדק (M-B091) | תיקון |
| 24 | Σv_n | "Σ_n v_n = 0" (system_report §7.4) | m₁₇₄₈ − m₀ = (0,−3,13,−1,2,−2,−4,−5) (M-B099) | התיקון: Σ_i v_{n,i} = 0 | תיקון (MASTER:33) |
| 25 | הצימוד לזמן | system_report:32 "[פתוח]" | MASTER "NOT CASE A" | גרסה מאוחרת. ראו T4-1 | גרסה |
| 26 | L₂ מול L₁ | Lip₂(Φ) = 2 sin(7π/16) = 1.961571 > 1 (M-B068) | Lip₁(Φ) ≤ 1, משפט 7 (M-B067) | נורמה אחרת. אובייקט 𝒟→Q זהה | הגדרה |
| 27 | 1.854 מול 1.939072 | max ρ_n לצעדים = 1.8540 (M-O049) | max על כל זוגות S11 = 1.939072 (M-O048) | קבוצות זוגות שונות; "1.85 לא שוחזר" (A5) נובע מהשוואה בין קבוצות שונות. שתיהן L₂, כלומר M-O | הגדרה |
| 28 | 1,236 איזומטריות מול 829 | Δ_n=0 ב־1,236 צעדים (M-B098) | 829/829 צעדים בתוך אותו תא (M-B131) | 1,236 כולל גם צעדים בין תאים | הגדרה |
| 29 | P מול P₁₂₈ | "P" = מערכת משפט 4 (S = P∩ℤ⁸) | P₁₂₈ := conv(S) | P ⊋ conv(S): ‏276 קודקודים, 199 לא שלמים (M-B064) | הגדרה |
| 30 | φ | φ = ימים מ־2011-03-01 mod 7, שלישי = 0 (festive-brown) | φ = ימים מ־1970-01-01 mod 7 (mathematical-spaces, admiring-babbage) | תוויות שונות לאותו גורם ℤ/7, עד כדי הזזה | הגדרה |
| 31 | H18 | 05_S11_FILE_COVERAGE:148 מנסח הפוך | V1_verdicts_output (9 פאות חסרות) | מקור ראשוני קודם לתיעוד נגזר | כלל המקור |
| 32 | "לא חושבו f-vector/h*/H-rep של Q ושל conv(Im m)" | A3 ו־A4 (M-B023, M-B024) | חושבו: M-B003, M-B010, M-B060 | כיסוי ענפי: חסר בענפי A3/A4 וקיים בענפי A5/A6 | לא סתירה |
| 33 | "אין Lip על 𝒟" | A3, A4 (M-B080) | Lip₁(Φ) ≤ 1 (M-B067) | Φ היא העתקת המיזוג 𝒟→Q. ‏Lip של **מעבר** f עדיין חסר (T7-6) | לא סתירה |
| 34 | נפח W1 | 33,338,381,100 (Delaunay) | 33,693,524,850 (M-B035) | IDENTITY:262 | תיקון |
| 35 | נוסחת |D_j| | C(37−C, 6−j) | C(38−C, 6−j) (M-B032) | MASTER:304 | תיקון |
| 36 | E4 | C(13,6) = 1,716 (12,012 מצבים) | C(14,6) = 3,003 (21,021 מצבים) (M-B176) | compute_all_output:51; R:882–905 | תיקון |
| 37 | Aut(D) מוכח מול לא מוכח | REPORT_corrected §11.6: Aut(D) = {id} | corrected_spec §11: "שזו כל Aut(Δ×K): לא הוכח" | שתי הגדרות: הראשון של אוטומורפיזמי סדר, השני של חבורה על הקבוצה. ראו #1 | הגדרה |
| 38 | Δz בלי מחזור | עד 163 (M-O039, W328) | עד 873 (M-B096, S11) | אוכלוסיות שונות | הגדרה |
| 39 | P₁₂₈ "simplicial: False" מול "7 פאות סימפליציאליות" | M-B012 | M-B017 | הפוליטופ אינו סימפליציאלי, אבל 7 מפאותיו סימפלקסים; אין קודקוד פשוט | לא סתירה |
| 40 | **מספר משתני הזמן** | SPEC_CONFLICT:53: "49 משתנים ו־7" | investigation8_v4: ‏27 גדלי סדר ו־29 גדלים תלויי שריג | לא הוכרע. ‏49+7 = 56 = 27+29, כך שייתכן שזו חלוקה אחרת של אותם 56 גדלים | **עדיין אמיתית** — לבדוק: רשימת הגדלים ב־SPEC_CONFLICT.md:53 מול רשימת הגדלים ב־investigation8_v4/SUMMARY.md |
| 41 | **תחילת S11** | GR:112: ‏R9 מתחיל ב־03.03.2011 | R:39: ‏S11 מתחיל ב־2011-03-05 | בשני המקורות 1,749 שורות. ייתכן שאין רשומה בין שני התאריכים | **עדיין אמיתית** (קלה) — לבדוק: התאריך של הרשומה הראשונה של S11 בקובץ הגולמי (sha 92ef2eb4…) |
| 42 | **סטטוס בודק הכיסוי Q.3** | CHECKLIST.md:14: "עדיין לא נבנה" | CHECKLIST.md:251: Q.3 ✔ | תיעוד נגזר. סדר העדכון בקובץ לא ידוע | **עדיין אמיתית** (תיעוד) — לבדוק: קיומו של בודק הכיסוי של Q.3 ב־agent2_examiner_package/final_pipeline |

---

## T3 — גרסאות שהוחלפו או תוקנו
| אובייקט / קובץ | גרסה ישנה | גרסה בתוקף | מקור התיקון | סוכן |
|---|---|---|---|---|
| ממצאים שהוגשו (Δ של x) | נפח 108,211.78; ‏E4=C(13,6)=1,716; ‏Aut=ℤ₂×ℤ₂; דירוג דואלי colex; מוביוס בלי x+e_k∈Δ; ‏(N_A+2)−x | 887503681/720; ‏C(14,6)=3,003; ‏{id}; ‏lex; עם התנאי; 38−x | R:882–905 | A1, A2, A4 |
| render.py | הוסר "ממוצע תיאורטי k·38/7" | הוחזר כממוצע על כל Δ | earlier_runs/.../render.py:229 → 253 | A1 |
| check_report.py | 24 אילוצי עקביות | 37 | שורות 79–91 | A1 |
| F-2, F-7, T1, T14, T18 | על table7 בסדר הפוך | F-12, בכיוון הנכון | F-13 | A2 |
| Modular Synchronization | ΔRank mod 7 | Δz mod 7 = ΔAbc mod 7 | BRANCH_MAPPING:191 | A2 |
| חקירה 6 | — | נפסלה (K7); חקירה 7 נבנתה מחדש | — | A2 |
| בדיקת יחידה 1.6 | נכשלה (00233.output) | "ALL 53 UNIT TESTS PASSED" | — | A2 |
| מפרט חקירה 7 | spec_v1.json (PROPOSED) | המפרט החתום | — | A2 |
| אוכלוסייה ראשית | W328 (328, table7) | S11 = 1,749 | SPEC_DRAFT_S11 | A2 |
| REPORT_v2.md | בטל (2026-11-18) | REPORT_DIRECTION.md (גרסה 3) | — | A3 |
| SPEC_v2, SPEC_v2_CHECKS, spec_v2.json, disposition_2287 | בטל | spec_v3 (לא במניפסט) | — | A3 |
| SPEC.md | גרסאות 1–2 | גרסה 3 | נספחים א', ב' | A3 |
| identity_summary.json | lattice_inside = 0 (הרצה מקוצרת) | system_identity/identity_summary.json | META_COGNITION:147 | A4 |
| s11_merge REPORT §4 | "לא קמורה סריגית"; "מרובה-ערכית"; rank 12; ממד טופולוגי 7 ל־31Δ₆×[7] | 1.10; "רבים-לאחד"; 11 על S11; 6 | :196–200 | A4 |
| חקירה 2 | יחסים מנוונים נספרו | תוקן | REPORT_investigation2:98 | A4 |
| CORRECTIONS #1–#6 (festive-brown) | "המיזוג לא משנה את המרחב"; "I לא קמורה"; זהות 31Δ₆; "לא חושב מבנה דינמי"; עירוב סיבים | (m,j) חח"ע; S = P₁₂₈∩Λ; ‏36Δ₇ בלבד; בוטל; תוקן | CORRECTIONS.md | A5 |
| ROW_VS_SPACE | "מסלול P₁₇₄₉"; רצף (8,9,11,12,15) | בוטלו (תלויי סדר) | — | A5 |
| החלטת אוכלוסייה | D1 (SYS) | D4 (S11) | DECISIONS_LOG (מחוץ למניפסט) | A5 |
| חקירה 8 | v1–v2 (סטטיסטיות); run1_before_nan_fix | v3 (גאומטרית); הריצה המתוקנת | — | A5 |
| MASTER_SYNTHESIS | "Σv_n = 0"; "1.85" | Σ_i v_{n,i}=0; ‏1.939072 (ראו T2-27); C(37−C,6−j) → C(38−C,6−j); באגים בזהויות 26–27 | MASTER:33, 304, 305 | A5, A6 |
| MASTER_SYNTHESIS בתוך zip | בלי §4.4; "לא הוכרע" | בשורש: "NOT CASE A" | — | A6 |
| IDENTITY_AND_CHARTS | העדפת M | נמחקה; "קנוני: P=(N−6)Δ₆×[K]" (למקטעים) | — | A5 |
| HULL_CONVS_REVIEW | "הגרסה היחידה" | נכתב מחדש | קומיט 352a5fc | A5 |
| archive_superseded/simplex_identity/* | IDENTITY_36D7_FORMAL ופלטיו; נפח W1 = 33,338,381,100 | system_report, geometric_study (fervent-bell); ‏33,693,524,850 | IDENTITY:262, 452 | A6 |
| time_layer v2→v5 | "חריגה מטווח Σ_N"; ‏B/C | superseded | v2:218, v3:336, v4:540, v5:520 | A6 |
| rejected/time_layer_S11* | נפסל (כלים מחוץ למפרט, הכרעה על Σ_N) | — | REJECTED.md | A6 |
| comparison_v6/other | קוד b6452225, פלט 372bcfd5, ‏117 אילוצים; תצורה c844ff99 | ad7a03de/a6d17199, ‏223 אילוצים; ab04b649 | — | A6 |
| הכרעת v4 "לא A" | [פסול] — TRANS אינו תלוי בזמן | — | v4 SUMMARY:157–161 | A6 |
| superseded_config_v6_countingbounds.json | תצורת חסמי מנייה | הוחלפה | — | A6 |

---

## T4 — הכרעות סותרות, וכל אחת עם הכלל שלה
### T4-1. הכרעת Θ (צמצום מועמדים ל־m_{n+1} מעבר ל־L1–L4)
| גרסה / מקור | הכרעה | אילוצים | הכלל |
|---|---|---|---|
| time_layer v2 (archive) | "חריגה מטווח Σ_N" | — | הכרעה על Σ_N, נפסלה. superseded (M-B142) |
| v3 / v4 / v5 | case B/C | — | v4 [פסול]: ‏TRANS אינו תלוי בזמן |
| investigation8 v2, v3 (150 שורות) | A | — | MASTER:195–199 (תיעוד נגזר) |
| 4_time_layer_v6, ישן (b6452225/372bcfd5) | **NOT A** | 117 | הדרות נכנסות; superseded |
| 4_time_layer_v6, חדש (ad7a03de/a6d17199) | **NOT A**; ‏B ו־C לא ניתנים להבחנה | 223 = 2 הפרדות + 4 קונוסים + 217 הדרות | כל אילוץ עם M≥9 (קונוס) / M≥8; הדרות נכנסות (M-B140) |
| MASTER_SYNTHESIS:239 | **NOT A** | 6 = 4 קונוסים + 2 הפרדות, w=0; צמצום ב־39 מתוך 1,748 | הדרות לא נכנסות; רק אילוצים גאומטריים עמידים (M-B141) |
| investigation8_v6 REPORT:52 | **C** (מכני) | — | ספירה מכנית של אילוצים |
| investigation8_v6 REPORT:102–109, כלל השער | **A** | G1=0, ‏G2a=0 (G2b=47, G2c=32) → 0 נכנסות | שער: הדרה נכנסת רק אם אינה כפויה מעוצמה. כל 307/217 ההדרות כפויות משובך היונים (M-B167, M-B166) |
| comparison_v6 COMPARISON:84 | **B** | שילוב | שילוב; סף על האיחוד נותן הפרדות מנוונות: 156/158 עם צד < 9 (M-B169) |
| עמידות | — | 22 מחלקות: 4 קונוסים + 2 הפרדות; ‏18 מחלקות: 4 + 1 (M-B168) | רזולוציית מחלקות הזמן |
| LOCKED_RULE | T_geo = T_cone + T_sep, קבוצת ייחוס של 1,748 הזזות מעגליות | — | ננעל לפני קבוצת הייחוס, אבל אחרי שהאילוצים הנצפים היו ידועים; התוצאה (shift_results.json) לא במניפסט (M-B148) |

**סיכום:** כל הכרעה נקבעת לפי ארבעה צירים: (1) רזולוציה, 22 מול 18 מחלקות; (2) סף לכל צד מול סף על האיחוד; (3) האם הדרות נכנסות, כלומר שער מול מכני; (4) אורך המדגם, 150 מול 1,748. אין במאגר כלל-על שמכריע ביניהם. ראו T7-15.

### T4-2. הכרעות נוספות
| # | הכרעה | אפשרות א' | אפשרות ב' | הכלל או המצב |
|---|---|---|---|---|
| 2 | ייצוג קנוני של 𝒟 | 36·Δ_7 (CORRECTIONS #4) | 31Δ_6×[K] (IDENTITY_AND_CHARTS) | הוכרע: 36·Δ_7. כלל הרכז (ג) |
| 3 | ספי E2–E7 | המפרט: |D_eff|=16,202,683; ‏S11 1,743 | R1: 16,242,723; ‏S11 1,749 | לא הוכרע. ספי R1 הם ערכי הקיצון של S11, ולכן S11 עובר בהגדרה. "אף אחד מהם אינו חוק… תיאור של טווח שנצפה" (M-B135) |
| 4 | מוסכמת השוויון ב־E3 | tie-before (0 אי-הסכמות) | tie-after (15,862) | לא הוכרע לגבי 𝒟. ‏R:882–905 מגביל את השקילות ל־tie-before |
| 5 | אוכלוסייה | S11 = 1,749 | W328 / SYS 2,505 | הוכרע: S11 (SPEC_DRAFT_S11; DECISIONS_LOG D4) |
| 6 | מוסכמת מרווחים | g1=Q−1 (ΣG=36) | g1=Q (ΣG=38) | שתיהן נכונות. אובייקט אחר (x לבדו) |
| 7 | Aut | {id} (סדר) | S₇×Z₂ (אפיני על הפריזמה) / Z₂×Z₂ (אינוולוציות) | לפי הגדרה (T2-1) |
| 8 | נורמה לבדיקת Lip(Φ) | L₁: ‏≤1, משפט 7 | L₂: ‏1.96 | L₁ היא הנורמה שבה נוסח משפט 7. ‏L₂ מסווגת M-O |
| 9 | פסיקת 2,287 השורות | direction_disposition | spec_v2/disposition | spec_v2 בטל |
| 10 | "שמורות" (Σg=36, 31, 703, 228, z mod 7) | "תכונת מרחב" | "חוק" | הוכרע: פונקציות קבועות על 𝒟, ואינן נכנסות כחוק (M-B108; SPEC_DRAFT_S11:50) |

---

## T5 — אובייקטים אחרים (איחוד של כל הסוכנים, מנורמל)
| # | אובייקט | K / הרחבה | abc עם QWERTY? | אוכלוסייה | עיקר הערכים | סוכנים / שורות M |
|---|---|---|---|---|---|---|
| 1 | Δ של x בלבד = P∩ℤ⁶ ⊂ ℤ⁶, ‏31·Δ_6 (slack s∈ℤ⁷_{≥0}, Σs=31) | הרחבה 31 | לא | S11 / כל המרחב | |Δ|=C(37,6)=2,324,784; ‏L(t)=C(t+6,6), L(31); ‏Vol=31⁶/6!=887503681/720; ‏det=31⁶; ‏7 קודקודים; ‏A_gap (rank 6); ‏G≥(0,1,1,1,1,1,0), ΣG=36/38; ‏E_supp; ‏(Δ,≤)≅L(6,31), גובה 186; מוביוס; μx על Δ; ‏39−x; הפרעות ±e_k (17,605/3,383); ‏U_{6,37}; דירוג colex; חסמי קואורדינטות | A1, A2 (91 שורות), A3, A4, A5, A6 / M-O001..O031 |
| 2 | קידוד 31Δ_6×{1..7} של 𝒟 (פריזמה) | 31 + גורם [7] | abc כגורם נפרד | — (אותן 16,273,488 נקודות) | f=(14,49,91,105,77,35,9,1); ‏χ=1; ‏Aut אפיני S₇×Z₂ מסדר 10,080; ממד טופולוגי 6 מול 7; סיב 𝓕 של 𝓧=𝓑⋉𝓕. **לא שקול ל־Q** (16,273,488 מול 32,224,114 נקודות). הקנוני הוא 36·Δ_7 | A1, A4, A5 / M-O050..O053 |
| 3 | ענן s ב־31Δ₆; קליפה קמורה (351 קודקודים, 97.24%, ‏79/127 פאות; ב־S11 ‏328 קודקודים, סדר Gale בגובה 22 וברוחב 268); ריבוד פאות C(7,k)·C(30,6−k); פוליטופי צעד δs∈A₆ (254/167/101); מנה L₃₁=31·A₆ | 31 | לא (s לבדו) | S11 / SYS | — | A4, A5 |
| 4 | מטריקות d_J, d_L1x, d_L1S על C([37],6) עם d_eq נפרד ל־Abc; ‏μ כאיזומטריה | — | abc בנפרד | S11 | d_J 1..6, d_L1x 1..148, d_L1S 2..62 | A2, A4 / M-O032..O034 |
| 5 | C כ־6·Δ_1, ‏R=C×C, ‏h(C) | — | abc בנפרד | S11 | — | A3 |
| 6 | חוקי GF(p) על x/S/b; ביטי שייכות (I1: ‏Σ=6); ‏Schönheim / Kruskal–Katona; ‏van der Waerden; ‏Dilworth על סדר הסריג של x מול הזמן | 31 | לא | S11 | 0 רכיבים עם חוק עקבי; Schönheim t2: חסם 50; width 475/268 | A2, A3, A4 / M-O022, O027, O030, O031 |
| 7 | AGL(1,37) על x / על Σ_S (62,832 מסלולים באורך 37, 0/1,748 מעברים) | 31 | לא | S11 | — | A3, A5 |
| 8 | מצב מורחב: 𝒟×h (h=(φ,Δ)∈ℤ/7×[1,39], 273 נקודות), ‏Δ×[7]×W, ‏Δ×[7]×ℤ/7 | — | כן | S11 | |P|=4,442,662,224; 32,546,976; 113,914,416 | A3 / M-O046, O047 |
| 9 | משטרים S1–S10: (N−6)Δ_6×[K], (N−7)Δ_7×[7]; ‏N_viable=C(N_A,6)·(N_A−6); ‏D_s לכל (N_A,K); ‏z=K·rank+(Abc−1) לכל משטר; ‏G_s מסדר ראשון ב־S9/S10; כפילות 1981 | K ∈ {39,8,39,40,42,45,49,45,10,8} | כן (בתוך המקטע) | S1–S10 | — | A1, A2, A3, A4, A5, A6 / M-O035 |
| 10 | 4,558 שורות מאוחדות | מעורב | בין קידודים שונים | S1–S11 מאוחד | V(z)=0.23545·z²−6,792,207.38·z+C; ‏λ=ln(0.5291)=−0.636; ‏z_{t+1}=0.5291·z_t+6,792,207.38; ‏dz_t=−0.4728·dz_{t−1}−1180.64; "Slack Invariant Σ=31"; "שלושה סוגי הדוקות"; ‏FFT; ענן ב־43Δ₆ (C עד 49); ‏3,479 ב־31Δ₆; חוק השעון 4,557/4,557 | A1, A2, A3, A4, A5, A6 |
| 11 | חלון W328 (מזהים 3649–3976, ‏2023-12-19..2026-10-06, סדר כרונולוגי הפוך) | 7 | כן | תת-חלון של S11 | טבלת f של 327 זוגות, חח"ע, בלי נקודות שבת; ‏Δz בלי מחזור עד 163; חיזוי 0/326; מפתחות מונוטוניות; ‏H-rep ב־328 שורות; ‏D3 שורות הדוקות 53/44/65/65/55; גרף שכנות 4..12 | A1, A2, A4, A6 / M-O036..O045 |
| 12 | נורמה L₂ על Φ | 7 | כן | S11 | ‏1.854 (צעדים); ‏1.939072 / 1.924091 (זוגות); ‏√(94/25)≈1.939 | A5, A6 / M-O048, O049 |
| 13 | קידודי זמן אחרים: g(v)=v², 2^v; מטריקות Aitchison ו־Hamming/Jaccard | 7 | כן | S11 / 2,505 | — | A6 |
| 14 | הדבקה v=(s,C)∈Δ₇(36), סכום 31+C (רק C=5) | קידוד אחר | הדבקה, לא מיזוג | SYS 368 / S11 262 | — | A5 |
| 15 | קומפלקס הרשומות על [37] | — | לא (QWERTY בלבד) | S11; S1–S10 | f=(37,666,7693,21664,10371,1749), ‏χ=−5,978, ‏β=[1,0,0,5979,0,0] | A5 |
| 16 | SFT ואנטרופיה של מילת המשטרים, GLMY H₁ | בסיס זמני | לא רלוונטי | S11 | — | A4 |
| 17 | פוליטופים אחרים על x | — | — | — | Vol(0≤t1≤…≤t6≤37)=37⁶/720; ‏36⁶/6! | A1, A2 / M-O007 |
| 18 | נתונים סינתטיים לכיול (חוקים שתולים, Fano C(7,3,2)=7, Kruskal–Katona) | — | — | סינתטי | — | A2 |
| 19 | domain_filter_documentation/* | מעורב | — | — | תיעוד נגזר שנדחה ומערבב ערכי K | A6 |
| 20 | מסגרת סטטיסטית (ערכי p, MI, FWER) של חקירה 8 v2 | — | — | S11 | מחוץ למסננים | A5 |
| 21 | מרחקי סריג L1 על x עם ערכי p | לפי מקטע | לא | S1–S11 | — | A4 |
| 22 | pre (756 רשומות לפני 2011-03-05) ו־R₂₅₀₅ | 7 | כן | pre / pre∪S11 | A6: אובייקט אחר; A5: ‏SYS כאוכלוסייה משנית (נשאר בגוף, T2 הערת היקף) | A5, A6 |

---

## T6 — קשרים חוצי-תחומים (הגדרה → נוסחה → סף → לוג)
**שרשרת 1: המיזוג והפוליטופ, עד הכרעת Θ**
1. **הגדרה.** ‏Φ(x,C)=m, כאשר y=sort(x∪{C}) ו־m=(y₁−1,…,37−y₇)∈Q∩Λ. ‏Ψ=(Φ,j) חח"ע (M-B028), ו־π∘Ψ=Φ (M-B092).
2. **ספירה.** ‏S=Φ(𝒟), ‏|S|=C(37,7)−C(30,7)+7·C(36,5)=10,898,616 (M-B029), עם תיאור פנימי (M-B030).
3. **פוליטופ.** ‏P₁₂₈=conv(S): ‏79 קודקודים, 128 פאות במשפחות F1–F7 בגדלים 8/1/50/31/7/19/12 (M-B034).
   - תעודה: certificate.json, ‏clean_clone_run.log, ‏2_verify_certificate.txt (M-B058, M-B058).
   - קמירות סריגית: S=P₁₂₈∩Λ (M-B055).
4. **פאות הדוקות.** ‏T(m), ‏F(m), ‏dim F(m)=7−rank (M-B013). ריבוד S: ‏{0:79,…,7:4,688,720} (M-B012).
5. **מיקום S11.**
   - 820 נקודות פנים, 635 שפה, 294 שפה פנימית (C∈x) (M-B009).
   - 77/128 פאות פגועות (M-B015).
   - 133 פאות נושאות ו־424 מעברים (M-B155).
6. **קבוצת מועמדים.** ‏Θ₀=S, כלומר L1–L4 אינם מצמצמים (M-B119, M-B119). מכאן 𝒞_{n+1} = (m′∈S : m′−m_n∈A₇) ∩ קונוסים ∩ זמן (M-B120), עם |𝒞_{n+1}| בין 80 ל־10,853,940 (M-B121).
7. **סף ושובך יונים.**
   - קונוס אמיתי רק כש־M≥9, כי W(9,7)=494/512 (M-B170). הפרדה דורשת M≥8 (Cover, M-B171).
   - ההדרות כפויות מעוצמה, 307/217 (M-B167). לכן כלל השער G1/G2 מכניס 0 מהן (M-B166).
8. **הכרעה.** T4-1. לוגים: 4_time_layer_v6, ‏MASTER_SYNTHESIS, ‏COMPARISON.

**שרשרת 2: קידוד z ושובך היונים**
1. **הגדרה.** ‏z=7·rank_colex(x)+(C−1) ↔ 𝒟. פענוח וקידוד חוזר נותנים 0 אי-התאמות (M-B052).
2. **עוקב טאוטולוגי.** ‏T_can(z)=z+1 הוא מחזור יחיד, טאוטולוגי (M-B074). המשך שורות 329–350 הוא מנייה של 𝒟, ולא תחזית (M-B127).
3. **מסלול נצפה.** ב־S11 יש 1,749 מצבים שונים (M-B101), והמסלול הוא מסלול פשוט עם b₁=0 (M-B102).
4. **f כטבלה.** f קיימת כטבלה, ולכן קיומה טאוטולוגי (M-B103).
5. **חסמים.** כל F:𝒟→𝒟 מחזורית בסופו של דבר, עם טרום-מחזור ועוד מחזור ≤ |𝒟| (M-B165). מהנתונים, האורך ≥ 1,749 (K18).
6. **הפרכות.** רקורסיות אפיניות מודולו |𝒟|=2⁴·3·7²·11·17·37 מופרכות (M-B104). ההפרכה תלויה בקידוד (M-B087).
7. **חסם Erdős–Szekeres.** LIS·LDS = 74·79 = 5,846 ≥ 1,749 (M-B184).

**שרשרת 3: מסנני E וקבוצה קבילה**
1. **הגדרה.** E1–E7, בשתי מערכות ספים (T4-3).
2. **ספירות.** ‏N_viol(𝒟) = 16,506 / 10,202 / 21,021 / 1,470 / 7,168 / 31,164 (M-B128).
3. **נוסחאות סגורות.** C(14,6), ‏C(10,6), הכלה והפרדה 1,024, ושיקוף μx ‏s↦228−s (M-B176..M-B180).
4. **קבוצה קבילה.** ‏|D_eff| = 16,202,683. צימוד שכבות: 7·|Δ_eff| − |D_eff| = 23,597 (M-B182).
5. **בדיקה.** ‏S11: 1,743 בפנים ו־6 בחוץ (M-B135), ולכן המסלול אינו מוכל ב־A.
6. **פסיקה.** "תיאור של טווח שנצפה, לא חוק" (M-B135).

**שרשרת 4: אי-התרחבות (CO → DS → PG)**
1. **CO.** למת Monge: ‏‖a−b‖₁ אינו גדל בהחלפת היפוך, והיא monovariant (M-B151). אינדוקציה עם סיום (M-B186).
2. **DS.** משפט 7: ‏Lip₁(Φ) ≤ 1 (M-B067).
3. **בדיקה ב־S11.** ‏0 הפרות על 1,528,626 זוגות (M-B130). ‏ρ_n ≤ 1 ב־1,748 צעדים, שהם חובה מתמטית ולא ממצא (M-B070). איזומטריה בתוך תא, 829/829 (M-B131).
4. **PG.** תאי R_j: ‏Φ אפינית למקוטעין (M-B069), עם ערכים סינגולריים 2 sin(kπ/16) (M-B068). מכאן Lip₂ = 1.96, כלומר נורמה אחרת.

**שרשרת 5: שעון ומכפלה משופעת**
1. **זהות.** ‏φ_t = φ_{t−1}+h_t (mod 7) מתקיימת ב־1,748/1,748, והיא זהות הגדרתית (M-B137).
2. **בסיס.** 104 זוגות מעבר מותרים ו־44 בשימוש (M-B137). ‏h_{t+1} הוא פונקציה של b_t רק ב־14/22 (M-B085).
3. **מחלקות זמן.** 22 מחלקות c_n (M-B137), ובכל אחת קונוס או הפרדה (שרשרת 1, שלב 7).
4. **מילים אסורות.** '121' אסורה. 122 המילים האחרות לא הוכרעו (M-B117).

**שרשרת 6: סימטריות**
1. **אינוולוציות.** ‏μx, ‏μK מתחלפות על 𝒟, עם טבלת V₄ (M-B076).
2. **הצמדה.** דרך z לקידוד lex (M-B077).
3. **Aut בסדר.** ‏Aut(D) = {id}, והאנטי-אוטומורפיזם היחיד הוא μx×μK (M-B048).
4. **בקרה.** מוטנט מצמד μK″ נכשל ב־6,930,288 נקודות (M-B134).
5. **השוואה.** ‏Aut(Q) = S₈ (M-B025) מול Aut(P₁₂₈) = {id} (M-B016).

**שרשרת 7: מחלקות השערות ושובך יונים**
1. **ספירת נעלמים.** C(8+d,d) נעלמים מול 1,748 משוואות: ‏d ≤ 5 ניתן להפרכה, ‏d = 6 לא (M-B189).
2. **ערובה.** e·S < W (M-B187).
3. **מבחן.** ב־d = 2, 3 אין חוק (M-B161).
4. **ממצא.** 16 יחסים ממעלה 3, וכולם מזהות השעון (M-B115).

---

## T7 — פתוחים וחסרים (מאוחד, עם מסלול החיפוש)
| # | פריט | חיפשו (סוכן: ענפים) | מצב מאוחד |
|---|---|---|---|
| 1 | f-vector, ‏χ, ‏h*, ‏L(t), ‏H-rep אי-יתיר של Q=36·Δ_7 | A1 (R1-blind, hopeful-darwin): רק Δ של x; A2 (4 ענפים): לא נמצא ב־12 כינויים; A3 (branch2, upbeat-davinci, dazzling-edison, simplx): רק C(43,7); A4 (epic-gauss, youthful-lamport, upbeat-brown, merge-combinatorial): לא נמצא | **נסגר** בענפי A5 (festive-brown: V15–V17; determined-hamilton: clean_clone_run) ובענפי A6 (simplex-merge archive, fervent-bell): M-B003, M-B006, M-B002 |
| 2 | H-rep של conv(Im m) | A4: לא נמצא; A3: לא נמצא | **נסגר:** P₁₂₈, ‏128 פאות (M-B010, M-B034) |
| 3 | TUM / TDI של מערכת האי-שוויונות: A_gap (x בלבד), 𝒟 עם E2–E7, ‏128 האי-שוויונות של P₁₂₈ | כל ששת הסוכנים, כל 24 הענפים | **פתוח.** קיים חלקית: y↔m אונימודולרי, ‏det L=1 (M-B156); בסיס A₇ עם det 1 (M-B156) |
| 4 | integrality gap כערך | A1, A2, A3, A4: לא נמצא; A5, A6: איכותי בלבד | **פתוח:** עד רציונלי 3331/60 ו־199 קודקודים לא שלמים (M-B064). אין ערך פער מטרה |
| 5 | דטרמיננטות של תת-מטריצות של מערכת האי-שוויונות | A2, A3, A4: לא נמצא; A5, A6: רק סימפלקסי טריאנגולציה | **פתוח.** 41,688 שייך למטריצת נתונים, ו"שרירותי" (M-B159) |
| 6 | Lip(f) של **מעבר** f על 𝒟/Q, ביחס למטריקה מוצהרת | A1: ‏Lip(z) לא חושב; A2: לא; A3, A4: לא; A5, A6: רק Lip(Φ) | **פתוח.** הצעת A4: ‏μx×μK ביחס ל־d_M = L1(G,G′)/2 + [pos≠pos′] (12_joint_geometry.py:107) |
| 7 | Lyapunov V(x_n) / monovariant לאורך S11 | כל השישה | **פתוח.** קיים רק על 4,558 (אובייקט אחר); השמורות קבועות על 𝒟 (M-B110, M-B150) |
| 8 | זיהוי F/f | A1, A2, A3, A4, A5, A6 | **פתוח.** הופרכו: אפיני מסדר 1–2 מודולו |𝒟|, ‏GF(p), פולינומי ממעלה ≤ 3, חוק C⁺ מעל F₇, ‏AGL/S₇, מנות גסות. נשארו: סדר k>1, תלות בזמן, מצב מלא (M-B112); מעלה 4–5 ([N10], ‏A3); רכיב הסיב על Q×{0..6} (A5); אופרטור בחירה בתוך 𝒞_{n+1} (MASTER:424, ‏A6); חקירה 7 רצה רק על 150 רשומות ובשלבים 0–2 (A2); ‏I0–I12 לא הורצו (A3) |
| 9 | f^{-1}(A) ⊆ A | A5 (4 ענפים) | **פתוח** לכל A (M-B091). f(A) ⊆ A: נכשל לליבה K (M-B146), ומתקיים ל־A = S (M-B119) |
| 10 | שימור סדר / אנדומורפיזם מונוטוני | A2: "לא נבדק"; A3: בסדר Gale×C בסיבי w | **חלקי:** הופרך ב־Gale×C, ‏τ ≥ 1164 > 874 (M-B191). לא נבדק בסדר על 36·Δ_7 |
| 11 | אינדוקציית אינווריאנט לולאה | A1: פענוח חמדני; A4, A5: לא נמצא | **חלקי:** קיים למשפט 7 (M-B186); חסר על המסלול (M-B185) |
| 12 | חרוטים נורמליים | A1, A2, A5: לא נמצא | **חלקי:** חרוטים משיקים קיימים, 930 קרניים (M-B037) |
| 13 | טריאנגולציה אונימודולרית של conv(S) | A6 | **פתוח** (IDENTITY:471, M-B040) |
| 14 | בחירת ספי E2–E7 ומוסכמת E3 | A1, A4 | **פתוח** (T4-3, T4-4) |
| 15 | Θ: הבחנה בין B ל־C; מבחן פרוספקטיבי לקונוסים | A6 | **פתוח:** למחלקות w≥1 יש רק 7 מעברים |
| 16 | f(z₁₇₄₈); ‏122 מילים אסורות מינימליות | A4 | **פתוח** (M-B117) |
| 17 | הצמדה דרך קידוד שאינו colex/lex, למשל דרך m∈36Δ_7 | A4 | **פתוח** |
| 18 | הצימוד Abc_t → x_{t+1} | A1 (FC:141) | **פתוח** |
| 19 | הריצה המלאה של חקירה 8 v3 (רצה על 150 שורות) | A5 | **פתוח** |
| 20 | גבול S10/S11 | A2 | תלוי מודל. עובדה שאינה תלויה במודל: "Abc = 8 לא מופיע אחרי 2011-03-01". ראו גם T2-41 |
| 21 | קבצים חסרים במניפסט | A3: spec_v3; ‏A5: ‏DECISIONS_LOG, הגדרת P, ‏Aut(P₁₂₈), ‏h* המלא, תוויות F₁…F₇; ‏A6: ‏shift_results.json, ‏7_policy_checks.txt, ‏segments_checks.py, הקובץ הגולמי והקודים 01 ו־04 של v5 (O1, O2), המאמת של simplex_identity (O5) | **נסגרו חוצי-סוכנים:** הגדרת P (M-B063), ‏Aut(P₁₂₈) (M-B016), ‏h* המלא (M-B060) ומשפחות F1–F7 (M-B034). **פתוחים:** spec_v3, ‏DECISIONS_LOG, ‏shift_results.json, ‏7_policy_checks.txt, ‏segments_checks.py, ‏O1, ‏O2, ‏O5 |
| 22 | אי-יתירות 7 אי-השוויונות של P⊂ℝ⁶ | A1 | אובייקט אחר (x בלבד), ואינו בגוף |

---

## T8 — כיסוי לפי ענף
עמודות 3–6 לקוחות מ־branch_base.tsv. "קבצי manifest שנבדקו" הוא מספר התכנים במניפסטים של כל הסוכנים, שמופיעים בענף, וקיבלו סטטוס ב־A*_files.tsv. "נקראו-עומק" כולל את שני הסטטוסים "נקרא-עומק". "טענות סוכנים (גולמי)" הוא מספר טענות הסוכנים שהענף מופיע בעמודת הענפים המועשרת שלהן. "שורות רישום M" הוא אותו מספר אחרי המיזוג.

| ענף | סוכן | קבצים (כולל zip) | תכנים שונים | נסרקו | תואמי מטריצה | קבצי manifest שנבדקו (כל הסוכנים) | נקראו-עומק | מהם תרמו טענות | התאמה רעשית שנדחתה | אובייקט אחר | טענות סוכנים (גולמי) | שורות רישום M (סה"כ / גוף) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mor99:claude/fervent-bell-fnpcy4 | A6 | 517 | 250 | 250 | 163 | 163 | 159 | 15 | 4 | 0 | 73 | 57 / 57 |
| Mor:claude/R1-blind | A1 | 522 | 506 | 506 | 249 | 249 | 175 | 23 | 60 | 14 | 93 | 55 / 27 |
| Mor:claude/admiring-babbage-6frgmj | A5 | 2478 | 1297 | 1297 | 208 | 208 | 131 | 44 | 28 | 49 | 142 | 87 / 69 |
| Mor:claude/blissful-gauss-a9wsla | A2 | 2540 | 1320 | 1320 | 208 | 208 | 131 | 48 | 27 | 50 | 117 | 59 / 41 |
| Mor:claude/branch2-scientific-protocol-6m3gms | A3 | 2530 | 1320 | 1320 | 220 | 220 | 138 | 50 | 27 | 55 | 121 | 66 / 49 |
| Mor:claude/brave-brown-zobtpd | A1 | 178 | 168 | 168 | 69 | 69 | 38 | 11 | 3 | 28 | 21 | 14 / 12 |
| Mor:claude/dazzling-edison-5c0ijv | A3 | 2722 | 1442 | 1442 | 255 | 255 | 141 | 49 | 27 | 87 | 109 | 61 / 44 |
| Mor:claude/determined-hamilton-qg6l05 | A5 | 2557 | 1376 | 1376 | 251 | 251 | 131 | 47 | 67 | 53 | 110 | 65 / 48 |
| Mor:claude/epic-gauss-vc5clg | A4 | 2467 | 1286 | 1286 | 195 | 195 | 118 | 40 | 28 | 49 | 103 | 59 / 42 |
| Mor:claude/fervent-knuth-gd0wpk | A2 | 2458 | 1277 | 1277 | 194 | 194 | 118 | 40 | 27 | 49 | 97 | 54 / 37 |
| Mor:claude/festive-brown-05zgwx | A5 | 2648 | 1433 | 1433 | 286 | 286 | 180 | 63 | 27 | 79 | 139 | 87 / 66 |
| Mor:claude/focused-ramanujan-rznyro | A2 | 2306 | 1222 | 1222 | 168 | 168 | 95 | 29 | 25 | 48 | 65 | 39 / 31 |
| Mor:claude/github-documentation-system-29xco7 | A6 | 2487 | 1306 | 1306 | 211 | 211 | 126 | 40 | 36 | 49 | 97 | 54 / 37 |
| Mor:claude/github-documentation-system-pm8w4q | A2 | 2458 | 1277 | 1277 | 194 | 194 | 118 | 40 | 27 | 49 | 97 | 54 / 37 |
| Mor:claude/hopeful-darwin-6rj5pd | A1 | 162 | 112 | 112 | 46 | 46 | 28 | 14 | 1 | 17 | 38 | 27 / 16 |
| Mor:claude/mathematical-spaces-dynamics-22ca8g | A5 | 2481 | 1300 | 1300 | 210 | 210 | 134 | 47 | 27 | 49 | 121 | 75 / 57 |
| Mor:claude/merge-combinatorial-topological-identities-9u7csw | A4 | 2463 | 1282 | 1282 | 195 | 195 | 119 | 41 | 27 | 49 | 115 | 71 / 53 |
| Mor:claude/nice-pasteur-w3a30u | A1 | 251 | 239 | 239 | 96 | 96 | 60 | 17 | 5 | 31 | 41 | 24 / 22 |
| Mor:claude/simplex-merge-identity-iilny6 | A6 | 2655 | 1374 | 1374 | 265 | 265 | 175 | 51 | 41 | 49 | 157 | 107 / 90 |
| Mor:claude/stoic-cannon-9xo0uh | A6 | 2640 | 1373 | 1373 | 215 | 215 | 119 | 40 | 45 | 51 | 101 | 55 / 38 |
| Mor:claude/upbeat-brown-osjnq5 | A4 | 2539 | 1316 | 1316 | 205 | 205 | 127 | 43 | 27 | 51 | 108 | 64 / 47 |
| Mor:claude/upbeat-davinci-lmgylr | A3 | 2469 | 1288 | 1288 | 198 | 198 | 119 | 40 | 27 | 52 | 97 | 54 / 37 |
| Mor:claude/youthful-lamport-vkt3vv | A4 | 2473 | 1292 | 1292 | 202 | 202 | 126 | 42 | 27 | 49 | 105 | 60 / 43 |
| Mor:simplx | A3 | 2700 | 1410 | 1410 | 240 | 240 | 146 | 52 | 27 | 67 | 115 | 66 / 47 |


**הערות:**
- **התאמה מלאה:** בכל 24 הענפים מספר התכנים שנבדקו שווה למספר תואמי המטריצה. כל תוכן שעבר את מטריצת השאילתות קיבל סטטוס אצל סוכן כלשהו.
- **brave-brown ו־nice-pasteur:** לא היו להם תכנים בלעדיים במניפסט של A1. הכיסוי שלהם נובע מתכנים משותפים שנבדקו אצל סוכנים אחרים.
- **simplex-merge-identity ו־fervent-bell:** לשני הענפים האלה התרומה הייחודית הגדולה ביותר לגוף, 90 ו־57 שורות גוף. שם נמצאים P₁₂₈, משפט 7 והכרעת Θ.


---

# נספח — סיכום המאמת העצמאי

# סיכום אימות בלתי-תלוי (V)

## אישורים (מתוך BRIEF.md, סעיף 2)
- "אני מאשר: אשתמש רק בשפה ובפורמליזם של שלושת התחומים כפי שהוגדרו, ללא תיאור ביצוע טכני."
- "אני מאשר: האובייקט הוא S11 (S1–S11), N=37, K=7, k_6=6, |𝒟|=16,273,488, Q=36·Δ_7; abc הוא איבר יחד עם QWERTY; לא אציג ממצאים על K=31 או K=36."
- "אני מאשר: לא אעבוד מהזיכרון; כל טענה מעוגנת בקובץ ובשורה."

לא נקראו קובצי A*_report.md. הקובץ המלא: `SP/out/V_verification.tsv` (147 שורות).

## היקף
- **טענות מפתח:** 87 שורות שמכסות את כל 19 נושאי המפתח.
- **מדגם:** 60 טענות, 10 לכל סוכן. המדגם מרובד לפי DS/PG/CO (3/3/3, ועוד אחת לתחום הגדול). הדגימה נעשתה ב-`random.Random(7)` על מספרי השורות (1 = השורה שאחרי הכותרת). שורות המפתח ושורות "לא נמצא" בלי מקור הוצאו מהמדגם.
- כל קובץ שצוטט אותר במאגר, בענף או בתוך zip, ונקרא בשורה המצוטטת.

## ספירות
| קבוצה | מאומת | מאומת עם תיקון שורה | שגוי | לא נמצא במקור | פורמליזם לא/חלקי | היקף לא/חלקי |
|---|---|---|---|---|---|---|
| מפתח (87) | 77 | 10 | 0 | 0 | 0 | 1 / 6 |
| מדגם (60) | 55 | 5 | 0 | 0 | 1 / 2 | 6 / 11 |

## שחזור בלתי-תלוי של ערכים, בספירה מלאה או מנוסחה
- |𝒟| = 7·C(37,6) = 16,273,488.
- C(43,7) = 32,224,114.
- |S| = C(37,7) − C(30,7) + 7·C(36,5) = 10,898,616.
- f(P₁₂₈) = (79,465,1224,1775,1476,665,128), ולכן χ = 2.
- Σh* = 33,693,524,850 = 7!·Vol.
- מפולינום ארהרט: L(1) = 10,898,616, ‏L(2) = 1,078,994,848, ‏(−1)⁷L(−1) = 4,688,720 = h*₇.
- **ספי המפרט** (E2 Abc∉{R,T,y}, E3 R≥Abc, E4 Q≤23, E5 y≥11, E6 ריצה≤4, E7 41≤Σ≤182):
  - מספרי הנקודות המפרות: E2–E7 = 16,506 / 10,202 / 21,021 / 1,470 / 7,168 / 31,164.
  - |Δ_eff| = 2,318,040, ‏|D_eff| = 16,202,683.
- **ספי המעטפת של R1** (E2 Abc∉{T,y}, E3 Abc≤R, E4 Q≤24, E6 ריצה≤5, E7 39≤Σ≤187; R1/outputs/03.10.txt:3-9):
  - |D_eff| = 16,242,723.
  - מספרי הנקודות המפרות: 644 / 10,202 / 12,012 / 1,470 / 224 / 14,196.
- 2 sin(7π/16) = 1.9615705608.
- C(14,6) = 3,003, ו-7·3,003 = 21,021 (סף Q≤23). ‏C(13,6) = 1,716, ו-7·1,716 = 12,012, תואמים לסף R1 Q≤24.
- 173 / 27 / 7 = הערך המרבי של e שמקיים e·S < W עבור (W,S) = (1740,10), (1704,63), (1584,211).
- 1,236 + 512 = 1,748.
- C(43,7) − C(36,7) = 23,876,434.

## הכרעות בנקודות הכפולות
- **|D_eff|:** הערך 16,202,683 מתקבל בספי המפרט, והערך 16,242,723 בספי מעטפת R1, שהם קצוות S11. אלה שני סטים של ספים, לא סתירה.
- **S11 עוברים:**
  - 1,749/1,749 בספי R1. זה נכון בהגדרה, כי הספים הם הקצוות של S11 (R1/outputs/02.9.txt:16).
  - 1,743/1,749 בספי המפרט, עם 6 כשלים (sources.json:770,775).
  - ה-1,743 שב-R1/outputs/11.8.txt:17 שייך לאובייקט אחר: **המצבים הדואליים μ(S11)**, בספי R1.
- **הזרקה (x,C)→Q:** ההעתקה חד-חד-ערכית רק עם סימון המיקום, כלומר (m,j) או (z,pos): ‏16,273,488 תמונות שונות. ההעתקה (x,C)↦m לבדה אינה חח"ע: יש לה 10,898,616 תמונות, ו-4,103,247 מהן מתקבלות מיותר ממקור אחד. ניסוח בלי הסימון שגוי.
- **E4:** הערך C(14,6) = 3,003 נכון. הערך C(13,6) שנמסר תוקן ב-compute_all_output.txt:51.
- **Θ:** אותה שאלה הוכרעה אחרת בגרסאות שונות:
  - v2: חריגה מטווח Σ_N.
  - v3 עד v5: CASE B/C.
  - v6 בהרצה "האחרת": NOT CASE A (117).
  - v6 החדש: NOT CASE A על 223 אילוצים.
  - MASTER §4.4: NOT CASE A על 6 אילוצים, עם צמצום ב-39 מעברים, ו-B ו-C לא ניתנים להבחנה.
  - investigation8_v6 (08_gate): **הכרעה A** (0 נכנסות).
- **Aut(D):**
  - המקור הראשוני (REPORT_corrected_research טענה 11.6, ש׳ 403-406): ‏Aut(D) = {id}, והאנטי-אוטומורפיזם היחיד הוא μx×μK.
  - ℤ2×ℤ2 = ⟨μx,μK⟩ היא חבורת העתקות שפועלות רכיב-רכיב על 𝒟, לא Aut של הסדר.
  - S_7×ℤ_2 (סדר 10,080) של R1 היא חבורת הסימטריות של המנסרה conv(Δ×K), מבנה שלישי.

## שגיאות שנמצאו
**שגיאות ערך אצל הסוכנים: 0.** בכל 147 הבדיקות הערך המדווח תואם את המקור.

**שגיאות ציטוט (15, תוקנו בעמודה correct_file:line):**
- A4-045: ‏15 → 15-22.
- A4-015: ‏769 → 769-778. הערך נמצא בש׳ 770.
- A3-031: ‏25 → 25-40.
- A3-040: ‏103 → 103,106-110.
- A3-041: ‏35 → 35-37.
- A2-041: ‏16-20 → 13-17.
- A4-048: ‏82 → 80-83.
- A6-068: השורה שצוטטה מכסה רק את v2. נוספו v3:336, v4:540, v5:520, other-v6:1671 ו-v6:2006.
- A1-PG-025: ‏393 → 393-406.
- A1-DS-038: ‏376 → 376-380.
- A3-042: ‏10 → 10,15-17.
- A4-018: ‏125 → 125-126.
- A4-030: ‏140 → 140-143.
- A4-046: ‏1121 → 1121-1122, 704-713.
- A5-055: **קובץ שגוי.** הציטוט אינו ב-SPEC_v3.md, אלא ב-s11_alphabet/IDENTITY_SKEW.md:85.

**שגיאת תוכן במקור, לא אצל הסוכן:**
- A2-033 מצטט נכון תיעוד נגזר שלפיו "חבורת האוטו+אנטי-אוטו של (Δ,≤)×(K,≤) היא Z₂×Z₂". זה סותר את טענה 11.6 במקור הראשוני: החבורה היא {id, μx×μK} ≅ ℤ2.

**דליפות היקף (scope_ok=לא):**
- A1-DS-041: נקודות השבת של T_can של R1 על Δ, שהוא x בלבד.
- A1-DS-040: ‏39−x על Δ.
- A1-PG-002, A1-PG-003, A1-PG-023, A1-PG-030: ‏L(t), אינטרוולים וסריג של Δ, כולם x בלבד.
- A1-CO-065: ‏P⊂ℝ⁶.

אצל A1 יש דפוס עקבי של טענות על Δ (x בלבד) שתויגו "S11 K=7 abc∈QWERTY". הן אינן על 𝒟.

**היקף חלקי (scope_ok=חלקי):**
- W328 ולא S11 המלא: A2-007, A2-019, A2-023, A4-009, A4-050.
- בסיס השעון (φ,h) ולא 𝒟: ליבת K ב-A5-064/065, ו-A4-018.
- נוסף משתנה w, כלומר 𝒟×ℤ/7: A3-040, A3-041, A3-042.
- SYS S1–S11 (האוכלוסייה המשנית): A5-051, A5-052, A5-067.
- המנסרה conv(Δ×K): A1-PG-018.
- הסיב 31Δ₆: A5-055.
- ספירה ברמת Δ: A1-CO-075.

**פורמליזם:**
- A6-086 (לא): כלל כיול סטטיסטי. הוא משתמש בהזזות מעגליות, בסף r/1748 ≤ 1/100 ובתיקון בונפרוני, ואלה מחוץ לשלושת התחומים.
- A1-PG-003 (חלקי): הערך כולל קטע קוד.
- A1-CO-081 (חלקי): הערך הוא שורת קוד של בודק אוטומטי.
- הערה ל-A5-082: התווית "L2" במקור היא שם הלמה. האי-שוויון עצמו ב-L1.

**מקורות superseded שצוטטו:** A3-015, A3-034, A3-050, A6-008, A6-045 (v5), A6-049. בכולם הערך נכון. עבור A6-045 קיים חישוב חוזר ב-recompute_S11_output.txt:25.


---

# נספח — מטריצת השאילתות (תחום|קטגוריה|זווית × ענף): מספר התכנים הייחודיים התואמים
קודי התחומים: DS, PG, CO. קטגוריות: metric=מדד, compute=חישוב, check=בדיקה. זוויות: term=מונח ישיר בעברית ובאנגלית, symbol=סימון מתמטי, role=תפקיד או פעולה, file=שם קובץ, סקריפט או לוג.

| query | fervent-bell-fnpcy4 | R1-blind | admiring-babbage-6frgmj | blissful-gauss-a9wsla | branch2-scientific-protocol-6m3gms | brave-brown-zobtpd | dazzling-edison-5c0ijv | determined-hamilton-qg6l05 | epic-gauss-vc5clg | fervent-knuth-gd0wpk | festive-brown-05zgwx | focused-ramanujan-rznyro | github-documentation-system-29xco7 | github-documentation-system-pm8w4q | hopeful-darwin-6rj5pd | mathematical-spaces-dynamics-22ca8g | merge-combinatorial-topological-identities-9u7csw | nice-pasteur-w3a30u | simplex-merge-identity-iilny6 | stoic-cannon-9xo0uh | upbeat-brown-osjnq5 | upbeat-davinci-lmgylr | youthful-lamport-vkt3vv | simplx |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS|metric|term | 75 | 13 | 142 | 150 | 155 | 20 | 162 | 148 | 138 | 135 | 157 | 118 | 150 | 135 | 22 | 142 | 135 | 27 | 163 | 151 | 143 | 137 | 142 | 162 |
| DS|metric|symbol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| DS|metric|role | 29 | 19 | 54 | 59 | 68 | 13 | 65 | 81 | 49 | 49 | 82 | 39 | 59 | 49 | 16 | 51 | 49 | 20 | 53 | 60 | 51 | 50 | 51 | 65 |
| DS|metric|file | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 6 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 3 | 2 | 2 | 2 | 2 |
| DS|compute|term | 5 | 0 | 78 | 81 | 84 | 11 | 80 | 110 | 78 | 77 | 77 | 74 | 87 | 77 | 12 | 77 | 77 | 15 | 80 | 89 | 77 | 79 | 79 | 80 |
| DS|compute|symbol | 16 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| DS|compute|role | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DS|compute|file | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 3 | 1 |
| DS|check|term | 10 | 13 | 28 | 21 | 24 | 6 | 38 | 32 | 15 | 15 | 30 | 13 | 26 | 15 | 0 | 15 | 15 | 10 | 18 | 23 | 15 | 17 | 15 | 34 |
| DS|check|symbol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DS|check|role | 5 | 4 | 15 | 18 | 21 | 9 | 17 | 17 | 14 | 14 | 18 | 12 | 16 | 14 | 4 | 15 | 14 | 11 | 15 | 21 | 14 | 14 | 14 | 21 |
| DS|check|file | 0 | 0 | 2 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| PG|metric|term | 155 | 3 | 28 | 26 | 30 | 11 | 40 | 31 | 20 | 17 | 73 | 11 | 30 | 17 | 11 | 32 | 18 | 12 | 69 | 29 | 25 | 18 | 18 | 30 |
| PG|metric|symbol | 22 | 0 | 25 | 32 | 31 | 15 | 23 | 27 | 23 | 23 | 23 | 16 | 31 | 23 | 12 | 23 | 23 | 15 | 24 | 32 | 23 | 23 | 23 | 23 |
| PG|metric|role | 21 | 1 | 13 | 13 | 12 | 5 | 12 | 15 | 12 | 12 | 12 | 5 | 19 | 12 | 11 | 14 | 12 | 5 | 19 | 22 | 12 | 13 | 12 | 12 |
| PG|metric|file | 4 | 0 | 9 | 9 | 9 | 4 | 18 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 0 | 10 | 9 | 4 | 9 | 10 | 9 | 9 | 9 | 13 |
| PG|compute|term | 145 | 49 | 92 | 83 | 92 | 38 | 137 | 148 | 79 | 79 | 164 | 67 | 99 | 79 | 31 | 94 | 80 | 50 | 151 | 94 | 90 | 83 | 83 | 118 |
| PG|compute|symbol | 46 | 0 | 3 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 37 | 0 | 8 | 0 | 0 | 2 | 1 | 0 | 18 | 1 | 2 | 0 | 0 | 8 |
| PG|compute|role | 68 | 259 | 213 | 212 | 224 | 62 | 253 | 237 | 205 | 204 | 275 | 172 | 214 | 204 | 43 | 213 | 208 | 96 | 228 | 224 | 211 | 210 | 214 | 237 |
| PG|compute|file | 33 | 1 | 2 | 2 | 2 | 1 | 6 | 9 | 2 | 2 | 5 | 2 | 2 | 2 | 1 | 2 | 2 | 1 | 79 | 2 | 2 | 2 | 2 | 2 |
| PG|check|term | 62 | 30 | 174 | 184 | 185 | 17 | 179 | 208 | 168 | 167 | 191 | 150 | 183 | 167 | 12 | 167 | 167 | 51 | 183 | 186 | 169 | 168 | 171 | 182 |
| PG|check|symbol | 5 | 4 | 3 | 3 | 3 | 0 | 3 | 3 | 3 | 3 | 6 | 3 | 9 | 3 | 0 | 3 | 3 | 3 | 4 | 5 | 3 | 3 | 3 | 3 |
| PG|check|role | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| PG|check|file | 0 | 5 | 12 | 15 | 10 | 1 | 9 | 9 | 9 | 9 | 17 | 6 | 10 | 9 | 2 | 9 | 9 | 4 | 10 | 12 | 9 | 9 | 10 | 9 |
| CO|metric|term | 44 | 256 | 128 | 142 | 143 | 58 | 132 | 135 | 127 | 126 | 156 | 107 | 140 | 126 | 39 | 127 | 126 | 77 | 140 | 149 | 130 | 126 | 129 | 131 |
| CO|metric|symbol | 43 | 0 | 5 | 5 | 5 | 0 | 5 | 8 | 5 | 5 | 5 | 5 | 14 | 5 | 0 | 5 | 5 | 0 | 14 | 6 | 6 | 5 | 5 | 5 |
| CO|metric|role | 41 | 251 | 96 | 102 | 106 | 44 | 108 | 100 | 96 | 96 | 123 | 87 | 104 | 96 | 20 | 99 | 98 | 60 | 116 | 108 | 104 | 98 | 101 | 105 |
| CO|metric|file | 0 | 0 | 16 | 16 | 16 | 5 | 16 | 17 | 16 | 16 | 16 | 16 | 16 | 16 | 3 | 16 | 16 | 5 | 16 | 17 | 16 | 16 | 16 | 16 |
| CO|compute|term | 33 | 28 | 74 | 76 | 75 | 15 | 84 | 69 | 68 | 67 | 80 | 49 | 76 | 67 | 27 | 69 | 67 | 26 | 77 | 82 | 70 | 68 | 70 | 82 |
| CO|compute|symbol | 7 | 228 | 22 | 24 | 25 | 8 | 29 | 22 | 22 | 22 | 37 | 20 | 28 | 22 | 0 | 23 | 22 | 19 | 29 | 25 | 27 | 22 | 22 | 27 |
| CO|compute|role | 91 | 48 | 184 | 188 | 188 | 18 | 210 | 195 | 180 | 179 | 222 | 164 | 187 | 179 | 17 | 186 | 179 | 39 | 217 | 195 | 188 | 184 | 186 | 200 |
| CO|compute|file | 2 | 0 | 8 | 8 | 8 | 8 | 8 | 9 | 8 | 8 | 12 | 8 | 8 | 8 | 6 | 8 | 8 | 8 | 12 | 8 | 8 | 8 | 8 | 8 |
| CO|check|term | 40 | 0 | 3 | 5 | 3 | 1 | 3 | 3 | 3 | 3 | 7 | 1 | 14 | 3 | 2 | 3 | 3 | 1 | 4 | 10 | 3 | 3 | 4 | 4 |
| CO|check|symbol | 0 | 1 | 4 | 5 | 6 | 1 | 5 | 4 | 4 | 4 | 6 | 0 | 11 | 4 | 3 | 4 | 4 | 0 | 4 | 9 | 5 | 4 | 4 | 5 |
| CO|check|role | 6 | 0 | 3 | 3 | 3 | 0 | 3 | 3 | 3 | 3 | 4 | 3 | 6 | 3 | 0 | 3 | 3 | 0 | 3 | 6 | 3 | 3 | 4 | 3 |
| CO|check|file | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
