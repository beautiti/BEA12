# מסמך אמת: 14 הנוסחאות, מופרד לפי אוכלוסייה

**נבנה:** 2026-12-07T07:30:16Z בידי `scripts/03_build.py` ו-`scripts/04_render.py`. מקורות: 29 הקבצים של `mapping/duplicates/` ב-commit 27199f9 (נקראו מה-commit עצמו ונמצאו זהים בית בבית לעותק בתיקייה, `raw/files29.tsv`), והקובץ הגולמי `mapping/decisions/input_from_raw_S.csv` (המשטר של כל שורה אומת מול טבלת הגדרה 3.2 ב-`robot/06_LAWS_DEFINITIONS_S.md`, blob a565641e, 0 חריגות). כל מספר כאן הוא פלט של סקריפט.

**העיקרון:** יחידת האמת היא זוג (טענה, אוכלוסייה). טענה נכנסת רק אם (1) הציטוט שלה נמצא ב-29 הקבצים (שלב 1, "נמצא"); (2) האוכלוסייה שלה מפורשת בציטוט (אסימון כמו S11 / 1,749 / 4,557, או תאריכי רשומות שנבדקו מול הקובץ הגולמי); (3) חישוב על הקובץ הגולמי **באותה אוכלוסייה** משחזר אותה (שלב 2, "אומת"), או שהציטוט נושא תג [הגדרה] / [נקבע]. "נמצא" אינו "אומת". איחוד רק על merge_key זהה בית בבית.

**נכנסו 2,728, יצאו 2,728** (זוגות שלב 1 + היגדים שלב 1; כל אחד בדלי אחד בדיוק, `ACCOUNTING.tsv`). סתירות אמיתיות (אותו merge_key, ערך שונה): **0**.

הדוח על אוכלוסיית 1,966 ועל המשטרים S9, S7, S2 (כולל S2 עם n = 3) והערבוב שלהם נמצא בקובץ נפרד: [`REPORT_Z1966_S9_S7_S2.md`](REPORT_Z1966_S9_S7_S2.md). אף שורה שלהם לא מופיעה במסמך הזה.

## 0. מילון האוכלוסיות של המסמך הזה

| מזהה | פרדיקט | n |
|---|---|---|
| `POP-ALL` | כל השורות של input_from_raw_S.csv = משטרים S1..S11 | 4,558 |
| `POP-S1` | segment == S1 (תאריך ב-[1968-09-03, 1971-11-30], N_A=39, K=39; 06 §3.2 שורה 422) | 170 |
| `POP-S3` | segment == S3 (תאריך ב-[1972-01-04, 1982-01-12], N_A=39, K=39; 06 §3.2 שורה 424) | 521 |
| `POP-S4` | segment == S4 (תאריך ב-[1982-01-19, 1986-06-10], N_A=40, K=40; 06 §3.2 שורה 425) | 230 |
| `POP-S5` | segment == S5 (תאריך ב-[1986-06-17, 1990-11-06], N_A=42, K=42; 06 §3.2 שורה 426) | 230 |
| `POP-S6` | segment == S6 (תאריך ב-[1990-11-13, 1993-09-07], N_A=45, K=45; 06 §3.2 שורה 427) | 147 |
| `POP-S8` | segment == S8 (תאריך ב-[2000-07-08, 2004-03-09], N_A=45, K=45; 06 §3.2 שורה 429) | 384 |
| `POP-S10` | segment == S10 (תאריך ב-[2009-02-28, 2011-03-01], N_A=37, K=8; 06 §3.2 שורה 431) | 221 |
| `POP-S11` | segment == S11 (תאריך ב-[2011-03-05, 2026-11-07], N_A=37, K=7; 06 §3.2 שורה 432) | 1,749 |

סכום S1..S11 = 4,558 = n(`POP-ALL`). M4|S11 ו-M4|ALL הן שתי רשומות שונות, כי האוכלוסיות שונות; ראו §5.

## 1. מלאי הכניסה: 14 הפריטים, שורה לכל מזהה

