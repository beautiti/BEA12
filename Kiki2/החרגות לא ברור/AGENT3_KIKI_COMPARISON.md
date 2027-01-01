# יישור אסימונים, כיסוי היסטוריה, והשוואה מלאה ל-Kiki (סוכן 3)

ענף `Kim` במאגר `beautiti/Mor`, ‏`/home/user/mor99`. נכתב 2026-12-12.

**מקרא הראיות:**
- **[פ]** פלט או סקריפט גולמי שנקרא בסבב הזה מתוך ה-blob עצמו. מצוינים blob (8 תווים ראשונים), נתיב ומספר שורה.
- **[ת]** נאסף מתיעוד קיים בתיקייה הזו או ב-`Kiki/`, בלי חיפוש חוזר. אם השורה הגולמית נבדקה גם בסבב הזה, זה מצוין. אם לא, כתוב **"לא אומת בסבב זה"**.
- **[ח]** חישוב אריתמטי שלי על מספרים שמופיעים בפלט. החישוב כתוב במלואו.

**שתי הבנות שביקשת שאציין במפורש:**
1. **הבנתי:** ל-Θ יש בקורפוס שלוש משמעויות, והן שכבות של אובייקט אחד. משמעות 2 (המסנן ‏𝒞) היא רכיב בתוך משמעות 1 (פונקציית המעבר Θ ≡ Γ). משמעות 3 (המכפלה המעוותת) היא סיווג של משמעות 1. אי אפשר ליישר בין המקורות כשאסימון נושא משמעויות כפולות. לכן בסעיף 1 כל משמעות מקבלת אסימון נפרד, וכך גם כל סימן אחר שנושא יותר ממשמעות אחת.
2. **הבנתי:** החיפוש הקודם לא כיסה את היסטוריית Mor, כלומר blobs שאינם בקצה של אף ענף. סעיף 2 מכסה אותם, בשני המאגרים, עבור כל קובץ שעליו נשענת ההשוואה.

**"המכונה" בסעיף 3** היא התיקייה `Kiki/` בענף Kim:
- `ANSWERS.md` ‏(107b5348)
- `JOURNAL.md`
- `README.md`
- `SYNTHESIS_SELECTION.md` ‏(b5fa2735)
- `code/`
- `out/`

---

## 1. יישור והפרדה של האסימונים

### 1.1 ‏Θ: שלוש שכבות של אובייקט אחד

| # | המשמעות | הנוסח במקור | מקור | **האסימון המופרד** |
|---|---|---|---|---|
| Θ-1 | פונקציית המעבר | "‏Γ ≡ Θ \| ‏Γ: (H_n, t_{n+1}) ↦ s_{n+1} ∈ Ω_{r(t_{n+1})} (D1). הצורה המפורשת שלה לא נקבעה" | [פ] ‏`Kiki2/agent/laws_review/src/06_LAWS.md` (bf260c55) שורה 120; שורה 130 (‏"Θ ≡ Γ"); שורה 80 (‏"Γ \| Θ \| פונקציית המעבר") | **‏Γ** (שקול ל-‏Θ_Γ) |
| Θ-2 | המסנן התלוי במחלקה: קבוצת המועמדים | "‏Θ₀=S, כלומר L1–L4 אינם מצמצמים … מכאן 𝒞_{n+1} = (m′∈S : m′−m_n∈A₇) ∩ קונוסים ∩ זמן (M-B120)" | [פ] ‏`branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/registry/M_tables.md` (7bc8a4d6) שורה 281 | **‏𝒞_{n+1}**. האפס שלו, ‏𝒞⁰_{n+1} := S, מחליף את "Θ₀ = S" |
| | | "𝒞_{n+1} = { m′ ∈ S : m′ − m_n ∈ A₇ } ∩ 𝒞_geometry(c_n) ∩ 𝒞_time(c_n)" ו-"גם L2–L4 לא מוסיפים צמצום (Θ₀)" | [פ] ‏`branch_docs/Mor99/Titi/master_synthesis/MASTER_SYNTHESIS.md` (ffb5e851) שורות 389 ו-391 | |
| | | "‏Θ בסקריפטי הניתוח הגאומטרי משמש גם כיחס סינון, וזה שימוש משני שאינו הגדרת המערכת" | [פ] ‏06_LAWS שורה 95 | |
| | | אותו אובייקט כמפה רב-ערכית: "‏Π(b, s) = { s′ ∈ Ω_{r(t_{n+1})} : Φ(s′) ∈ 𝓗_c ∩ 𝓒_c ∩ 𝓔_c, ‏M1–M4 מתקיימים, ‏s′ ∉ H_n }" | [פ] ‏`DEFINITIONS_KIM2.md` (74de84f6) §14.4, שורות 314–334 | **‏Π(b, s)**, אותו אובייקט ברמת המצב s |
| Θ-3 | המכפלה המעוותת | "‏Θ(b, x) = (θ(b), T_b(x)) \| — \| שקולה למתמר Mealy. בסיס הזמן: ‏φ⁺ = φ + h mod 7, ‏(N_A, K) = reg(date)" | [פ] ‏06_LAWS שורה 764 | **‏Θ_⋊(b, x) = (θ_B(b), T_b(x))** |
| | | "skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}" | [פ] ‏`Kiki2/laws_review/main/src/evidence_outputs/A7_skew_product_output.txt` (4fb7ef97) שורה 13 | |
| | | "‏Π̂ : B × Ω_r ⊸ B × Ω_r, ‏Π̂(b, s) := {(σ(b), s′) : s′ ∈ Π(b, s)}" | [פ] ‏DEFINITIONS_KIM2 §5.1, שורות 115–118 | **‏Π̂**, הגרסה הרב-ערכית של Θ_⋊ |

**היחסים בין שלוש השכבות, מתוך הנוסחאות של המקורות:**
- **‏Θ-2 רכיב בתוך Θ-1.**
  - **הנוסחה המועמדת:** ‏`x_{n+1} = … arg extr_{x in A(H_n, t_{n+1})} Psi_Theta(…)`.
  - **קבוצת המועמדים שבה:** ‏`A(H_n, t_{n+1}) = { … x in intersection_{k=b(n)}^{n} (H_k intersection C_k intersection E_k) \ {x_k} }`.
  - **מקור:** 06_LAWS שורות 702–715.
  - **בכתיב המופרד:** ‏**Γ = Sel_{Ψ} ∘ 𝒞**. החיתוך ‏𝓗_k ∩ 𝓒_k ∩ 𝓔_k הוא ‏𝒞_geometry, ו-Sel_{Ψ} הוא arg extr של Ψ_Θ.
  - **אותו פירוק ברישום מוקדם:** ‏"`S_{t+1} = δ(S_t, u_t)`" ו-"`y_{t+1} = g(S_{t+1}, u_t, 𝓜_t) ∈ 𝓜_t`" (‏[פ] ‏`step1749_rebuild/PREREG_P.md` (33126885) שורות 7–8).
- **‏Θ-3 סיווג של Θ-1.**
  - **המקור:** 06_LAWS שורה 764: "שקולה למתמר Mealy".
  - **בכתיב המופרד:** Θ_⋊ היא הצגה של Γ כמכפלה מעוותת.
  - **הבסיס:** ‏`b = (φ, h)` (A7 שורה 13), או ‏`b = (φ_n, φ_{n+1}, ⌊h_n/7⌋)` (DEFINITIONS §14.4).
  - **הסיב:** המצב.
  - **‏T_b:** מפת הסיב.

### 1.2 ‏θ קטנה, ‏T, ו-Ψ: האסימונים שנוגעים ב-Θ

| סימן | משמעות | מקור | אסימון מופרד |
|---|---|---|---|
| θ | מפת הבסיס, ‏θ(φ, h) = φ + h mod 7 | [פ] 06_LAWS שורה 764; ‏A7 שורה 13 | **‏θ_B** |
| θ | סף ההפסקה: "`PASS T100 theta : [14, 14, 14, 14, 14, 14, 14, 7, 7, 7, 7] \| theta(r) = 2*7/\|Slot(r)\|`" | [פ] ‏`kim2_code/the_rule.out` (9f94e7bc) שורה 1; ‏Kiki ‏`ANSWERS.md` §5 | **‏θ_thr(r)** |
| T | שכבת הזמן ‏(t_n, φ_n, h_n, hd_n, week, class, id_n) | [פ] 06_LAWS שורות 113 ו-138 | **‏𝒯** |
| T | הרכיב x₅ | [פ] 06_LAWS שורות 82 ו-113 | **‏x₅** |
| T | קבוצת הצעדים שנצפו: "`T (observed steps) = [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] ; \|T\| = 10`" | [פ] A7 שורה 6; ‏`10_identity.txt` (eafa3064) שורה 34: "`T = H = set of observed steps`" | **‏hSet** (06_LAWS שורה 168) |
| T_b | מפת הסיב של המכפלה המעוותת | [פ] 06_LAWS שורה 764 | **‏T_b** |
| T1–T5 | בדיקות 1–5 של ‏step1749_rebuild | [פ] ‏`PREREG_T1-T5.md` (b6185456) | **‏Test1–Test5** |
| T100–T301 | מזהי שורות ב-`the_rule.out` | [פ] the_rule.out | מזהים בלבד |
| Tight(m) | הפאות ההדוקות (שמו הקודם T(m)) | [פ] 06_LAWS שורה 207 | **‏Tight** |
| Ψ | ‏Ψ = (Φ, j), הקידוד ההפיך | [פ] ‏`recompute_S11_output.txt` (9e372c76) שורה 9: "`[R4] Psi^-1(m_n, j_n) = (x_n, C_n): 1749 of 1749`" | **‏Ψ** |
| Ψ_Θ | פונקציונל הבחירה: "שונה מ-Ψ = (Φ, j)" | [פ] 06_LAWS שורות 224 ו-725 | **‏Ψ_sel** |

### 1.3 כל שאר הסימנים שנושאים יותר ממשמעות אחת

שורה לכל משמעות. כשה-blob של מקור כבר צוין למעלה, הוא לא חוזר.

