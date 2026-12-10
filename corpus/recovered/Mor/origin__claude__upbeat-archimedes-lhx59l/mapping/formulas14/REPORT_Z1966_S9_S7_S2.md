# דוח נפרד: אוכלוסיית 1,966, המשטרים S9, S7, S2 והערבוב שלהם

**נבנה:** 2026-12-07T07:30:16Z מאותו `TRUTH.json`. כל מה שכאן מופרד מהמסמך הראשי ולא מתערבב איתו.

- `POP-Z1966`: z mod 7 = C − 1, z = K_r·colex(x) + (C − 1), על כל 4,558 השורות, n = 1,966. זו אוכלוסייה בפני עצמה. אין איחוד של משטרים שלמים שגודלו 1,966.
- `GRP-S9-S7-S2`: segment ∈ {S9, S7, S2} (ערבוב משטרים), n = 906 (לא 1,966). זוגות עוקבים נספרים רק בתוך אותו משטר-רציף בקובץ.
- `POP-S2`: n = 3 (שני זוגות עוקבים בלבד). `POP-S7`: n = 354. `POP-S9`: n = 549.

## `POP-Z1966` (n = 1,966)

פרדיקט: z mod 7 = C − 1, z = K_r·colex(x) + (C − 1), על כל 4,558 השורות.

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-328146fdce27` | 8,11 | x_{n+1} = F(x_n) | pairs=1763; distinct keys=1763; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 200 |
| `TR-6a17e8a7dce2` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=1763; distinct keys=1763; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 201 |
| `TR-be0be8becfa9` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=1763; distinct keys=1763; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 202 |
| `TR-d5f5a762c313` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=1763; distinct keys=1763; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 203 |
| `TR-4745b9c4abe0` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=1763; distinct keys=1763; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 204 |
| `TR-3f2912c59a67` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=1763; distinct keys=99; repeated keys=67; conflicting keys=65 | NOT A FUNCTION (65 conflicting keys) | first witness: key (1, 7, (2, 2)) at 1980-05-13, 1990-02-13 | raw/verification.tsv line 205 |
| `TR-4e1b7326b1f4` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=1763; distinct keys=156; repeated keys=93; conflicting keys=92 | NOT A FUNCTION (92 conflicting keys) | first witness: key (1, 7, (2, 2)) at 1980-05-13, 1990-02-13 | raw/verification.tsv line 206 |
| `TR-860df459fb3e` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=1763; distinct keys=7; repeated keys=6; conflicting keys=5 | NOT A FUNCTION (5 conflicting keys) | first witness: key 2 at 1980-05-13, 1987-03-31, 1989-04-11, 1989-10-10 | raw/verification.tsv line 195 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 1763/1763; C-DISTINCT-STATES [s = (x, C)] = 1966/1966; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=11; weekdays present=7; weekdays with >1 gap value=5 [0, 2, 3, 4, 6]

## `GRP-S9-S7-S2` (n = 906)

פרדיקט: segment ∈ {S9, S7, S2} (ערבוב משטרים).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-fe7d81602833` | 8,10,11 | x_{n+1} = F(x_n) | pairs=903; distinct keys=902; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key (5, 14, 15, 23, 25, 34) at 2005-11-19, 2008-12-04 | raw/verification.tsv line 216 |
| `TR-9fba72ea9c02` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=903; distinct keys=903; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 217 |
| `TR-b7b1309f9674` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=903; distinct keys=903; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 218 |
| `TR-237e201c1de5` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=903; distinct keys=903; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 219 |
| `TR-fcdc7e43c98f` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=903; distinct keys=903; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 220 |
| `TR-a6047299d41f` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=903; distinct keys=170; repeated keys=101; conflicting keys=100 | NOT A FUNCTION (100 conflicting keys) | first witness: key (8, 7, (2, 2)) at 1971-12-14, 1994-10-18, 1996-07-23, 1997-01-14 | raw/verification.tsv line 221 |
| `TR-85e047d1055f` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=903; distinct keys=217; repeated keys=114; conflicting keys=113 | NOT A FUNCTION (113 conflicting keys) | first witness: key (8, 7, (2, 2)) at 1971-12-14, 1994-10-18, 1996-07-23, 1997-01-14 | raw/verification.tsv line 222 |
| `TR-5af5eadc6976` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=903; distinct keys=7; repeated keys=7; conflicting keys=5 | NOT A FUNCTION (5 conflicting keys) | first witness: key 2 at 1971-12-14, 1971-12-21, 1993-09-21, 1993-09-28 | raw/verification.tsv line 211 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 903/903; C-DISTINCT-STATES [s = (x, C)] = 906/906; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=10; weekdays present=7; weekdays with >1 gap value=5 [1, 2, 3, 4, 6]

