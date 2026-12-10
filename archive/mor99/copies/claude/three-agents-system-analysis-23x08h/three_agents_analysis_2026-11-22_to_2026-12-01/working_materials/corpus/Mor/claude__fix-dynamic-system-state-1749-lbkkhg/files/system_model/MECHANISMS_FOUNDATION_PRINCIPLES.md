# נקודת היסוד, העקרונות והמנגנונים של המערכת

**מה זה:** מסמך נפרד, שמשלים את `SYSTEM_MODEL.md` (המסמך המרכזי). הוא מרכז את שלושת הנושאים כפי שהם מנוסחים במאגרים **beautiti/Mor** ו־**beautiti/Mor99**.
**התחום:** S11. ‏1,749 רשומות, מ־2011-03-05 עד 2026-11-07, עם ‏N_A = 37 ו־K = 7. מקטעים אחרים מצוינים במפורש.
**כלל העבודה:** כל טענה מגיעה עם מקור (ריפו, ענף, קובץ). שום דבר לא נכתב מהזיכרון.

## תגי מעמד
| תג | משמעות |
|---|---|
| [מוכח] | הוכחה או מנייה מלאה על כל 𝒟 |
| [נתון] | מתקיים בכל הרשומות של האוכלוסייה שצוינה |
| [מסגרת] | הגדרה מחייבת של המשתמשת, לא תוצאה |
| [הוכרע לפי כלל] | הכרעה לפי כלל שנקבע מראש |
| [טקסט מודבק] | טקסט שהודבק בצ'אט ונשמר כמות שהוא. לא אומת במאגר |
| [פורמליזציה] | ניסוח שלי לטקסט מילולי. המקור לא קובע אותו באופן יחיד |

**חמשת תגי הטענה** (אובייקט, קידוד, נורמה, אוכלוסייה, מוסכמה) נשמרים כאן כך: כשהאוכלוסייה אינה S11 (למשל 328 נקודות או 4,558 שורות), היא מצוינת ליד הטענה.

**מקורות מקוצרים** (קישורים מלאים בסעיף 5):
| קיצור | ריפו / ענף / קובץ |
|---|---|
| FRAME | Mor / `claude/merge-combinatorial-topological-identities-9u7csw` / `discrete_combinatorial_system/FRAMEWORK.md` |
| SYNTH | Mor / אותו ענף / `discrete_combinatorial_system/SYNTHESIS.md` |
| META | Mor / אותו ענף / `analysis_scripts/full_4558/pasted_tightenings_and_meta_mechanisms.md` |
| FORM7 | Mor / אותו ענף / `analysis_scripts/full_4558/pasted_formulas_7_components.md` |
| KEY | Mor / אותו ענף / `analysis_scripts/full_4558/pasted_KEY_piecewise_model_toolbox_outputs.md` |
| REG | Mor / `claude/github-documentation-system-pm8w4q` / `domain_documentation_K7/registry/M_registry.tsv` |
| MAP | Mor / אותו ענף / `deterministic_system_map/00_MAP.md` |
| R1C | Mor / `claude/R1-blind` / `AGENT2_FINAL_CONCLUSIONS.md` |
| TE | Mor / `claude/youthful-lamport-vkt3vv` / `investigation8_time_element/REPORT.md` |
| SR | Mor99 / `claude/fervent-bell-fnpcy4` / `system_report/REPORT.md` |
| MS | Mor99 / אותו ענף / `master_synthesis/MASTER_SYNTHESIS.md` |
| FD | Mor99 / אותו ענף / `final_decisions/STATUS.md` |
| RB | Mor / `claude/fix-dynamic-system-state-1749-lbkkhg` / `step1749_rebuild/` (החישובים של הסשן הזה) |

---

## 1. נקודת היסוד

### 1.1 הניסוח המחייב של המשתמשת [מסגרת]
המקור הוא FRAME §1 ו־§3: "מקור ההגדרה: המשתמשת (2026-11-12). המסגרת הזו מחייבת עד הודעה חדשה, וכל שאר המסמכים כפופים לה."