| סימן | משמעות | מקור (שורה) | אסימון מופרד |
|---|---|---|---|
| **λ** | פונקציית הפלט של Mealy: "`--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c`" | [פ] ‏`kim2_code/mealy_test.out` (a101f038) שורה 15 | **‏λ_A** (06_LAWS שורה 170) |
| λ | משקל ב-Ψ_Θ: "‏w_k, ‏λ \| המשקולות של Ψ_Θ. לא קבועות במאגר" | [פ] 06_LAWS שורה 227 | **‏λ_sel** |
| λ | ערך עצמי מרבי: "`lambda_max = 3.000000`" | [פ] A7 שורה 51; ‏10_identity שורה 191 (‏"`spectral radius λ = 3.000000`") | **‏λ_max** |
| λ | משתנה הפולינום האופייני (השם הקודם) | [פ] 06_LAWS שורה 206 | **‏ξ** |
| **σ** | השיקוף ‏σ(h) = 7 − h | [פ] 06_LAWS שורה 154 | **‏σ_h** |
| σ | הסעת הבסיס ‏σ: B → B | [פ] DEFINITIONS §5.1 שורה 118 | **‏σ_B** (= θ_B) |
| σ | קלט הזמן של האוטומט, ‏σ^A_n | [פ] 06_LAWS שורה 170 | **‏σ^A_n** |
| σ | תמורה ב-S7: "`most used sigma: [((3, 4, 6, 0, 1, 2, 5), 1)]`" | [פ] A7 שורה 27 | **‏π ∈ Sym₇** |
| σ | תמורה ‏σ ∈ Sym([1..N_A]) במשפחת העתקות | [פ] 06_LAWS §10.4 שורה 678 | **‏π_key** |
| σ | כלל ניקוד: "`=== (2) rule sigma: position of the true next state inside C_(n+1)`" | [פ] ‏`step1749_rebuild/out_C1_validate.txt` (54a07d4b) שורה 28 | **‏score rule** |
| **δ / Δ** | כלל המעבר של אוטומט, ‏δ_A | [פ] 06_LAWS שורה 170; ‏mealy_test שורה 2: "`--- delta: Q x Sigma -> Q, with Q = Omega_r`" | **‏δ_A** |
| δ | עדכון המצב בתוכנית P: ‏`S_{t+1} = δ(S_t, u_t)` | [פ] PREREG_P שורה 7 | **‏δ_P** |
| Δ, δ | הפרש בין רשומה n+1 לרשומה n (‏δg ≡ Δg) | [פ] 06_LAWS שורה 152 | **‏Δ(·)** (אופרטור) |
| Δ | מרווח הימים h: ‏`(φ_t, Δ)` ו-"`(z_t + Delta) mod 7`" | [פ] PREREG_T שורה 21; ‏`out_T2_control.txt` שורה 5 | **‏h** |
| Δ_n | פגם האיזומטריה: "`Delta = (\|\|dx\|\|_1 + \|dC\|) - \|\|dy\|\|_1 >= 0 at all steps: True`" | [פ] recompute_S11 שורה 25 | **‏Def_n** |
| kΔ_d | סימפלקס (31Δ₆, ‏36Δ₇) | [פ] 06_LAWS שורה 153; ‏A7 שורה 12 | **‏kΔ_d** |
| Δ | קבוצת השרשראות: "`unit moves staying in Delta`"; ‏"`D = Δ × [7]`" | [ת] ‏CLAUDE_MACHINE_CONDITIONS §1.6 (math_axioms). **לא אומת בסבב זה** | **‏𝒳** (06_LAWS שורה 158) |
| Delta(34) | שרשראות עם x₆ ≤ 34 | [פ] ‏`06_regimes_clocks.out` (7d707cbf) שורה 15 | **‏𝒳(34)** |
| δ | הסף בקריטריון MDL: ‏L(M) + L(נתונים \| M) < L(נתונים) − δ | [פ] 06_LAWS §10.5 | **‏δ_MDL** |
| **r / R** | פונקטור המשטר: ‏r: t ↦ r(t) ∈ {S1, …, S11} | [פ] 06_LAWS שורה 116 | **‏r(t)** |
| r1–r3 | מחלקות הבסיס של A7: "`elements per regime: {'r1': 1138, 'r2': 447, 'r3': 164}`" | [פ] A7 שורה 17; הכלל בסקריפט `A7_skew_product.py` (7943083b) שורות 5–8 ו-51–55 | **‏Bas1–Bas3** |
| R1–R3 | החלוקה של identity.py: "`members per regime: {1: 1284, 2: 346, 3: 119}`" | [פ] 10_identity שורות 100–102 | **‏IdR1–IdR3** |
| | **06_LAWS** שורה 86 ממפה "r1–r3, ‏R1–R3 \| Bas1–Bas3". שורות 385–389 ו-346 שם מפרידות: "‏R1/R2/R3 של `identity.py` (‏1,284 / 346 / 119) היא חלוקה שלישית. היא אינה Bas". הספירות בפלטים הגולמיים הן 1,138/447/164 ו-1,284/346/119 | [פ] | שני אסימונים |
| R000–R250 | מזהי שורות ב-`regularity_test.out` | [פ] (090e2af7) | מזהים בלבד |
| R000–R118 | רשומות היומן של Kiki | [פ] ‏`Kiki/JOURNAL.md` | **‏J-R** |
| R1–R19, ‏RT1–RT9 | מזהי ראיה ב-`Kiki/SYNTHESIS_SELECTION.md` | [פ] | מזהים בלבד |
| r_t | דירוג המצב האמיתי בין המועמדים ב-P1 | [פ] PREREG_P שורה 32 | **‏rk_t** |
| r | ‏stratum (מספר קואורדינטות אפס): "`stratum r=4`" | [ת] SYNTHESIS_SELECTION R12, מ-05_theta.json | **‏str** |
| **ρ** | הרשומה: ‏ρ_n = (t_n, id_n, r_n, x_n, C_n) | [פ] 06_LAWS שורה 114 | **‏ρ_n** |
| ρ_n | יחס כיווץ: "`[3C] rho_n <= 1 at all 1748 transitions: True`" | [פ] ‏`4_time_layer_v6.txt` (f65a8d2f) שורה 115 | **‏Lip_n** |
| ρ_N | שיקוף: "`rho_N(x)=N+1-x`" | [פ] 06_regimes_clocks שורה 19 | **‏μ_x** (06_LAWS שורה 155) |
| **s / S** | המצב: ‏s_n = (x_n, C_n) | [פ] 06_LAWS שורה 115 | **‏s_n** |
| s | וקטור הפערים: "`s in 31*Delta_6 (s >= 0, sum = 31)`" | [פ] A7 שורה 4; ‏06_LAWS שורה 221: "בטקסטים שלך s בתוך 31Δ₆ הוא g" | **‏g** |
| S1–S11 | המשטרים | [פ] 10_identity שורות 13–23 | **‏S1–S11** |
| S1–S5 | חוקי השימור | [פ] 06_LAWS שורה 95 | **‏SH1–SH5** |
| S | ‏ImΦ = 10,898,616 נקודות | [פ] 06_LAWS שורות 87 ו-163; ‏`out_C1_build.txt` (9ad654b7) שורה 14 | **‏ImΦ** |
| S_t | מצב בתוכנית P | [פ] PREREG_P שורה 7 | **‏q_t** |
| S(H_n) | סטטיסטיקה מצטברת | [פ] 06_LAWS שורה 228 | **‏Stat(H_n)** |
| S | המפקח בתורת הבקרה | [ת] ‏CLAUDE_MACHINE_CONDITIONS §2 | **‏Sup** |
| S7 / S_7 | החבורה הסימטרית | [פ] A7 שורה 27; ‏06_LAWS שורה 92 | **‏Sym₇** |
| S1–S12 (תגיות) | מזהי שורות ב-recompute_S11 | [פ] | מזהים בלבד |
| **C / 𝒞** | הרכיב השביעי של המצב, ‏1 ≤ C ≤ K_r | [פ] 06_LAWS שורה 147 | **‏C** |
| 𝒞_{n+1} | קבוצת המועמדים | ראו Θ-2 | **‏𝒞_{n+1}** |
| 𝒞₁₇₄₉ | "`\|C_1749\| = 16,244,296 states (10,886,487 distinct m) of \|D\| = 16,273,488`" | [פ] out_C1_build שורה 50 | **‏𝒞^{bnd}_{1749}**: חסמים שנלמדו מכל 1,748 המעברים |
| 𝓒_k | קונוס | [פ] 06_LAWS שורה 226 (השם הקודם C_k) | **‏𝓒_k** |
| K_c | קונוס: "‏m_n + K_c אם c היא אחת מ-4 מחלקות הקונוסים" | [פ] MASTER_SYNTHESIS (ffb5e851) שורה 394 | **‏𝓒_c** |
| case C, ‏C_feedback | ההכרעה ב-investigation8_v6 | [פ] mor99 ‏`Titi/investigation8_v6/out/06_decision.json` (5854d227): ‏`"verdict": "C"` | **‏case-C** |
| C(a,b) | מקדם בינומי | [פ] 06_LAWS שורות 177 ו-204 | **‏binom** |
| C1, C2 | החישובים של step1749_rebuild | [פ] README שורות 32 ו-52 | **‏Calc1, Calc2** |
| **K / k** | שלוש המשמעויות שכבר הופרדו ב-Kiki: מצבי מכונה, רדיוס הסיב (K_r), בסיס אוטומט | [ת+פ] ‏`Kiki/ANSWERS.md` §2; ‏`a2_k13_proof.txt` שורה 1 "`K=13`" (מצבי מכונה); ‏10_identity שורות 13–23 עמודת `K` (‏K_r) | **‏k_Q, K_r, k_base** |
| K | המפרט בתורת הבקרה | [ת] ‏CLAUDE_MACHINE_CONDITIONS §2 | **‏Spec** |
| K_c | קונוס | ראו C | **‏𝓒_c** |
| k | מספר הקואורדינטות שהן אפס | [פ] 10_identity שורה 61 | **‏z₀** |
| k | אורך מילה או בלוק: "`k=7: distinct 7-blocks 211`" | [פ] 10_identity שורה 189 | **‏ℓ** |
| k | שארית: "`sum a_i s_i == k (mod m)`" | [פ] ‏`d07_weight_vector_name.txt` (ad7fab86) שורה 7 | **‏κ** |
| **φ** | ‏`φ_n = t_n mod 7`, ראשון = 0 (קנונית) | [פ] 06_LAWS שורות 132 ו-263; ‏`robot/verify_out.txt` (6685f3da) שורה 19: "`V017 \| records.csv column phi == t mod 7 \| 4558`"; ‏PREREG_T שורה 9; README של step1749 שורה 27 | **‏φ** |
| φ | שני = 0 (הגדרה 2.1, ‏`date.weekday()`) | [פ] 06_LAWS שורה 264; ‏verify_out שורה 13: "`V011 \| (t-1) mod 7 == date.weekday() (Mon=0), all records \| 4558`" | **‏φ_{2.1} = φ − 1 mod 7** |
| φ | שלישי = 0 (Mor): "`phi_t in Z/7 (weekday, Tue = 0, = d_t mod 7 on the helix)`" | [פ] ‏`A7_skew_product.py` שורה 3; ‏README של step1749 שורה 30 (השדה `phi` ב-`s11.json`); ‏06_LAWS שורה 267: "‏φ_canon = p_Mor + 2 (mod 7)" | **‏p_Mor = φ − 2 mod 7** |
| φ | חמישי = 0: ‏`"phi_weekday": {"0": "Thu", … "2": "Sat"}`, עם t = ימים מ-1970-01-01 (‏`2011-03-05,15038`) | [פ] mor99 ‏`Titi/system_report/out/04_data.json` (db0113f8) שורות 5–13; ‏`04_data.py` (5a80af29) שורות 13–15; ‏`investigation8_v4/out/01_states.csv` שורה 2 | **‏φ_epoch = φ − 4 mod 7** [ח: ‏15038 mod 7 = 2 = שבת] |
| φ | ערכים 1..7: "`weekday per state: one number in Z/7, values [1, 2, 3, 4, 5, 6, 7]`" | [פ] d07 שורה 1 | **‏wd₁..₇** |
| φ_gold | יחס הזהב | [פ] 06_LAWS שורה 217 | **‏φ_gold** |
| **t** | ‏`date.toordinal()`: "`V010 \| t = date.toordinal(); example 2011-03-05 \| 734201`" | [פ] verify_out שורה 11 | **‏t** |
| t | ימים מ-1970-01-01 (‏15038 ב-2011-03-05) | [פ] ‏01_states.csv שורה 2 | **‏t_epoch** |
| d_t | ימים מעוגן שלישי D0: "`assert D0.weekday() == 1, "anchor must be a Tuesday"`" | [פ] ‏`A7_skew_product.py` שורות 23–28 | **‏d_t** |
| t | אינדקס סכימה (שמו הקודם; היום u) | [פ] 06_LAWS שורה 205 | **‏u** |
| t | אינדקס רשומה בבדיקות: "`transition t leads from state t to t+1`" | [פ] PREREG_T שורה 6; 06_LAWS שורה 220 | **‏n** |
| **h** | ‏h_n = t_{n+1} − t_n (אינדקס לפי מוצא) | [פ] 06_LAWS שורה 111 | **‏h_n** |
| h | ‏h_t = d_t − d_{t−1} (אינדקס לפי יעד) | [פ] ‏`A7_skew_product.py` שורה 3; ‏v6 שורה 156: "`identity h_n+1 = (phi_n+1 - phi_n) mod 7 + …`" | **‏h_n^{arr} = h_{n−1}** |
| c | אותה מחלקת מעבר בשני האינדוקסים: ‏`c = (φ_n, φ_{n+1}, ⌊h_n/7⌋)` (06_LAWS שורה 229); ‏`c_n = (φ_n, φ_{n+1}, ⌊h_{n+1}/7⌋)` | [פ] MASTER_SYNTHESIS שורה 392 | **‏c_n**, עם h לפי מוצא |
| (φ, h) | נקודת בסיס, לפי יעד: תא (0, 3) = 712 | [פ] 10_identity שורה 42 | **‏b^{arr}** |
| | לפי מוצא, בקונבנציית ראשון = 0: "`family phi_h value (6, 3) records 712`" | [פ] ‏`out_P3_counter.txt` (166fd0e9) שורה 6; ‏PREREG_P שורה 17: "‏`phi_h` = ‏(φ_t, h_{t+1})" | **‏b^{dep}** |
| | אותם 712 צעדי שבת→שלישי ב-v6: "`Sat->Tue 712 \| 712`" | [ת] SYNTHESIS_SELECTION R14 | |
| | ‏a4: "`first input of clique positions {('Sat', '3'): 411}`" | [פ] ‏`a4_clique_out.txt` (8ac407ab) שורה 7 | |
| **H** | ההיסטוריה הפעילה ‏H_n = (ρ_{beg(n)}, …, ρ_n) | [פ] 06_LAWS שורות 119 ו-140 | **‏H_n** |
| H | קבוצת הצעדים: "`T = H = set of observed steps … \|H\| = 10`" | [פ] 10_identity שורה 34 | **‏hSet** |
| H_k / 𝓗_k | חצי-מרחב: "`x in intersection … (H_k intersection C_k intersection E_k)`" | [פ] 06_LAWS שורה 714 ושורה 226 | **‏𝓗_k** |
| ℋ | רכיבי שכבת הזמן בבסיס: ‏B := ℤ/K_r × ℋ | [פ] DEFINITIONS §5.1 שורה 116 | **‏ℋ_𝒯** |
| H₀, ‏H₁ | הומולוגיה: "`(dim H0, dim H1) = (1, 15)`" | [פ] A7 שורה 54 | **‏H₁^{hom}** (06_LAWS שורה 186) |
| H_{r,k} | חורים (M2) | [פ] 06_LAWS שורה 83 | **‏Hol_{r,k}** |
| H-rep | ייצוג הפוליטופ בפאות | [פ] 06_LAWS שורה 185 | **‏H-rep** |
| **P** | ‏P₁₂₈ = conv(Φ(D_S11)) | [פ] 06_LAWS שורה 164 | **‏P₁₂₈** |
| P1–P3 | תוכניות בחירה, הטלה ומונה | [פ] PREREG_P שורות 30, 38 ו-48 | **‏Prog1–Prog3** |
| P5, ‏P10 | פריטים פתוחים: "`P5 \| המשקולות w_k ו-λ`"; ‏"`P10 \| I_{j_n} כפונקציה דטרמיניסטית`" | [פ] 06_LAWS שורות 1039 ו-1044 | **‏Open-P5, Open-P10** |
| P_j | מטריצת התמורה בתא j | [פ] 06_LAWS שורה 89; ‏`cells_affine_output.txt` שורה 9 | **‏Perm_j** |
| P₀, ‏P_k | חלוקות השקילות של Mealy | [ת] ‏AGENT_MEALY17 ו-CLAUDE_MEALY17 §13–14 | **‏𝔓₀, 𝔓_k** |
| P | מטריצת מעבר: ‏"הערך העצמי השני של P הוא 0.0602" | [ת] CLAUDE_MACHINE_CONDITIONS §1.1. **לא אומת בסבב זה** | **‏M_C** |
| P_naive | הפוליטופ הנאיבי | [פ] 06_LAWS שורה 188 | **‏P_naive** |
| **A** | סריגי השורשים ‏A_d = {v ∈ ℤ^{d+1} : Σv = 0}: ‏Δg ∈ A₆, ‏Δm ∈ A₇ | [פ] 06_LAWS שורה 156; ‏v6 שורה 1648: "`L1: v_n in V_0 ∩ Z^8 = A_7`" | **‏A₆, A₇** |
| A1, ‏A1a, ‏A1b | חוק האיפוס | [פ] 06_LAWS שורה 136 | **‏AP1, AP1a, AP1b** |
| A(H_n, t_{n+1}) | קבוצת המועמדים בנוסחה המועמדת | [פ] 06_LAWS שורה 225 | **‏𝒜(H_n, t_{n+1})** |
| A_j | המטריצה האפינית בתא j | [פ] 06_LAWS שורה 89 | **‏Amat_j** |
| case A | ההכרעה "`NOT CASE A`" | [פ] v6 שורה 2006 | **‏case-A** |
| A | מטריצה באופרטור אפיני ‏m_{n+1} = A·m_n + b | [ת] SYNTHESIS_SELECTION N5 | **‏M_aff** |
| a | וקטור המשקלים: "`The weight vector is written a = (a_0..a_6)`" | [פ] d07 שורה 7 | **‏a** |
| A | מטריצת סמיכות: "`det(I - zA)`" | [פ] A7 שורה 50 | **‏Adj** |
| A_c | מטריצת הקונוס ‏A_c·v ≥ 0 | [פ] DEFINITIONS §14.2 שורה 308 | **‏Cone_c** |
| A0–A10 | תגיות ב-cells_affine | [פ] | מזהים בלבד |
| [A] | המקור החיצוני (Conley–Morse) | [פ] DEFINITIONS שורה 11 | **‏Src[A]** |
| A7_… | שם הסקריפט `A7_skew_product` | [פ] | שם קובץ |
| **f** | גודל הסיב ‏f_n: "`[R5] fibre sizes f_n: {1: 746, 2: 638, 3: 308, 4: 56, 5: 1}`" | [פ] recompute_S11 שורה 10 | **‏f_n** |
| f | מטרה נסתרת: "`cannot be explained by ANY objective f(., c)`" | [פ] ‏`out_T1_garp.txt` (33676055) שורה 32 | **‏obj(·, c)** |
| f | ‏f: S → S ב-[B] | [פ] DEFINITIONS שורות 11 ו-97 | **‏f_[B]** |
| F | הסיב: "`\|F\| = \|31*Delta_6\| x 7 = 2324784 x 7 = 16273488`" | [פ] A7 שורה 12 | **‏Fib** |
| F_r | מפת הסיב | [פ] A7 שורה 13 | **‏T_b** |
| F(m_n), ‏F₀ | המרחב החוקי | [פ] 06_LAWS שורה 171 | **‏Feas(m_n)** |
| F_p | שדה סופי: "`=== F_7 : target C_(t+1) - 1`" | [פ] ‏`out_T5_ffield.txt` (90bc36bb) שורה 3 | **‏𝔽_p** |
| **g** | וקטור הפערים של x, ‏g ∈ ℤ⁷ | [פ] 06_LAWS שורה 148 | **‏g** |
| g | הבחירה בתוכנית P: ‏`y_{t+1} = g(S_{t+1}, u_t, 𝓜_t)` | [פ] PREREG_P שורה 8 | **‏Sel** |
| g(v) | עיוות מונוטוני בבדיקה: "`[4.2b] g(v) = v^2 order-only: j unchanged True …`" | [פ] ‏v6 ‏72d330a6 שורה 168 | **‏mono(v)** |
| **w** | ‏w = ⌊h/7⌋ במחלקות v6: "`their w values: [0]`" | [פ] v6 שורה 2002 | **‏q_n** (06_LAWS שורה 230) |
| w_k | משקולות Ψ_Θ | [פ] 06_LAWS שורה 227 | **‏w_k** |
| w | יום השבוע כמשקל: "`w^T s = w * sum(s) = 31*w on all states`" | [פ] d07 שורה 3 | **‏wd** (ההכרעה ב-d07: "using one letter for both is a type error") |
| w | מקדם בחוק הסיב: "‏C'=w·s+αC+β (mod 7)" | [פ] ‏`01_DS_discrete_dynamical_systems.md` (bc0f746f) שורה 76 | **‏a** (לפי d07) |
| w | מחרוזת קלט באורך n של Mealy | [ת] AGENT_MEALY17 §11 | **‏u₁…u_n** |
| **Ω / ω** | ‏Ω_r = {(x, C) : M1–M4} | [פ] 06_LAWS שורות 117 ו-133 | **‏Ω_r** |
| | ספירה, אחרי M4 בלבד: "`V082 \| \|D_S11 after M4\| \| 16263286`" | [פ] verify_out שורה 86 | **‏Ω_r^{M1–M4} = 16,263,286** |
| | ספירה, עם חורי x₆: "`V084 \| \|Omega_S11\| (M1-M4, x6 holes {12,14}) \| 16211398`" | [פ] verify_out שורה 88 | **‏E_r = 16,211,398** |
| | בשכבות של DEFINITIONS: ‏L2 ‏`Ω_r` ‏16,263,286; ‏L3 ‏`E_r` ‏16,211,398, "‏**מדגם — אסור לקרוא לו Ω**" | [פ] DEFINITIONS שורות 134–135 | |
| | "`size_Omega`" = 16,273,488 (שזה ‏\|D\|) | [ת] SYNTHESIS_SELECTION R19, מ-`B_S11.json`. **לא אומת בסבב זה** | **‏D_r** |
| Ω0 | ‏37⁷ = 94,931,877,133 | [ת] CLAUDE_MACHINE_CONDITIONS §1.6. **לא אומת בסבב זה** | **‏Ω_raw** |
| Ω_k | ממדי קומפלקס הנתיבים: "`dim Ω_k = {0: 3, 1: 6, 2: 12, 3: 24}`" | [פ] 10_identity שורה 226 | **‏Ω^{GLMY}_k** |
| ω | וקטור הלוח המלא | [פ] PREREG_T שורות 9 ו-24 | **‏ω_cal** |
| ω | זוג: "`omega=(phi_n, Delta_n+1)`" | [פ] out_C1_validate שורה 58 | **‏c₂ = (φ_n, h_n)** |
| ω(γ) | קבוצת גבול אומגה | [פ] DEFINITIONS שורה 105 | **‏ω-lim** |
| **m** | ‏m = Φ(x, C) ∈ ℤ⁸, ‏Σ = 36: "`m_1748 = [1, 1, 24, 1, 4, 3, 1, 1]`" | [פ] 06_LAWS שורה 149; ‏out_C1_build שורה 2 | **‏m** |
| | **שתי מפות קואורדינטות לאותו m:** ‏ℤ⁸ (06_LAWS) מול ‏`a·(m₀..m₆) ≤ b` (README של step1749 שורה 17) ומול ‏`a ∈ ℤ⁷` (DEFINITIONS §14.1). ‏m₇ = 36 − Σ_{i<7} m_i | [פ] | **‏m** (8 רכיבים), ‏m̄ = (m₀..m₆) |
| m | מודולוס: "`(Z/m)^7`"; ‏"`moduli m<=2000`" | [פ] d07 שורה 4; ‏the_rule שורה 22 | **‏ν** (06_LAWS שורה 197) |
| M | סף מדיניות: "`M= 9`" (מספר נקודות במחלקה) | [פ] DEFINITIONS §14.2 שורה 302 | **‏n_c** (06_LAWS שורה 194) |
| **E7** | סף מדגם בתוך ‏D_eff ‏(E2–E7) | [פ] DEFINITIONS שורה 136 | **‏chk-E7** (06_LAWS שורה 192) |
| E7 | שורת מדידה: "`E7 \| משטרים שאוחדו במצב הגלובלי של c8 \| 11 (S1..S11), ‏4,558 רשומות`" | [פ] 06_LAWS שורה 939 | **‏Meas-E7** |
| E7 | פריט ברשימת הנוסחים השגויים: "`E7 \| "Γ היא מנגנון דחייה גאומטרי מטרי"`" | [פ] 06_LAWS שורה 1006 | **‏Err-E7** |
| E7 | פריט בהעדר הראיה של Kiki: "`E7. ‏B מול C ב-geometric_study v6`" | [פ] ‏`Kiki/SYNTHESIS_SELECTION.md` שורה 381 | **‏Kiki-E7** |
| E_φ, ‏𝓔_k | מחלקות היום; הדרות | [ת] SYNTHESIS_SELECTION N11; [פ] 06_LAWS שורה 226 | **‏E_φ, ‏𝓔_k** |
| **Γ** | פונקציית המעבר | ראו Θ-1 | **‏Γ** |
| Γ | אלפבית הפלט: ‏`lambda: Q x Sigma -> Gamma` | [פ] mealy_test שורה 15; ‏06_LAWS שורה 95 | **‏Γ^{out}** |
| Γ | ‏1,748 זוגות המעבר | [פ] 06_LAWS שורה 95 | **‏Γ^{pairs}** |
| Γ(S, f) | הגרף הפונקציונלי ב-[B] | [פ] DEFINITIONS שורה 11 | **‏Γ_[B]** |
| **Σ** | אלפבית הקלט של Mealy: "`Sigma: a = (phi, h, month, day) \| conflicts 0 \| \|Sigma\| 1731 \| delta IS a function`" | [פ] mealy_test שורה 9 | **‏Σ_in** |
| Σ_N | ביקורת פרמוטציות: "`[4.0] Sigma_N is OUTSIDE the decision of v6`" | [פ] v6 שורה 155 | **‏Σ_N** |
| **order (SFT)** | ‏Kiki: "subshift מסוג סופי, SFT מסדר 2", מעל ‏`Ω_r × ℤ/7 × אלפבית ה-h` | [פ] ‏`Kiki/ANSWERS.md` §3, פריט 2 | **‏window = 2** |
| | ‏A7: "`order-1 SFT on the regime alphabet: det(I - zA) = (1)z^0 + (-3)z^1`"; "`order-2 SFT (states = allowed 2-words): entropy log2 = 1.237141`" | [פ] A7 שורות 50–52 | **‏order = memory** |
| | ‏10_identity: "`SFT of order 2 (vertices = allowed 1-blocks, 3 vertices): spectral radius λ = 3.000000`" | [פ] 10_identity שורה 191 | **‏order = window** |
| | **היישור:** אותו גרף, עם קודקודים = 1-בלוקים, נקרא "order-1" ב-A7 ו-"order 2" ב-10_identity. **הספירה של A7 = הספירה של 10_identity פחות 1.** ‏Kiki משתמשת בספירה של 10_identity | | |