## `POP-S9` (n = 549)

פרדיקט: segment == S9 (תאריך ב-[2004-03-12, 2009-02-24], N_A=34, K=10; 06 §3.2 שורה 430).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (1)

**תווית: לא מסווג** (1)

| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |
|---|---|---|---|---|---|---|---|---|---|
| `TR-060b081a321c` | לא מסווג (default (layer-B statement: no meaning name)) | 11,8,10 | היגד `ST-c2ca1e4ed8d4` | \| **x ו-C** \| **שום דבר שנמצא** \| אף ערוץ לא נמצא. כל פונקציה F(x_n, C_n, h_n, slot) מופרכת ב-S3, וכל F(x_n) מופרכת ב-S3, ב-S9 וב-S10. כל המשפחות המובנות מופרכות במערכת כולה (טבלה 3). מצב חבוי שמייצר את C צריך לפחות 519 מצבים \| [חושב `04`, ‏`05`, ‏`06`, ‏`07`] \| | `raw/auto_quotes.tsv:13743` | [מחושב] (raw/verification.tsv line 152) | refuted | pairs=548; distinct keys=547; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) |


### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-ba3c78b5f7be` | 8,10,11 | x_{n+1} = F(x_n) | pairs=548; distinct keys=547; repeated keys=1; conflicting keys=1 | NOT A FUNCTION (1 conflicting keys) | first witness: key (5, 14, 15, 23, 25, 34) at 2005-11-19, 2008-12-04 | raw/verification.tsv line 152 |
| `TR-1ad88b4aebc6` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=548; distinct keys=548; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 153 |
| `TR-a15516c228aa` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=548; distinct keys=548; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 154 |
| `TR-9699744e2e43` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=548; distinct keys=548; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 155 |
| `TR-d84fd7b4b91f` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=548; distinct keys=548; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 156 |
| `TR-dfeb8d5f3048` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=548; distinct keys=76; repeated keys=48; conflicting keys=47 | NOT A FUNCTION (47 conflicting keys) | first witness: key (3, 4, (2, 6)) at 2004-03-20, 2004-08-07, 2004-11-20, 2005-01-22 | raw/verification.tsv line 157 |
| `TR-b619fd9ae346` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=548; distinct keys=106; repeated keys=60; conflicting keys=59 | NOT A FUNCTION (59 conflicting keys) | first witness: key (7, 4, (6, 2)) at 2004-03-23, 2004-06-22, 2004-07-20, 2004-08-17 | raw/verification.tsv line 158 |
| `TR-52fda319a4bd` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=548; distinct keys=7; repeated keys=6; conflicting keys=3 | NOT A FUNCTION (3 conflicting keys) | first witness: key 2 at 2004-03-20, 2004-03-27, 2004-04-03, 2004-04-17 | raw/verification.tsv line 147 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 548/548; C-DISTINCT-STATES [s = (x, C)] = 549/549; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=5; weekdays present=7; weekdays with >1 gap value=3 [2, 4, 6]

## `POP-S7` (n = 354)

