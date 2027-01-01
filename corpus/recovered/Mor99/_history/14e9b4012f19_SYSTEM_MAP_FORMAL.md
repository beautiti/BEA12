# מיפוי פורמלי של המערכת S1–S11: רכיבים, מרחבים, חוקים והעתקות

**עקרון המסמך:** חוקי המערכת נתונים. הם מוצגים כהגדרות ואקסיומות, ולא כטענות שצריך לבדוק. במסמך הזה לא בוצע שום חישוב חדש. כל מספר לקוח מהמיפויים הקודמים: `system_map/SYSTEM_MAP.md`, ‏`system_profile/SYSTEM_PROFILE_S1_S11.md` ו-`DEFINITIONS_AND_FORMULAS.md`.

**עמודת המקור בכל טבלה** מציינת מאיפה בא החוק:
- **נקבע:** חוק מתוך המחקר שלך.
- **מחושב:** עובדה שנמדדה על הנתונים.

---

## 0. מבנה המערכת: שלוש שכבות

```
שכבת הזמן (קלט)          t_n  ──►  φ_n, h_n, משבצת, מחלקה, יום עברי (B), id_n
        │
        ▼  בחירה
שכבת המסגרת (משטר)       r(t_n) ∈ {S1..S11}  ──►  (N_A, K, סוג, טווחים, חסמים)  ──►  Ω_r
        │
        ▼  שייכות
שכבת המצב                s_n = (x_n, C_n) ∈ Ω_r ;  קידודים: g_n, m_n, rank_n, z_n, j_n
```

---

## 1. רשומה ומצב

**הגדרה 1.1 (רשומה).** רשומה n היא שישייה סדורה
`ρ_n = (t_n, id_n, r_n, x_n, C_n)`, ‏`n = 0..4557`.

**הגדרה 1.2 (מצב).** המצב של רשומה n הוא `s_n = (x_n, C_n)`, כאשר:
- `x_n = (x_{n,1}, …, x_{n,6}) ∈ ℤ⁶`, שרשרת עולה: ‏`x_{n,1} < x_{n,2} < … < x_{n,6}`.
- ‏`C_n ∈ ℤ`.

השמות של רכיבי השרשרת: ‏`Q = x₁`, ‏`W = x₂`, ‏`E = x₃`, ‏`R = x₄`, ‏`T = x₅`, ‏`Y = x₆`.

**הגדרה 1.3 (אי-הפרדות).** ‏x הוא אובייקט אחד: קבוצה בת 6 איברים. ששת האיברים מופיעים תמיד יחד. **[נקבע]**

---

## 2. שכבת הזמן

**הגדרה 2.1 (זמן).**
- ‏`t_n ∈ ℤ` הוא מספר היום הסידורי של התאריך.
- ‏`h_n = t_{n+1} − t_n`.
- ‏`φ_n = (t_n − 1) mod 7`, כאשר שני = 0, שלישי = 1, …, ראשון = 6.

