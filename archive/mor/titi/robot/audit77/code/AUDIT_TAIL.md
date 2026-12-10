## 6. הערות על המפרט

**N1: החורים של x₆ ב-S11 חסרים ב-titi2.**
- הערכים x₆ = 12 ו-x₆ = 14 לא מופיעים באף רשומה של S11 (הטווח 11–37).
- לפי ההגדרה של M2, הם חורים (`Hol_{x₆} = {12, 14}`).
- titi2 מונה חורים רק ל-x₂ ול-x₅.
- ‏`t1b_B.py` ו-`space_check.py` מוציאים את שני הערכים, ולכן כאן הם עוברים את בדיקת Ω.
- ‏|Ω_S11| = 16,211,398 עם החורים האלה, ו-16,222,857 בלעדיהם.

**N2: ‏ZT3 (אין רשומה ביום טוב) מתקיים בנתונים, 0/3,404.** בבדיקה Z3 נכשל קובץ שקלט הזמן שלו (φ_n, ‏h_{n+1}) הוא הטלה שמשמיטה את hd_{n+1}. לכן הקלט אינו מבחין בין הזזה שנגרמה מיום טוב לבין הזזה אחרת.

## 7. הרצה מחדש

```bash
python3 code/extents.py records.csv 06_records_full.csv
cd code && python3 audit.py ../paths77.txt
```

**קובצי הקלט:**
- ‏`records.csv`: ‏titi2, ‏`angel33/claude/out/records.csv`.
- ‏`06_records_full.csv`: ‏Mor99/Titi, ‏`…/claude__serene-meitner-ufbwlj/files/unified_units/`.
- ‏`paths77.txt`: רשימת הקבצים, בתיקייה הזו.

**גרסאות מכונה:** [audit_matrix.tsv](audit_matrix.tsv), ‏[audit_findings.tsv](audit_findings.tsv).
