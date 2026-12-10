# מפת תחומים: אילו תחומים מכסים הקבצים

> המיפוי נעשה לפי מה שמופיע בפועל בקבצים: פונקציות, בדיקות ושמות סעיפים.
> **סה״כ: 16 תחומים.** פיזיקה ותדרים במובן הספקטרלי (פורייה) לא מופיעים בקבצים. ראו סעיף 3.

---

## 1. רשימת התחומים והקבצים

### 1. קומבינטוריקה
C(37,6), stars-and-bars, זהות hockey stick, מערכת המספרים הקומבינטורית (rank ו־unrank), מנייה מלאה בסדר lex ו־colex, ספירת נקודות.
**קבצים:** math_structure.py, math_axioms.py, verify_answers.py, filter_enum.py, why_329.py, answer4q.py, facts4q.py, chi_D.py, constraints.py, structure_tests.py, codec/verify_codec.py, expected_logs/math_axioms.txt, expected_logs/filter_enum.txt, expected_logs/codec_file_order.txt

### 2. גאומטריה בדידה ופוליטופים
סימפלקס 6־ממדי, 7 קודקודים, נפח 31⁶/6!, פולינום Ehrhart, נקודות שריג, תיבה חוסמת, מהלכי יחידה ודרגות חופש מקומיות.
**קבצים:** math_axioms.py, expected_logs/math_axioms.txt

### 3. אלגברה לינארית
ייצוג Hx ≤ b (7 אי־שוויונות), slack, דרגת מטריצה, ערכים עצמיים של מטריצת הקורלציות.
**קבצים:** math_axioms.py, verify_structure.py, expected_logs/math_axioms.txt

### 4. תורת החבורות וסימטריה
החבורה S7 (5,040 תמורות של ה־slacks), המייצב של הנתונים, האינוולוציה μ(x)=38−x, שבירת סימטריה.
**קבצים:** math_axioms.py, structure_tests.py (מראה), math_structure.py (מראה), expected_logs/math_axioms.txt

### 5. תורת הסדר וסטטיסטיי סדר
שרשרת סדר חזקה, טרנזיטיביות, משפט A (שרשרת דרגות), שרשרת התפלגויות מצטברות (שליטה סטוכסטית), מיון S1..S7, pos(ABC).
**קבצים:** math_axioms.py, math_structure.py, verify_structure.py, structure_tests.py, structure_log.py, recheck_table.py, constraints.py, uploads/61d7427c-order_statistics_7.xlsx, uploads/d20451ca-table7_sorted.csv (עמודות S1..S7, ABC_pos), expected_logs/structure_log.txt, expected_logs/math_axioms.txt

### 6. תורת הקבוצות
משלים (סכום 703), וקטור אינצידנס 0/1, חיתוך וחפיפה בין שורות, ערכים שונים בשורה.
**קבצים:** math_axioms.py, math_structure.py, verify_structure.py, structure_tests.py, answer4q.py

### 7. לוגיקה ושיטה אקסיומטית
אקסיומות P1–P3, אילוצים נגזרים D1–D11, גרירות (Q>7 ⇒ ABC<Q), פונקציה מציינת χ_D, נקודת שבירה לוגית.
**קבצים:** math_axioms.py, math_structure.py, constraints.py, chi_D.py, structure_log.py, recheck_table.py, verify_answers.py, filter_enum.py, expected_logs/math_axioms.txt, expected_logs/structure_log.txt

### 8. תורת המספרים וחשבון מודולרי
z mod 7 = ABC−1, ΔZ mod 7, מספר שלם אחד בבסיס 16,273,488 (בסיס מעורב), פירוק z = 7·rank + (c−1).
**קבצים:** answer4q.py, facts4q.py, why_329.py, verify_answers.py, codec/verify_codec.py

### 9. סטטיסטיקה תיאורית ומתאמים
ממוצע, חציון, Pearson, Spearman, Kendall τ-b, תרומת כל שורה למתאם, רגרסיה ליניארית.
**קבצים:** verify_structure.py, structure_tests.py, structure_log.py, facts4q.py, why_329.py, expected_logs/structure_log.txt

### 10. התפלגויות ושכיחויות ("תדרים" במובן של שכיחות)
טבלת שכיחות 37×6, התפלגות לכל מקום N_k(v), היסטוגרמת סכומים N(s)=N(228−s), שורות לכל שכבה c, ספירות ABC.
**קבצים:** verify_structure.py, math_structure.py, math_axioms.py, structure_tests.py, expected_logs/math_axioms.txt

### 11. ניתוח רגישות ויציבות
342 תת־קבוצות דטרמיניסטיות: 328 השמטות של שורה אחת (leave-one-out), 10 בלוקים ו־4 חצאים. יציבות סימן, אות מול רעש.
**קבצים:** structure_tests.py, structure_log.py, recheck_table.py, constraints.py, math_axioms.py, expected_logs/structure_log.txt

### 12. תורת האינפורמציה
ביטים לשורה, log2(6!), אנטרופיה שולית, אנטרופיית פערים, אורך תיאור (Kolmogorov), תכולת מידע.
**קבצים:** structure_tests.py, math_structure.py, constraints.py, structure_log.py, codec/verify_codec.py, expected_logs/structure_log.txt, expected_logs/codec_file_order.txt

### 13. קידוד ודחיסה
קודק ללא אובדן (985 בתים), קידוד ופענוח, השוואה ל־gzip, bz2 ו־xz.
**קבצים:** codec/verify_codec.py, expected_logs/codec_file_order.txt, uploads/combinations_QWERTYABC.csv, uploads/combinations_QWERTYABC_sorted.csv

