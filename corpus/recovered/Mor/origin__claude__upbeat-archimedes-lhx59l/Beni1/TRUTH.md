# מסמך אמת — Beni1: 14 הנוסחאות, לפי אוכלוסייה

**מה זה:** מסמך אחד שמאחד רק רשומות שעברו אימות מלא. רשומה היא **זוג (טענה × אוכלוסייה)**, ולכל זוג מזהה קבוע משלו (`B1-` + 12 התווים הראשונים של sha256 של מפתח הטענה ושם האוכלוסייה). טענה נכונה באוכלוסייה אחת ושגויה באחרת היא שתי רשומות על שני אובייקטים, ולא סתירה. המסמך הזה מכיל **רק** את POP-ALL ‏(4,558) ואת POP-S11 ‏(1,749), כל אחת בסעיף נפרד. ‏POP-Z1966 ‏(1,966) והמשטרים S9, ‏S7, ‏S2 נמצאים בדוח נפרד: [REPORT_Z1966_S9_S7_S2.md](REPORT_Z1966_S9_S7_S2.md). שאר המשטרים: [REPORT_OTHER_REGIMES.md](REPORT_OTHER_REGIMES.md).

**מקורות (קריאה בלבד):** 29 הקבצים של `mapping/duplicates/` כפי שהם ב-commit ‏27199f9 (נקראו עם git, ‏29 קבצים, מזהי blob נבדקו מחדש: `out/files29.tsv`); הקובץ הגולמי `jspreadsheet.xlsx` (נקרא ישירות, sha256 ‏`92ef2eb4…`); טבלת המשטרים, הגדרה 3.2 ב-`robot/06_LAWS_DEFINITIONS_S.md` שורות 422–432. כל 11 המשטרים: מספר השורות בגולמי שווה למספר שבטבלה (`out/00_inputs_log.txt`).

**"נמצא" אינו "אומת".** שלב 1 (`scripts/01_found.py`) מוצא היגדים ב-29 הקבצים. שלב 2 (`scripts/02_verify.py`) מחשב על הגולמי, לכל אוכלוסייה בנפרד. זוג נכנס למסמך רק אם השבר שבהיגד שווה לערך שחושב **לאותה אוכלוסייה** (`scripts/03_build.py`, כלל הקישור כתוב בראש הקובץ).

**ספירה (מ-`TRUTH.json`):** שורות שנמצאו: 2425; היגדים שונים (איחוד רק על בתים זהים): 1039; זוגות היגד × אוכלוסייה: 1088; לפי דלי: FOUND_NOT_VERIFIED 338, NOT_REPRODUCED 2, POP_NOT_IN_RAW 3, UNSCOPED 669, VERIFIED 76. סתירות אמיתיות (אותו מזהה, ערכים שונים): **0**. כל שורה שנמצאה מופיעה פעם אחת ב-`ACCOUNTING.tsv`.

## 0. מלאי הכניסה: 14 הפריטים, שורה לכל מזהה

פריטים 4, 5, 6 זהים בית בבית (מפתח אחד), וכך גם 2 ו-13, ו-3 ו-14. האיחוד הוא רק על המפתח הזהה; כל מזהה מופיע בשורה משלו. פריט 12 אינו זהה לפריט 1 (בפריט 1 יש חלופה נוספת), ולכן הוא אובייקט נפרד.