### 1.4 בדיקת היישור על נקודה אחת

**712 צעדי שבת→שלישי עם h = 3** מופיעים בארבעה מקורות, בארבע קונבנציות, ונותנים אותו מספר:
- 10_identity שורה 42: ‏`φ = 0`, ‏`h = 3`. שלישי = 0, לפי יעד.
- ‏`out_P3_counter.txt` שורה 6: ‏`phi_h (6, 3) … 712`. ראשון = 0, לפי מוצא.
- ‏v6: ‏`Sat->Tue 712`. שמות ימים.
- ‏`a4_clique_out` שורה 7: ‏`('Sat', '3')`. לפי מוצא.

**חישוב [ח]:** ‏`p_Mor(שלישי) = 0` ו-`φ(שבת) = 6`. ‏(6 + 3) mod 7 = 2 = שלישי בקונבנציית ראשון = 0, ו-`2 − 2 = 0 = p_Mor`.

**הנוסחה של Kiki לשבוע:**
- ‏`ANSWERS.md` §4: ‏"‏`week(t) = t − ((φ+2) mod 7)`" ו-"השבוע מתחיל בשבת".
- **[ח]** הנוסחה נותנת שבת כתחילת השבוע בקונבנציה של הגדרה 2.1 (שני = 0): ‏`φ_{2.1}(שבת) = 5`, ו-`(5+2) mod 7 = 0`.
- בקונבנציה הקנונית (ראשון = 0) אותו שבוע נכתב ‏`t − ((φ+1) mod 7)`, כי `φ(שבת) = 6` ו-`(6+1) mod 7 = 0`.