פרדיקט: segment == S7 (תאריך ב-[1993-09-14, 2000-07-04], N_A=49, K=49; 06 §3.2 שורה 428).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-bed4326d1421` | 8,11 | x_{n+1} = F(x_n) | pairs=353; distinct keys=353; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 120 |
| `TR-cd1d3ffd8d2b` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=353; distinct keys=353; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 121 |
| `TR-53b8b57aceb9` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=353; distinct keys=353; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 122 |
| `TR-457c7ffdd9ef` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=353; distinct keys=353; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 123 |
| `TR-0bf2da44c9a7` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=353; distinct keys=353; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 124 |
| `TR-050d30d668ee` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=353; distinct keys=96; repeated keys=53; conflicting keys=53 | NOT A FUNCTION (53 conflicting keys) | first witness: key (46, 7, (2, 2)) at 1993-09-21, 1994-03-08, 1994-11-22, 1997-12-30 | raw/verification.tsv line 125 |
| `TR-fe69ae3573f4` | 1,8,10,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=353; distinct keys=111; repeated keys=54; conflicting keys=54 | NOT A FUNCTION (54 conflicting keys) | first witness: key (46, 7, (2, 2)) at 1993-09-21, 1994-03-08, 1994-11-22, 1997-12-30 | raw/verification.tsv line 126 |
| `TR-27e4e8273b39` | 8,10 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=353; distinct keys=4; repeated keys=3; conflicting keys=3 | NOT A FUNCTION (3 conflicting keys) | first witness: key 2 at 1993-09-21, 1993-09-28, 1993-10-05, 1993-10-12 | raw/verification.tsv line 115 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 353/353; C-DISTINCT-STATES [s = (x, C)] = 354/354; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=7; weekdays present=4; weekdays with >1 gap value=3 [2, 3, 4]

## `POP-S2` (n = 3)

פרדיקט: segment == S2 (תאריך ב-[1971-12-07, 1971-12-21], N_A=36, K=8; 06 §3.2 שורה 423).

### טענות מהקורפוס שאומתו באוכלוסייה הזו (0)

אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.

### חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד (8)

תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.

| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |
|---|---|---|---|---|---|---|
| `TR-cde39321a42b` | 8,11 | x_{n+1} = F(x_n) | pairs=2; distinct keys=2; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 40 |
| `TR-1a8b19efbb35` | 8,11 | s_{n+1} = F(s_n), s = (x, C) | pairs=2; distinct keys=2; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 41 |
| `TR-eeef01393613` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = t_{n+1} − t_n | pairs=2; distinct keys=2; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 42 |
| `TR-08c1eb24a37c` | 1,8,9,12 | s_{n+1} = F(s_n, u_n), u_n = (t_{n+1} − t_n, φ_{n+1}) | pairs=2; distinct keys=2; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 43 |
| `TR-191e61d8a48b` | 1,8,9,12 | s_{n+1} = F(x_n, C_n, h_n, slot), h_n = t_n − t_{n−1}, slot = φ_{n+1} | pairs=2; distinct keys=2; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 44 |
| `TR-79a712c3b0fb` | 1,8,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_{n+1} − t_n | pairs=2; distinct keys=2; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 45 |
| `TR-a75f344ad25c` | 1,8,12 | C_{n+1} = f(C_n, h, (φ_n, φ_{n+1})), h = t_n − t_{n−1} | pairs=2; distinct keys=2; repeated keys=0; conflicting keys=0 | FUNCTION ON DATA (no conflicting key); no key repeats, so the test cannot refute | — | raw/verification.tsv line 46 |
| `TR-d8f0dafe6748` | 4,5,6,8 | Δ = t_{n+1} − t_n as a function of φ_n (item 4 needs Δ(s_t)) | pairs=2; distinct keys=1; repeated keys=1; conflicting keys=0 | FUNCTION ON DATA (no conflicting key) | — | raw/verification.tsv line 35 |

### מספרים נלווים (מחושבים, לא טענה): C-WEEKDAY [φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)] = 2/2; C-DISTINCT-STATES [s = (x, C)] = 3/3; C-GAP-BY-WEEKDAY [grouped by φ of the earlier record (φ_n)] = distinct gap values=1; weekdays present=1; weekdays with >1 gap value=0 []

## לא התבקש: M4 באוכלוסיות האלה

| בדיקה | `POP-Z1966` | `GRP-S9-S7-S2` | `POP-S9` | `POP-S7` | `POP-S2` |
|---|---|---|---|---|---|
| z mod 7 = C − 1 (z = K_r·rank + C − 1) | 1966/1966 | 110/906 | 61/549 | 49/354 | 0/3 |
| C ∉ x | 1661/1966 | 810/906 | 454/549 | 354/354 | 2/3 |
| C ≤ x₄ | 1965/1966 | 753/906 | 547/549 | 203/354 | 3/3 |