### 14. ניתוח רצפים
הרצף z_i ו־Δz, אוטו־קורלציה, חיפוש מחזוריות, ריצות סימן, מבחן ניבוי קדימה, מונוטוניות לפי סדרים.
**קבצים:** answer4q.py, facts4q.py, why_329.py, filter_enum.py, expected_logs/filter_enum.txt

### 15. אימות תוכנה ושלמות נתונים
sha256, שני מימושים בלתי תלויים, זהות בין CSV ל־XLSX, בדיקות נוסחה ב־Excel, הרצה מתועדת ושחזור.
**קבצים:** verify_structure.py, structure_log.py, recheck_table.py, verify_answers.py, math_axioms.py, math_structure.py, filter_enum.py, run_all.sh, README.md, uploads/edc8af2e-C1.xlsx, uploads/966b16f7-table_____________.csv, כל 4 הקבצים ב־expected_logs/, PASS.md, FAIL.md

### 16. מתודולוגיה ואפיסטמולוגיה
הבחנה בין נגזר לנצפה ("observed, not derivable"), "A4 NOT structure", אות מול רעש, תנאי הכרחי שנבדק מול כמה סדרים, הפרדה בין PASS ל־FAIL, תוכן מול סדר.
**קבצים:** constraints.py, structure_log.py, structure_tests.py, filter_enum.py, why_329.py, README.md, expected_logs/structure_log.txt, PASS.md, FAIL.md, SYNTHESIS.md

---

## 2. מטריצה: קובץ × תחום

מקרא: 1 קומבינטוריקה · 2 גאומטריה · 3 אלגברה לינארית · 4 חבורות · 5 סדר · 6 קבוצות · 7 לוגיקה · 8 מספרים · 9 סטטיסטיקה · 10 שכיחויות · 11 רגישות · 12 אינפורמציה · 13 קידוד · 14 רצפים · 15 אימות · 16 מתודולוגיה

| ☑ | קובץ | תחומים | מס׳ |
|---|---|---|---|
| ☑ | README.md | 15, 16 | 2 |
| ☑ | verify_structure.py | 3, 5, 6, 9, 10, 15 | 6 |
| ☑ | structure_tests.py | 1, 4, 5, 6, 9, 10, 11, 12, 16 | 9 |
| ☑ | structure_log.py | 5, 7, 9, 11, 12, 15, 16 | 7 |
| ☑ | recheck_table.py | 5, 7, 11, 15 | 4 |
| ☑ | math_structure.py | 1, 4, 5, 6, 7, 10, 12, 15 | 8 |
| ☑ | math_axioms.py | 1, 2, 3, 4, 5, 6, 7, 10, 11, 15 | 10 |
| ☑ | why_329.py | 1, 8, 9, 14, 16 | 5 |
| ☑ | verify_answers.py | 1, 7, 8, 15 | 4 |
| ☑ | filter_enum.py | 1, 7, 14, 15, 16 | 5 |
| ☑ | constraints.py | 1, 5, 7, 11, 12, 16 | 6 |
| ☑ | chi_D.py | 1, 7 | 2 |
| ☑ | answer4q.py | 1, 6, 8, 14 | 4 |
| ☑ | facts4q.py | 1, 8, 9, 14 | 4 |
| ☑ | codec/verify_codec.py | 1, 8, 12, 13 | 4 |
| ☑ | expected_logs/math_axioms.txt | 1, 2, 3, 4, 5, 7, 10, 15 | 8 |
| ☑ | expected_logs/filter_enum.txt | 1, 14, 15 | 3 |
| ☑ | expected_logs/structure_log.txt | 5, 7, 9, 11, 12, 15, 16 | 7 |
| ☑ | expected_logs/codec_file_order.txt | 1, 12, 13, 15 | 4 |
| ☑ | uploads/d20451ca-table7_sorted.csv | 5 | 1 |
| ☑ | uploads/966b16f7-table_____________.csv | 15 | 1 |
| ☑ | uploads/edc8af2e-C1.xlsx | 15 | 1 |
| ☑ | uploads/61d7427c-order_statistics_7.xlsx | 5 | 1 |
| ☑ | uploads/combinations_QWERTYABC.csv | 13 | 1 |
| ☑ | uploads/combinations_QWERTYABC_sorted.csv | 13 | 1 |
| ☑ | run_all.sh | 15 | 1 |
| ☑ | PASS.md | 15, 16 | 2 |
| ☑ | FAIL.md | 15, 16 | 2 |
| ☑ | SYNTHESIS.md | 16 | 1 |

29 קבצים במטריצה (26 שהתקבלו ו־3 שנוצרו). היומן עצמו לא נכלל.

---

## 3. תחומים שלא מכוסים

| תחום | מצב בקבצים |
|---|---|
| פיזיקה | ☐ לא מופיעה. יש רק מונחים בהשאלה: "conservation" (AX4), "degrees of freedom" (AX2), "symmetry breaking" (L3). אין מודל פיזיקלי |
| תדרים במובן ספקטרלי (פורייה, תדירות בזמן) | ☐ לא מופיעים. "תדר" מופיע רק במובן של שכיחות (תחום 10), ויש חיפוש מחזוריות פשוט ב־answer4q.py (תחום 14) |
| הסתברות ומודלים סטוכסטיים | ☐ לא מופיעים. הקבצים מצהירים "no random numbers, no simulation, no model" |