המפתח הוא sha256 של הטקסט כפי שנכתב. פריטים 4, 5, 6 זהים בית בבית ולכן חולקים מפתח; כך גם 2 ו-13, וגם 3 ו-14. פריט 12 אינו זהה לפריט 1 (פריט 1 כולל גם את s' = δ(s, σ)), ולכן הוא מפתח נפרד. החתימות (regex) של כל פריט: `INPUT_FORMULAS.json`.

| # | הפריט (מילולי) | מפתח | זהה ל- | זוגות שכבה A | היגדים שכבה B | סטטוס | למה |
|---|---|---|---|---|---|---|---|
| 1 | \(x_{t+1} = F(x_t, u_t)\) או \(s' = \delta(s, \sigma)\) | `97609f92d874` | — | 11 | 183 | **נכלל** | 7 טענות מהקורפוס שאומתו ו-45 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי |
| 2 | \(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\) | `3d0934e2a544` | 13 | 0 | 0 | **לא נכלל** | לא נמצא: אף שורה ב-29 הקבצים לא תואמת את החתימות של הפריט (INPUT_FORMULAS.json) |
| 3 | \(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\) | `17cd911ed41a` | 14 | 0 | 12 | **לא נכלל** | נמצא (0 זוגות בשכבה A, 12 היגדים בשכבה B) ולא אומת: אין בדיקה חישובית או תג [הגדרה]/[נקבע] באוכלוסייה מפורשת; 7 מתוך 12 ההיגדים הם שורות קוד |
| 4 | \(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\) | `f0885f179ae5` | 5,6 | 10 | 190 | **נכלל** | 0 טענות מהקורפוס שאומתו ו-1 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי; הצורה המדויקת Δ(s_t) (התוספת פונקציה של המצב בלבד, בדיקה C-DELTA-OF-STATE): מתקיימת רק ב-POP-S1 (pairs=169; distinct keys=1; repeated keys=1; conflicting keys=0), כלומר יום שבוע אחד ומרווח אחד: Δ קבוע ו-φ קבוע; בכל אוכלוסייה אחרת של המסמך הראשי Δ אינו פונקציה של φ_n. חוקי היום בשבוע (Z1, D2, Z2, K = 7) אומתו בצורה s_{t+1} = (s_t + u_t) mod 7 עם קלט חיצוני u_t = t_{n+1} − t_n, ולכן הם נרשמו תחת פריטים 1 ו-12, ולא כמופע של הפריט הזה |
| 5 | \(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\) | `f0885f179ae5` | 4,6 | 10 | 190 | **נכלל** | 0 טענות מהקורפוס שאומתו ו-1 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי; הצורה המדויקת Δ(s_t) (התוספת פונקציה של המצב בלבד, בדיקה C-DELTA-OF-STATE): מתקיימת רק ב-POP-S1 (pairs=169; distinct keys=1; repeated keys=1; conflicting keys=0), כלומר יום שבוע אחד ומרווח אחד: Δ קבוע ו-φ קבוע; בכל אוכלוסייה אחרת של המסמך הראשי Δ אינו פונקציה של φ_n. חוקי היום בשבוע (Z1, D2, Z2, K = 7) אומתו בצורה s_{t+1} = (s_t + u_t) mod 7 עם קלט חיצוני u_t = t_{n+1} − t_n, ולכן הם נרשמו תחת פריטים 1 ו-12, ולא כמופע של הפריט הזה |
| 6 | \(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\) | `f0885f179ae5` | 4,5 | 10 | 190 | **נכלל** | 0 טענות מהקורפוס שאומתו ו-1 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי; הצורה המדויקת Δ(s_t) (התוספת פונקציה של המצב בלבד, בדיקה C-DELTA-OF-STATE): מתקיימת רק ב-POP-S1 (pairs=169; distinct keys=1; repeated keys=1; conflicting keys=0), כלומר יום שבוע אחד ומרווח אחד: Δ קבוע ו-φ קבוע; בכל אוכלוסייה אחרת של המסמך הראשי Δ אינו פונקציה של φ_n. חוקי היום בשבוע (Z1, D2, Z2, K = 7) אומתו בצורה s_{t+1} = (s_t + u_t) mod 7 עם קלט חיצוני u_t = t_{n+1} − t_n, ולכן הם נרשמו תחת פריטים 1 ו-12, ולא כמופע של הפריט הזה |
| 7 | \(g(s, c) = \begin{cases} g_1(s) & \text{if } P(s, c) \\ g_2(s) & \text{if } \neg P(s, c) \end{cases}\) | `d2ee6e55ef70` | — | 4 | 160 | **לא נכלל** | נמצא (4 זוגות בשכבה A, 160 היגדים בשכבה B) ולא אומת: אין בדיקה חישובית או תג [הגדרה]/[נקבע] באוכלוסייה מפורשת; 33 מתוך 160 ההיגדים הם שורות קוד |
| 8 | \(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\) | `e4c759e0775e` | — | 28 | 814 | **נכלל** | 10 טענות מהקורפוס שאומתו ו-72 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי |
| 9 | \(\delta : S \times \Sigma \to S, \quad s' = \delta(s, \sigma)\) | `55145b4bffd0` | — | 18 | 267 | **נכלל** | 0 טענות מהקורפוס שאומתו ו-27 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי |
| 10 | \(\delta : S \times \Sigma \to \mathcal{P}(S)\) / \(P(s' \mid s) = \mathbb{P}(S_{t+1} = s' \mid S_t = s)\) | `cea26b168722` | — | 12 | 289 | **נכלל** | 5 טענות מהקורפוס שאומתו ו-37 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי |
| 11 | \(y = f(x)\) | `95179649da76` | — | 5 | 531 | **נכלל** | 4 טענות מהקורפוס שאומתו ו-18 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי |
| 12 | \(x_{t+1} = F(x_t, u_t)\) | `0c7c23aae23a` | — | 11 | 183 | **נכלל** | 7 טענות מהקורפוס שאומתו ו-45 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי |
| 13 | \(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\) | `3d0934e2a544` | 2 | 0 | 0 | **לא נכלל** | לא נמצא: אף שורה ב-29 הקבצים לא תואמת את החתימות של הפריט (INPUT_FORMULAS.json) |
| 14 | \(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\) | `17cd911ed41a` | 3 | 0 | 12 | **לא נכלל** | נמצא (0 זוגות בשכבה A, 12 היגדים בשכבה B) ולא אומת: אין בדיקה חישובית או תג [הגדרה]/[נקבע] באוכלוסייה מפורשת; 7 מתוך 12 ההיגדים הם שורות קוד |

## `POP-ALL` (n = 4,558)

פרדיקט: כל השורות של input_from_raw_S.csv = משטרים S1..S11.

### טענות מהקורפוס שאומתו באוכלוסייה הזו (4)

**תווית: חוק** (4)

| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |
|---|---|---|---|---|---|---|---|---|---|
| `TR-d2fc788cfa1b` | חוק (a) | 1,12 | משמעות `Z1.law`: חוק זמן Z1 (≡ZT1): משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n | **חוק Z1 (משוואת היום בשבוע).** `φ_n+1 ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]** | `raw/curated_quotes.tsv:2613` | [מחושב] (raw/verification.tsv line 2) | 4557/4557 | 4557/4557 | ANALYTIC IDENTITY |
| `TR-6cf766c8df49` | חוק (a) | 1,12 | משמעות `D2.weekday_law`: חוק D2 בטבלת חוקי הבעלים: משוואת המעבר של היום בשבוע | \| D2 \| **משוואת המעבר של היום בשבוע** \| `φ_n+1 ≡ φ_n + h_n (mod 7)` \| [הוכח], [חושב 4,557/4,557] \| | `raw/curated_quotes.tsv:554` | [מחושב] (raw/verification.tsv line 2) | 4557/4557 | 4557/4557 | ANALYTIC IDENTITY |
| `TR-47fddcdd7e09` | חוק (a) | 1,12 | משמעות `Z2.phi`: חוק Z2 ברשימה "מזהה": φ_{n+1} = (φ_n + h_{n+1}) mod 7 | \| Z2 \| Z \| חוק \| φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ \| RA1 \| P091 \| | `raw/curated_quotes.tsv:2707` | [מחושב] (raw/verification.tsv line 2) | 4557/4557 | 4557/4557 | ANALYTIC IDENTITY |
| `TR-6c1b8aaa0fd1` | חוק (a) | 1,12 | משמעות `D1.time_law`: חוק D1 בטבלת חוקי הבעלים: "התקדמות הזמן" [הגדרה] | …(auto-extracted unit) LAWS_SEPARATION:63 blob cd5ab58f69c5 [הגדרה] \|\| col:מעמד=[הגדרה] heading:S1–S11 @הפרדת החוקים של המערכת S1–S11: מבניים־מחוללים ודינמיים \| D1 \| **התקדמות הזמן** \| `t_n+1 = t_n + h_n` \| [הגדרה] \| - | `raw/curated_quotes.tsv:474` | [הגדרה] (raw/curated_quotes.tsv:474) | — | — | [הגדרה] |


### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-f176267eb92b` | 8,10,11 | x_{n+1} = F(x_n) | pairs=4557; distinct keys=4552; repeated keys=5; conflicting keys=5 | NOT A FUNCTION (5 conflicting keys) | first witness: key (1, 11, 15, 16, 23, 32) at 1978-05-02, 2014-01-21 | raw/verification.tsv line 8 |
| `TR-d952eee209e4` | 8,10,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=4557; distinct keys=4556; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 9 |
| `TR-0eadd8b6c5b8` | 1,8,9,10,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=4557; distinct keys=4556; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18, 7) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 10 |
| `TR-50bd732206a8` | 1,8,9,10,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=4557; distinct keys=4556; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18, 7, 2) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 11 |
| `TR-7c88439e14f6` | 1,8,9,10,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=4557; distinct keys=4555; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18, 7, 2) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 12 |
| `TR-5fa367429170` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=4557; distinct keys=361; repeated keys=228; conflicting keys=226 | NOT A FUNCTION (226 conflicting keys) | first witness: key (2, 7, (2, 2)) at 1968-09-10, 1969-01-07, 1969-03-11, 1969-04-08 | raw/verification.tsv line 13 |
| `TR-2d5e9e939cf7` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=4557; distinct keys=495; repeated keys=258; conflicting keys=257 | NOT A FUNCTION (257 conflicting keys) | first witness: key (35, 7, (2, 2)) at 1968-09-17, 1970-03-10, 1971-02-02, 1973-04-24 | raw/verification.tsv line 14 |
| `TR-ec8b751f5ad8` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=4557; distinct keys=7; repeated keys=7; conflicting keys=6 | NOT A FUNCTION (6 conflicting keys) | first witness: key 2 at 1968-09-10, 1968-09-17, 1968-09-24, 1968-10-01 | raw/verification.tsv line 3 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 4557/4557; C-DISTINCT-STATES [s = (x, C)] = 4557/4558; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=15; weekdays present=7; weekdays with >1 gap value=6 [0, 1, 2, 3, 4, 6]