**חוק Z1 (משוואת היום בשבוע).** ‏`φ_{n+1} ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]**

**חוק Z2 (משבצות נומינליות).** ‏`Slot(r) = {1}` כאשר r ∈ {S1, …, S7}, ו-`Slot(r) = {1, 5}` כאשר r ∈ {S8, …, S11}. ‏**[נקבע]**

**הגדרה 2.2 (מעבר נומינלי).** המעבר מרשומה n לרשומה n+1 נומינלי אם מתקיים אחד מאלה:

| משטרים | φ_n | φ_{n+1} | h_n |
|---|---|---|---|
| S1–S7 | 1 | 1 | 7 |
| S8–S11 | 1 | 5 | 4 |
| S8–S11 | 5 | 1 | 3 |

כל מעבר אחר הוא **מוזז**.
**סה"כ במערכת:** 3,775 מעברים נומינליים ו-772 מוזזים. **[מחושב]**

**הגדרה 2.3 (תוספת חמישי).** במשטרים S9–S11 מופיעה רשומה עם φ = 3 בין שלישי לשבת. ‏**[מחושב]**

**הגדרה 2.4 (יום עברי, גרסה B).** ‏`hd_n = HebrewDate(date_n + 1)`. השעה היא 23:00–23:40. ‏**[נקבע]**

**חוק Z3 (יום טוב).** במשטרים r ∈ {S6, …, S11} אין אף רשומה שבה `festival(hd_n) ≠ ∅`. ‏**[מחושב 0/3,404]**

**הגדרה 2.5 (שבוע עברי).** ‏`week(t) = t − ((φ + 2) mod 7)`, כלומר השבוע מתחיל בשבת האזרחית.

**הגדרה 2.6 (מחלקת רשומה).** בכל שבוע מסווגים את הרשומות כך:
- ‏**regular:** רשומה שנופלת על משבצת נומינלית.
- רשומות שלא נופלות על משבצת נומינלית מסודרות לפי תאריך. ה-`missing` הראשונות מהן מקבלות **replaced**, וכל השאר מקבלות **added**. כאן `missing` הוא מספר המשבצות הנומינליות שלא מולאו באותו שבוע.

**סה"כ:** 4,163 / 198 / 197. **[מחושב]**

**הגדרה 2.7 (id).**

| תקופה | נוסחה |
|---|---|
| ‏`date_n ≤ 1999-08-24` | ‏`id_n = 100·(year_n mod 100) + ord_n`, כאשר ord_n מתאפס ל-1 בכל 1 בינואר |
| ‏`date_n ≥ 1999-08-31` | ‏`id_n = n − 575` |

**חוק Z4.** ‏`id_{n+1} = id_n + 1`. בתקופה השנתית יש איפוס ב-1 בינואר. id סופר רשומות, לא ימים. ‏**[מחושב]**

---

## 3. שכבת המסגרת: המשטר

**הגדרה 3.1 (הפונקטור של הזמן).** ‏`r: t ↦ r(t) ∈ {S1, …, S11}`, פונקציה מדרגות של התאריך. כל משטר הוא קטע תאריכים רציף, והקטעים זרים זה לזה. **[מחושב 4,558/4,558]**

**הגדרה 3.2 (פרמטרי המשטר).**

| משטר | מ- | עד | N_A | K | סוג | משבצות |
|---|---|---|---|---|---|---|
| S1 | 1968-09-03 | 1971-11-30 | 39 | 39 | I | {שלישי} |
| S2 | 1971-12-07 | 1971-12-21 | 36 | 8 | II | {שלישי} |
| S3 | 1972-01-04 | 1982-01-12 | 39 | 39 | I | {שלישי} |
| S4 | 1982-01-19 | 1986-06-10 | 40 | 40 | I | {שלישי} |
| S5 | 1986-06-17 | 1990-11-06 | 42 | 42 | I | {שלישי} |
| S6 | 1990-11-13 | 1993-09-07 | 45 | 45 | I | {שלישי} |
| S7 | 1993-09-14 | 2000-07-04 | 49 | 49 | I | {שלישי} |
| S8 | 2000-07-08 | 2004-03-09 | 45 | 45 | I | {שלישי, שבת} |
| S9 | 2004-03-12 | 2009-02-24 | 34 | 10 | II | {שלישי, שבת} + חמישי |
| S10 | 2009-02-28 | 2011-03-01 | 37 | 8 | II | {שלישי, שבת} + חמישי |
| S11 | 2011-03-05 | 2026-11-07 | 37 | 7 | II | {שלישי, שבת} + חמישי |

**הגדרה 3.3 (סוג).** סוג I הוא K = N_A. סוג II הוא K < N_A.

---

## 4. שכבת המצב: המרחב Ω_r והחוקים המבניים

**חוק M1 (שרשרת וטווח החוק).** ‏`k ≤ x_k ≤ N_A − 6 + k`, ‏`k = 1..6`. ‏**[נקבע]**

**חוק M2 (טווח נצפה לכל ערך).** לכל ערך יש טווח משלו בכל משטר, ‏`x_k ∈ [L_{r,k}, U_{r,k}] \ H_{r,k}`, כאשר ‏`H_{r,k}` היא קבוצת הערכים שאף פעם לא מופיעים. **[נקבע]**

| משטר | Q | W | E | R | T | Y | C |
|---|---|---|---|---|---|---|---|
| S1 | 1–24 | 2–28 | 5–31 | 7–37 | 11–38 | 17–39 | 1–39 |
| S3 | 1–22 | 2–32 | 3–33 | 6–37 | 10–38 | 16–39 | 1–39 |
| S4 | 1–25 | 2–33 | 5–36 | 10–38 | 12–39 | 21–40 | 1–40 |
| S5 | 1–31 | 3–33 | 4–36 | 7–40 | 13–41 | 16–42 | 1–42 |
| S6 | 1–22 | 3–29 | 4–37 | 9–43 | 12–44 | 17–45 | 1–45 |
| S7 | 1–29 | 2–37 | 4–44 | 7–46 | 15–48 | 20–49 | 1–49 |
| S8 | 1–25 | 2–37 | 3–38 | 8–40 | 10–44 | 16–45 | 1–45 |
| S9 | 1–20 | 2–28 | 3–29 | 5–32 | 7–33 | 13–34 | 1–10 |
| S10 | 1–21 | 2–27 | 4–31 | 7–35 | 10–36 | 14–37 | 1–8 |
| S11 | 1–24 | 2–32 | 3–34 | 4–35 | 7–36 | 11–37 | 1–7 |

הקבוצות `H_{r,k}` מפורטות ב-`system_profile` §3ב. ב-S11 הן:
- ‏`H_{W} = {29, 30, 31, 33}`.
- ‏`H_{T} = {5, 6, 8}`. הערכים 5 ו-6 נמצאים מתחת לטווח הנצפה של T, ולכן ממילא לא נכללים בו. הערך 8 הוא חור בתוך הטווח.
- ל-E ול-R אין חורים.

**חוק M3 (רכיב C).** ‏`1 ≤ C ≤ K_r`. ‏C מופיע בכל רשומה. ‏**[נקבע]**

**חוק M4 (C קובע את x בתוך הרשומה).** ‏**[נקבע]** התוכן המדויק משתנה לפי המשטר:

| משטר | הצורה של החוק |
|---|---|
| סוג I (S1, S3–S8) | ‏`C ∉ x`, כלומר `x ∪ {C}` הוא 7 ערכים שונים בתחום [1..N_A] |
| S10, S11 | ‏`C ≤ R = x₄`, ומכאן `j ≤ 3` |
| S9 | ‏`C ≤ T = x₅`, ומכאן `j ≤ 4` |

**הגדרה 4.1 (מרחב המצבים של משטר).**
`Ω_r = { (x, C) : M1, M2, M3, M4 מתקיימים במשטר r }`

**הגדרה 4.2 (המרחב הפורמלי, בלי M2).**
`|D_r| = C(N_A, 6) · K` בסוג II, ו-`|D_r| = C(N_A, 6) · (N_A − 6)` בסוג I.
עבור S11: ‏`|D| = 16,273,488`. אחרי M4 נשארים 16,263,286.

---

## 5. קידודים: העתקות ממרחב המצבים

| העתקה | הגדרה | תכונה |
|---|---|---|
| **g** (פערים) | ‏`g = (x₁−1, x₂−x₁−1, …, x₆−x₅−1, N_A−x₆) ∈ ℤ⁷_{≥0}` | נקודה בסימפלקס ‏`(N_A−6)·Δ⁶` |
| **m** (Φ) | ‏`y = sort(x ∪ {C})`, ‏`m = (y₁−1, y₂−y₁, …, y₇−y₆, N_A−y₇) ∈ ℤ⁸` | נקודה בסימפלקס ‏`(N_A−1)·Δ⁷` |
| **j** | ‏`j = #{x_k < C}` | |
| **Ψ** | ‏`Ψ = (Φ, j)` | חד-חד-ערכית על D (מתוך המאגר) |
| **rank** (colex) | ‏`rank = Σ_k C(x_k − 1, k)` | חד-חד-ערכית ועל, אל `[0, C(N_A, 6))` |
| **z** | ‏`z = K · rank + C − 1` | חד-חד-ערכית ועל, אל `[0, K·C(N_A, 6))` |
| **P_r** | ‏`P_r = conv(Φ(D_r))` | עבור S11: ‏P₁₂₈, עם 79 קודקודים ו-128 פאות |

