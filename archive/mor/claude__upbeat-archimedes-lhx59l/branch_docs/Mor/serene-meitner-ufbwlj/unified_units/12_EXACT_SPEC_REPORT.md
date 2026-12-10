# 12: ‏P3-ext, ‏P2-fiber ו־P1-cycle, הרצה מדויקת לפי המפרט

**הקוד:** `EXT/exact_spec.py` ו־`EXT/exact_spec_p2p1.py`.

**המשטרים:** כל הסדרה; אל יום שלישי (760); אל שבת (756); ‏regular = 1,283 המעברים הנומינליים; ‏added (144); ‏replaced (88).

## 1. טבלת אימות בקרות החיוב
| תת־מודול | תוצאה |
|---|---|
| P3-ext.1 | עבר |
| P3-ext.2 | **נכשל** |
| P3-ext.3 | עבר |
| P2-fiber | עבר |
| P1-cycle | עבר |

## 2. תוצאות על S11
*רק מודולים שהבקרה שלהם עברה ב־100%.*

## P3-ext.1: LCG, עם gcd מרביעיות עוקבות בתוך המשטר
- **ביקורת, Tue:** gcd = 2324784. ‏M שחוזר: 2324784. ‏(a, c) שוחזרו באופן יחיד: True.
- **ביקורת, Sat:** gcd = 2324784. ‏M שחוזר: 2324784. ‏(a, c) שוחזרו באופן יחיד: True.
- **הביקורת:** עברה.
| משטר | מעברים | gcd (רביעיות עוקבות) | M עקבי > max z |
|---|---|---|---|
| all | 1748 | 1 | אין |
| Tue | 760 | 1 | אין |
| Sat | 756 | 1 | אין |
| regular (nominal 1,283) | 1283 | 1 | אין |
| added (144) | 144 | 1 | אין |
| replaced (88) | 88 | 1 | אין |

## P3-ext.2: מחולל קונגרואנטי ריבועי
**תנאי המעבר:** שחזור מלא, כלומר המקדמים השתולים הם הפתרון היחיד mod M.
- **ביקורת, M = 16273488:** מספר הפתרונות mod M: יותר מ־256. שחזור יחיד: False.
- **ביקורת, M = 16211398:** מספר הפתרונות mod M: 196. שחזור יחיד: False.
  - **הסיבה:** 16211398 = 2^1·7^1·613^1·1889^1. ב־ℤ/2 ‏z² ≡ z, ולכן a₂ ו־a₁ נקבעים שם רק דרך הסכום שלהם. גם בגורמים 3 ו־7 יש ערכים של z שעבורם z² ו־z לא מפרידים בין המקדמים. כל הפתרונות נותנים את אותה פונקציה על הערכים שנצפו.
- **הביקורת:** **נכשלה לפי הקריטריון שלך (שחזור מלא), ולכן התוצאה של P3-ext.2 על S11 לא מדווחת**.

## P3-ext.3: GF(2), עם בקרות Xorshift24 ו־LFSR24
- **ביקורת, Xorshift24:** המטריצה שוחזרה בדיוק: True (דרגת המצבים 24). ‏deg minpoly(L) = 24. ‏BM החזיר את minpoly(L) ב־24/24 ביטים.
- **ביקורת, LFSR24:** המטריצה שוחזרה בדיוק: True (דרגת המצבים 24). ‏deg minpoly(L) = 24. ‏BM החזיר את minpoly(L) ב־24/24 ביטים.
- **הביקורת:** עברה.
- **‏S11, ‏BM לכל ביט:** [873, 874, 875, 877, 875, 874, 875, 875, 872, 875, 872, 874, 875, 875, 874, 875, 875, 875, 873, 876, 874, 875, 876, 874].
| משטר | מעברים | דרגת המצבים | ‏L קיימת |
|---|---|---|---|
| all | 1748 | 24 | אין |
| Tue | 760 | 24 | אין |
| Sat | 756 | 24 | אין |
| regular (nominal 1,283) | 1283 | 24 | אין |
| added (144) | 144 | 24 | אין |
| replaced (88) | 88 | 24 | אין |