## `POP-S1` (n = 170)

פרדיקט: segment == S1 (תאריך ב-[1968-09-03, 1971-11-30], N_A=39, K=39; 06 §3.2 שורה 422).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-b2417992e34e` | 8,11 | x_{n+1} = F(x_n) | pairs=169; distinct keys=169; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 24 |
| `TR-00061b7bed32` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=169; distinct keys=169; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 25 |
| `TR-ee1abc1fa54d` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=169; distinct keys=169; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 26 |
| `TR-1c990dacf320` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=169; distinct keys=169; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 27 |
| `TR-a49d499c555c` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=169; distinct keys=168; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 28 |
| `TR-b9b59a2046b8` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=169; distinct keys=38; repeated keys=35; conflicting keys=35 | NOT A FUNCTION (35 conflicting keys) | first witness: key (2, 7, (2, 2)) at 1968-09-10, 1969-01-07, 1969-03-11, 1969-04-08 | raw/verification.tsv line 29 |
| `TR-985598a7d19b` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=169; distinct keys=38; repeated keys=35; conflicting keys=35 | NOT A FUNCTION (35 conflicting keys) | first witness: key (35, 7, (2, 2)) at 1968-09-17, 1970-03-10, 1971-02-02 | raw/verification.tsv line 30 |
| `TR-070779738ef6` | 4,5,6,8 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=169; distinct keys=1; repeated keys=1; conflicting keys=0 | FUNCTION ON DATA (no conflicting key) | — | raw/verification.tsv line 19 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 169/169; C-DISTINCT-STATES [s = (x, C)] = 170/170; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=1; weekdays present=1; weekdays with >1 gap value=0 []

## `POP-S3` (n = 521)

פרדיקט: segment == S3 (תאריך ב-[1972-01-04, 1982-01-12], N_A=39, K=39; 06 §3.2 שורה 424).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (3)

**תווית: לא מסווג** (3)

| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |
|---|---|---|---|---|---|---|---|---|---|
| `TR-81f458869cc1` | לא מסווג (default (layer-B statement: no meaning name)) | 1,12,8,10 | היגד `ST-c2ca1e4ed8d4` | \| **x ו-C** \| **שום דבר שנמצא** \| אף ערוץ לא נמצא. כל פונקציה F(x_n, C_n, h_n, slot) מופרכת ב-S3, וכל F(x_n) מופרכת ב-S3, ב-S9 וב-S10. כל המשפחות המובנות מופרכות במערכת כולה (טבלה 3). מצב חבוי שמייצר את C צריך לפחות 519 מצבים \| [חושב `04`, ‏`05`, ‏`06`, ‏`07`] \| | `raw/auto_quotes.tsv:13743` | [מחושב] (raw/verification.tsv line 60) | refuted (≥1 conflicting key) | pairs=520; distinct keys=519; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) |
| `TR-a513012c8760` | לא מסווג (default (layer-B statement: no meaning name)) | 11,8,10 | היגד `ST-c2ca1e4ed8d4` | \| **x ו-C** \| **שום דבר שנמצא** \| אף ערוץ לא נמצא. כל פונקציה F(x_n, C_n, h_n, slot) מופרכת ב-S3, וכל F(x_n) מופרכת ב-S3, ב-S9 וב-S10. כל המשפחות המובנות מופרכות במערכת כולה (טבלה 3). מצב חבוי שמייצר את C צריך לפחות 519 מצבים \| [חושב `04`, ‏`05`, ‏`06`, ‏`07`] \| | `raw/auto_quotes.tsv:13743` | [מחושב] (raw/verification.tsv line 56) | refuted | pairs=520; distinct keys=519; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) |
| `TR-f7cffe73dccf` | לא מסווג (default (layer-B statement: no meaning name)) | 11,8,10 | היגד `ST-883414200d4e` | \| DS-C1 \| N5: ניווט מסדר ראשון על המצב המלא, x_{t+1} = F_s(x_t): ב-1981-12-22 וב-1981-12-29 המצב (4,7,19,28,31,32)+18, ואחריהם (4,7,12,15,27,29)+21; מסדר ראשון נובע F(x) = x ולכן x_{t+2} = x, בניגוד למה שקרה: סתירה; תקף לנתונים כפי שנרשמו. \| אובייקט אחר: המקטעים S1–S11 (רשומות 1981-12-22, ‏1981-12-2 | `raw/auto_quotes.tsv:1898` | [מחושב] (raw/verification.tsv line 226) | 1981-12-22 = 1981-12-29 = (4,7,19,28,31,32)+18, then (4,7,12,15,27,29)+21 | 1981-12-22 = 1981-12-29 = (4, 7, 19, 28, 31, 32)+18; next 1982-01-05 = (4, 7, 12, 15, 27, 29)+21 | FOUND |


### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-46f975e6faf0` | 8,10,11 | x_{n+1} = F(x_n) | pairs=520; distinct keys=519; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key (4, 7, 19, 28, 31, 32) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 56 |
| `TR-e59fc87dd0df` | 8,10,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=520; distinct keys=519; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 57 |
| `TR-fe3b4b8f8d79` | 1,8,9,10,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=520; distinct keys=519; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18, 7) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 58 |
| `TR-f65335fcdcf3` | 1,8,9,10,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=520; distinct keys=519; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18, 7, 2) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 59 |
| `TR-01c0e0f28abe` | 1,8,9,10,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=520; distinct keys=519; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key ((4, 7, 19, 28, 31, 32), 18, 7, 2) at 1981-12-29, 1982-01-05 | raw/verification.tsv line 60 |
| `TR-99ce87e8812f` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=520; distinct keys=41; repeated keys=39; conflicting keys=39 | NOT A FUNCTION (39 conflicting keys) | first witness: key (19, 7, (2, 2)) at 1972-01-11, 1972-09-19, 1973-04-10, 1973-07-17 | raw/verification.tsv line 61 |
| `TR-250f3d8bd468` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=520; distinct keys=42; repeated keys=39; conflicting keys=39 | NOT A FUNCTION (39 conflicting keys) | first witness: key (38, 7, (2, 2)) at 1972-01-18, 1972-03-28, 1972-10-03, 1973-01-16 | raw/verification.tsv line 62 |
| `TR-cf6c37cd669b` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=520; distinct keys=1; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key 2 at 1972-01-11, 1972-01-18, 1972-01-25, 1972-02-01 | raw/verification.tsv line 51 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 520/520; C-DISTINCT-STATES [s = (x, C)] = 520/521; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=3; weekdays present=1; weekdays with >1 gap value=1 [2]