---

## 2. כיסוי: הקצוות וההיסטוריה המלאה של שני המאגרים

### 2.1 השיטה (הסקריפטים ב-scratchpad, לא נוספו למאגר)
- **כל ה-blobs:** ‏`git rev-list --all --objects | git cat-file --batch-check`, בכל מאגר.
- **כל הנתיבים של כל blob:** ‏`git log --all --raw --no-abbrev --no-renames`. כך blob נמצא גם כשהנתיב הראשון שלו שונה.
- **קצות הענפים:** ‏`git ls-tree -r` על כל ‏`refs/remotes/origin/*` ו-`refs/heads/*`. ב-Mor ‏41 ענפי remote, ב-mor99 ‏8.
- **מצב:** 2026-12-12, אחרי `git fetch`. הקצה של Kim הוא אחרי fast-forward ל-`origin/Kim`.

### 2.2 התוצאה
| מאגר | blobs בכל ההיסטוריה | לא בקצה של אף ענף במאגר עצמו | לא בקצה של אף ענף בשני המאגרים |
|---|---|---|---|
| Mor | 8,609 | 195 | 195 |
| mor99 | 2,965 | 210 | 2 |

**הערה:** ב-`Kiki/out/inventory.out` כתוב "`Mor: blobs ever=8309 … history-only=251`". זו מדידה ממועד מוקדם יותר של Kiki, לפני שנוספו כ-300 blobs (‏Kiki2 ואחרים).