## P2-fiber, לפי המפרט
**השלמות שהמפרט לא מגדיר:**
- **שוויון בכלל של יום שלישי:** נשבר לפי min z′.
- **232 המעברים לימים שאינם שלישי או שבת:** אינם שייכים לאף משטר של יום בשבוע. בשרשרת השתולה נבחר בהם min z′.
- **החלוקה לפי cls:** ‏regular = 1,283 המעברים הנומינליים; ‏added = 144; ‏replaced = 88. ל־233 המעברים המוזזים שמגיעים לרשומה רגילה אין תווית במפרט, ולכן הם לא נכללו.
- **ביקורת, Sat:** באימון 344/344, במבחן 80/80. הכלל שזוהה: min z′.
- **ביקורת, Tue:** באימון 373/373, במבחן 81/81. הכלל שזוהה: max ∣x′∩x_n∣ ואז min z′.
- **הביקורת:** עברה (100%).
- **מה הסננים הוציאו מכל הסיבים:** D_bounded 1; ‏j 0; ‏TOOL4 0.
| n+1 | f_valid=1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| שפה (294) | 294 | 0 | 0 | 0 | 0 |
| פנים (1,454) | 452 | 637 | 308 | 57 | 0 |
- **מעברים עם f_valid ≥ 2:** 1002.
**weekday B**
| משטר | אימון | % | מבחן | % | הכלל הטוב ביותר באימון |
|---|---|---|---|---|---|
| Sat | 157/344 | 45.6 | 36/80 | 45.0 | max ℓ₁ ואז min z′ |
| Tue | 185/373 | 49.6 | 33/81 | 40.7 | min ∣x′∩x_n∣ ואז max ℓ₁ |
**cls**
| משטר | אימון | % | מבחן | % | הכלל הטוב ביותר באימון |
|---|---|---|---|---|---|
| added | 32/59 | 54.2 | 4/17 | 23.5 | max z′ |
| regular (nominal) | 285/618 | 46.1 | 54/131 | 41.2 | max ℓ₁ ואז min z′ |
| replaced | 21/36 | 58.3 | 4/12 | 33.3 | min ℓ∞ ואז min z′ |

## P1-cycle, לפי המפרט
**השדות:** ‏B_weekday הוא B_hebrew_weekday. ב־cls_{n+1}, ‏233 המעברים שאין להם תווית במפרט סומנו unlabeled.