1. **הסוג:** "המערכת היא מערכת דיסקרטית־קומבינטורית, סופית ודטרמיניסטית." היא אינה תהליך סטטיסטי, אקראי או רציף: "בפרויקט אין מודל הסתברותי, מודל אפס או 'רעש'".
2. **המצב:** כל מצב הוא איבר בדיד של אלפבית סופי. אקסיומות, חוקי סדר ויחסים אלגבריים קובעים אילו איברים הם מצבים.
3. **המסלול:** "המסלול γ: t ↦ xₜ = (Aₜ, cₜ) ∈ D מתנהל בסריג הסימפלקס 6 (× 7 שכבות) כישות דטרמיניסטית עצמאית. המגבלות משמשות כתחום תוחם (Bounding Constraints) בלבד, ולא כגורם מנווט."

על אלה, ארבע הערות מעמד:
- "דיסקרטית", "קומבינטורית" ו"סופית" מוכחות: ‏D ⊂ ℤ⁷, ומנייה מלאה נותנת ‏|D| = 16,273,488. [מוכח] (FRAME §1, טבלה)
- "דטרמיניסטית" מסומנת במקור כ**מסגרת**: הנחת יסוד, לא תוצאה. [מסגרת] (FRAME §1)
- ההבחנה בין **תחימה** ל**ניווט** היא משפט: הזהויות (‏Σg = 36, ‏Σg′ = 31, ‏703, ‏z mod 7) קבועות על כל D, ולכן אינן בוחרות בין מצבים. [מוכח] (FRAME §3; ‏M48, ‏T16)
- **מוסכמת הזמן:** ‏φ = t mod 7, כאשר t = date.toordinal(). יום ראשון = 0. [מסגרת] (הגדרת המשתמשת בשיחה; מיושם ב־RB `common.py`)

### 1.2 נקודת היסוד במבנה: שלוש הגדרות שמהן נגזר הכול [מוכח]
- **‏Ω₀ = [37]⁷ ⟶ D** דרך שלושה אילוצים פרימיטיביים בלתי תלויים, P1, ‏P2 ו־P3. (SYNTH §1–2; ‏M4–M7)
- **‏D = Δ × [7]:**
  - Δ = {1 ≤ x₁ < … < x₆ ≤ 37}, ו־|Δ| = C(37,6) = 2,324,784.
  - לכן |D| = 16,273,488 = 2⁴·3·7²·11·17·37.
  (R1C §2.1; ‏REG M-O001)
- **כל האילוצים הנגזרים D1–D11** נובעים מ־P1–P3, ואומתו במנייה מלאה. הם לא מסירים אף ביט נוסף, ולכן "**D מתואר בשלושה משפטים**". (SYNTH, שכבה 0 → 1; ‏M8, ‏M9)

### 1.3 נקודת היסוד ברכיבים: שני רכיבים ויחס מיזוג [מוכח]
- **רכיב אורדינלי:** ‏A = x = (Q, W, E, R, T, Y), נקודת שריג בסימפלקס 6.
- **רכיב מחזורי, "שעון פנימי":** ‏ABC = c ∈ [1, 7]. (FRAME §2.1)
- **יחס המיזוג:** ‏(A, c) ⟷ (S, pos(c)), כאשר S = sort(A ∪ {c}) ו־pos(c) = 1 + |{k : x_k < c}|.
  - הוא מתקיים בכל 16,273,488 המצבים (THM-D; ‏M25).
  - בקידוד של `SYSTEM_MODEL`: ‏Ψ = (Φ, j) חח"ע, אבל Φ לבדה אינה חח"ע ויש לה 10,898,616 תמונות. (RB `out_C4_full_state.txt`)
- **מבנה מכפלה:** ‏c אינו קשור ל־A במבנה, מלבד D5–D9. החריג היחיד הוא הנקודה ((1..6), 7) ב־D5. (SYNTH; ‏M47, ‏M29)

### 1.4 נקודת היסוד בזמן [נתון / מוכח]
- **הזמן חיצוני למצב:** אף אחת מ־3,960 בדיקות השעון לא יצאה חיובית (TE §3.6). חקירה 3 לא דחתה אף אחת מ־67 המשפחות.
- **המבנה הוא מכפלה משופעת** ‏𝓧 = 𝓑 ⋉ 𝓕 (REG M-O053):
  - **בסיס זמן:** ‏b_t → b_{t+1} = (φ_t + h_{t+1} mod 7, h_{t+1}).
  - **סיב:** ‏(s, C)_{t+1} = F_r((s, C)_t), עם ‏|𝓕| = 2,324,784 × 7 = 16,273,488.

---

## 2. העקרונות