### 2.3 ‏blobs היסטוריים שהם גרסאות של הקבצים שעליהם נשענת ההשוואה
ההתאמה נעשתה לפי שם הקובץ, על כל הנתיבים של כל blob, מתוך 195 + 2 ה-blobs ההיסטוריים. כל אחד מהם נבדק מול הגרסה החיה.

| קובץ | blob היסטורי | מה נבדק | תוצאה |
|---|---|---|---|
| ‏`05_mealy_S1.out` (mor99) | 877a7b96, ‏cd02592f | קידומת של 7120c7b9 החי? | **כן**: 14/16 ו-13/16 שורות |
| ‏`05_mealy_S7.out` | 2083aa15, ‏e6a577b5 | קידומת של b26b2f64? | **כן**: 14/15 ו-13/15 |
| ‏`05_mealy_S8.out` | cd8b0375, ‏e020b210 | קידומת של החי? | **כן**: 11/13 ו-12/13 |
| ‏`05_mealy_S9.out` | 499ff064, ‏a1c50e59 | קידומת של החי? | **כן**: 13/14 ו-12/14 |
| ‏`05_mealy_S10.out` | f8ad5c15 | קידומת של החי? | **כן**: 13/15 |
| ‏`DEFINITIONS_KIM2.md` | 2aa38a0a (253 שורות, commit ‏51edfdf) | ‏diff מול 74de84f6 החי | בגרסה ההיסטורית: ‏"‏Π אינו קיים (הכרעה 7.1)". החיה מוסיפה את §14: ‏"‏Π קיים, שלם ומפורש. הפער האמיתי: ‏Ψ_Θ (w_k, λ) אינו מכויל" (+186 שורות) |
| ‏`DEFINITIONS_KIM2.md` | ff1ef680 (343 שורות, commit ‏8c9010e) | ‏diff מול החי | החיה מוסיפה את §15: ‏≤_Θ, ‏"0 מחזורים באורך ≥ 2 בכל 11 המשטרים" (+93 שורות) |
| ‏`kim2_code/mealy_test.out` | 9b139970 (commit ‏525fdeb) | ‏diff מול a101f038 החי | החי מוסיף את שורות 26–42: ‏M500–M531. ביניהן "`M51S11 \| … here 7/1748 \| corpus 7/1748`" ו-"`M531 … B13 bounds the minimal Mealy state count for S11 between 7 and 1748, both finite`" |
| ‏`a2_k13_proof.txt`, ‏`a4_clique_out.txt`, ‏`a5_open_out.txt` | 7a3df3a5, ‏8ac407ab, ‏d7443ee2 | היכן הם בהיסטוריה | ב-commit ‏efff515 (2026-12-03, ‏`robot/automata/out/`) בהיסטוריה של Kim. **שוחזרו בזהות blob** ל-`Kiki2/restore/Titi_efff515/` (commit ‏5e49652), ולכן הם עכשיו בקצה |
| ‏`Kiki/JOURNAL.md` ×4, ‏`Kiki/README.md` ×3, ‏`Kiki/SYNTHESIS_SELECTION.md` ×1 | 22465aa8, ‏239eafe3, ‏940d0318, ‏a6f4e6da; ‏41aa3d7f, ‏54f40997, ‏5be130fb; ‏a6d39a0c | — | גרסאות קודמות של Kiki עצמה. רשומות; לא נעשה diff |
| ‏`verify_kim2.py`/`.out` | 7088a34c, ‏f9471136 | 5 השורות הראשונות | ‏K000–K004: אותו sha של הקלט (fd6e00da…), ‏4,558 רשומות ו-11 משטרים. לא נשען עליו |

**קבצי המקור שאין להם גרסה היסטורית שונה** (blob יחיד בכל ההיסטוריה, בקצה):
- ‏`10_identity.txt` (eafa3064)
- ‏PREREG_T1-T5, ‏PREREG_P
- כל `out_T*`, ‏`out_P*`, ‏`out_C*` שצוטטו
- ‏`the_rule.out`, ‏`06_LAWS.md` (bf260c55)
- ‏`07_reset_conflict.out`, ‏`06_regimes_clocks.out`

**שתי גרסאות חיות של אותו קובץ, שתיהן בקצה:**
- ‏**A7 output:** ‏4fb7ef97 ו-ae21e1bd. ההבדל היחיד הוא 2 שורות אזהרה של openpyxl (commit ‏263a250: "all computed lines identical").
- ‏**`4_time_layer_v6.txt`:** ‏72d330a6 ו-f65a8d2f. ההשוואה ב-SYNTHESIS_SELECTION §6.6 [ת], ואומתה כאן:
  - ‏72d330a6, שורה 1549: "`constraints meeting the threshold …: 117`". שורה 1671: "`… a constraint on a class with w >= 1 exists`".
  - ‏f65a8d2f, שורה 1778: "`…: 223`". שורה 2006: "`… B and C are not separable on these constraints`".
  - ‏"Theta reduction": ‏227 מול 118 שורות. בגרסה החיה, ‏118 מתוך 118 עם "`actual m_n+1 always among them`".
- **ההשלכה על היישור:** כל אחד משלושת המקורות של Θ-2 מצטט גרסה מסוימת:

| מקור | הגרסה שהוא מצטט | הראיה |
|---|---|---|
| DEFINITIONS §14 | 72d330a6 | ‏`branch_docs/Mor99/Titi/comparison_v6/other/4_time_layer_v6.txt`; "`lattice constraints …: 117`" |
| ‏MASTER_SYNTHESIS (ffb5e851) | 72d330a6 | שורה 111 מצטטת "‏`4_time_layer_v6` שורות 1315–1317". זה מספר השורה ב-72d330a6: שורה 1317 |
| ‏`regularity_test.out` | 72d330a6 | שורה 9: "`the 117 Theta constraints`" |
| ‏Kiki SYNTHESIS | f65a8d2f (223) | |

### 2.4 הענף `claude/system-structure-identification-wfqbge`
- **מה נבדק:**
  - ‏`git ls-remote origin` בשני המאגרים: ‏37 refs ב-Mor ו-8 ב-mor99. אין ref שמכיל `identification` או `wfqbge`.
  - ‏`git rev-list --all --objects` בשני המאגרים: אין נתיב `identification/`, ואין `06_SYNTHESIS_JOINT_DECISION.md` או `08_PROVENANCE.md`.
- **המצב:** הקבצים האלה אינם בשני המאגרים, ולכן הם לא נקראו.
- **ההיעדר הזה אינו משמש כראיה לשום דבר.**

### 2.5 יומן קריאה

**נקרא במלואו** (מהשורה הראשונה עד האחרונה; שורות ארוכות הוצגו עד 260–400 תווים):
- ‏A7 output (54 שורות)
- ‏`10_identity.txt` (252)
- ‏`PREREG_T1-T5.md` (63), ‏`PREREG_P.md` (67), ‏README של step1749_rebuild (72)
- הפלטים של step1749_rebuild:
  - ‏`out_T1_garp` (37), ‏`out_T1b_lp` (6), ‏`out_T2_enum` (16), ‏`out_T2_control` (9), ‏`out_T3_control` (3)
  - ‏`out_T4_mealy` (18), ‏`out_T4_control` (8), ‏`out_T5_ffield` (30)
  - ‏`out_P1_selection_real` (19), ‏`out_P1_selection_plantA` (19), ‏`out_P2_projection_real` (31), ‏`out_P3_counter` (25), ‏`out_P3_control` (1), ‏`out_P_plantA_ranks` (2)
  - ‏`out_C1_build` (51), ‏`out_C1_validate` (63)
- ‏`a2_k13_proof` (20), ‏`a4_clique_out` (8), ‏`a5_open_out` (26)
- ‏`07_reset_conflict.out` (30), ‏`06_regimes_clocks.out` (81)
- ‏`the_rule.out` (27), ‏`yes_no_verify.out` (19), ‏`regularity_test.out` (22), ‏`mealy_test.out` (43)
- ‏`d07_weight_vector_name.txt` (7)
- ‏Kiki: ‏`README.md`, ‏`ANSWERS.md`, ‏`JOURNAL.md`, ‏`SYNTHESIS_SELECTION.md`, וכל 10 קבצי `Kiki/out/*.out`
- התיקייה הזו: ‏`CLAUDE_MACHINE_CONDITIONS.md`, ‏`CLAUDE_P5_P10_SCRIPTS.md`

**נקרא חלקית:**