---

## 6. חוקי שימור

**[נקבע]** ו-**[מחושב]**:

| # | חוק השימור | בתוקף |
|---|---|---|
| S1 | ‏`Σ g = N_A − 6` | בכל רשומה |
| S2 | ‏`Σ m = N_A − 1` | בכל רשומה |
| S3 | ‏`Σ Δg = 0` ו-`Σ Δm = 0` | בכל מעבר בתוך משטר |
| S4 | ‏`z mod K = C − 1`, ולכן `ΔC ≡ Δz (mod K)` | בכל רשומה ובכל מעבר |
| S5 | ‏`r`, ‏`N_A`, ‏`K`, `Ω_r` נשמרים | בתוך משטר |

---

## 7. יציבות מבנית

**חוק Y1.** בתוך משטר r, כל רשומה נמצאת ב-Ω_r, וכל החוקים M1 עד M4 מתקיימים. ‏**[נקבע]**

**חוק Y2.** בגבול בין משטרים `r → r′`, כבר הרשומה הראשונה מקיימת את החוקים של `r′`. ‏**[מחושב 10/10]**

---

## 8. איפוס

**חוק A1 (רק הזמן מאפס את המערכת).** ‏**[נקבע]** אירועי האיפוס הם פונקציה של הזמן בלבד:

