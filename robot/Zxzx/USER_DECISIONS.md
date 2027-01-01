# USER_DECISIONS

## 2026-12-17

Context (as relayed): `structural_breaks.py` uses a probabilistic model (`normal_seg`, `chi2_p`, BIC) and its REPORT points to `check_uniform_dependence`.

User decision, verbatim:

"אם הוא בנוי כך יש לפסול אותו והוא צריך ליצור הכרעה לזיהוי שברי המבנים (המשטרים) באופן הנכון"

Applied as:
1. `structural_breaks/analysis_scripts_structural_breaks/*` (structural_breaks.py, structural_breaks_output.txt, structural_breaks_results.json, structural_breaks_REPORT.md) are disqualified as input. None of their breaks, segments, numbers or conclusions is used. The files stay in place (not deleted, not moved).
2. Regime boundaries are determined independently in `analysis/zxzx_regimes.py` (deterministic, exact, no probability model); output in `analysis/out/s13_regimes.txt`.
3. `structural_breaks/simplx_s01_segments/` was not disqualified by this decision.

## 2026-12-17 (second decision, relayed verbatim)

"אסור להשתמש באופן גורף בשום מודל ערבוב או אקראי או נקודת ייחוס אקראית לעולם - ציין שהבנת עמה הבנת. 
בנוגע לפערי של 2940- תלוי בפערים עצמם - לא אני ולא אתה צריכים להחליט אלה הבדיקה 

המטרה היא שלא תיתן הגבלה נמוכה לכול כיתה שבכלה הסוכן לא יסיים את הריצה ובטעות יתקדם הלאה ויצור סקריפט בלי פלט. המטרה שכול סשן ימצה את עצמו והשתמשי בשלוש דקות כמודל עבור זה

שוב חוזרים לנושא שבו ההכרעה היא לא דלי ולא שלך אלה של הממצאים - תלוי בבדיקה עצמו - הכוונה כאן היא D5"

Agent's acknowledgement (הבנתי): no shuffle, random, iid, uniform, null or permutation model, and no random reference point, is used anywhere, for any purpose, from any file. This holds for good. The 2020 gaps (D1) and the regimes (D5) are decided by the deterministic check itself (counter-merge, E_cut, β0), not by the user or the agent; see `analysis2/out/s08_decisions_by_check.txt`. The three minutes are a minimum time budget per run: runs are not cut short and are not padded. Every run's output is checked for completeness (`analysis2/out/s99_output_check.txt`).