| קובץ | השורות שנקראו |
|---|---|
| ‏`A7_skew_product.py` | 1–30 ו-50–56, מתוך 189 |
| ‏`out_C2_algebraic.txt` | 1–40 ו-283–299, מתוך 299 |
| ‏`out_T3_rules.txt` | 1 ו-38–39, מתוך 58 |
| ‏`05_mealy_S1..S11.out` | 3 השורות הראשונות ו-2 האחרונות בכל קובץ. ב-S11: כל השורות של הסיכום |
| ‏`robot/verify_out.txt` | שורות V010–V115 שצוטטו, ו-SUMMARY |
| ‏`DEFINITIONS_KIM2.md` | 100–140 ו-283–345, ועוד grep |
| ‏`06_LAWS.md` | 30–240, ‏260–268, ‏380–392, ‏641–770, ‏930–940 ו-998–1002, ועוד grep |
| ‏`4_time_layer_v6.txt` f65a8d2f | השורות 115, ‏155–156, ‏1648–1655, ‏1776, ‏1778, ‏2002, ‏2005 ו-2006, ועוד ספירות |
| ‏`4_time_layer_v6.txt` 72d330a6 | 168–171, ‏1317, ‏1549, ‏1670 ו-1671, ועוד ספירה |
| ‏`recompute_S11_output.txt` | 6, 8–12, 24–29, 50 ו-51 |
| ‏`cells_affine_output.txt` | 8, 9 ו-11 |
| ‏`out_p2fiber.md` | 9–17 |
| ‏`out_exact_spec_p2p1.md` | 6–9, 12–14 ו-18–19 |
| ‏`MASTER_SYNTHESIS.md` (ffb5e851) | 111 ו-385–426 |
| ‏`M_tables.md` | 281 |
| ‏`01_DS_discrete_dynamical_systems.md` | 75–82 |
| mor99 ‏`04_data.py` | 1–16 |
| mor99 ‏`04_data.json` | 600 התווים הראשונים |
| mor99 ‏`01_states.csv` | 3 השורות הראשונות |
| mor99 ‏`05_theta.json`, ‏`06_decision.json` | המפתחות `n_instances`, ‏`n_consistent`, ‏`verdict`, ‏`no_separation_entering` ו-`no_cone_entering` |

**נפתח בלבד** (כותרות):
- ‏`AGENT.md`, ‏`AGENT2_*.md`
- ‏`AGENT_MACHINE_NAME.md`, ‏`AGENT_MEALY17.md`, ‏`AGENT_SKEW_MEALY.md`
- ‏`CLAUDE_MACHINE_NAME.md`, ‏`CLAUDE_MAIN.md`, ‏`CLAUDE_MEALY17.md`
- ‏`PROGRESS_MEALY17.md`

---

## 3. השוואה מלאה, רכיב אחר רכיב: Kiki מול המקורות של סעיפים 1–4

**הטבלאות בנויות כך:**
- **עמודת Kiki** מביאה מה ש-`Kiki/` קובעת, ואיפה.
- **עמודת המקורות** מביאה את שורת הפלט הגולמית שאומתה.
- **עמודת היישור** אומרת את היחס ביניהן: זהה, משלים, או אותו אובייקט באסימון אחר.

### 3.1 המצב
| Kiki | המקורות (שורה מאומתת) | היישור |
|---|---|---|
| ‏`s = (x, C) ∈ Ω_r`; ‏"מצב הסיכום": "הרשומה הקודמת ו-φ" (‏ANSWERS §3, פריט 3) | ‏06_LAWS שורה 115: ‏"‏s_n = (x_n, C_n)" | זהה |
| | ‏A7 שורה 3: "`THE ELEMENT X_t = (s_t, C_t, phi_t, h_t) : 7 + 1 + 1 + 1 = 10 integer coordinates`"; שורה 8: "`distinct X_t: 1749 / 1749`" | ‏X_t של A7 = (g, C) × (φ, h), כלומר סיב × בסיס. ‏s של A7 = g |
| | ‏recompute_S11 שורה 8: "`distinct m: 1749 of 1749 ; distinct (x, C): 1749 ; distinct x: 1749`" | תומך: כל 1,749 המצבים שונים |
| | ‏mealy_test שורה 20: "`M300 \| PASS \| Q = (s, H_n): conflicts \| got 0`"; שורה 21: "`520 distinct states for 521 records`" | ‏Q = (s, H_n) סוגר את δ ב-S3 |

### 3.2 קלט הזמן
| Kiki | המקורות | היישור |
|---|---|---|
| ‏ZT1: ‏`φ_{n+1} ≡ φ_n + h_n mod 7` (‏ANSWERS §3, פריט 1); מונה של 7 מצבים | ‏regularity_test שורה 8: "`R120 \| PASS \| Z1 phi_{n+1} = phi_n + h_n (mod 7): a 7-state counter \| got (4547, 4547)`" | זהה. 4,547 = המעברים בתוך משטר |
| | ‏verify_out שורה 16: "`V014 \| Z1: phi_{n+1} == phi_n + h_n (mod 7), consecutive records \| 4557 \| 4557`" | כל 4,557 המעברים |
| | ‏A7 שורה 7: "`phi_t = d_t mod 7 and phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)`"; ‏recompute S5: "`h_n+1 ≡ phi_n+1 - phi_n (mod 7) for all 1748 steps: True`" | ‏S11 בשתי קונבנציות האינדקס של h |
| אלפבית הקלט ב-05_mealy: ‏(dow, h). ב-S11: ‏"`inputs 15`" | ‏`05_mealy_S11.out` (44b48234) שורה 1: "`segment S11: blocks 6, output steps 1741, inputs 15, output alphabet 7`" | זהה |
| — | ‏`out_T4_mealy.txt` (0574813d) שורה 3: "`input symbols 22`" ל-(φ_t, Δ), על כל המעברים בלי בלוקים | אלפבית אחר: 22 = התאים התפוסים של 10_identity שורה 39 |
| — | ‏a4 שורה 1: "`v0 (phi_n,h_{n+1})`"; ‏a2 שורה 1: "`symbols=16`" (v0) ו-"`symbols=17`" (v2) | אלפבית בתוך בלוק |
| — | ‏mealy_test שורה 9: "`Sigma: a = (phi, h, month, day) \| conflicts 0 \| \|Sigma\| 1731 \| delta IS a function`" | **משלים את Kiki:** עם קלט לוח מלא, δ היא פונקציה ב-S3 |

### 3.3 המרחב המותר Ω
| Kiki | המקורות | היישור |
|---|---|---|
| "‏`\|Ω_S11\|·7 = 113,479,786`" (‏ANSWERS §3, פריט 3, מתוך R122) | ‏regularity_test שורה 10: "`R122 \| REPORT \| bound on the number of summary states for S11 \| \|Omega_S11\| * 7 = 113,479,786 - large, and finite`" | **[ח]** ‏113,479,786 / 7 = 16,211,398 = ‏V084 (‏`E_r` של DEFINITIONS L3). ‏Kiki משתמשת ב-"Ω_S11" במשמעות **E_r** |
| — | ‏V082: ‏16,263,286 (אחרי M4) = Ω_r של DEFINITIONS L2 | אסימון מופרד: ‏Ω_r^{M1–M4} |
| — | ‏A7 שורה 12: ‏`|F| = 16273488` = ‏\|D\| | הסיב של A7 = D_r, לפני M4 |
| — | ‏out_C1_build שורה 50: "`\|C_1749\| = 16,244,296 states`" | ‏𝒞^{bnd}_{1749}: ‏D עם חסמי צעד |
| — | ‏yes_no_verify שורה 6: "`PASS Q1.40 reader-states-used : 4556 \| … כולם מתוך Omega x 7 סופי`"; שורה 7: "`PASS Q1.41 reader-errors : 0`" | **משלים את Kiki:** הקורא הסופי רץ בפועל על 4,557 מעברים, עם 0 שגיאות |

### 3.4 זיכרון ואיפוס
| Kiki | המקורות | היישור |
|---|---|---|
| ‏A1a: גבול בלוק כש-`r` מתחלף או `h ≥ θ_thr(r)`; ‏"10 מיתוגים ו-15 הפסקות, כלומר 26 בלוקים" (ANSWERS §5) | ‏verify_out שורות 53, 54 ו-56: "`V051 \| regime changes \| 10`", ‏"`V052 \| breaks (h>=14 S1-S7, h>=7 S8-S11, inside regime) \| 15`", ‏"`V054 \| combined segments … = 10+15+1 \| 26`" | זהה |
| ‏θ_thr(r) = 14/7 = 2·7/\|Slot(r)\| | ‏the_rule שורה 1 (T100), שורה 3: "`PASS T210 blocks-from-time-only : 26 \| הכלל קורא רק (t_n,t_{n+1},r) ומייצר 26 בלוקים`" | זהה |
| ‏S11: ‏8 בלוקים, ומהם 2 בני רשומה אחת (ANSWERS §3) | ‏the_rule שורה 4: "`PASS T211 S11-blocks : [1001, 1, 48, 345, 191, 1, 82, 80]`"; ‏verify_out שורה 59: "`V057 … [1, 1, 48, 80, 82, 191, 345, 1001]`"; שורה 58: "`V056 … [(1000, 39), (1001, 7), (1049, 33), (1394, 21), (1585, 9), (1586, 7), (1668, 11)]`" | זהה |
| "‏`06_regimes_clocks.out` מונה 28 התחלות בלוק … ההפרש של 2 לא יושב כאן" (ANSWERS §5) | ‏06_regimes_clocks שורות 24–51: ‏28 התחלות. **לפי משטר:** ‏S5: ‏2 (‏`1986-06-17`, ‏`1986-07-08`); ‏S7: ‏3 (‏`1993-09-14`, ‏`1995-10-12`, ‏`1998-10-07`); כל השאר שווים ל-V055. ‏verify_out שורה 57: "`V055 … 'S5': 1, … 'S7': 2 …`" | **משלים את Kiki:** ההפרש של 2 יושב **ב-S5 (+1) וב-S7 (+1)**. ‏05_mealy סופר אותו דבר: ‏`S5: blocks 2`, ‏`S7: blocks 3` (שורה 1 בכל קובץ) |
| ‏A1b: ‏`week(t_{n+1}) ≠ week(t_n)`, מחזורי mod 7 (ANSWERS §4) | ‏the_rule שורה 9: "`PASS T300 A1b-mod7 : True`"; ‏yes_no שורה 17: "`PASS Q2.41 nominal-is-residue : [1, 2] \| … k-אוטומטי לכל k>=2`" | זהה |
| ‏A1a אינו פונקציה של t לבד (ANSWERS §4) | ‏regularity_test שורה 18: "`R230 … It is a function of the PAIR, not of t`"; שורה 14: "`R210 \| PASS \| moduli m=2..1200 where the same t mod m gives both reset and no reset \| got 1199`" | זהה |
| | ‏yes_no שורה 14: "`PASS Q2.21 dfa-states : 173 \| … הוא משנן, לא מחשב`" | תומך |