| # | העיקרון | הניסוח המדויק | מעמד | מקור |
|---|---|---|---|---|
| ע1 | **סופיות ובדידות** | ‏D ⊂ ℤ⁷, ‏\|D\| = 16,273,488 | [מוכח] | FRAME §1 |
| ע2 | **דטרמיניזם** | המצב הבא נקבע על ידי פונקציה של המצב או של ההיסטוריה, בלי רכיב הסתברותי | [מסגרת] | FRAME §1 |
| ע3 | **תחימה ולא ניווט** | המגבלות והזהויות קובעות **איפה** המסלול יכול להיות (xₜ ∈ D), ולא **לאן** הוא זז | [מוכח] (הזהויות קבועות על D) | FRAME §3; ‏REG M-O045: "תחומות ולא מנווטות" |
| ע4 | **הפרדת רכיבים** | ‏QWERTY (x ∈ Δ), ‏Abc (c ∈ [K]) והתאריך מוגדרים בנפרד. הם מתחברים רק דרך המיזוג (מצב) ודרך הבסיס (זמן) | [מוכח] (מכפלה) | FRAME §2.1; ‏SYNTH; ‏REG M-O053 |
| ע5 | **שלושה פרימיטיבים** | P1–P3 בלתי תלויים, וכל השאר נגזר מהם | [מוכח] | SYNTH §1–2 |
| ע6 | **אין סימטריה** | ‏Aut(Δ, ≤) = Aut(D) = {id}. ‏μx(x) = 38 − (x הפוך) הוא האנטי־אוטומורפיזם היחיד. ‏⟨μx, μK⟩ ≅ Z₂ × Z₂ | [מוכח] | R1C §2.5; ‏REG M-O014 |
| ע7 | **שבירה מלאה של S₈ ב־S** | כל העתקה אפינית ששולחת את S = P₁₂₈ ∩ Λ על עצמה היא הזהות. עידון הצבעים מגיע ל־207 מחלקות בגודל 1 | [מוכח] | SR משפט 4.1 |
| ע8 | **חוק שימור יחיד** | ‏v_n = m_{n+1} − m_n ∈ A₇. הצעדים יוצרים את A₇ באינדקס 1, ולכן Σv = 0 הוא חוק השימור היחיד | [מוכח] + [נתון] | SR §7.4 (L1); ‏`SYSTEM_MODEL` §4.2 |
| ע9 | **פרמטרי משטר מהנתונים** | בכל מקטע ‏N_A = max(y) ו־K = max(Abc) | [נתון] | FRAME §2.3 (G5) |
| ע10 | **מיזוג בכל המקטעים** | ‏D6 ו־D7 מתקיימים ב־11 מתוך 11 מקטעים | [מוכח] | FRAME §2.3 |
| ע11 | **הקידוד מכריח זהויות** | ‏z mod 7 = C − 1, ‏Δz ≡ ΔC (mod 7), ‏ρ_n ≤ 1 (מ־L2) ו־‏[C ∈ x] ⟺ m_k = 0 הן חובות של הקידוד, לא דינמיקה | [מוכח] | `SYSTEM_MODEL` §5; ‏SR §7.4 |
| ע12 | **שיטת העבודה** | אין מודל הסתברותי. כל טענה מסווגת: הגדרה, משפט, בנייה, זהות, תיאור או הפרכה | [מסגרת] | SYNTH (פתיח); ‏R1C (פתיח) |

---

## 3. המנגנונים

### 3.1 מנגנוני הקידוד [מוכח]
| מנגנון | הניסוח | מקור |
|---|---|---|
| Rank colex | ‏rank(x) = Σ C(x_k − 1, k), בטווח 0..2,324,783 | R1C §2.2 |
| Unrank חמדני | ‏rem₆ = rank. לכל k = 6..1: ‏c_k = max{c : C(c, k) ≤ rem_k}, ‏x_k = c_k + 1, ‏rem_{k−1} = rem_k − C(c_k, k). השארית הסופית היא 0 | REG M-O028 |
| אינדקס z | ‏z = 7·rank + (C − 1). זו התאמה חח"ע ועל ל־[0, 16,273,487]. ‏C היא הספרה הנמוכה בבסיס 7 | R1C §2.2; ‏RB `out_C1_build.txt` |
| ייצוגים שקולים | ‏G (מרווחים, Σ = 36), ‏S (סלאק, Σ = 31), ‏λ_k = x_k − k (מחיצה בקופסה 6 × 31) | R1C §2.2 |
| מיזוג Φ / Ψ | ‏y = sort(x ∪ {C}), ‏m = (y₁ − 1, Δy, 37 − y₇) ∈ 36·Δ₇. ‏Ψ = (Φ, j) חח"ע | `SYSTEM_MODEL` §3; ‏RB `out_C4_full_state.txt` |