## `POP-S4` (n = 230)

פרדיקט: segment == S4 (תאריך ב-[1982-01-19, 1986-06-10], N_A=40, K=40; 06 §3.2 שורה 425).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-48792b53d549` | 8,11 | x_{n+1} = F(x_n) | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 72 |
| `TR-cbec3c631599` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 73 |
| `TR-031563be7b8d` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 74 |
| `TR-dc8644c1c581` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 75 |
| `TR-bad511fb3045` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 76 |
| `TR-bec7187d68a5` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=229; distinct keys=53; repeated keys=39; conflicting keys=39 | NOT A FUNCTION (39 conflicting keys) | first witness: key (17, 7, (2, 2)) at 1982-01-26, 1982-08-24, 1982-12-07, 1983-08-30 | raw/verification.tsv line 77 |
| `TR-a63bd630c896` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=229; distinct keys=57; repeated keys=39; conflicting keys=39 | NOT A FUNCTION (39 conflicting keys) | first witness: key (17, 7, (2, 2)) at 1982-01-26, 1982-08-24, 1982-12-07, 1983-08-30 | raw/verification.tsv line 78 |
| `TR-61a00032d2ec` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=229; distinct keys=5; repeated keys=3; conflicting keys=3 | NOT A FUNCTION (3 conflicting keys) | first witness: key 2 at 1982-01-26, 1982-02-02, 1982-02-09, 1982-02-16 | raw/verification.tsv line 67 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 229/229; C-DISTINCT-STATES [s = (x, C)] = 230/230; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=8; weekdays present=5; weekdays with >1 gap value=3 [1, 2, 4]

## `POP-S5` (n = 230)

פרדיקט: segment == S5 (תאריך ב-[1986-06-17, 1990-11-06], N_A=42, K=42; 06 §3.2 שורה 426).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-7c9519b19ac7` | 8,11 | x_{n+1} = F(x_n) | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 88 |
| `TR-15826d02469d` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 89 |
| `TR-0b8296dcf468` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 90 |
| `TR-ad5733bf90d2` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 91 |
| `TR-136ce18410fa` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=229; distinct keys=229; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 92 |
| `TR-e0e803f84e5c` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=229; distinct keys=70; repeated keys=41; conflicting keys=41 | NOT A FUNCTION (41 conflicting keys) | first witness: key (35, 7, (2, 2)) at 1986-06-24, 1986-11-11, 1989-06-13, 1989-12-26 | raw/verification.tsv line 93 |
| `TR-3804bec5ec0e` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=229; distinct keys=80; repeated keys=42; conflicting keys=42 | NOT A FUNCTION (42 conflicting keys) | first witness: key (35, 7, (2, 2)) at 1986-06-24, 1986-11-11, 1989-06-13, 1989-12-26 | raw/verification.tsv line 94 |
| `TR-d542d307a65b` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=229; distinct keys=4; repeated keys=4; conflicting keys=3 | NOT A FUNCTION (3 conflicting keys) | first witness: key 2 at 1986-06-24, 1986-06-26, 1986-07-15, 1986-07-22 | raw/verification.tsv line 83 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 229/229; C-DISTINCT-STATES [s = (x, C)] = 230/230; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=7; weekdays present=4; weekdays with >1 gap value=3 [2, 3, 4]