### 3.5 המעבר = קבוצת המועמדים + הבחירה g
| Kiki | המקורות | היישור |
|---|---|---|
| ‏R10: ‏"`L1-L4 do not reduce the candidate set`" (SYNTHESIS §6.2) | ‏v6 f65a8d2f שורה 1655: "`candidates for m_n+1 after L1-L4, for every n: all 10898616 points of S`"; ‏M_tables שורה 281: "‏Θ₀=S" | זהה. ‏**𝒞⁰_{n+1} = ImΦ** |
| ‏R11: ‏"`NOT CASE A`", ‏223 אילוצים, ‏118 שורות צמצום | ‏v6 שורות 1778, 2005 ו-2006, ו-118/118 שורות עם "`actual m_n+1 always among them`" | זהה (גרסה f65a8d2f) |
| — | ‏DEFINITIONS §14.4: ‏`Π(b, s)` עם 𝓗 ∩ 𝓒 ∩ 𝓔; "‏Π מכיל את העוקב האמיתי בכל 1,748 המעברים" | אותו אובייקט ברמת s, מגרסה 72d330a6 (117 אילוצים) |
| ‏R12–R13: ‏`n_consistent 80`; ‏`"verdict": "C"` | mor99 ‏05_theta.json (b94d8986): ‏`"n_instances": 1660`, ‏`"n_consistent": 80`; ‏06_decision.json (5854d227): ‏`"verdict": "C"`, ‏`"no_separation_entering": true`, ‏`"no_cone_entering": true` | זהה |
| — | ‏out_C1_build שורה 24: "`\|C_1749\| route A = 16,244,296`"; שורה 43: "`identical z-sets: True`" | **משלים:** ‏𝒞 עם חסמי צעד, בשני מסלולים |
| — | ‏out_C1_validate שורה 25: "`test : true next state kept in 245 of 248`"; שורה 53: "`on test: truth first in 0 of 245`" | ‏𝒞 עם חסמים שנלמדו על האימון; ומיקום האמת בתוכו לפי 10 ציונים |
| ‏g (Sel), ‏P5: "ערכי w_k ו-λ לא חושבו באף אחד מהקבצים האלה" (SYNTHESIS E1) | ‏PREREG_P שורה 8: ‏`y_{t+1} = g(S_{t+1}, u_t, 𝓜_t) ∈ 𝓜_t` | הגדרת g |
| | ‏out_T1_garp שורה 6: "`classes (phi_t, Delta) : 22 classes, 14 with >= 2 steps ; with a cycle 14 ; steps inside cycles 1740 of 1748`"; שורה 32: "`a class with a cycle cannot be explained by ANY objective f(., c), linear or not`"; ביקורת, שורה 37: "`cycles 0`" | **משלים את P5:** ב-N_D ולפי מחלקות (φ_t, Δ), אף משקל w(c) אינו מסביר את הבחירה. זה חל על כל פונקציה, ולכן גם על כל Ψ_Θ לפי מחלקה |
| | ‏out_T3_rules שורה 38: "`transitions covered by at least one of the 30 rules: train 0 of 1398 ; test 0 of 348`"; ביקורת out_T3_control שורות 1–3: "`rule reports selection: True`" ×3 | כללי מרחק עם משקל יחידה |
| | ‏out_P1_selection_real שורה 2: "`steps where at least one of the 30 rules selects the truth (r = 0): 0`"; שורה 3: "`with positive net gain: 0`"; ‏plantA שורה 3: "`with positive net gain: 903`" | אותו דבר, לפי הקשר לוח |
| ‏N1: כלל לקסיקוגרפי בתוך הסיב התקף, 45.0% במבחן (SYNTHESIS §3.1) | ‏`out_exact_spec_p2p1.md` שורה 18: "`\| Sat \| 157/344 \| 45.6 \| 36/80 \| 45.0 \| max ℓ₁ ואז min z′ \|`" | זהה |

### 3.6 הפלט
| Kiki | המקורות | היישור |
|---|---|---|
| פלט 05_mealy: ‏C (‏"`output alphabet 7`" ב-S11) | ‏05_mealy_S11 שורה 1; ‏out_T4_mealy שורה 2: "`(phi_t, Delta) -> C_(t+1)`" | הפלט = ‏C_{n+1} |
| — | ‏mealy_test שורה 16: "`lambda = C_n+1 is single-valued on S3 \| got 1`"; שורות 17–18: ‏Δx ו-ΔC | ‏λ_A חד-ערכית ב-S3 |
| — | ‏06_LAWS §10.2: "פלט \| ‏s_{n+1} = (x_{n+1}, C_{n+1}), **x ו-C יחד**" | **יישור:** הפלט של D1 הוא s_{n+1}. בכל קידודי ה-Mealy שנבדקו, הפלט הוא C_{n+1} |

### 3.7 המכפלה המעוותת: בסיס וסיב
| Kiki | המקורות | היישור |
|---|---|---|
| אלפבית ה-SFT: ‏`Ω_r × ℤ/7 × אלפבית ה-h` (ANSWERS §3) | ‏A7 שורה 11: "`\|B\| = \|Z/7\| x \|T\| = 7 x 10 = 70 ; occupied base points: 22`"; שורה 12: "`\|X\| = \|B\| x \|F\| = 1139144160`" | האלפבית של Kiki = ‏Fib × B, כש-Fib = E_r ולא D_r |
| — | ‏10_identity שורות 36–39 (אותם 70 ו-22) | תומך |
| — | ‏A7 שורה 14: "`base points with one next step: 14 of 22`"; שורה 33: "`base points b_t that determine the next regime: 12 of 22`" | **משלים:** הבסיס קובע את הצעד הבא ב-14/22 ואת המשטר הבא ב-12/22 |
| — | ‏DEFINITIONS §5.1: ‏`B := ℤ/K_r × ℋ`; "מסקנה 5.1.1. ‏[A] חל על (B × Ω_r, Π̂) … ולא על (Ω_r, Π)" | **יישור:** ‏ℤ/K_r כאן נושא את φ. ב-S11 ‏K_r = 7, ולכן ‏ℤ/K_r = ℤ/7 = הבסיס של A7 |
| — | ‏06_LAWS שורה 764: "שקולה למתמר Mealy" | Θ_⋊ |

### 3.8 משטרים
| Kiki | המקורות | היישור |
|---|---|---|
| ‏r היא פונקציית מדרגות על 11 קטעים; הגבולות ניתנים כטבלה (ANSWERS §5) | ‏10_identity שורות 13–23 (גודל, ‏N_A, ‏K, תאריך ראשון ואחרון לכל משטר); ‏06_regimes_clocks שורות 2–12 (‏N, ‏K, ‏type I/II) | זהה |
| המרווחים בין מיתוגים ו-"אין מודולוס" (ANSWERS §5) | ‏the_rule שורה 21: "`W300 … [28, 3668, 1610, 1610, 1036, 2489, 1343, 1814, 735]`"; שורה 22: "`W301 … []`"; שורה 25: "`W304 \|Slot\| לפי סדר: [1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2]`" | זהה |
| — | ‏A7 שורה 18: "`base points carrying more than one regime: 7 of 22`"; שורה 49: "`forbidden 3-words: 6 of 27`" | **אסימון מופרד:** אלה **Bas1–Bas3** (מחלקות בסיס בתוך S11), לא r(t) |

### 3.9 ‏SFT
| Kiki | המקורות | היישור |
|---|---|---|
| ‏2-מקומי, "SFT מסדר 2"; ‏"§18 במפרט … 123 מילים אסורות מינימליות באורך ≤ 7" | ‏10_identity שורה 190: "`minimal forbidden words (length ≤ 7): 123 ['121', '313', …]`" | זהה (מילת **IdR**) |
| — | ‏10_identity שורות 245–247: "`… IMPOSSIBLE in the full base Z/7 x H under the base law: ['121']`"; "`the remaining 122 minimal forbidden words are realisable by the base law and are absent from this realisation only`" | **משלים:** מילה אחת כפויה מחוק הבסיס; 122 נעדרות מהמימוש הזה |
| חלון ≤ 2 | ‏regularity_test שורה 9: "`R121 … Window <= 2, so a summary state of (previous record, phi) suffices`"; ‏yes_no שורה 5: "`PASS Q1.30 max-window : 2 \| כל 13 משפחות החוקים: חלון <= 2`" | זהה |
| — | ‏A7 שורות 50–52 (Bas): ‏`det(I - zA) = 1 − 3z`; ‏`log2 λ = 1.584963`; ‏order-2: ‏1.237141 | ‏SFT על Bas (ראו "order" ב-1.3) |