### 3.2 המנגנון הגאומטרי [מוכח]
- **‏S = P₁₂₈ ∩ Λ**, ‏|S| = 10,898,616. ל־P₁₂₈ יש 79 קודקודים ו־128 פאות. (`SYSTEM_MODEL` §3; ‏RB `out_C1_build.txt`)
- **Φ אפינית למקוטעין:** בתוך תא j מתקיים m = A_j·u + b_j.
  - הערכים הסינגולריים הם σ(A_j) = 2 sin(kπ/16), ‏k = 1..7, זהים לכל j.
  - גלובלית Φ אינה אפינית.
  (SR §5)
- **איזומטריה בתוך תא (משפט 5.1):** אם j(x, C) = j(u, d), אז ‖y − y′‖₁ = ‖x − u‖₁ + |C − d|. ב־S11 זה מתקיים ב־829 מתוך 829 צעדים. (SR §5)
- **כיווץ L1 (משפט 7):** ‏‖Δy‖₁ ≤ ‖Δx‖₁ + |ΔC| על כל D × D. במטריקה L2 היחס מגיע עד כ־1.85, ולכן "כיווץ" תלוי בנורמה. (SR §5; ‏REG M-O048, ‏M-O049)
- **שמירת סדר בלבד:** ‏j, ‏f ו־[C ∈ x] אינווריאנטיים תחת כל העתקה עולה ממש של הערכים. (SR §5)
- **אנטי־אוטומורפיזם:** ‏μx מחליף colex ב־lex: ‏rank_colex(μx x) = C(37,6) − 1 − rank_lex(x). (R1C §2.5)

### 3.3 מנגנון הזמן: הבסיס [מוכח / נתון]
- **פאזה:** ‏φ_{n+1} = φ_n + h_{n+1} (mod 7), כאשר h הוא המרווח בימים. (`SYSTEM_MODEL` §4.1; ‏REG M-O053)
- **משטר:** ‏(N_A, K) = reg(date), ב־11 מקטעים מ־1968-09-03. ‏S11 מתחיל אחרי ההופעה האחרונה של ABC = 8, ב־2011-03-01. (R1C §1; ‏FRAME §2.3)
- **לוח הזמנים ב־S11** [נתון] (SR §7.2; ‏TE §3.5):
  - 1,283 צעדים רגולריים (שבת→שלישי ושלישי→שבת) ו־465 צעדים אחרים.
  - הצעדים האחרים: חמישי→שבת 150, ‏שלישי→חמישי 151 ועוד.
  - יום חמישי נעדר ב־2011 וב־2013–2016.
- **הלוח העברי, וריאנט B (אחרי השקיעה):** 0 רשומות ביום טוב ורשומה אחת בשבת. זה מבנה של הלוח, לא של המצב. [נתון] (RB `out_H_hebrew_cross.txt`, ‏`out_H2_verification.txt`)

### 3.4 מנגנון הצעד: הלמות L1–L4 [מוכח] (אומתו על S11 [נתון])
| למה | הטענה | אימות | מקור |
|---|---|---|---|
| L1 | ‏Σv_n = 0, ‏v_n ∈ A₇ | 1,748 מתוך 1,748 | SR §7.4 |
| L2 | ‏‖Δy‖₁ ≤ ‖Δx‖₁ + \|ΔC\| | 0 חריגות על כל 1,528,626 הזוגות | SR §7.4 |
| L3 | ‏j_n = j_{n+1} ⇒ שוויון ב־L2 | 829 מתוך 829 | SR §7.4 |
| L4 | inner ⇒ f = 1. לא inner ⇒ f ≥ j + 1 | 0 חריגות | SR §7.4 |