## `POP-S6` (n = 147)

פרדיקט: segment == S6 (תאריך ב-[1990-11-13, 1993-09-07], N_A=45, K=45; 06 §3.2 שורה 427).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-d2e7e5d64da7` | 8,11 | x_{n+1} = F(x_n) | pairs=146; distinct keys=146; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 104 |
| `TR-ca04bdc9ba7a` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=146; distinct keys=146; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 105 |
| `TR-7f63824d49fa` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=146; distinct keys=146; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 106 |
| `TR-02a3326cb1c5` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=146; distinct keys=146; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 107 |
| `TR-12962fc9d2ab` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=146; distinct keys=146; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 108 |
| `TR-0ce842ee7afa` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=146; distinct keys=58; repeated keys=34; conflicting keys=34 | NOT A FUNCTION (34 conflicting keys) | first witness: key (12, 7, (2, 2)) at 1990-11-20, 1991-03-12, 1991-10-01, 1991-10-08 | raw/verification.tsv line 109 |
| `TR-f18a864b56ba` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=146; distinct keys=64; repeated keys=33; conflicting keys=33 | NOT A FUNCTION (33 conflicting keys) | first witness: key (12, 7, (2, 2)) at 1990-11-20, 1991-03-12, 1991-10-08 | raw/verification.tsv line 110 |
| `TR-0fe9b94a8b84` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=146; distinct keys=4; repeated keys=3; conflicting keys=3 | NOT A FUNCTION (3 conflicting keys) | first witness: key 2 at 1990-11-20, 1990-11-27, 1990-12-04, 1990-12-11 | raw/verification.tsv line 99 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 146/146; C-DISTINCT-STATES [s = (x, C)] = 147/147; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=6; weekdays present=4; weekdays with >1 gap value=3 [2, 3, 4]

## `POP-S8` (n = 384)

פרדיקט: segment == S8 (תאריך ב-[2000-07-08, 2004-03-09], N_A=45, K=45; 06 §3.2 שורה 429).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-9acf1d4026b9` | 8,11 | x_{n+1} = F(x_n) | pairs=383; distinct keys=383; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 136 |
| `TR-f9bd4ebad764` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=383; distinct keys=383; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 137 |
| `TR-3c61c871665b` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=383; distinct keys=383; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 138 |
| `TR-9a3605f06f74` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=383; distinct keys=383; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 139 |
| `TR-9c10a6ac4ec4` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=383; distinct keys=383; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 140 |
| `TR-3975916d277d` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=383; distinct keys=129; repeated keys=86; conflicting keys=86 | NOT A FUNCTION (86 conflicting keys) | first witness: key (10, 3, (6, 2)) at 2000-07-11, 2002-01-08 | raw/verification.tsv line 141 |
| `TR-1867b8b56973` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=383; distinct keys=140; repeated keys=85; conflicting keys=85 | NOT A FUNCTION (85 conflicting keys) | first witness: key (10, 4, (6, 2)) at 2000-07-11, 2002-01-08 | raw/verification.tsv line 142 |
| `TR-07fb9d77986c` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=383; distinct keys=6; repeated keys=5; conflicting keys=2 | NOT A FUNCTION (2 conflicting keys) | first witness: key 6 at 2000-07-11, 2000-07-18, 2000-07-25, 2000-08-01 | raw/verification.tsv line 131 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 383/383; C-DISTINCT-STATES [s = (x, C)] = 384/384; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=5; weekdays present=6; weekdays with >1 gap value=2 [2, 6]