| אירוע | מה מתאפס | מספר אירועים |
|---|---|---|
| ‏`r(t_{n+1}) ≠ r(t_n)` | ‏(N_A, K, Ω, M1–M4) | 10 |
| 1 בינואר, בתקופה השנתית | ‏`ord` של id | 31 |
| ‏`week(t_{n+1}) ≠ week(t_n)` | מונה המשבצות בשבוע, ולכן המחלקה | בכל שבוע |
| הפסקה, `h_n ≥ 7` (S8–S11) או `h_n ≥ 14` (S1–S7) | גבול בלוק | 15 |

---

## 9. דינמיקה תלוית-מסלול

**הגדרה 9.1 (היסטוריה).** ‏`H_n = (ρ_{b(n)}, …, ρ_n)`, כאשר `b(n)` היא הרשומה הראשונה אחרי אירוע האיפוס האחרון שקדם ל-n, לפי חוק A1.

**חוק D1 (תלות במסלול).** ‏**[נקבע]**
`s_{n+1} = Γ(H_n, t_{n+1})`, כאשר `s_{n+1} ∈ Ω_{r(t_{n+1})}`.
המשמעות: המצב הבא נקבע מתוך ההיסטוריה מאז האיפוס האחרון, ומתוך הזמן של הרשומה הבאה, בתוך המרחב שהזמן בוחר.

**מה נקבע ומה לא:** הצורה המפורשת של Γ לא נקבעה במסמך הזה. החוקים שבסעיפים 2–8 הם הגבולות שבתוכם Γ פועלת.

---

## 10. סיכום: המערכת כמבנה פורמלי

```
𝓢 = ( T , r , {Ω_r} , {M1..M4} , {S1..S5} , A1 , Γ )

T   : t_n , φ_n , h_n , hd_n (B) , week , class , id_n          (חוקים Z1–Z4)
r   : t ↦ S_r                                               (הפונקטור של הזמן)
Ω_r : {(x,C) : שרשרת, טווח לכל ערך, C ∈ [1..K_r], C קובע את x}   (M1–M4)
S   : Σg, Σm, ΣΔ = 0, z mod K = C−1, שימור המסגרת בתוך משטר
A1  : איפוס על ידי הזמן בלבד
Γ   : s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω_{r(t_{n+1})}                 (D1)
```

---

## 11. קישורים למחקרים שבוצעו בפועל במאגר (Mor ו-Mor99)

**איך נבנתה הרשימה:** חיפוש טקסט בכל הענפים של שני הריפו, בעברית ובאנגלית. כשלא נמצא מחקר שמוקדש לנושא מסוים, זה נכתב במפורש.