### 3.5 מנגנון המסלול: מכפלה משופעת ומכונה סופית [מוכח]
- **מכפלה משופעת:** בסיס (φ, h) וסיב F_r על (s, C). (REG M-O053)
- **מרחב המכונה המלאה:** ‏P = (36·Δ₇ × [7], תמונת 𝒟) × (ℤ/7 × [1, 39]). ‏|P| = 16,273,488 × 273 = 4,442,662,224. (REG M-O046)
- **משפט שובך היונים על P:** "any deterministic f: P → P has every orbit eventually periodic with transient + period ≤ |P|". (REG M-O047; ‏FRAME §4.1 F-3)
- **צורת המכונה, כלי 4** [פורמליזציה] (KEY; ‏RB `TOOL4_FORMAL.md`):
  - עדכון מצב: S_{t+1} = δ(S_t, u_t).
  - בחירה: z_{t+1} = g(S_{t+1}, u_t, 𝓜_t).
  - u_t = (φ_t, h_{t+1}, לוח עברי).
  - המקור מתאר את הכלי במילים: "פונקציית מעבר דיסקרטית שמקדמת את המערכת ממצב z_t למצב z_{t+1} באמצעות דילוגים מוגדרים בתוך הסימפלקס".
- **פונקציית הניווט F:** המאגר קובע בעצמו "טרם זוהתה" (FRAME §3). מה שנבדק ונשלל מפורט ב־`SYSTEM_MODEL` §4.5–4.6. **לכן אין במסמך הזה מנגנון ניווט מאומת.**

### 3.6 מנגנוני־העל וההדוקות, כפי שהודבקו [טקסט מודבק]
**אוכלוסייה:** 4,558 שורות, 1968–2026.
- **שלושה סוגי הדוקות:** קצה (גבולות הסימפלקס וערכי קיצון), פנימיות (חוקי מעבר: אינרציה, תנופה ‏Δz) וגורפות (שימור, זחיחה). (META §1)
- **ארבעה מנגנוני־על** (META §2):
  1. אינרציה, ‏r ≈ 0.53.
  2. תנופה והחזרה למרכז, ‏r ≈ −0.47.
  3. זחיחה כרונולוגית, ‏r ≈ −0.27.
  4. גרדיאנט היררכי, מ־Q, W, E אל העמודות העליונות.
- **נוסחאות** (FORM7):
  - ‏G(z) = 0.5291·z + 6,792,207.38.
  - ‏V(z) = 0.23545·z² − 6,792,207.38·z + C.
  - ‏λ = ln(0.5291) = −0.636.
  - ‏ABC_{t+1} = 0.5027·ABC_t + 6.11.
  - ‏N_viable = 16,273,488.
  - פעימה: ‏A·cos(2πt/T + φ) + γt.
  - ‏Rank colex.

**המעמד של הטקסט הזה, לפי המאגר עצמו:**
- הוא סטטיסטי: מתאמים, התפלגות נורמלית ל־P(Δz | z). זה **מתנגש** בעיקרון ע12 ובקביעה של FRAME §1: "אין מודל הסתברותי".
- לגבי ‏r ≈ −0.47, ‏SYNTH (שכבה 2 → 3) קובע: "‏−0.47 ו־−0.70 נקבעים אלגברית מ־ρ₁ ומ־ρ₂ באמצעות אופרטור ההפרש. הם אינם ממצאים נפרדים" (T6–T8, ‏C16). על 328 הנקודות שם, ρ₁(z) = 0.026 (T5).
- ‏`SYSTEM_MODEL` §5 (מ־v5 audit) קובע: "אוטוקורלציה של −½ בפיגור 1 היא תכונה מבנית של קבוצת המצבים, ולא של הזמן".
- הערך N_viable = 16,273,488 מוכח בנפרד (ע1). שאר המקדמים לא שוחזרו במאגר.

---

## 4. כיסוי: מה המסמך הזה מכסה ומה לא

**אישור מפורש: המסמך הזה אינו מכסה את כל העקרונות, המנגנונים ונקודות היסוד שנמצאים במאגר.** הוא מכסה את מה שנקרא בפועל, כמפורט כאן.