| מפתח | מטרה | הקשרים | חוזרים (מעברים) | סותרים | ביקורת |
|---|---|---|---|---|---|
| B_year_kind | I_edge(n+1) | 3 | 3 (1748) | 3 | עברה |
| B_year_kind | I_ΔC=0 | 3 | 3 (1748) | 3 | עברה |
| B_year_kind | j_{n+1} | 3 | 3 (1748) | 3 | עברה |
| B_leap | I_edge(n+1) | 2 | 2 (1748) | 2 | עברה |
| B_leap | I_ΔC=0 | 2 | 2 (1748) | 2 | עברה |
| B_leap | j_{n+1} | 2 | 2 (1748) | 2 | עברה |
| B_heb_month_no | I_edge(n+1) | 13 | 13 (1748) | 13 | עברה |
| B_heb_month_no | I_ΔC=0 | 13 | 13 (1748) | 13 | עברה |
| B_heb_month_no | j_{n+1} | 13 | 13 (1748) | 13 | עברה |
| B_holiday_flag | I_edge(n+1) | 2 | 2 (1748) | 2 | עברה |
| B_holiday_flag | I_ΔC=0 | 2 | 2 (1748) | 2 | עברה |
| B_holiday_flag | j_{n+1} | 2 | 2 (1748) | 2 | עברה |
| B_weekday | I_edge(n+1) | 7 | 6 (1747) | 6 | עברה |
| B_weekday | I_ΔC=0 | 7 | 6 (1747) | 5 | עברה |
| B_weekday | j_{n+1} | 7 | 6 (1747) | 6 | עברה |
| cls_{n+1} | I_edge(n+1) | 4 | 4 (1748) | 4 | עברה |
| cls_{n+1} | I_ΔC=0 | 4 | 4 (1748) | 4 | עברה |
| cls_{n+1} | j_{n+1} | 4 | 4 (1748) | 4 | עברה |
| B_year_kind + B_leap | I_edge(n+1) | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_leap | I_ΔC=0 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_leap | j_{n+1} | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_heb_month_no | I_edge(n+1) | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_heb_month_no | I_ΔC=0 | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_heb_month_no | j_{n+1} | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_holiday_flag | I_edge(n+1) | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_holiday_flag | I_ΔC=0 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_holiday_flag | j_{n+1} | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_weekday | I_edge(n+1) | 19 | 18 (1747) | 15 | עברה |
| B_year_kind + B_weekday | I_ΔC=0 | 19 | 18 (1747) | 12 | עברה |
| B_year_kind + B_weekday | j_{n+1} | 19 | 18 (1747) | 17 | עברה |
| B_year_kind + cls_{n+1} | I_edge(n+1) | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + cls_{n+1} | I_ΔC=0 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + cls_{n+1} | j_{n+1} | 12 | 12 (1748) | 12 | עברה |
| B_leap + B_heb_month_no | I_edge(n+1) | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_heb_month_no | I_ΔC=0 | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_heb_month_no | j_{n+1} | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_holiday_flag | I_edge(n+1) | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_holiday_flag | I_ΔC=0 | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_holiday_flag | j_{n+1} | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_weekday | I_edge(n+1) | 13 | 12 (1747) | 11 | עברה |
| B_leap + B_weekday | I_ΔC=0 | 13 | 12 (1747) | 10 | עברה |
| B_leap + B_weekday | j_{n+1} | 13 | 12 (1747) | 12 | עברה |
| B_leap + cls_{n+1} | I_edge(n+1) | 8 | 8 (1748) | 8 | עברה |
| B_leap + cls_{n+1} | I_ΔC=0 | 8 | 8 (1748) | 8 | עברה |
| B_leap + cls_{n+1} | j_{n+1} | 8 | 8 (1748) | 8 | עברה |
| B_heb_month_no + B_holiday_flag | I_edge(n+1) | 26 | 26 (1748) | 23 | עברה |
| B_heb_month_no + B_holiday_flag | I_ΔC=0 | 26 | 26 (1748) | 26 | עברה |
| B_heb_month_no + B_holiday_flag | j_{n+1} | 26 | 26 (1748) | 26 | עברה |
| B_heb_month_no + B_weekday | I_edge(n+1) | 52 | 49 (1745) | 43 | עברה |
| B_heb_month_no + B_weekday | I_ΔC=0 | 52 | 49 (1745) | 38 | עברה |
| B_heb_month_no + B_weekday | j_{n+1} | 52 | 49 (1745) | 49 | עברה |
| B_heb_month_no + cls_{n+1} | I_edge(n+1) | 47 | 46 (1747) | 41 | עברה |
| B_heb_month_no + cls_{n+1} | I_ΔC=0 | 47 | 46 (1747) | 36 | עברה |
| B_heb_month_no + cls_{n+1} | j_{n+1} | 47 | 46 (1747) | 43 | עברה |
| B_holiday_flag + B_weekday | I_edge(n+1) | 13 | 12 (1747) | 12 | עברה |
| B_holiday_flag + B_weekday | I_ΔC=0 | 13 | 12 (1747) | 8 | עברה |
| B_holiday_flag + B_weekday | j_{n+1} | 13 | 12 (1747) | 12 | עברה |
| B_holiday_flag + cls_{n+1} | I_edge(n+1) | 8 | 8 (1748) | 8 | עברה |
| B_holiday_flag + cls_{n+1} | I_ΔC=0 | 8 | 8 (1748) | 7 | עברה |
| B_holiday_flag + cls_{n+1} | j_{n+1} | 8 | 8 (1748) | 8 | עברה |
| B_weekday + cls_{n+1} | I_edge(n+1) | 10 | 9 (1747) | 9 | עברה |
| B_weekday + cls_{n+1} | I_ΔC=0 | 10 | 9 (1747) | 8 | עברה |
| B_weekday + cls_{n+1} | j_{n+1} | 10 | 9 (1747) | 9 | עברה |
| B_year_kind + B_leap + B_heb_month_no | I_edge(n+1) | 75 | 75 (1748) | 69 | עברה |
| B_year_kind + B_leap + B_heb_month_no | I_ΔC=0 | 75 | 75 (1748) | 70 | עברה |
| B_year_kind + B_leap + B_heb_month_no | j_{n+1} | 75 | 75 (1748) | 73 | עברה |
| B_year_kind + B_leap + B_holiday_flag | I_edge(n+1) | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_holiday_flag | I_ΔC=0 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_holiday_flag | j_{n+1} | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_weekday | I_edge(n+1) | 35 | 29 (1742) | 23 | עברה |
| B_year_kind + B_leap + B_weekday | I_ΔC=0 | 35 | 29 (1742) | 21 | עברה |
| B_year_kind + B_leap + B_weekday | j_{n+1} | 35 | 29 (1742) | 26 | עברה |
| B_year_kind + B_leap + cls_{n+1} | I_edge(n+1) | 24 | 24 (1748) | 24 | עברה |
| B_year_kind + B_leap + cls_{n+1} | I_ΔC=0 | 24 | 24 (1748) | 21 | עברה |
| B_year_kind + B_leap + cls_{n+1} | j_{n+1} | 24 | 24 (1748) | 24 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 76 | 74 (1746) | 58 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 76 | 74 (1746) | 62 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | j_{n+1} | 76 | 74 (1746) | 73 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | I_edge(n+1) | 144 | 132 (1736) | 103 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | I_ΔC=0 | 144 | 132 (1736) | 91 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | j_{n+1} | 144 | 132 (1736) | 125 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 135 | 123 (1736) | 93 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 135 | 123 (1736) | 75 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | j_{n+1} | 135 | 123 (1736) | 114 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | I_edge(n+1) | 35 | 29 (1742) | 21 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | I_ΔC=0 | 35 | 29 (1742) | 18 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | j_{n+1} | 35 | 29 (1742) | 27 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 23 | 23 (1748) | 21 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 23 | 23 (1748) | 18 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | j_{n+1} | 23 | 23 (1748) | 23 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | I_edge(n+1) | 28 | 27 (1747) | 24 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | I_ΔC=0 | 28 | 27 (1747) | 19 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | j_{n+1} | 28 | 27 (1747) | 26 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 49 | 48 (1747) | 42 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 49 | 48 (1747) | 43 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | j_{n+1} | 49 | 48 (1747) | 48 | עברה |
| B_leap + B_heb_month_no + B_weekday | I_edge(n+1) | 98 | 94 (1744) | 73 | עברה |
| B_leap + B_heb_month_no + B_weekday | I_ΔC=0 | 98 | 94 (1744) | 63 | עברה |
| B_leap + B_heb_month_no + B_weekday | j_{n+1} | 98 | 94 (1744) | 87 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 89 | 86 (1745) | 66 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 89 | 86 (1745) | 53 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | j_{n+1} | 89 | 86 (1745) | 78 | עברה |
| B_leap + B_holiday_flag + B_weekday | I_edge(n+1) | 25 | 24 (1747) | 19 | עברה |
| B_leap + B_holiday_flag + B_weekday | I_ΔC=0 | 25 | 24 (1747) | 15 | עברה |
| B_leap + B_holiday_flag + B_weekday | j_{n+1} | 25 | 24 (1747) | 21 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 16 | 16 (1748) | 15 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 16 | 16 (1748) | 13 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | j_{n+1} | 16 | 16 (1748) | 16 | עברה |
| B_leap + B_weekday + cls_{n+1} | I_edge(n+1) | 19 | 18 (1747) | 17 | עברה |
| B_leap + B_weekday + cls_{n+1} | I_ΔC=0 | 19 | 18 (1747) | 16 | עברה |
| B_leap + B_weekday + cls_{n+1} | j_{n+1} | 19 | 18 (1747) | 18 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 88 | 83 (1743) | 64 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 88 | 83 (1743) | 58 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 88 | 83 (1743) | 77 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 80 | 72 (1740) | 56 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 80 | 72 (1740) | 51 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 80 | 72 (1740) | 66 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 80 | 73 (1741) | 63 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 80 | 73 (1741) | 54 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 80 | 73 (1741) | 69 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 19 | 18 (1747) | 17 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 19 | 18 (1747) | 13 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 19 | 18 (1747) | 17 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 140 | 129 (1737) | 92 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 140 | 129 (1737) | 94 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | j_{n+1} | 140 | 129 (1737) | 117 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | I_edge(n+1) | 253 | 212 (1707) | 135 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | I_ΔC=0 | 253 | 212 (1707) | 124 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | j_{n+1} | 253 | 212 (1707) | 179 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 240 | 186 (1694) | 114 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 240 | 186 (1694) | 104 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | j_{n+1} | 240 | 186 (1694) | 156 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | I_edge(n+1) | 59 | 46 (1735) | 35 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | I_ΔC=0 | 59 | 46 (1735) | 33 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | j_{n+1} | 59 | 46 (1735) | 42 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 46 | 44 (1746) | 35 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 46 | 44 (1746) | 30 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | j_{n+1} | 46 | 44 (1746) | 40 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | I_edge(n+1) | 52 | 45 (1741) | 35 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | I_ΔC=0 | 52 | 45 (1741) | 30 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | j_{n+1} | 52 | 45 (1741) | 42 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 222 | 185 (1711) | 119 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 222 | 185 (1711) | 111 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 222 | 185 (1711) | 164 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 205 | 170 (1713) | 107 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 205 | 170 (1713) | 95 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 205 | 170 (1713) | 149 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 209 | 179 (1718) | 129 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 209 | 179 (1718) | 111 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 209 | 179 (1718) | 160 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 51 | 45 (1742) | 33 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 51 | 45 (1742) | 28 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 51 | 45 (1742) | 41 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 155 | 142 (1735) | 98 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 155 | 142 (1735) | 87 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 155 | 142 (1735) | 119 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 139 | 125 (1734) | 90 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 139 | 125 (1734) | 74 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 139 | 125 (1734) | 111 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 145 | 133 (1736) | 98 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 145 | 133 (1736) | 80 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 145 | 133 (1736) | 117 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 37 | 35 (1746) | 28 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 37 | 35 (1746) | 23 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 37 | 35 (1746) | 30 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 129 | 112 (1731) | 84 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 129 | 112 (1731) | 73 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 129 | 112 (1731) | 100 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 361 | 272 (1659) | 148 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 361 | 272 (1659) | 140 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 361 | 272 (1659) | 217 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 335 | 239 (1652) | 126 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 335 | 239 (1652) | 122 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 335 | 239 (1652) | 196 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 349 | 267 (1666) | 151 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 349 | 267 (1666) | 140 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 349 | 267 (1666) | 213 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 88 | 70 (1730) | 50 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 88 | 70 (1730) | 43 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 88 | 70 (1730) | 62 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 304 | 235 (1679) | 142 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 304 | 235 (1679) | 125 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 304 | 235 (1679) | 199 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 219 | 186 (1715) | 123 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 219 | 186 (1715) | 101 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 219 | 186 (1715) | 153 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 468 | 321 (1601) | 156 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 468 | 321 (1601) | 148 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 468 | 321 (1601) | 243 | עברה |
**הביקורות:** כולן עברו.
**מפתחות עם 0 סתירות:** אין.

## 3. הכרעת גבול אפיסטמית
- **סעיף 5.3, אפשרות א, כלל עם 0 סתירות באימון ובמבחן:** לא נמצא.
- **סעיף 5.3, אפשרות ב:** **התנאי לא מתקיים.** ההצהרה מותנית בכך שכל בקרות החיוב עוברות ב־100%. הבקרה של P3-ext.2 נכשלה לפי הקריטריון "שחזור מלא של המקדמים", ולכן ההצהרה של אפשרות ב **לא נאמרת** בדוח הזה.
- **הסיבה שהבקרה של P3-ext.2 נכשלה:** בשני המודולוסים המועמדים יש גורמים קטנים, 2·7 ו־2⁴·3·7². בהם z² ו־z אינם מפרידים בין המקדמים, ולכן קיימים פתרונות רבים שנותנים אותה פונקציה.