| # | הפריט (מילה במילה) | מפתח (sha256, 12) | זהה בית בבית ל- | שורות שנמצאו | היגדים שונים | זוגות שאומתו | רשומות אמת | סטטוס | למה |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `\(x_{t+1} = F(x_t, u_t)\) או \(s' = \delta(s, \sigma)\)` | `97609f92d874` | 1 | 739 | 312 | 0 | 90 | נכלל | נמצא: 739 שורות, 312 היגדים שונים. אומת (היגד x אוכלוסייה): 0. חישוב על הגולמי: T04_FULLSTATE_FN, T05_FULLSTATE_INPUT_FN, T06_C_INPUT_FN, T07_PHI_INPUT_FN, T12_STATE_REPEATS |
| 2 | `\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)` | `3d0934e2a544` | 2,13 | 0 | 0 | 0 | 0 | לא נכלל | לא נמצא: אף שורה ב-29 הקבצים לא תאמה לחתימות ODE; אין גם חישוב אפשרי על הגולמי. |
| 3 | `\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)` | `17cd911ed41a` | 3,14 | 15 | 12 | 0 | 0 | לא נכלל | נמצא: 15 שורות, 12 היגדים שונים. אומת (היגד x אוכלוסייה): 0. אין חישוב אפשרי על הגולמי: Φ ו-M_t לא מוגדרים (T14_ARGMIN ב-out/verification.tsv) |
| 4 | `\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)` | `f0885f179ae5` | 4,5,6 | 275 | 93 | 76 | 166 | נכלל | נמצא: 275 שורות, 93 היגדים שונים. אומת (היגד x אוכלוסייה): 76. חישוב על הגולמי: T01_PHI_REC, T02_DELTA_PHI_FN, T03_DELTA_C_FN, T10_Z_MOD7, T11_DC_DZ_MOD7 |
| 5 | `\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)` | `f0885f179ae5` | 4,5,6 | 275 | 93 | 76 | 166 | נכלל (מפתח זהה בית בבית לפריט 4) | הטקסט של פריט 5 זהה בית בבית לפריט 4 (מפתח f0885f179ae5). איחוד מותר רק על מפתח זהה, ולכן כל הרשומות של פריט 4 הן גם של פריט 5. המזהה 5 לא הושמט. |
| 6 | `\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)` | `f0885f179ae5` | 4,5,6 | 275 | 93 | 76 | 166 | נכלל (מפתח זהה בית בבית לפריט 4) | הטקסט של פריט 6 זהה בית בבית לפריט 4 (מפתח f0885f179ae5). איחוד מותר רק על מפתח זהה, ולכן כל הרשומות של פריט 4 הן גם של פריט 6. המזהה 6 לא הושמט. |
| 7 | `\(g(s, c) = \begin{cases} g_1(s) & \text{if } P(s, c) \\ g_2(s) & \text{if } \neg P(s, c) \end{cases}\)` | `d2ee6e55ef70` | 7 | 7 | 6 | 0 | 0 | לא נכלל | נמצא: 7 שורות, 6 היגדים שונים. אומת (היגד x אוכלוסייה): 0. אין בדיקה על הגולמי שמבטאת את הפריט: בהיגדים שנמצאו אין g₁, g₂, P או שבר לבדוק (TRUTH.md §4) |
| 8 | `\(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\)` | `e4c759e0775e` | 8 | 1501 | 625 | 0 | 126 | נכלל | נמצא: 1501 שורות, 625 היגדים שונים. אומת (היגד x אוכלוסייה): 0. חישוב על הגולמי: T02_DELTA_PHI_FN, T03_DELTA_C_FN, T04_FULLSTATE_FN, T05_FULLSTATE_INPUT_FN, T06_C_INPUT_FN, T07_PHI_INPUT_FN, T12_STATE_REPEATS |
| 9 | `\(\delta : S \times \Sigma \to S, \quad s' = \delta(s, \sigma)\)` | `55145b4bffd0` | 9 | 29 | 13 | 0 | 72 | נכלל | נמצא: 29 שורות, 13 היגדים שונים. אומת (היגד x אוכלוסייה): 0. חישוב על הגולמי: T04_FULLSTATE_FN, T05_FULLSTATE_INPUT_FN, T06_C_INPUT_FN, T07_PHI_INPUT_FN |
| 10 | `\(\delta : S \times \Sigma \to \mathcal{P}(S)\) / \(P(s' \mid s) = \mathbb{P}(S_{t+1} = s' \mid S_t = s)\)` | `cea26b168722` | 10 | 9 | 2 | 0 | 36 | נכלל | נמצא: 9 שורות, 2 היגדים שונים. אומת (היגד x אוכלוסייה): 0. חישוב על הגולמי: T08_PHI_SUCC_SETS, T09_C_SUCC_SETS |
| 11 | `\(y = f(x)\)` | `95179649da76` | 11 | 0 | 0 | 0 | 18 | נכלל (חישוב בלבד) | לא נמצא ב-29 הקבצים (0 שורות לחתימות Y_EQ_FX). החילוץ הדטרמיניסטי חושב על הגולמי: T04_FULLSTATE_FN |
| 12 | `\(x_{t+1} = F(x_t, u_t)\)` | `0c7c23aae23a` | 12 | 739 | 312 | 0 | 90 | נכלל | נמצא: 739 שורות, 312 היגדים שונים. אומת (היגד x אוכלוסייה): 0. חישוב על הגולמי: T04_FULLSTATE_FN, T05_FULLSTATE_INPUT_FN, T06_C_INPUT_FN, T07_PHI_INPUT_FN, T12_STATE_REPEATS |
| 13 | `\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)` | `3d0934e2a544` | 2,13 | 0 | 0 | 0 | 0 | לא נכלל (מפתח זהה בית בבית לפריט 2) | הטקסט של פריט 13 זהה בית בבית לפריט 2 (מפתח 3d0934e2a544). איחוד מותר רק על מפתח זהה, ולכן כל הרשומות של פריט 2 הן גם של פריט 13. המזהה 13 לא הושמט. |
| 14 | `\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)` | `17cd911ed41a` | 3,14 | 15 | 12 | 0 | 0 | לא נכלל (מפתח זהה בית בבית לפריט 3) | הטקסט של פריט 14 זהה בית בבית לפריט 3 (מפתח 17cd911ed41a). איחוד מותר רק על מפתח זהה, ולכן כל הרשומות של פריט 3 הן גם של פריט 14. המזהה 14 לא הושמט. |

החתימות (regex) של כל פריט: `out/INPUT_ITEMS.json`.

## 0א. מילון תוויות סגור

התוויות: חוק, אילוץ, אסימון, דטרמיניסטיות, ו"לא מסווג" למה שלא מתאים. ההגדרות מצוטטות מילה במילה ב-`LABELS.json` (מ-`raw/strong_defs.tsv.gz`; ל"אסימון" אין הגדרה בקורפוס, ומצוטטת ההגדרה של המבקר הקודם מ-`METHOD.md:25`, מסומנת ככזו). תווית חוק או אילוץ מזוהה גם אחרי קידומת ונקודתיים (`^[^:|]{1,40}:\s*חוק`) וגם בתא טבלה (`| חוק |`, ‏`∣ חוק ∣`), ויש לה עדיפות על פני אסימון. חוק [מחושב] חייב מקור חישובי (סקריפט, קובץ פלט, מיקום). חוק [נקבע] או [הגדרה] חייב מקור פורמלי (קובץ מתוך ה-29, שורה, התג מילה במילה) ולא סקריפט (`SCHEMA.json`).


## 1. POP-ALL: כל המשטרים S1–S11

## POP-ALL — n = 4558, זוגות עוקבים = 4557
**פרדיקט:** כל השורות של הקובץ הגולמי (S1..S11). **הרכב לפי משטר:** S1:170;S2:3;S3:521;S4:230;S5:230;S6:147;S7:354;S8:384;S9:549;S10:221;S11:1749.

### חילוץ דטרמיניסטי מחושב על הגולמי (POP-ALL)