### 3.10 גודל מכונת Mealy: כל קידוד בשורה משלו
| קידוד | קלט / איפוס / היקף | התוצאה (שורה מאומתת) | מקור |
|---|---|---|---|
| **Kiki** (חזית v2) | התחלה חופשית, ‏8 בלוקים | "**≥ 18 מצבים, לקידוד הזה בלבד**" | ‏`Kiki/ANSWERS.md` §3; ‏`Kiki/out/unsat_frontier.tsv` |
| ‏a2 | ‏v0/v2, ‏`cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=16/17` | "`-> UNSAT`"; "`lemmas checked (RUP): 330518`" / "`412002`"; "`VERIFIED: top-level conflict -> UNSATISFIABLE`" | ‏`a2_k13_proof.txt` (7a3df3a5) שורות 1, 3, 6–7 ו-14–15 |
| ‏a4 | אותה משפחת קידוד: ‏1,741 עמדות | "`v0 (phi_n,h_{n+1}): … clique lower bound on k = 411 (verified=True)`"; "`v2 canonical cls: … k = 408 (verified=True)`"; ביקורות: "`CONTROL planted 3-state, start=q0 … k = 3`" ו-"`start=free … k = 3`" | ‏a4 שורות 1–5 |
| | **היחס ל-Kiki** | **משלים את Kiki:** ‏≥ 408 (v2) ו-≥ 411 (v0). שתיהן verified=True, עם ביקורת מושתלת שמחזירה 3. ה-≥ 18 של Kiki מוכל בזה | |
| ‏a5 | ‏v2 + פרמטר עברי אחד של n+1 | "`v2+B_heb_day: … k = 31`" … "`v2+B_leap: … k = 258`"; תחת L_max: "`B_leap \|Sigma\|= 31 admissible k <= 10`" | ‏`a5_open_out.txt` (d7443ee2) שורות 12–26 |
| ‏05_mealy S11 | ‏(dow, h), ‏15 סמלים, איפוס ל-q₀ בכל בלוק, 6 בלוקים | "`RESULT S11: no machine with k <= 20 states (all UNSAT, solver)`" | ‏05_mealy_S11 |
| ‏07 | קלט לוח (day, h) / בלי קלט; ‏S11 ‏8 בלוקים | "`S11: blocks 8; pairs … different output: 6`" (שורה 12); "`… 15`" (שורה 25) | ‏`07_reset_conflict.out` (2cd6b28b) |
| ‏07, אוטונומי מדויק | בלוק יחיד | "`S1: … exact minimal autonomous machine size = 168`"; "`S2: … = 2`"; "`S10: … = 218`" | ‏07 שורות 27–29 |
| ‏05_mealy S2 | — | "`RESULT S2: minimal k = 2`" | ‏05_mealy_S2 |
| ‏B13 (דרך mealy_test) | ‏Σ = (φ_{n+1}, h_n) | "`M51S11 \| … here 7/1748 \| corpus 7/1748`" | ‏mealy_test שורה 38 |
| ‏Test4 (step1749) | ‏(φ_t, Δ), ‏22 סמלים, בלי בלוקים, 1,400 צעדי אימון | "`k = 12: unsat (323s)`"; "`k = 13: unknown (1218s)`"; ביקורת: "`k = 3: sat`" | ‏out_T4_mealy שורות 15–17; ‏out_T4_control שורה 6 |
| מגבלת אורך התיאור | — | "‏L_max = 2,000 ביט … מודל מכונת Mealy עם k ≥ 19 חורג מהמגבלה"; ‏a4 שורה 7: "`machine with k=411, \|Sigma\|=16 needs 75,561 bits (L_max 2,000; S11 in-block data 41,706)`" | ‏06_LAWS §10.5 |
| | **יישור מספרים:** ‏06_LAWS §10.5 מתקן את 41,706 ל-41,698 ("מחושבים על D_S11 אחרי M4 … לא על Ω_S11") | ‏a4 משתמש ב-41,706 | |

### 3.11 ‏P5: המשקולות
| Kiki | המקורות | היישור |
|---|---|---|
| ‏E1: ערכי a / w_k ו-λ לא חושבו; ‏d07 קובע טיפוס ושם (SYNTHESIS §3.2) | ‏d07 שורה 7: "`The weight vector is written a = (a_0..a_6): c' = (a^T s + alpha c + beta) mod 7`" | זהה |
| — | ‏06_LAWS שורה 1039: "`P5 \| המשקולות w_k ו-λ בנוסחת המועמד \| כיול בתוך L_max`"; ‏DEFINITIONS §14.4 פריט 4: "‏מה שחסר הוא ‏`Ψ_Θ` — צירוף המרחקים עם ‏w_k ו-λ" | הגדרת P5 |
| — | ‏out_T1_garp שורות 6, 8 ו-10: מחלקות (φ_t, Δ) 14/14, ‏(+חודש עברי) 78/78, ‏(+מחזור מטוני) 93/93, כולן "`with a cycle`" | **משלים את P5:** כל שקלול w(c) לפי המחלקות האלה, בכל צורה, ב-N_D |
| — | ‏out_T1b_lp שורה 1: "`classes (phi_t, Delta) : {'feasible': 1} ; test steps predicted 1, correct 0`"; שורה 6: "`exit=124`" | ‏LP ב-N_J1 |
| — | ‏out_C1_validate שורות 30–51: ‏10 ציונים × min/max, ‏`first(min)` ו-`first(max)` = 0/245 במבחן בכולם | משקל יחידה לכל ציון בתוך 𝒞 |

### 3.12 ‏P10: ‏I_j
| Kiki | המקורות | היישור |
|---|---|---|
| ‏R4/R5: איזומטריה בתוך תא; ‏829/829; ‏721,354/721,354 (SYNTHESIS) | ‏verify_out שורות 107–108: "`V111 \| S11 all pairs with same j: count, isometric \| (721354, 721354)`"; "`V112 \| … consecutive pairs with same j … \| (829, 829)`" | זהה |
| | ‏recompute S7: "`steps with j_n = j_n+1: 829 ; of them with Delta = 0 (isometry): 829 ; by cell: {0: 657, 1: 158, 2: 14}`" | זהה |
| | ‏`cells_affine_output.txt` שורה 9: "`[A8] inside a cell j, y = P_j u is a fixed coordinate permutation, hence \|\|y - y'\|\|_1 = \|\|x - x'\|\|_1 + \|C - C'\| exactly`" | ‏Perm_j: הצורה של I_j |
| ‏V113: ‏828/913 בתוך בלוקים | ‏verify_out שורה 109: "`V113 \| S11 in-block steps: j preserved / j changed \| (828, 913)`"; ‏06_LAWS שורה 739: "בתוך הבלוקים j נשמר ב-828 מתוך 1,741 צעדים" | זהה |
| — | ‏06_LAWS שורה 1044: "`P10 \| I_{j_n} כפונקציה דטרמיניסטית \| אין במאגר נוסחה סגורה. צריך פונקציונל בחירה בתוך Cell_{j_n}`" | הגדרת P10 |
| ‏R8: ‏746 מעברים עם מועמד יחיד בסיב התקף; ‏1,002 עם 2 ומעלה | ‏`out_p2fiber.md` שורות 15–17: "`\| שפה (294) \| 294 \| …`", "`\| פנים (1,454) \| 452 \| 637 \| 308 \| 57 \| 0 \|`", "`מעברים עם f_valid ≥ 2: 1002`" | זהה. **[ח]** ‏294 + 452 = 746 |
| — | ‏verify_out שורה 111: "`V115 \| j-graph: edge 3->3 present \| False`"; ‏recompute S10: אין (3,3) בין 15 הזוגות | מעברי התאים |

### 3.13 ‏ι(ρ_beg): מצב ההתחלה של בלוק
| Kiki | המקורות | היישור |
|---|---|---|
| ‏05_mealy: "כל בלוק מתחיל ב-q₀"; ‏S11 ‏(`no machine with k <= 20`) היא "הפרכה של המודל 'איפוס לאותו q₀ בכל פער'" (ANSWERS §3) | ‏07 שורות 12 ו-25 (6 ו-15 זוגות סותרים) | זהה |
| — | ‏06_regimes_clocks שורה 52: "`distinct X: 28 of 28`" | כל התחלת בלוק היא מצב אחר |
| — | ‏06_LAWS שורה 899: "‏FAIL כאשר … האיפוס מתעלם מ-ρ_beg ∈ H_n" | **הגדרת ι:** המצב ההתחלתי נגזר מ-ρ_beg |
| — | ‏a2 שורה 1: "`reset=free`"; ‏a4 שורות 4–5: ביקורת עם ‏`start=q0` ועם `start=free` | קידודי ההתחלה החופשית |
| — | ‏the_rule שורה 2: "`PASS T200 functional-on-time : 1 \| 67 מחלקות קלט-זמן, בכל אחת פלט יחיד`"; שורה 8: "`PASS T223 distinct-states : 4557 \| … ואף אחד מהם אינו קלט של הכלל`" | גבולות הבלוקים (‏ρ_beg) נקבעים מהזמן בלבד |

---

## 4. ריכוז ההשלמות ל-Kiki מתוך המקורות

| # | רכיב | ‏Kiki | ההשלמה, מהשורה המאומתת |
|---|---|---|---|
| 1 | גודל Mealy, ‏S11, התחלה חופשית | ‏≥ 18 | ‏≥ 408 (v2) ו-≥ 411 (v0), ‏verified=True (a4 שורות 1–2). ‏K = 13 ‏UNSAT עם DRAT ‏VERIFIED (a2) |
| 2 | ההפרש 26 מול 28 בלוקים | "לא יושב כאן" | ‏S5 +1 ו-S7 +1 (06_regimes_clocks שורות 31–32 ו-35–37 מול V055) |
| 3 | ‏P5 | ערכים לא חושבו | ‏GARP: כל מחלקה של (φ_t, Δ) עם ≥ 2 צעדים מכילה מעגל, 14/14 (out_T1_garp שורה 6). זה פוסל כל מטרה f(·, c) על המחלקות האלה |
| 4 | ‏Ω_S11 | ‏113,479,786 / 7 | זה E_r = 16,211,398 (V084). ‏Ω_r^{M1–M4} = 16,263,286 (V082) |
| 5 | ‏δ פונקציה | — | עם ‏Σ = (φ, h, month, day): ‏`conflicts 0`, ‏`delta IS a function` (mealy_test שורה 9). עם ‏Q = (s, H_n): ‏`conflicts 0` (שורה 20) |
| 6 | ‏SFT | 123 מילים | 1 כפויה מחוק הבסיס (‏'121'), ו-122 נעדרות מהמימוש (10_identity שורות 245–247) |
| 7 | המכפלה המעוותת | אלפבית ‏Ω_r × ℤ/7 × h | ‏\|B\| = 70, ‏22 תפוסים; צעד הבא יחיד ב-14/22; המשטר הבא נקבע ב-12/22 (A7 שורות 11, 14 ו-33) |
| 8 | ‏Θ-2 | f65a8d2f (223) | שלושת המקורות של Θ₀ / 𝒞 / Π מצטטים את 72d330a6 (117). ראו §2.3 |