**נקרא במלואו או בחלקיו העיקריים, לצורך המסמך:**
- **מקורות `SYSTEM_MODEL` §10:** ‏`00_MAP`, ‏`domain_documentation_K7` (חלקי), חקירה 8 (v4, ‏v5, ‏v6), ‏`final_decisions`, ‏`MASTER_SYNTHESIS` §4, ‏`time_element`, ‏`breaks_dependence`, חקירה 3, ‏blind audit ו־`step1749_rebuild`.
- **נוספו עכשיו:**
  - המרשם `M_registry.tsv`: כל השורות M-B001..M-B193, ושורות M-O001..M-O053 בחיתוך ל־160 תווים.
  - `system_report/REPORT.md` (Mor99): ‏§4.4, ‏§5 ו־§7.1–7.4.
  - `FRAMEWORK.md`: ‏§1 עד תחילת §4.
  - `SYNTHESIS.md`: ‏§1–2.
  - `pasted_tightenings_and_meta_mechanisms.md` ו־`pasted_formulas_7_components.md`: הראשון במלואו, השני עד §6.
  - `AGENT2_FINAL_CONCLUSIONS.md`: ‏§1–2.6.

**לא נקרא, ולכן ייתכן שיש בו עקרונות או מנגנונים שלא נכללו כאן:**
- קבצים בתוך zip: כ־32,930 מתוך 49,701 רשומות במלאי.
- שאר `FRAMEWORK.md` (§4 והלאה) ושאר `SYNTHESIS.md`.
- `AGENT2_FINAL_CONCLUSIONS.md` מ־§3, ו־`R1_COMPARISON.md`.
- בתיקייה `analysis_scripts/full_4558/`: שמונה קבצים נוספים (Markov mod 7, פעימה, ‏z/Δz, משטרים ועוד), וכן `KEY` במלואו.
- `analysis_scripts/generator/` (GENERATOR_REPORT, ‏STAGE2) ו־`discrete_combinatorial_system/` (‏FINDINGS_TABLE, ‏CONVERSIONS, ‏DOMAINS_MAP, ‏SEGMENTS).
- `examiner_recomputation/`, ‏`examiner_review/` ו־`investigation3/REPORT_investigation4/5`.
- `s11_alphabet`, ‏`simplx` ופלטי חקירות 6 ו־7.
- `literature_review_time`.
- שאר `system_report` של Mor99, ופלטי `out/` של v4 ו־v5.
- המרשם: הטקסט המלא של שורות M-O (נקרא חתוך ל־160 תווים). במרשם יש 246 שורות בסך הכול, 193 M-B ו־53 M-O, וכולן נקראו לפחות בחיתוך הזה.

**קומיטים שלא נדחפו או שנמחקו** אינם קיימים ב־GitHub, ולכן אינם ניתנים לקריאה מהסשן הזה.

---

## 5. קישורים
- FRAME: https://github.com/beautiti/Mor/blob/claude/merge-combinatorial-topological-identities-9u7csw/discrete_combinatorial_system/FRAMEWORK.md
- SYNTH: https://github.com/beautiti/Mor/blob/claude/merge-combinatorial-topological-identities-9u7csw/discrete_combinatorial_system/SYNTHESIS.md
- META: https://github.com/beautiti/Mor/blob/claude/merge-combinatorial-topological-identities-9u7csw/analysis_scripts/full_4558/pasted_tightenings_and_meta_mechanisms.md
- FORM7: https://github.com/beautiti/Mor/blob/claude/merge-combinatorial-topological-identities-9u7csw/analysis_scripts/full_4558/pasted_formulas_7_components.md
- KEY: https://github.com/beautiti/Mor/blob/claude/merge-combinatorial-topological-identities-9u7csw/analysis_scripts/full_4558/pasted_KEY_piecewise_model_toolbox_outputs.md
- REG: https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/domain_documentation_K7/registry/M_registry.tsv
- MAP: https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/deterministic_system_map/00_MAP.md
- R1C: https://github.com/beautiti/Mor/blob/claude/R1-blind/AGENT2_FINAL_CONCLUSIONS.md
- TE: https://github.com/beautiti/Mor/blob/claude/youthful-lamport-vkt3vv/investigation8_time_element/REPORT.md
- SR: https://github.com/beautiti/Mor99/blob/claude/fervent-bell-fnpcy4/system_report/REPORT.md
- MS: https://github.com/beautiti/Mor99/blob/claude/fervent-bell-fnpcy4/master_synthesis/MASTER_SYNTHESIS.md
- FD: https://github.com/beautiti/Mor99/blob/claude/fervent-bell-fnpcy4/final_decisions/STATUS.md
- RB: https://github.com/beautiti/Mor/tree/claude/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild
- המסמך המרכזי: https://github.com/beautiti/Mor/blob/claude/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md