## `POP-S10` (n = 221)

פרדיקט: segment == S10 (תאריך ב-[2009-02-28, 2011-03-01], N_A=37, K=8; 06 §3.2 שורה 431).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (1)

**תווית: לא מסווג** (1)

| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |
|---|---|---|---|---|---|---|---|---|---|
| `TR-838fd6c71c7f` | לא מסווג (default (layer-B statement: no meaning name)) | 11,8,10 | היגד `ST-c2ca1e4ed8d4` | \| **x ו-C** \| **שום דבר שנמצא** \| אף ערוץ לא נמצא. כל פונקציה F(x_n, C_n, h_n, slot) מופרכת ב-S3, וכל F(x_n) מופרכת ב-S3, ב-S9 וב-S10. כל המשפחות המובנות מופרכות במערכת כולה (טבלה 3). מצב חבוי שמייצר את C צריך לפחות 519 מצבים \| [חושב `04`, ‏`05`, ‏`06`, ‏`07`] \| | `raw/auto_quotes.tsv:13743` | [מחושב] (raw/verification.tsv line 168) | refuted | pairs=220; distinct keys=219; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) |


### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-71b73d010a24` | 8,10,11 | x_{n+1} = F(x_n) | pairs=220; distinct keys=219; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key (13, 14, 26, 32, 33, 36) at 2010-09-25, 2010-10-19 | raw/verification.tsv line 168 |
| `TR-8a02f325cea5` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=220; distinct keys=220; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 169 |
| `TR-142179176156` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=220; distinct keys=220; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 170 |
| `TR-d71eb15ed606` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=220; distinct keys=220; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 171 |
| `TR-dfc3530eb885` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=220; distinct keys=220; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 172 |
| `TR-593155af12fc` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=220; distinct keys=40; repeated keys=24; conflicting keys=24 | NOT A FUNCTION (24 conflicting keys) | first witness: key (8, 3, (6, 2)) at 2009-03-03, 2010-03-02, 2010-06-08, 2010-06-15 | raw/verification.tsv line 173 |
| `TR-efee5f239126` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=220; distinct keys=53; repeated keys=28; conflicting keys=28 | NOT A FUNCTION (28 conflicting keys) | first witness: key (8, 4, (6, 2)) at 2009-03-03, 2010-03-02, 2010-06-15, 2010-08-10 | raw/verification.tsv line 174 |
| `TR-567e478e41b1` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=220; distinct keys=5; repeated keys=5; conflicting keys=2 | NOT A FUNCTION (2 conflicting keys) | first witness: key 6 at 2009-03-03, 2009-03-10, 2009-03-17, 2009-03-24 | raw/verification.tsv line 163 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 220/220; C-DISTINCT-STATES [s = (x, C)] = 221/221; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=4; weekdays present=5; weekdays with >1 gap value=2 [2, 6]

## `POP-S11` (n = 1,749)

פרדיקט: segment == S11 (תאריך ב-[2011-03-05, 2026-11-07], N_A=37, K=7; 06 §3.2 שורה 432).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (7)

**תווית: חוק** (1)

| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |
|---|---|---|---|---|---|---|---|---|---|
| `TR-e7ad70018d41` | חוק (a) | 1,12 | משמעות `Z2.phi`: חוק Z2 ברשימה "מזהה": φ_{n+1} = (φ_n + h_{n+1}) mod 7 | \| Z2 \| Z \| חוק \| φ_n+1 = (φ_n + h_n+1) mod 7, כאשר φ_n = d_n mod 7 וראשון = 0. ב־1,748/1,748 ב־S11, וב־4,557/4,557 בכל הקובץ \| RA1 \| P091 \| | `raw/curated_quotes.tsv:2707` | [מחושב] (raw/verification.tsv line 178) | 1748/1748 | 1748/1748 | ANALYTIC IDENTITY |

**תווית: אסימון** (4)

| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |
|---|---|---|---|---|---|---|---|---|---|
| `TR-12ee57f6b6be` | אסימון (default:token) | 8 | משמעות `Gam.pairs`: Γ = Γ^pairs: קבוצת 1,748 זוגות המעבר שנצפו {(X_n, X_{n+1})} | **P-003.** `T` נתונה אקסטנסיונלית כגרף של 1,748 זוגות סדורים, `Γ = {(X_n, X_n+1)}`, `\|Γ\| = 1,748`. כל 1,749 המצבים שונים, ולכן יחס המעבר הנצפה הוא פונקציה: 0 סתירות לחד־ערכיות. זה סעיף החד־ערכיות בהגדרות Kalman–Falb–Arbib §1.2 ו־Sipser 1.5. [מוכח] *[MAP §II.1.1–II… | `raw/curated_quotes.tsv:3708` | [מחושב] (raw/verification.tsv line 182) | 1749/1749 distinct | 1749/1749 | ALL DISTINCT |
| `TR-f8b202840593` | אסימון (default:token) | 8,11 | משמעות `Gam.pairs`: Γ = Γ^pairs: קבוצת 1,748 זוגות המעבר שנצפו {(X_n, X_{n+1})} | **P-003.** `T` נתונה אקסטנסיונלית כגרף של 1,748 זוגות סדורים, `Γ = {(X_n, X_n+1)}`, `\|Γ\| = 1,748`. כל 1,749 המצבים שונים, ולכן יחס המעבר הנצפה הוא פונקציה: 0 סתירות לחד־ערכיות. זה סעיף החד־ערכיות בהגדרות Kalman–Falb–Arbib §1.2 ו־Sipser 1.5. [מוכח] *[MAP §II.1.1–II… | `raw/curated_quotes.tsv:3708` | [מחושב] (raw/verification.tsv line 185) | 0 contradictions | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute |
| `TR-8f526a827d39` | אסימון (default:token) | 8 | משמעות `T.table`: T = טבלת 1,748 הזוגות | \| T כפונקציה \| נתונה אקסטנסיונלית ב־1,748 זוגות. אף מצב לא חוזר, ולכן אין סתירה לחד־ערכיות. **הסתייגות של המאגר:** בכל סדרה בלי חזרות יחס המעבר הוא פונקציה (91% מהסדרות האפשריות). זו טאוטולוגיה, ולא הוכח… | `raw/curated_quotes.tsv:3047` | [מחושב] (raw/verification.tsv line 185) | 1,748 pairs, no state repeats, no contradiction | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute |
| `TR-6dcb8c331993` | אסימון (default:token) | 8 | משמעות `w.weeks`: w_n = מספר השבועות (h = r + 7w) | >> לא. w אינו משתנה הזמן היחיד: מהנתונים מחושבים גם תאריך (1749 ערכים), אינדקס t, id, ומרווח בימים (10 ערכים). המרווח אינו פונקציה של w: ב־4 מתוך 7 ימי השבוע יש לו יותר מערך אחד. | `raw/curated_quotes.tsv:3576` | [מחושב] (raw/verification.tsv line 180) | 10 gap values; 4 of 7 weekdays with more than one | distinct gap values=10; weekdays present=7; weekdays with >1 gap value=4 [0, 2, 4, 6] | COMPUTED |

**תווית: לא מסווג** (2)

| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |
|---|---|---|---|---|---|---|---|---|---|
| `TR-5d6bf95c04a6` | לא מסווג (default) | 8,10,1,12 | משמעות `match.exact`: MATCH = שחזור מדויק של מספר במקור | …1_S11.md (angel33/system_profile) 102 C_n+1=f(C_n,h_n,slot) — נשלל; S11: 62 contradictory keys of 92 S11 92 keys, 62 contradictory (key = C_n, h, weekday pair) MATCH (exact) | `raw/curated_quotes.tsv:1869` | [מחושב] (raw/verification.tsv line 189) | 92 keys, 62 contradictory | pairs=1748; distinct keys=92; repeated keys=64; conflicting keys=62 | NOT A FUNCTION (62 conflicting keys) |
| `TR-a0e14c60c14f` | לא מסווג (default) | 8 | משמעות `T1.ident`: בדיקה T1: זיהוי — מה בכלל ניתן לבדוק על F | \| **כ־2** \| §4, שכבה 3 \| **חסר ניתוח של זיהוי.** כל 1,749 המצבים שונים, ולכן "F דטרמיניסטית על המצב המלא" אינה ניתנת להפרכה (§2.2). הדוח לא מזכיר זאת \| T1 ב־§4: בודקים קודם מה ניתן לזיהוי, ורק אז מגדירים את המחלקות \| | `raw/curated_quotes.tsv:2362` | [מחושב] (raw/verification.tsv line 185) | no repeated state, so not refutable | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute |


### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-b9887c346471` | 8,11 | x_{n+1} = F(x_n) | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 184 |
| `TR-3d47eaaa6b22` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 185 |
| `TR-cb9636a78782` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 186 |
| `TR-4c342008d5f9` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 187 |
| `TR-094d5697861e` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=1748; distinct keys=1748; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 188 |
| `TR-75b14bee7ae4` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=1748; distinct keys=92; repeated keys=64; conflicting keys=62 | NOT A FUNCTION (62 conflicting keys) | first witness: key (6, 3, (6, 2)) at 2011-03-08, 2011-05-03, 2011-06-21, 2011-08-02 | raw/verification.tsv line 189 |
| `TR-13ec88cb8963` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=1748; distinct keys=149; repeated keys=90; conflicting keys=89 | NOT A FUNCTION (89 conflicting keys) | first witness: key (6, 4, (6, 2)) at 2011-03-08, 2011-06-21, 2011-08-02, 2011-08-09 | raw/verification.tsv line 190 |
| `TR-9032e40e0421` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=1748; distinct keys=7; repeated keys=6; conflicting keys=4 | NOT A FUNCTION (4 conflicting keys) | first witness: key 6 at 2011-03-08, 2011-03-15, 2011-03-22, 2011-03-29 | raw/verification.tsv line 179 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 1748/1748; C-DISTINCT-STATES [s = (x, C)] = 1749/1749; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=10; weekdays present=7; weekdays with >1 gap value=4 [0, 2, 4, 6]

## 3. נמצא ולא אומת (לא נכלל כעובדה)

| דלי | מספר |
|---|---|
| UNSCOPED | 1,692 |
| FOUND_NOT_VERIFIED (MAIN) | 985 |
| BOUND | 18 |
| FOUND_NOT_VERIFIED (MAIN;OTHER_POPULATION) | 11 |
| FOUND_NOT_VERIFIED (OTHER_POPULATION) | 11 |
| FOUND_NOT_VERIFIED (MAIN;SEPARATE) | 9 |
| FOUND_NOT_VERIFIED (SEPARATE) | 2 |

הרשימה המלאה, עם ציטוט מילולי ומיקום לכל שורה: `ACCOUNTING.tsv`. UNSCOPED = לא נמצא אסימון אוכלוסייה בציטוט, ולכן אין לשורה תווית בתוקף כעובדה.

## 4. לא נמצא

- **פריט 2:** ביקשת \(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\). **לא נמצא** ב-29 הקבצים: אף שורה לא תואמת את החתימות (d·/dt, \frac{d…, ẋ, ODE, differential equation, משוואה דיפרנציאלית).
- **פריט 13:** ביקשת \(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\). **לא נמצא** ב-29 הקבצים: אף שורה לא תואמת את החתימות (d·/dt, \frac{d…, ẋ, ODE, differential equation, משוואה דיפרנציאלית).

## 5. לא התבקש (מידע סמוך, מחושב, לא חלק מהאמת של 14 הפריטים)

**M4 לפי אוכלוסייה.** שלוש בדיקות שונות, כל אחת באוכלוסייה שלה; אף שורה לא סותרת שורה אחרת:

| בדיקה | `POP-ALL` | `POP-S1` | `POP-S3` | `POP-S4` | `POP-S5` | `POP-S6` | `POP-S8` | `POP-S10` | `POP-S11` |
|---|---|---|---|---|---|---|---|---|---|
| z mod 7 = C − 1 (z = K_r·rank + C − 1) | 1966/4558 | 7/170 | 14/521 | 7/230 | 39/230 | 3/147 | 6/384 | 31/221 | 1749/1749 |
| C ∉ x | 4114/4558 | 170/170 | 521/521 | 230/230 | 230/230 | 147/147 | 384/384 | 167/221 | 1455/1749 |
| C ≤ x₄ | 3663/4558 | 94/170 | 302/521 | 121/230 | 128/230 | 81/147 | 214/384 | 221/221 | 1749/1749 |

- `D1.dyn` (s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω_{r(t_{n+1})}) נמצא עם אוכלוסייה מפורשת (Ω_{r(·)}, כל המשטרים), אבל בציטוטים שלו ב-29 הקבצים אין תג [נקבע] או [הגדרה], ואין לו סקריפט. לכן לא נכלל. הסכמה מקבלת חוק כזה ברגע שהציטוט נושא את התג.
- `T4.noF` ("אין F: 𝒳 → 𝒳 עם x_n+1 = F(x_n)" (5 עדים)): בציטוט אין אוכלוסייה, ולכן הוא ב-UNSCOPED. החישוב: 5 מפתחות סותרים מתקבלים רק ב-`POP-ALL` (pairs=4557; distinct keys=4552; repeated keys=5; conflicting keys=5); בכל משטר בנפרד המספר הוא 0 או 1 (טבלאות §2 ו-REPORT).
- היגד מפריט 10 ("P(z_t+1 ∣ z_t, z_t−1, …) = 1 / N_viable(r) ; R9: N_A=37, K=7, N_viable = C(37,6)·7 = 16,273,488") שייך לאוכלוסייה OTHER:R1..R9. החשבון עצמו נכון (2324784·7 = 16273488); טענת ההסתברות לא נבדקה.