| מזהה רשומה | פריטים | מה נבדק | ערך (פלט הסקריפט) | הכרעה | מקור חישובי |
|---|---|---|---|---|---|
| `B1-70c3d326e2d5` | — | מספר רשומות | 4558 | — | `T00_N@POP-ALL` |
| `B1-51a0e006f5d2` | — | מספר זוגות עוקבים (סמוכים בקובץ, שניהם באוכלוסייה) | 4557 | — | `T00_PAIRS@POP-ALL` |
| `B1-9fd28b45c529` | 4,5,6 | φ_{n+1} ≡ φ_n + h_n (mod 7) | 4557/4557 | זהות לוח שנה; מתקיימת בכל קידוד של φ (06 §3.3) | `T01_PHI_REC@POP-ALL` |
| `B1-941171628774` | 4,5,6,8 | Δ = h_n mod 7 הוא פונקציה של φ_n (s = φ, K = 7) | ערכי φ_n: 7; עם חזרה: 7; עם יותר מ-Δ אחד: 6 | לא פונקציה | `T02_DELTA_PHI_FN@POP-ALL` |
| `B1-f20b2e3fe4f0` | 4,5,6,8 | Δ = (C_{n+1} − C_n) mod K הוא פונקציה של C_n (s = C, K = K_r) | ערכי C_n: 49; עם חזרה: 49; עם יותר מ-Δ אחד: 49; זוגות עם K שווה: 4547/4557 | לא פונקציה | `T03_DELTA_C_FN@POP-ALL` |
| `B1-3bef6a55d648` | 1,8,9,11,12 | s_{n+1} = F(s_n), s = (x, C) | מצבים שונים: 4556; עם חזרה: 1; עם יותר מעוקב אחד: 1 | לא פונקציה | `T04_FULLSTATE_FN@POP-ALL` |
| `B1-2ea3fdf0cb73` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = h_n | מפתחות (s_n, h_n) שונים: 4556; עם חזרה: 1; עם יותר מעוקב אחד: 1 | לא פונקציה | `T05_FULLSTATE_INPUT_FN@POP-ALL` |
| `B1-6dec37ecfe2b` | 1,8,9,12 | C_{n+1} = F(C_n, h_n) | מפתחות (C_n, h_n): 239; עם חזרה: 176; עם יותר מעוקב אחד: 175 | לא פונקציה | `T06_C_INPUT_FN@POP-ALL` |
| `B1-7d6a29c9fcf3` | 1,8,9,12 | φ_{n+1} = δ(φ_n, h_n) | מפתחות (φ_n, h_n): 38; עם חזרה: 28; עם יותר מעוקב אחד: 0 | פונקציה | `T07_PHI_INPUT_FN@POP-ALL` |
| `B1-95b2d71539df` | 10 | קבוצות העוקבים של φ_n וספירות P(φ'∣φ) (ללא קלט) | מצבי φ: 7; עם יותר מעוקב אחד: 6; φ=0→{2:46, 4:1}; φ=1→{1:1, 2:5, 6:10}; φ=2→{0:44, 1:4, 2:1547, 3:13, 4:222, 5:19, 6:1032}; φ=3→{1:1, 2:14, 3:3, 4:2, 6:42}; φ=4→{0:3, 2:34, 3:4, 4:14, 6:196}; φ=5→{2:19}; φ=6→{1:10, 2:1215, 3:42, 4:12, 6:2} | — | `T08_PHI_SUCC_SETS@POP-ALL` |
| `B1-91430a51ffa2` | 10 | קבוצות העוקבים של C_n (δ: S → P(S)) | ערכי C: 49; עם יותר מעוקב אחד: 49; גדלי קבוצות: 5:1, 7:2, 8:1, 15:1, 17:1, 18:2, 20:1, 25:3, 26:2, 27:6, 28:5, 29:1, 30:5, 31:7, 32:4, 34:3, 35:1, 36:1, 37:1, 40:1 | — | `T09_C_SUCC_SETS@POP-ALL` |
| `B1-04f3af95601c` | 4,5,6 | z mod 7 = C − 1, z = colex(x)·K_r + (C − 1) | 1966/4558 | — | `T10_Z_MOD7@POP-ALL` |
| `B1-f43269ce65dc` | 4,5,6 | ΔC ≡ Δz (mod 7) | 2635/4557 | — | `T11_DC_DZ_MOD7@POP-ALL` |
| `B1-8062bb260efc` | 1,8,12 | מצבים (x, C) שמופיעים יותר מפעם אחת באוכלוסייה | 1 | — | `T12_STATE_REPEATS@POP-ALL` |

### היגדים מהקורפוס שאומתו על POP-ALL (42)

| מזהה זוג | תווית | ההיגד מילה במילה | נטען | חושב | מקור חישובי | שורה ב-29 הקבצים |
|---|---|---|---|---|---|---|
| `B1-b999777d5572` | לא מסווג |   - "∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣"   | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `DUPLICATES.md:1282` |
| `B1-e3dd9624ffa5` | לא מסווג |   - "…ource.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) LAWS_SEPARATION [הוכח] [חושב 4,557/4,557] ∣∣ מעמד=[הוכח], [חושב 4,557/4,557] 4,557 ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ -"   | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `DUPLICATES.md:1284` |
| `B1-b714efb94e20` | לא מסווג |   - "…cd5ab58f69c5 [הוכח] [חושב 4,557/4,557] ∣∣ col:מעמד=[הוכח], [חושב 4,557/4,557] 4,557 ∣∣ heading:S1–S11 @הפרדת החוקים של המערכת S1–S11: מבניים־מחוללים ודינמיים ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ -"   | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `DUPLICATES.md:1286` |
| `B1-32fe0f1411d9` | חוק |   - "∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣"   | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `DUPLICATES.md:2164` |
| `B1-c77f35c4ff95` | חוק |   - "**חוק Z1 (משוואת היום בשבוע).** `φ_n+1 ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]**"   | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `DUPLICATES.md:2605` |
| `B1-bd8d6f644bb0` | חוק | X1 curated cross-label משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n (mod 7) Z2 (Z2.phi) ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ Mor:commit b41c551cda:unified_units/05_UNIT_MAP_ALL_INFORMATION.md 58 2026-11-30..2026-11-30 session_01UxBFa34sTGJMRoDcYZ75YA mine (auditor): same formula/object stated under different labels; judged from the quotes | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `aliases.tsv:3` |
| `B1-652d3383da14` | לא מסווג | X1 curated cross-label משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n (mod 7) D2 (D2.weekday_law) ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ Mor:Titi:branch_docs/Mor99/titi2/angel33/exports/angel33_package.zip :: angel33/laws_separation/LAWS_SEPARATION.md 64 2026-12-01..2026-12-04 session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa478fRuzJqRR81QHyt mine (auditor): same formula/object stated under different labels; judged from the quotes | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `aliases.tsv:4` |
| `B1-bf2e1f66c83d` | חוק | ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:1043` |
| `B1-339864037d19` | חוק | …2 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 05_UNIT_MAP_ALL_INFORMATION (none on line) 1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ - | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:1044` |
| `B1-ebbbab620204` | חוק | …150 registry_enriched.tsv [A_formal_laws] (auto-extracted unit) 05_UNIT_MAP_ALL_INFORMATION:58 blob fd07457e24b7 (none on line) 1,748 4,557 S11 ∣∣ col:תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ - | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:1045` |
| `B1-dc1fab551f2d` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 he_law,token ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:1046` |
| `B1-7eb44e431c09` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 T Z2  1,748 4,557 S11 ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ 4 Mor:claude/modest-cray-17n6ig:branch_doc… | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:1047` |
| `B1-33e127db11ae` | חוק | U10150 05_UNIT_MAP_ALL_INFORMATION A_formal_laws fd07457e24b7 58 T Z2 0  1,748 4,557 S11 G08227 ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ 4 Mor:claude/modest-cray-17n6ig:b… | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:1048` |
| `B1-e5d06193155d` | חוק | **חוק Z1 (משוואת היום בשבוע).** `φ_n+1 ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]** | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:1123` |
| `B1-43a5818cec80` | לא מסווג | ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:700` |
| `B1-4ecb567ebe17` | לא מסווג | …ource.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) LAWS_SEPARATION [הוכח] [חושב 4,557/4,557] ∣∣ מעמד=[הוכח], [חושב 4,557/4,557] 4,557 ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ - | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:701` |
| `B1-474e9d94dce5` | לא מסווג | …cd5ab58f69c5 [הוכח] [חושב 4,557/4,557] ∣∣ col:מעמד=[הוכח], [חושב 4,557/4,557] 4,557 ∣∣ heading:S1–S11 @הפרדת החוקים של המערכת S1–S11: מבניים־מחוללים ודינמיים ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ - | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:702` |
| `B1-274338f1c407` | לא מסווג | D2  1 1 LAWS_SEPARATION [הוכח] [חושב 4,557/4,557] ∣∣ מעמד=[הוכח], [חושב 4,557/4,557] 4,557 ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:703` |
| `B1-bd07ca0b0ddc` | לא מסווג | cd5ab58f69c5cf509f72f118b17966eb24791e9f md 64 T D2 [הוכח] [חושב 4,557/4,557] 4,557 ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ 6 Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/laws… | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:704` |
| `B1-80c92ac06ee6` | לא מסווג | U08500 LAWS_SEPARATION A_formal_laws cd5ab58f69c5 64 T D2 0 [הוכח] [חושב 4,557/4,557] 4,557 G07288 ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ 6 Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/ang… | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `labels_meanings.tsv:705` |
| `B1-501687de1050` | לא מסווג | **Z1 ≡ ZT1.** ‏φ_{n+1} ≡ φ_n + h_n (mod 7). [מחושב 4,557/4,557] | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/auto_quotes.tsv:11627` |
| `B1-14b9afc7ff0e` | חוק | ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/auto_quotes.tsv:11641` |
| `B1-e3d9837ddd79` | לא מסווג | ∣ D2 ∣ **משוואת המעבר של היום בשבוע** ∣ ‏`φ_{n+1} ≡ φ_n + h_n (mod 7)` ∣ [הוכח], [חושב 4,557/4,557] ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/auto_quotes.tsv:1528` |
| `B1-82c8c7709042` | חוק | ID-Z2 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 05_UNIT_MAP_ALL_INFORMATION (none on line) 1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣  | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/auto_quotes.tsv:17070` |
| `B1-d2929ae1036b` | חוק | ∣ P024 ∣ **חוק הפאזה על כל הקובץ:** ‏φ_{n+1} = φ_n + h_{n+1} (mod 7), ‏4,557/4,557; ‏d_t = d_{t−1} + h_t ∣ [מוכח]+[נתון] ∣ [U01] §8 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/auto_quotes.tsv:6787` |
| `B1-cbb1f4b82dd2` | לא מסווג |   2 2026-12-01 claud table:c0  [col=#] החוק: **משוואת המעבר של היום בשבוע** ∣ נוסחה: `φ_n+1 ≡ φ_n + h_n (mod 7)` ∣ מעמד: [הוכח], [חושב 4,557/4,557] | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/dump1.txt:492` |
| `B1-be7d0b9b245e` | חוק | ID-Z2 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 05_UNIT_MAP_ALL_INFORMATION (none on line) 1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ - | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:156900` |
| `B1-25f4de837ec8` | חוק | RG-U10150 registry_enriched.tsv [A_formal_laws] (auto-extracted unit) 05_UNIT_MAP_ALL_INFORMATION:58 blob fd07457e24b7 (none on line) 1,748 4,557 S11 ∣∣ col:תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ - | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:156902` |
| `B1-9132140312e1` | חוק | Z2 ZT2 1 1 05_UNIT_MAP_ALL_INFORMATION  1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:156928` |
| `B1-d1694f7ed8e1` | חוק | - `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md (+3 copies):58` — ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:156939` |
| `B1-7dfa9fa5f3db` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 he_law,token ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:156966` |
| `B1-b051a26e3b8e` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 T Z2  1,748 4,557 S11 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ 4 Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/serene-meitner-u | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:156983` |
| `B1-b5c562b04db3` | חוק | U10150 05_UNIT_MAP_ALL_INFORMATION A_formal_laws fd07457e24b7 58 T Z2 0  1,748 4,557 S11 G08227 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ 4 Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md ; Mor:claude/upbeat-archimedes-lhx59l:branc | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:157007` |
| `B1-4e41d6482b74` | חוק | φ Greek claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md (+3 copies) 58 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:157062` |
| `B1-97caebba2152` | חוק | Z# signature law code (06 §1.1) claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md (+3 copies) 58 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:157064` |
| `B1-1c13d21e439c` | לא מסווג | - `Mor:claude/modest-cray-17n6ig:robot/06_LAWS_DEFINITIONS_S.md (+1 copies):271` — **Z1 ≡ ZT1.** ‏φ_{n+1} ≡ φ_n + h_n (mod 7). [מחושב 4,557/4,557] | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:54144` |
| `B1-37b30b2534ac` | לא מסווג | a565641e9f243993410c86739a95c613b1b1967d md 271 token **Z1 ≡ ZT1.** ‏φ_{n+1} ≡ φ_n + h_n (mod 7). [מחושב 4,557/4,557] | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:54151` |
| `B1-5168961a2c79` | לא מסווג | bf260c55469dd68028d6ba029672078f61f4d6de md 271 token **Z1 ≡ ZT1.** ‏φ_{n+1} ≡ φ_n + h_n (mod 7). [מחושב 4,557/4,557] | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:54152` |
| `B1-e187eadf8aba` | לא מסווג | φ Greek claude Mor:claude/modest-cray-17n6ig:robot/06_LAWS_DEFINITIONS_S.md (+1 copies) 271 **Z1 ≡ ZT1.** ‏φ_{n+1} ≡ φ_n + h_n (mod 7). [מחושב 4,557/4,557] | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:54182` |
| `B1-8ee0f66cbf4d` | לא מסווג | Z# signature law code (06 §1.1) claude Mor:claude/modest-cray-17n6ig:robot/06_LAWS_DEFINITIONS_S.md (+1 copies) 271 **Z1 ≡ ZT1.** ‏φ_{n+1} ≡ φ_n + h_n (mod 7). [מחושב 4,557/4,557] | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/strong_defs.tsv.gz:54183` |
| `B1-07b0579b12c6` | חוק | **חוק Z1 (משוואת היום בשבוע).** ‏`φ_{n+1} ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]** | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/weak_usage.tsv:4336` |
| `B1-b3cd14c49fec` | לא מסווג | ZT1 laws_core.tsv (SMF §1–§9) SYSTEM_MAP_FORMAL.md:186 [מחושב 4,557/4,557] 4,557/4,557 **חוק ZT1 (משוואת היום בשבוע).** ‏`φ_{n+1} ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]** named ∣ V014:PASS/PASS/PASS V015:PASS/PASS/PASS | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/weak_usage.tsv:4367` |

**כל הזוגות (היגד × POP-ALL) לפי דלי:** FOUND_NOT_VERIFIED: 47, NOT_REPRODUCED: 2, VERIFIED: 42. הרשימה המלאה, עם התוויות, האסימונים והשמות שבכל היגד: `by_population/POP-ALL.tsv`; אינדקס: `by_population/POP-ALL_codes_tokens.tsv`.


## 2. POP-S11: משטר S11 בלבד

## POP-S11 — n = 1749, זוגות עוקבים = 1748
**פרדיקט:** משטר S11 לפי תאריך (06 §3.2 שורה 432). **הרכב לפי משטר:** S11:1749.

### חילוץ דטרמיניסטי מחושב על הגולמי (POP-S11)

| מזהה רשומה | פריטים | מה נבדק | ערך (פלט הסקריפט) | הכרעה | מקור חישובי |
|---|---|---|---|---|---|
| `B1-3661f9ccf280` | — | מספר רשומות | 1749 | — | `T00_N@POP-S11` |
| `B1-832a520aa221` | — | מספר זוגות עוקבים (סמוכים בקובץ, שניהם באוכלוסייה) | 1748 | — | `T00_PAIRS@POP-S11` |
| `B1-99e803672917` | 4,5,6 | φ_{n+1} ≡ φ_n + h_n (mod 7) | 1748/1748 | זהות לוח שנה; מתקיימת בכל קידוד של φ (06 §3.3) | `T01_PHI_REC@POP-S11` |
| `B1-013c2749034c` | 4,5,6,8 | Δ = h_n mod 7 הוא פונקציה של φ_n (s = φ, K = 7) | ערכי φ_n: 7; עם חזרה: 6; עם יותר מ-Δ אחד: 4 | לא פונקציה | `T02_DELTA_PHI_FN@POP-S11` |
| `B1-7058a9c82a1b` | 4,5,6,8 | Δ = (C_{n+1} − C_n) mod K הוא פונקציה של C_n (s = C, K = K_r) | ערכי C_n: 7; עם חזרה: 7; עם יותר מ-Δ אחד: 7; זוגות עם K שווה: 1748/1748 | לא פונקציה | `T03_DELTA_C_FN@POP-S11` |
| `B1-52aad7483e4a` | 1,8,9,11,12 | s_{n+1} = F(s_n), s = (x, C) | מצבים שונים: 1748; עם חזרה: 0; עם יותר מעוקב אחד: 0 | לא ניתן להכרעה: אין מצב שחוזר | `T04_FULLSTATE_FN@POP-S11` |
| `B1-56ba24c04ed3` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = h_n | מפתחות (s_n, h_n) שונים: 1748; עם חזרה: 0; עם יותר מעוקב אחד: 0 | לא ניתן להכרעה: אין מפתח שחוזר | `T05_FULLSTATE_INPUT_FN@POP-S11` |
| `B1-6332b7cb8157` | 1,8,9,12 | C_{n+1} = F(C_n, h_n) | מפתחות (C_n, h_n): 35; עם חזרה: 28; עם יותר מעוקב אחד: 28 | לא פונקציה | `T06_C_INPUT_FN@POP-S11` |
| `B1-68cf600e8b9e` | 1,8,9,12 | φ_{n+1} = δ(φ_n, h_n) | מפתחות (φ_n, h_n): 22; עם חזרה: 14; עם יותר מעוקב אחד: 0 | פונקציה | `T07_PHI_INPUT_FN@POP-S11` |
| `B1-1a8f9b717415` | 10 | קבוצות העוקבים של φ_n וספירות P(φ'∣φ) (ללא קלט) | מצבי φ: 7; עם יותר מעוקב אחד: 4; φ=0→{2:36, 4:1}; φ=1→{6:9}; φ=2→{0:34, 2:1, 4:151, 5:1, 6:573}; φ=3→{6:21}; φ=4→{0:3, 2:10, 6:151}; φ=5→{2:1}; φ=6→{1:9, 2:712, 3:21, 4:12, 6:2} | — | `T08_PHI_SUCC_SETS@POP-S11` |
| `B1-bce8dc7cfbec` | 10 | קבוצות העוקבים של C_n (δ: S → P(S)) | ערכי C: 7; עם יותר מעוקב אחד: 7; גדלי קבוצות: 7:7 | — | `T09_C_SUCC_SETS@POP-S11` |
| `B1-3956706d0d7a` | 4,5,6 | z mod 7 = C − 1, z = colex(x)·K_r + (C − 1) | 1749/1749 | — | `T10_Z_MOD7@POP-S11` |
| `B1-b71e479d3e7a` | 4,5,6 | ΔC ≡ Δz (mod 7) | 1748/1748 | — | `T11_DC_DZ_MOD7@POP-S11` |
| `B1-41be44fa48ec` | 1,8,12 | מצבים (x, C) שמופיעים יותר מפעם אחת באוכלוסייה | 0 | — | `T12_STATE_REPEATS@POP-S11` |

### היגדים מהקורפוס שאומתו על POP-S11 (34)

| מזהה זוג | תווית | ההיגד מילה במילה | נטען | חושב | מקור חישובי | שורה ב-29 הקבצים |
|---|---|---|---|---|---|---|
| `B1-9bb1a668112f` | חוק |   - "∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣"   | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `DUPLICATES.md:2164` |
| `B1-0313ba190413` | חוק |   - "…2 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 05_UNIT_MAP_ALL_INFORMATION (none on line) 1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, ו"   | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `DUPLICATES.md:2166` |
| `B1-29b7a0937f81` | חוק |   - "…150 registry_enriched.tsv [A_formal_laws] (auto-extracted unit) 05_UNIT_MAP_ALL_INFORMATION:58 blob fd07457e24b7 (none on line) 1,748 4,557 S11 ∣∣ col:תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, ו"   | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `DUPLICATES.md:2168` |
| `B1-a220a1ad1392` | חוק | X1 curated cross-label משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n (mod 7) Z2 (Z2.phi) ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ Mor:commit b41c551cda:unified_units/05_UNIT_MAP_ALL_INFORMATION.md 58 2026-11-30..2026-11-30 session_01UxBFa34sTGJMRoDcYZ75YA mine (auditor): same formula/object stated under different labels; judged from the quotes | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `aliases.tsv:3` |
| `B1-3486eb072597` | חוק | ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `labels_meanings.tsv:1043` |
| `B1-1e4194518a21` | חוק | …2 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 05_UNIT_MAP_ALL_INFORMATION (none on line) 1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ - | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `labels_meanings.tsv:1044` |
| `B1-89e5c47a763a` | חוק | …150 registry_enriched.tsv [A_formal_laws] (auto-extracted unit) 05_UNIT_MAP_ALL_INFORMATION:58 blob fd07457e24b7 (none on line) 1,748 4,557 S11 ∣∣ col:תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ - | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `labels_meanings.tsv:1045` |
| `B1-550305a6fc6d` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 he_law,token ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `labels_meanings.tsv:1046` |
| `B1-f6eb09b2efd9` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 T Z2  1,748 4,557 S11 ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ 4 Mor:claude/modest-cray-17n6ig:branch_doc… | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `labels_meanings.tsv:1047` |
| `B1-e5cdeaeb232a` | חוק | U10150 05_UNIT_MAP_ALL_INFORMATION A_formal_laws fd07457e24b7 58 T Z2 0  1,748 4,557 S11 G08227 ∣ Z2 ∣ Z ∣ חוק ∣ φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ P091 ∣ 4 Mor:claude/modest-cray-17n6ig:b… | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `labels_meanings.tsv:1048` |
| `B1-2058928919ae` | לא מסווג | …, 165). אין חוק. הטובה ביותר g ∈ ℚ[w] ממעלה ≤ 2: 1,472/1,748. הקובץ `lattice_points_S11.csv` מכיל את כל 1,749 המצבים (x, s, C, w) ∣ ⏎ ∣ מבנה C ו־h ∣ `structure/G1`, `G2`, `structure2/S2_h.txt`, `structure_Ch/*.txt`, `joint2/h_clock_check.txt` ∣ C = אחד מאיברי x ב־294. φ_t+1 = φ_t + h (mod 7) על 1,748/1,748. h_t+1 = 7 − h_t כש־h_t ∈ {3, 4}: 1,103/1,748. C_t = h… | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `labels_meanings.tsv:574` |
| `B1-cee6d1b79d19` | חוק | ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:11641` |
| `B1-e833be91260e` | לא מסווג | ∣ Z7 ∣ זהות הזמן ∣ h_{n+1} = (φ_{n+1} − φ_n) mod 7 + 7⌊h_{n+1}/7⌋. כש-h < 7, ‏h נקבע על ידי (φ_n, φ_{n+1}) ∣ [מוכח] ∣ 1,748/1,748. יש 7 מעברים עם h ≥ 7 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:11670` |
| `B1-35d6ab80e374` | לא מסווג | ∣ השעון ∣ ‏`φ_{n+1} = φ_n + h_{n+1} (mod 7)` ∣ ‏1,748 מתוך 1,748 ∣ `00_MAP` II.2.1 ∣ | 1,748 מתוך 1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:14293` |
| `B1-4c4f7d726ad1` | חוק | ∣ **חוק המרווח** ∣ `h_{n+1} = (φ_{n+1} − φ_n) mod 7 + 7⌊h/7⌋` ∣ **1,748/1,748** ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:14354` |
| `B1-9087a004267b` | לא מסווג | ∣ מבנה C ו־h ∣ `structure/G1`, ‏`G2`, ‏`structure2/S2_h.txt`, ‏`structure_Ch/*.txt`, ‏`joint2/h_clock_check.txt` ∣ ‏C = אחד מאיברי x ב־294. ‏φ_{t+1} = φ_t + h (mod 7) על 1,748/1,748. ‏h_{t+1} = 7 − h_t כש־h_t ∈ {3, 4}: ‏1,103/1,748. ‏C_t = h_t ב־241/1,749. התאריכים משוחזרים במדויק מהפערים ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:14611` |
| `B1-0127da5e47bc` | אסימון | - `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md (+5 copies):68` — - **המרווח:** `h_{n+1} = (φ_{n+1} − φ_n) mod 7 + 7·⌊h/7⌋`, ב־1,748 מתוך 1,748. כאשר `h < 7`, ‏h הוא פונקציה של `(φ_n, φ_{n+1})`. [מוכח] | 1,748 מתוך 1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:16167` |
| `B1-959a959f1405` | לא מסווג | ∣ G5-D13 ∣ DDS ∣ חישוב ∣ x_{n+1}∈F(x_n) — מכפלה משופעת ∣ 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (∣𝓑∣=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, ∣𝓕∣=16,273,488 ∣ b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 ∣ — ∣ VERIFIED ∣ S11/K=36,7 ∣ primary ∣ Mor:claude/festive-brow | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:1661` |
| `B1-2635b7fec84f` | חוק | ID-Z2 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 05_UNIT_MAP_ALL_INFORMATION (none on line) 1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣  | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:17070` |
| `B1-9506c3fcbc32` | חוק | ∣ P092 ∣ 8 ∣ חוק המרווח: h_{n+1} = (φ_{n+1} − φ_n) mod 7 + 7⌊h/7⌋, ב־1,748/1,748. כש־h < 7 (‏1,741 מעברים), h הוא פונקצ ∣ N3 חוק הזמן ∣ ישירה ∣ h=4 בשלישי→שבת ו־h=3 בשבת→שלישי = החוק הנומינלי שלך ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:6873` |
| `B1-60b4e51a4318` | לא מסווג | ∣ מבנה C ו־h ∣ `structure/G1`, `G2`, `structure2/S2_h.txt`, `structure_Ch/*.txt`, `joint2/h_clock_check.txt` ∣ C = אחד מאיברי x ב־294. φ_t+1 = φ_t + h (mod 7) על 1,748/1,748. h_t+1 = 7 − h_t כש־h_t ∈ {3, 4}: 1,103/1,748. C_t = h… | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/curated_quotes.tsv:1391` |
| `B1-c2be00db3b48` | אסימון | - **המרווח:** `h_{n+1} = (φ_{n+1} − φ_n) mod 7 + 7·⌊h/7⌋`, ב־1,748 מתוך 1,748. כאשר `h < 7`, ‏h הוא פונקציה של `(φ_n, φ_{n+1})`. [מוכח] | 1,748 מתוך 1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:148036` |
| `B1-d7a5293cf7c0` | אסימון | h Latin letter with sub/superscript (and bare in math context) claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md (+5 copies) 68 - **המרווח:** `h_{n+1} = (φ_{n+1} − φ_n) mod 7 + 7·⌊h/7⌋`, ב־1,748 מתוך 1,748. כאשר `h < 7`, ‏h הוא פונקציה של `(φ_n, φ_{n+1})`. [מוכח] | 1,748 מתוך 1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:148490` |
| `B1-000e94b8ca93` | חוק | ID-Z2 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 05_UNIT_MAP_ALL_INFORMATION (none on line) 1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ - | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:156900` |
| `B1-c03a89ff3f24` | חוק | RG-U10150 registry_enriched.tsv [A_formal_laws] (auto-extracted unit) 05_UNIT_MAP_ALL_INFORMATION:58 blob fd07457e24b7 (none on line) 1,748 4,557 S11 ∣∣ col:תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ - | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:156902` |
| `B1-4f39e51ef26c` | חוק | Z2 ZT2 1 1 05_UNIT_MAP_ALL_INFORMATION  1,748 4,557 S11 ∣∣ תחום=Z ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:156928` |
| `B1-552ff6324694` | חוק | - `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md (+3 copies):58` — ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:156939` |
| `B1-25eb62c1029f` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 he_law,token ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:156966` |
| `B1-361a4488fcb6` | חוק | fd07457e24b7d7e7564d7d5a058fcd2350ac7111 md 58 T Z2  1,748 4,557 S11 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ 4 Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/serene-meitner-u | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:156983` |
| `B1-54ad541eba8b` | חוק | U10150 05_UNIT_MAP_ALL_INFORMATION A_formal_laws fd07457e24b7 58 T Z2 0  1,748 4,557 S11 G08227 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ 4 Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md ; Mor:claude/upbeat-archimedes-lhx59l:branc | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:157007` |
| `B1-eb01b5d4b78b` | חוק | φ Greek claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md (+3 copies) 58 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:157062` |
| `B1-5c65e2775797` | חוק | Z# signature law code (06 §1.1) claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.md (+3 copies) 58 ∣ Z2 ∣ Z ∣ חוק ∣ ‏φ_{n+1} = (φ_n + h_{n+1}) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ ∣ RA1 ∣ ‏P091 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:157064` |
| `B1-4705c5b520e1` | לא מסווג | ∣ G5-D13 ∣ DDS ∣ חישוב ∣ x_{n+1}∈F(x_n) — מכפלה משופעת ∣ 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (∣𝓑∣=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, ∣𝓕∣=16,273,488 ∣ b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 ∣ — ∣ VERIFIED ∣ S11/K=36,7 ∣ primary ∣ Mor:claude/festive-brown-05zgwx:s11_alphabet/A7_skew_product_output.txt:7,11-13 ∣ 2026-11-21 ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/strong_defs.tsv.gz:7179` |
| `B1-e118fb87b68d` | לא מסווג | RG-U07306 registry_enriched.tsv [A_formal_laws] (auto-extracted unit) 01_POSITIVE_UNITS_v2:444 blob a9bf4ded97ed [מוכח] 1,748 - **חוק המרווח:** h_{n+1} = (φ_{n+1} − φ_n) mod 7 + 7⌊h/7⌋, ב־1,748/1,748. כש־h < 7 (‏1,741 מעברים), h הוא פונקציה של (φ_n,  | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/weak_usage.tsv:5708` |

**כל הזוגות (היגד × POP-S11) לפי דלי:** FOUND_NOT_VERIFIED: 270, VERIFIED: 34. הרשימה המלאה, עם התוויות, האסימונים והשמות שבכל היגד: `by_population/POP-S11.tsv`; אינדקס: `by_population/POP-S11_codes_tokens.tsv`.


## 3. אותה בדיקה, הכרעה שונה לפי אוכלוסייה (לא סתירה)

כל שורה כאן היא שתי רשומות על שני אובייקטים. ההכרעה תלויה באוכלוסייה, ולכן אין ביניהן סתירה.

| בדיקה | POP-ALL | POP-S11 |
|---|---|---|
| `T04_FULLSTATE_FN` | לא פונקציה | לא ניתן להכרעה: אין מצב שחוזר |
| `T05_FULLSTATE_INPUT_FN` | לא פונקציה | לא ניתן להכרעה: אין מפתח שחוזר |
| `T10_Z_MOD7` | לא בכל השורות | כל השורות |
| `T11_DC_DZ_MOD7` | לא בכל השורות | כל השורות |

## 4. לא נמצא

מה שביקשת ולא נמצא, במפורש:

- **פריט 2** `\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)`: לא נמצא: אף שורה ב-29 הקבצים לא תאמה לחתימות ODE; אין גם חישוב אפשרי על הגולמי.
- **פריט 11** `\(y = f(x)\)`: לא נמצא ב-29 הקבצים (0 שורות לחתימות Y_EQ_FX). החילוץ הדטרמיניסטי חושב על הגולמי: T04_FULLSTATE_FN
- **פריט 13** `\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)`: הטקסט של פריט 13 זהה בית בבית לפריט 2 (מפתח 3d0934e2a544). איחוד מותר רק על מפתח זהה, ולכן כל הרשומות של פריט 2 הן גם של פריט 13. המזהה 13 לא הושמט.
- **פריט 1, החלופה `s' = δ(s, σ)`:** שורות שתאמו למשפחה `DELTA_APP`: 0. ההיגדים של פריט 1 נמצאו דרך `NEXT_FN` (739 שורות).
- **פריטים 3/14:** היגדים שנמצאו: 12; מהם עם Φ או M_t: 0. בלי Φ אין מה לחשב (`T14_ARGMIN`).
- **פריט 7:** היגדים שנמצאו: 6; מהם עם g₁/g₂ או ¬P: 0. אין זוג שאומת (0).
- **פריטים 8, 9, 10:** זוגות שאומתו: 0, 0, 0. ההיגדים שנמצאו לא מציינים אוכלוסייה עם שבר שחושב. החילוץ הדטרמיניסטי עצמו חושב (סעיפים 1–2).
- **חוקים פורמליים ([נקבע] / [הגדרה]) בתוך ההיגדים של 14 הפריטים, עם אוכלוסייה:** 0. הסכמה מקבלת חוק כזה בלי סקריפט; הבודק מראה זאת בבקרה חיובית על שורה אמיתית של D1.time_law מתוך ה-29.
- **הגדרה של "אסימון" בקורפוס:** לא נמצאה ב-`strong_defs.tsv.gz`. המקור היחיד: METHOD.md:25 (המבקר הקודם).

## 5. לא התבקש

מידע סמוך שחושב באותו מעבר. הוא לא חלק מ-14 הפריטים ולא נכנס לספירות למעלה.

**M4 לפי ניסוח ולפי אוכלוסייה** (כל ניסוח הוא אובייקט אחר; 06 §3.2 נותן ל-S11 את "C ≤ x₄ (j ≤ 3)" ולמשטרים מסוג I את "C ∉ x"):

| אוכלוסייה | C ∉ x | C ≤ x₄ | C ≤ x₅ | C ≤ x₂ |
|---|---|---|---|---|
| POP-ALL | 4114/4558 | 3663/4558 | 3954/4558 | 2774/4558 |
| POP-S11 | 1455/1749 | 1749/1749 | 1749/1749 | 1599/1749 |

- מצבים (x, C) שחוזרים ב-POP-ALL: 1 (מתוך 4557 מצבים שונים); ב-POP-S11: 0. זו הסיבה ש-`T04` ב-POP-ALL "לא פונקציה" וב-POP-S11 "לא ניתן להכרעה".

## 6. איך בודקים בלי Claude

```
python3 check/beni1_check.py            # בודק חיצוני: סכמה, מקורות, ספירה, שחזור עצמאי של מספרים מהגולמי
python3 check/beni1_check.py --selftest # מזריק פגמים ומוודא שכולם נדחים
```
היומן: [JOURNAL.md](JOURNAL.md). הכול ארוז ב-`bundle/`.

