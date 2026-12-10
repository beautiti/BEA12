# איך משחזרים את כל האימותים

1. **שכפול מלא** (לא `--single-branch`), כי הסקריפטים קוראים קבצים מהענף הראשי ומענף `simplex-merge-identity` דרך git:
   ```
   git clone https://github.com/beautiti/Mor && cd Mor && git checkout claude/determined-hamilton-qg6l05
   ```
2. **דרישות:** ‏Python 3, ‏numpy, ‏pandas, ‏scipy ו-gudhi (לטופולוגיה). כל החישובים מדויקים: שלמים או שברים.
3. **הרצה, והשוואה לפלט השמור.** כל פקודה כותבת את קובץ ה-JSON שלה מחדש. אם `git diff` ריק, הפלט שוחזר בית אחר בית.
   ```
   python3 research_mapping/verification/facts_36D7_intrinsic.py        # 36Δ₇ בקואורדינטות שלו בלבד (כ-40 שניות)
   python3 research_mapping/verification/verify_hull_convS.py           # אימות עצמאי של conv(S) (כמה דקות)
   bash    research_mapping/verification/rerun_hull_convS.sh            # הרצה חוזרת של הקוד המקורי ו-diff מול הפלט השמור (כ-3 דקות)
   python3 research_mapping/verification/verify_merge_claims_S11.py
   python3 research_mapping/verification/reproduce_adhoc_checks.py
   git diff --stat research_mapping/verification/
   ```