| נושא | מה נמצא | קישור |
|---|---|---|
| **עקרון שובך היונים** | חקירה 8 v6: הדרה שנכפית מעוצמה לפי עקרון שובך היונים, בכל 307 המקרים | https://github.com/beautiti/Mor99/blob/claude/fervent-bell-fnpcy4/investigation8_v6/REPORT.md <br>קוד: https://github.com/beautiti/Mor99/blob/claude/fervent-bell-fnpcy4/investigation8_v6/code/07_pigeonhole.py <br>פלט: https://github.com/beautiti/Mor99/blob/claude/fervent-bell-fnpcy4/investigation8_v6/out/07_pigeonhole.json <br>הנחה במסגרת: https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/discrete_combinatorial_system/FRAMEWORK.md |
| **הרחבת המצב כדי לטפל בזיכרון** | זיכרון מסדר גבוה ומצב חבוי (‏T4/T1B); המונים, 233 מצבים, כמצב חבוי; אורך הזיכרון (U5) | https://github.com/beautiti/Mor/blob/claude/serene-meitner-ufbwlj/unified_units/07_T4_T1B_RERUN_AND_CHECKS.md <br>https://github.com/beautiti/Mor/blob/claude/serene-meitner-ufbwlj/unified_units/18_SUMMARY_EPISTEMIC.md <br>https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/examiner_review/KNOWLEDGE_MAP.md <br>בשיחה הזו: https://github.com/beautiti/Mor99/blob/Titi/angel/Tomi2/TOMI2_REPORT1_GAPS_ZEROED.md, ‏https://github.com/beautiti/Mor99/blob/titi2/angel33/limit/run2/computations/06_hidden_state.py |
| **גרפים פונקציונליים ותורת האוטומטים** | Γ כקבוצת זוגות המעבר, כלומר גרף המעבר; המסלול הוא שביל פשוט; גרפי מעבר בין פאות ובין ערכי j; רכיבי האוטומט (K20); מערכות דינמיות בדידות | https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/deterministic_system_map/00_MAP.md <br>https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/formal_system_mapping/00_MAPPING.md <br>https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/examiner_review/KNOWLEDGE_MAP.md <br>https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md |
| **מפה סטרובוסקופית (פואנקרה או פלוקה)** | **לא נמצא מחקר כזה.** כל ההופעות של "Poincaré" מתייחסות לנוסחת אוילר-פואנקרה של הפוליטופ (χ = 2), ולא למפת פואנקרה | (לדוגמה) https://github.com/beautiti/Mor99/blob/claude/fervent-bell-fnpcy4/master_synthesis/MASTER_SYNTHESIS.md, שורה I.13 |
| **הצורה המפורשת של Γ** | **לא נמצאה צורה מפורשת.** במאגר Γ מוגדר כקבוצת 1,748 זוגות המעבר שנצפו, ולא כחוק | https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/deterministic_system_map/00_MAP.md, שורה 56 <br>https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/formal_system_mapping/00_MAPPING.md, שורה 25 |
| **פתרונות שמתאפסים מחדש** | במאגר Mor: העיקרון בלבד (עיקרון 8, ‏C003, ‏E_valid). הבדיקות עצמן נעשו בשיחה הזו: העתקות שמתאפסות בכל פער; מכונת Mealy עם איפוס; ‏r1 עד r3 | https://github.com/beautiti/Mor/blob/claude/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md <br>https://github.com/beautiti/Mor99/blob/Titi/angel/Tomi1/TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md <br>https://github.com/beautiti/Mor99/blob/Titi/angel/Tomi2/TOMI2_REPORT1_GAPS_ZEROED.md <br>https://github.com/beautiti/Mor99/tree/titi2/angel33/reset |
| **מבוי סתום או יציאה מהתחום** | ‏AX3-NESTED: "no dead ends". לכל רישא חוקית יש לפחות השלמה אחת, ומספר ההשלמות הוא C(37−x_k, 6−k) | https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/analysis_scripts/PASS.md, שורה 74 <br>https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/discrete_combinatorial_system/FINDINGS_TABLE.md (‏M38) <br>https://github.com/beautiti/Mor/blob/claude/blissful-gauss-a9wsla/branch_mapping_report/02_brave-brown_ALL_CHECKS.md (בדיקה 107) |
| **נקודת שבת של מפת המחזור** | מחזוריות ונקודות שבת, ‏f^p(x) = x ו-f(x*) = x*. אין נקודת שבת במסלול של S11 | https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md, ‏§2.2 <br>https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/deterministic_system_map/00_MAP.md, שורות 305–307 |
| **כמה מושכים במקביל (רב-יציבות)** | **לא נמצא מחקר כזה.** יש רק טענות על "בור פוטנציאל" ועל מעריך ליאפונוב. הביקורת העיוורת סימנה את המונח "אטרקטור" כפרשנות שאינה נתמכת | https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/analysis_scripts/full_4558/pasted_formulas_7_components.md <br>https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/AUDIT_REPORT_blind_audit.md, שורה 18 |
| **מחזורים ארוכים (תת-הרמוניים)** | ‏f^p(x) = x לכל L ≤ 1,748: נמצאו 0 זוגות. חסם transient + period ≥ 1,748. אין מחזוריות של Δz עד חצי מאורך המקטע | https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/domain_documentation_K7/registry/A3_report.md, שורות 59–60 <br>https://github.com/beautiti/Mor/blob/claude/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md, שורה 42 |
