# 15: ביצוע מלא של המפרט, עם הפרמטרים הנעולים

## 0. כל סעיף במפרט: מה בוצע, ואיפה
| סעיף | הדרישה | מה בוצע | הקובץ |
|---|---|---|---|
| 1.1 | colex בלבד; ‏D ו־S נפרדים | assert על z = 7·colex + C − 1 בכל הרשומות; ‏m ב־S מחושב בנפרד | EXT/common_ext.py |
| 1.2 | D_bounded, ‏j ≤ 3, ‏TOOL4; לא E2/E4/E6/E7 | `in_Dbounded`, ‏`jfun` ו־assert של TOOL4. ‏E2/E4/E6/E7 לא מופיעים בקוד | EXT/common_ext.py |
| 1.3 | אין מפתחות עם x_n או months_since_epoch | מפתחות P1 הם רק 6 השדות המחזוריים | LOCKED/p1_locked.py |
| 1.4 | בקרה שתולה לפני כל מודול | P3-ext.1, ‏P3-ext.3: ‏`p3e13_locked.py`. ‏P3-ext.2: ‏`p3e2_locked.py`. ‏P2: ‏`p2_locked.py`. ‏P1: כל שורה. הריצות על חלוקת cls משתמשות באותן פונקציות שהבקרות שלהן עברו | LOCKED/* |
| 2, משטרים | שלישי / שבת לפי φ, ‏cls (regular = 1,283, added, replaced), וכל הסדרה | TUE / SAT / SHIFTED_OTHER (נעול) וכל הסדרה: 14. חלוקת cls: חלק A להלן | LOCKED/p3e13_locked.py, complete_spec.py |
| 2.1 | gcd של רביעיות עוקבות; בקרה עם M = 2,324,784 בשני משטרים | בוצע. הבקרה עברה | LOCKED/p3e13_locked.py |
| 2.2 | ‏16,273,488, ‏16,211,398, הגורמים הראשוניים שלהם, ו־M לא ידוע | חזקות הראשוניים של 16,273,488 (נעול), ‏613 ו־1889 (גורמי 16,211,398), ו־G₂ מדטרמיננטות 4×4 (נעול). ‏16,211,398 קטן מ־max z, ולכן אינו קביל | LOCKED/p3e2_locked.py, complete_spec.py |
| 2.2, בקרה | שחזור מלא של המקדמים | M = 16,211,383 (נעול). המקדמים שוחזרו באופן יחיד בשלושת המשטרים | LOCKED/p3e2_locked.py |
| 2.3 | ‏BM לכל ביט; ‏L גלובלית ולכל משטר; בקרות Xorshift24 ו־LFSR24 | בוצע, כולל דרגות rank[v_n] ו־rank[v_n ∣ v_{n+1}] | LOCKED/p3e13_locked.py, complete_spec.py |
| 3.1 | סיב חוקי, ‏3 מסננים, התפלגות f_valid על השפה ובפנים | בוצע | LOCKED/complete_spec.py |
| 3.2 | כללים בתוך הסיב, לפי יום ולפי cls | 12 הכללים הנעולים, לפי TUE / SAT / SHIFTED_OTHER ולפי cls. ‏ℓ∞ לא נכלל, כי הוא לא ברשימה הנעולה | LOCKED/p2_locked.py, complete_spec.py |
| 3.2, בקרה | כלל תלוי־יום | TUE כלל 9, ‏SAT כלל 8, ‏SHIFTED_OTHER כלל 12 (נעול). זוהו ב־100% | LOCKED/p2_locked.py |
| 4 | P1-cycle: 63 צירופים × 3 מטרות, עם בקרה בכל שורה | בוצע. ‏233 המעברים מחוץ לערכי cls, לפי תשובתך | LOCKED/p1_locked.py |
| 5 | דוח במבנה הנדרש | סעיפים 1–3 להלן | — |

**השלמות שלי שממתינות לאישור שלך:**
- **בחירת 5,000 הרביעיות ב־TUE וב־SAT:** בדיקת רגישות על רביעיות עוקבות בלבד נותנת אותו G₂ = 2.
- **‏z₀ של השרשרות השתולות:** z₀ של S11.
- **‏G₂ בחלוקת cls:** חושב על רביעיות עוקבות.

## 1. טבלת אימות בקרות החיוב
| תת־מודול | תוצאה |
|---|---|
| P3-ext.1 | עבר |
| P3-ext.2 | עבר |
| P3-ext.3 | עבר |
| P2-fiber | עבר |
| P1-cycle | עבר |

## 2. תוצאות על S11
### לפי משטרי היום (TUE / SAT / SHIFTED_OTHER)
- **ביקורת P3-ext.1, TUE:** gcd = 2324784. ‏M = 2324784. ‏(a, c) יחיד: True.
- **ביקורת P3-ext.1, לא TUE:** gcd = 2324784. ‏M = 2324784. ‏(a, c) יחיד: True.
- **בקרת P3-ext.1:** עברה.
| משטר | מעברים | gcd (רביעיות עוקבות) | M עקבי > max z |
|---|---|---|---|
| TUE | 760 | 1 | אין |
| SAT | 756 | 1 | אין |
| SHIFTED_OTHER | 232 | 1 | אין |
| all | 1748 | 1 | אין |
- **ביקורת P3-ext.3, Xorshift24:** המטריצה מדויקת: True. הפולינום המינימלי ב־24/24 ביטים.
- **ביקורת P3-ext.3, LFSR24:** המטריצה מדויקת: True. הפולינום המינימלי ב־24/24 ביטים.
- **בקרת P3-ext.3:** עברה.
| משטר | מעברים | ‏L קיימת |
|---|---|---|
| TUE | 760 | אין |
| SAT | 756 | אין |
| SHIFTED_OTHER | 232 | אין |
| all | 1748 | אין |

## P3-ext.2: מחולל קונגרואנטי ריבועי, לפי הפרמטרים הנעולים
**הבקרה:** M = 16211383. נבדק שהוא ראשוני. המקדמים: TUE (3, 5, 7), ‏SAT (11, 13, 17), ‏SHIFTED_OTHER (19, 23, 29). ערך ההתחלה: z₀ של S11 mod M, כלומר 4568814.
- **ביקורת, TUE (760 מעברים, 5000 רביעיות):** ‏G₂ = 32422766. ‏M שחוזר: 16211383. המקדמים שחוזרו: [[3, 5, 7]]. **עבר**.
- **ביקורת, SAT (756 מעברים, 5000 רביעיות):** ‏G₂ = 32422766. ‏M שחוזר: 16211383. המקדמים שחוזרו: [[11, 13, 17]]. **עבר**.
- **ביקורת, SHIFTED_OTHER (232 מעברים, 229 רביעיות):** ‏G₂ = 32422766. ‏M שחוזר: 16211383. המקדמים שחוזרו: [[19, 23, 29]]. **עבר**.
- **בקרת P3-ext.2:** **עברה (100%)**.

### ‏S11: פתירות מדויקת mod p^k (אם קיימים a₂, a₁, c ב־ℤ/p^k עקביים בכל המשטר)
| משטר | מעברים | 2 | 4 | 8 | 16 | 3 | 7 | 49 | 11 | 17 | 37 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TUE | 760 | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר |
| SAT | 756 | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר |
| SHIFTED_OTHER | 232 | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר | לא פתיר |

### ‏S11: שחזור M לא ידוע
| משטר | רביעיות | G₂ | M > max z שעקבי |
|---|---|---|---|
| TUE | 5000 | 2 | אין |
| SAT | 5000 | 2 | אין |
| SHIFTED_OTHER | 229 | 2 | אין |

**בדיקת רגישות להשלמה שלי:** ‏G₂ על רביעיות עוקבות בלבד ב־TUE וב־SAT:
- TUE: ‏G₂ = 2
- SAT: ‏G₂ = 2

## P2-fiber, לפי הפרמטרים הנעולים
**הבקרה:** שרשרת שתולה על אותם m_{n+1}, עם מצב ההתחלה של S11. הכללים: TUE → כלל 9, ‏SAT → כלל 8, ‏SHIFTED_OTHER → כלל 12. מעברים עם f_valid ≥ 2: 1002.
- **ביקורת, TUE:** כלל 9 נותן באימון 373/373 ובמבחן 81/81. כללים עם 100% בשני החלקים: [9]. **עבר**.
- **ביקורת, SAT:** כלל 8 נותן באימון 344/344 ובמבחן 80/80. כללים עם 100% בשני החלקים: [8]. **עבר**.
- **ביקורת, SHIFTED_OTHER:** כלל 12 נותן באימון 95/95 ובמבחן 29/29. כללים עם 100% בשני החלקים: [12]. **עבר**.
- **בקרת P2-fiber:** **עברה (100%)**.

### ‏S11: מעברים עם f_valid ≥ 2: 1002
**TUE** (נכונים / לא מוכרע / סה״כ, ובסוגריים אחוז נכונים)

| כלל | אימון | מבחן |
|---|---|---|
| 1: min z′ | 157 / 0 / 373 (42.1%) | 35 / 0 / 81 (43.2%) |
| 2: max z′ | 165 / 0 / 373 (44.2%) | 28 / 0 / 81 (34.6%) |
| 3: min L1(x′,x_n) | 134 / 16 / 373 (35.9%) | 32 / 5 / 81 (39.5%) |
| 4: max ∣x′∩x_n∣ | 22 / 309 / 373 (5.9%) | 11 / 64 / 81 (13.6%) |
| 5: min j′ | 165 / 0 / 373 (44.2%) | 28 / 0 / 81 (34.6%) |
| 6: min ∣C′−C_n∣ | 159 / 25 / 373 (42.6%) | 33 / 8 / 81 (40.7%) |
| 7: (min L1, min z′) | 140 / 0 / 373 (37.5%) | 34 / 0 / 81 (42.0%) |
| 8: (min L1, max z′) | 139 / 0 / 373 (37.3%) | 32 / 0 / 81 (39.5%) |
| 9: (max ∣x′∩x_n∣, min z′) | 147 / 0 / 373 (39.4%) | 37 / 0 / 81 (45.7%) |
| 10: (max ∣x′∩x_n∣, max z′) | 150 / 0 / 373 (40.2%) | 33 / 0 / 81 (40.7%) |
| 11: (min j′, min z′) | 165 / 0 / 373 (44.2%) | 28 / 0 / 81 (34.6%) |
| 12: (min ∣C′−C_n∣, min z′) | 173 / 0 / 373 (46.4%) | 35 / 0 / 81 (43.2%) |

**SAT** (נכונים / לא מוכרע / סה״כ, ובסוגריים אחוז נכונים)

| כלל | אימון | מבחן |
|---|---|---|
| 1: min z′ | 152 / 0 / 344 (44.2%) | 36 / 0 / 80 (45.0%) |
| 2: max z′ | 152 / 0 / 344 (44.2%) | 31 / 0 / 80 (38.8%) |
| 3: min L1(x′,x_n) | 141 / 18 / 344 (41.0%) | 32 / 1 / 80 (40.0%) |
| 4: max ∣x′∩x_n∣ | 31 / 280 / 344 (9.0%) | 7 / 61 / 80 (8.8%) |
| 5: min j′ | 152 / 0 / 344 (44.2%) | 31 / 0 / 80 (38.8%) |
| 6: min ∣C′−C_n∣ | 157 / 26 / 344 (45.6%) | 29 / 5 / 80 (36.2%) |
| 7: (min L1, min z′) | 151 / 0 / 344 (43.9%) | 33 / 0 / 80 (41.2%) |
| 8: (min L1, max z′) | 147 / 0 / 344 (42.7%) | 32 / 0 / 80 (40.0%) |
| 9: (max ∣x′∩x_n∣, min z′) | 149 / 0 / 344 (43.3%) | 31 / 0 / 80 (38.8%) |
| 10: (max ∣x′∩x_n∣, max z′) | 155 / 0 / 344 (45.1%) | 31 / 0 / 80 (38.8%) |
| 11: (min j′, min z′) | 152 / 0 / 344 (44.2%) | 31 / 0 / 80 (38.8%) |
| 12: (min ∣C′−C_n∣, min z′) | 167 / 0 / 344 (48.5%) | 30 / 0 / 80 (37.5%) |

**SHIFTED_OTHER** (נכונים / לא מוכרע / סה״כ, ובסוגריים אחוז נכונים)

| כלל | אימון | מבחן |
|---|---|---|
| 1: min z′ | 41 / 0 / 95 (43.2%) | 15 / 0 / 29 (51.7%) |
| 2: max z′ | 47 / 0 / 95 (49.5%) | 9 / 0 / 29 (31.0%) |
| 3: min L1(x′,x_n) | 40 / 1 / 95 (42.1%) | 13 / 0 / 29 (44.8%) |
| 4: max ∣x′∩x_n∣ | 9 / 74 / 95 (9.5%) | 7 / 21 / 29 (24.1%) |
| 5: min j′ | 47 / 0 / 95 (49.5%) | 9 / 0 / 29 (31.0%) |
| 6: min ∣C′−C_n∣ | 35 / 9 / 95 (36.8%) | 9 / 6 / 29 (31.0%) |
| 7: (min L1, min z′) | 41 / 0 / 95 (43.2%) | 13 / 0 / 29 (44.8%) |
| 8: (min L1, max z′) | 40 / 0 / 95 (42.1%) | 13 / 0 / 29 (44.8%) |
| 9: (max ∣x′∩x_n∣, min z′) | 42 / 0 / 95 (44.2%) | 19 / 0 / 29 (65.5%) |
| 10: (max ∣x′∩x_n∣, max z′) | 45 / 0 / 95 (47.4%) | 13 / 0 / 29 (44.8%) |
| 11: (min j′, min z′) | 47 / 0 / 95 (49.5%) | 9 / 0 / 29 (31.0%) |
| 12: (min ∣C′−C_n∣, min z′) | 39 / 0 / 95 (41.1%) | 10 / 0 / 29 (34.5%) |

**כללים עם 0 סתירות באימון ובמבחן:** אין.

### חלוקת cls, ההתפלגות על השפה ובפנים, ומועמדי 16,211,398
## A. ‏P3-ext על חלוקת cls
### P3-ext.1
| משטר | מעברים | gcd | M עקבי > max z |
|---|---|---|---|
| regular (nominal 1,283) | 1283 | 1 | אין |
| added (144) | 144 | 1 | אין |
| replaced (88) | 88 | 1 | אין |

### P3-ext.2: פתירות mod p^k
**הסימונים:** ✓ = פתיר, ✗ = לא פתיר. העמודות 613 ו־1889 הן גורמי 16,211,398 מהמפרט המקורי. ‏16,211,398 עצמו קטן מ־max z = 16,271,725, ולכן אינו קביל כמודולוס של מחולל.

| משטר | 2 | 2^2 | 2^3 | 2^4 | 3 | 7 | 7^2 | 11 | 17 | 37 | 613 | 1889 | G₂ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TUE | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | 2 |
| SAT | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | 2 |
| SHIFTED_OTHER | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | 2 |
| all | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | 2 |
| regular (nominal 1,283) | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | 2 |
| added (144) | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | 2 |
| replaced (88) | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | 2 |

### P3-ext.3
- **‏BM לכל ביט i = 0..23 (כל הסדרה, 1,749 ערכים):** [873, 874, 875, 877, 875, 874, 875, 875, 872, 875, 872, 874, 875, 875, 874, 875, 875, 875, 873, 876, 874, 875, 876, 874]

**הקריטריון:** אם rank[v_n | v_{n+1}] > rank[v_n], אין העתקה ליניארית L.

| משטר | מעברים | rank[v_n] | rank[v_n ∣ v_{n+1}] (48 ביט) | ‏L קיימת |
|---|---|---|---|---|
| TUE | 760 | 24 | 48 | אין |
| SAT | 756 | 24 | 48 | אין |
| SHIFTED_OTHER | 232 | 24 | 48 | אין |
| all | 1748 | 24 | 48 | אין |
| regular (nominal 1,283) | 1283 | 24 | 48 | אין |
| added (144) | 144 | 24 | 48 | אין |
| replaced (88) | 88 | 24 | 48 | אין |

## D. P2-fiber: התפלגות f_valid, ותוצאות לפי cls ולפי שפה / פנים
| n+1 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| שפה (294) | 294 | 0 | 0 | 0 | 0 |
| פנים (1,454) | 452 | 637 | 308 | 57 | 0 |
- **מעברים עם f_valid ≥ 2:** 1002. מתוכם על השפה: 0. כלומר כל מעברי הסיב המרובה הם בפנים, ולכן לחלוקה לפי שפה / פנים אין חלק "שפה" בבדיקת הכלל.

**לפי cls (נכונים / לא מוכרע / סה״כ):**

| כלל | regular (nominal 1,283) אימון | regular (nominal 1,283) מבחן | added (144) אימון | added (144) מבחן | replaced (88) אימון | replaced (88) מבחן |
|---|---|---|---|---|---|---|
| 1: min z′ | 270/0/618 | 54/0/131 | 23/0/59 | 8/0/17 | 18/0/36 | 7/0/12 |
| 2: max z′ | 272/0/618 | 49/0/131 | 32/0/59 | 4/0/17 | 15/0/36 | 5/0/12 |
| 3: min L1(x′,x_n) | 237/30/618 | 52/6/131 | 25/0/59 | 7/0/17 | 15/1/36 | 6/0/12 |
| 4: max ∣x′∩x_n∣ | 48/500/618 | 15/104/131 | 8/42/59 | 4/13/17 | 1/32/36 | 3/8/12 |
| 5: min j′ | 272/0/618 | 49/0/131 | 32/0/59 | 4/0/17 | 15/0/36 | 5/0/12 |
| 6: min ∣C′−C_n∣ | 273/39/618 | 49/12/131 | 23/8/59 | 7/5/17 | 12/1/36 | 2/1/12 |
| 7: (min L1, min z′) | 250/0/618 | 55/0/131 | 25/0/59 | 7/0/17 | 16/0/36 | 6/0/12 |
| 8: (min L1, max z′) | 248/0/618 | 52/0/131 | 25/0/59 | 7/0/17 | 15/0/36 | 6/0/12 |
| 9: (max ∣x′∩x_n∣, min z′) | 255/0/618 | 53/0/131 | 24/0/59 | 11/0/17 | 18/0/36 | 8/0/12 |
| 10: (max ∣x′∩x_n∣, max z′) | 258/0/618 | 55/0/131 | 30/0/59 | 7/0/17 | 15/0/36 | 6/0/12 |
| 11: (min j′, min z′) | 272/0/618 | 49/0/131 | 32/0/59 | 4/0/17 | 15/0/36 | 5/0/12 |
| 12: (min ∣C′−C_n∣, min z′) | 293/0/618 | 51/0/131 | 27/0/59 | 8/0/17 | 12/0/36 | 2/0/12 |

## P1-cycle: ‏233 המעברים לא שויכו לאף ערך של cls
**מתחום הבדיקה:** במפתחות שמכילים cls נבדקו 1,515 מעברים, ובשאר המפתחות 1,748.

| מפתח | מטרה | מעברים | הקשרים | חוזרים (מעברים) | סותרים | ביקורת |
|---|---|---|---|---|---|---|
| B_year_kind | I_edge(n+1) | 1748 | 3 | 3 (1748) | 3 | עברה |
| B_year_kind | I_ΔC=0 | 1748 | 3 | 3 (1748) | 3 | עברה |
| B_year_kind | j_{n+1} | 1748 | 3 | 3 (1748) | 3 | עברה |
| B_leap | I_edge(n+1) | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_leap | I_ΔC=0 | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_leap | j_{n+1} | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_heb_month_no | I_edge(n+1) | 1748 | 13 | 13 (1748) | 13 | עברה |
| B_heb_month_no | I_ΔC=0 | 1748 | 13 | 13 (1748) | 13 | עברה |
| B_heb_month_no | j_{n+1} | 1748 | 13 | 13 (1748) | 13 | עברה |
| B_holiday_flag | I_edge(n+1) | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_holiday_flag | I_ΔC=0 | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_holiday_flag | j_{n+1} | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_weekday | I_edge(n+1) | 1748 | 7 | 6 (1747) | 6 | עברה |
| B_weekday | I_ΔC=0 | 1748 | 7 | 6 (1747) | 5 | עברה |
| B_weekday | j_{n+1} | 1748 | 7 | 6 (1747) | 6 | עברה |
| cls_{n+1} | I_edge(n+1) | 1515 | 3 | 3 (1515) | 3 | עברה |
| cls_{n+1} | I_ΔC=0 | 1515 | 3 | 3 (1515) | 3 | עברה |
| cls_{n+1} | j_{n+1} | 1515 | 3 | 3 (1515) | 3 | עברה |
| B_year_kind + B_leap | I_edge(n+1) | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_leap | I_ΔC=0 | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_leap | j_{n+1} | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_heb_month_no | I_edge(n+1) | 1748 | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_heb_month_no | I_ΔC=0 | 1748 | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_heb_month_no | j_{n+1} | 1748 | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_holiday_flag | I_edge(n+1) | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_holiday_flag | I_ΔC=0 | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_holiday_flag | j_{n+1} | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_weekday | I_edge(n+1) | 1748 | 19 | 18 (1747) | 15 | עברה |
| B_year_kind + B_weekday | I_ΔC=0 | 1748 | 19 | 18 (1747) | 12 | עברה |
| B_year_kind + B_weekday | j_{n+1} | 1748 | 19 | 18 (1747) | 17 | עברה |
| B_year_kind + cls_{n+1} | I_edge(n+1) | 1515 | 9 | 9 (1515) | 9 | עברה |
| B_year_kind + cls_{n+1} | I_ΔC=0 | 1515 | 9 | 9 (1515) | 9 | עברה |
| B_year_kind + cls_{n+1} | j_{n+1} | 1515 | 9 | 9 (1515) | 9 | עברה |
| B_leap + B_heb_month_no | I_edge(n+1) | 1748 | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_heb_month_no | I_ΔC=0 | 1748 | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_heb_month_no | j_{n+1} | 1748 | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_holiday_flag | I_edge(n+1) | 1748 | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_holiday_flag | I_ΔC=0 | 1748 | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_holiday_flag | j_{n+1} | 1748 | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_weekday | I_edge(n+1) | 1748 | 13 | 12 (1747) | 11 | עברה |
| B_leap + B_weekday | I_ΔC=0 | 1748 | 13 | 12 (1747) | 10 | עברה |
| B_leap + B_weekday | j_{n+1} | 1748 | 13 | 12 (1747) | 12 | עברה |
| B_leap + cls_{n+1} | I_edge(n+1) | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_leap + cls_{n+1} | I_ΔC=0 | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_leap + cls_{n+1} | j_{n+1} | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 26 | 26 (1748) | 23 | עברה |
| B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 26 | 26 (1748) | 26 | עברה |
| B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 26 | 26 (1748) | 26 | עברה |
| B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 52 | 49 (1745) | 43 | עברה |
| B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 52 | 49 (1745) | 38 | עברה |
| B_heb_month_no + B_weekday | j_{n+1} | 1748 | 52 | 49 (1745) | 49 | עברה |
| B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 34 | 33 (1514) | 29 | עברה |
| B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 34 | 33 (1514) | 25 | עברה |
| B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 34 | 33 (1514) | 31 | עברה |
| B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 13 | 12 (1747) | 12 | עברה |
| B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 13 | 12 (1747) | 8 | עברה |
| B_holiday_flag + B_weekday | j_{n+1} | 1748 | 13 | 12 (1747) | 12 | עברה |
| B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 6 | 6 (1515) | 5 | עברה |
| B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 8 | 7 (1514) | 7 | עברה |
| B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 8 | 7 (1514) | 6 | עברה |
| B_weekday + cls_{n+1} | j_{n+1} | 1515 | 8 | 7 (1514) | 7 | עברה |
| B_year_kind + B_leap + B_heb_month_no | I_edge(n+1) | 1748 | 75 | 75 (1748) | 69 | עברה |
| B_year_kind + B_leap + B_heb_month_no | I_ΔC=0 | 1748 | 75 | 75 (1748) | 70 | עברה |
| B_year_kind + B_leap + B_heb_month_no | j_{n+1} | 1748 | 75 | 75 (1748) | 73 | עברה |
| B_year_kind + B_leap + B_holiday_flag | I_edge(n+1) | 1748 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_holiday_flag | I_ΔC=0 | 1748 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_holiday_flag | j_{n+1} | 1748 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_weekday | I_edge(n+1) | 1748 | 35 | 29 (1742) | 23 | עברה |
| B_year_kind + B_leap + B_weekday | I_ΔC=0 | 1748 | 35 | 29 (1742) | 21 | עברה |
| B_year_kind + B_leap + B_weekday | j_{n+1} | 1748 | 35 | 29 (1742) | 26 | עברה |
| B_year_kind + B_leap + cls_{n+1} | I_edge(n+1) | 1515 | 18 | 18 (1515) | 18 | עברה |
| B_year_kind + B_leap + cls_{n+1} | I_ΔC=0 | 1515 | 18 | 18 (1515) | 15 | עברה |
| B_year_kind + B_leap + cls_{n+1} | j_{n+1} | 1515 | 18 | 18 (1515) | 18 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 76 | 74 (1746) | 58 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 76 | 74 (1746) | 62 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 76 | 74 (1746) | 73 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 144 | 132 (1736) | 103 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 144 | 132 (1736) | 91 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | j_{n+1} | 1748 | 144 | 132 (1736) | 125 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 96 | 88 (1507) | 69 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 96 | 88 (1507) | 57 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 96 | 88 (1507) | 82 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 35 | 29 (1742) | 21 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 35 | 29 (1742) | 18 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 35 | 29 (1742) | 27 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 17 | 17 (1515) | 16 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 17 | 17 (1515) | 13 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 17 | 17 (1515) | 17 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 22 | 21 (1514) | 18 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 22 | 21 (1514) | 13 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 22 | 21 (1514) | 20 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 49 | 48 (1747) | 42 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 49 | 48 (1747) | 43 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 49 | 48 (1747) | 48 | עברה |
| B_leap + B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 98 | 94 (1744) | 73 | עברה |
| B_leap + B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 98 | 94 (1744) | 63 | עברה |
| B_leap + B_heb_month_no + B_weekday | j_{n+1} | 1748 | 98 | 94 (1744) | 87 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 64 | 61 (1512) | 46 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 64 | 61 (1512) | 37 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 64 | 61 (1512) | 57 | עברה |
| B_leap + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 25 | 24 (1747) | 19 | עברה |
| B_leap + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 25 | 24 (1747) | 15 | עברה |
| B_leap + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 25 | 24 (1747) | 21 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 12 | 12 (1515) | 11 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 12 | 12 (1515) | 9 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 12 | 12 (1515) | 12 | עברה |
| B_leap + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 15 | 14 (1514) | 13 | עברה |
| B_leap + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 15 | 14 (1514) | 12 | עברה |
| B_leap + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 15 | 14 (1514) | 14 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 88 | 83 (1743) | 64 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 88 | 83 (1743) | 58 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 88 | 83 (1743) | 77 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 58 | 53 (1510) | 42 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 58 | 53 (1510) | 38 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 58 | 53 (1510) | 49 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 59 | 54 (1510) | 46 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 59 | 54 (1510) | 40 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 59 | 54 (1510) | 51 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 15 | 14 (1514) | 13 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 15 | 14 (1514) | 9 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 15 | 14 (1514) | 13 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 140 | 129 (1737) | 92 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 140 | 129 (1737) | 94 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 140 | 129 (1737) | 117 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 253 | 212 (1707) | 135 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 253 | 212 (1707) | 124 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | j_{n+1} | 1748 | 253 | 212 (1707) | 179 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 168 | 132 (1479) | 89 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 168 | 132 (1479) | 84 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 168 | 132 (1479) | 117 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 59 | 46 (1735) | 35 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 59 | 46 (1735) | 33 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 59 | 46 (1735) | 42 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 34 | 32 (1513) | 27 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 34 | 32 (1513) | 21 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 34 | 32 (1513) | 28 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 40 | 33 (1508) | 25 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 40 | 33 (1508) | 21 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 40 | 33 (1508) | 30 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 222 | 185 (1711) | 119 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 222 | 185 (1711) | 111 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 222 | 185 (1711) | 164 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 150 | 127 (1492) | 83 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 150 | 127 (1492) | 76 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 150 | 127 (1492) | 113 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 154 | 135 (1496) | 102 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 154 | 135 (1496) | 91 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 154 | 135 (1496) | 123 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 39 | 33 (1509) | 24 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 39 | 33 (1509) | 19 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 39 | 33 (1509) | 30 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 155 | 142 (1735) | 98 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 155 | 142 (1735) | 87 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 155 | 142 (1735) | 119 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 100 | 92 (1507) | 67 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 100 | 92 (1507) | 56 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 100 | 92 (1507) | 84 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 106 | 98 (1507) | 73 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 106 | 98 (1507) | 61 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 106 | 98 (1507) | 89 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 29 | 27 (1513) | 21 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 29 | 27 (1513) | 17 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 29 | 27 (1513) | 22 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 97 | 85 (1503) | 65 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 97 | 85 (1503) | 58 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 97 | 85 (1503) | 76 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 361 | 272 (1659) | 148 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 361 | 272 (1659) | 140 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 361 | 272 (1659) | 217 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 243 | 181 (1453) | 102 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 243 | 181 (1453) | 102 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 243 | 181 (1453) | 154 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 259 | 208 (1464) | 125 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 259 | 208 (1464) | 118 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 259 | 208 (1464) | 173 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 65 | 51 (1501) | 37 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 65 | 51 (1501) | 32 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 65 | 51 (1501) | 44 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 230 | 181 (1466) | 115 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 230 | 181 (1466) | 107 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 230 | 181 (1466) | 158 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 163 | 142 (1494) | 95 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 163 | 142 (1494) | 83 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 163 | 142 (1494) | 119 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 356 | 260 (1419) | 132 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 356 | 260 (1419) | 129 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 356 | 260 (1419) | 201 | עברה |
**הביקורות:** כולן עברו. **מפתחות עם 0 סתירות:** אין.

## 3. הכרעת גבול אפיסטמית
- **כלל או אופרטור עם 0 סתירות באימון (1,400) ובמבחן (348):** לא נמצא, לא בחלוקת היום ולא בחלוקת cls.
- **כל הבדיקות ב־P3-ext וב־P2-fiber נכשלו, וכל בקרות החיוב עברו ב־100%. לכן, כנדרש:**
  - **נסגרה** משפחת המחוללים בדרגה נמוכה וכללי הסיב הגלויים.
  - **בהינתן 1,749 תצפיות בלי גישה למצב הפנימי הנסתר של המחולל (רגיסטר רחב או גרעין שחורגים מ־24 הביטים של z_n), חצינו את גבול הכריעות של שחזור המנגנון המלא מתוך הסדרה הנצפית לבדה.**
