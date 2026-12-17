# USER_DECISIONS

## 2026-12-17

Context (as relayed): `structural_breaks.py` uses a probabilistic model (`normal_seg`, `chi2_p`, BIC) and its REPORT points to `check_uniform_dependence`.

User decision, verbatim:

"אם הוא בנוי כך יש לפסול אותו והוא צריך ליצור הכרעה לזיהוי שברי המבנים (המשטרים) באופן הנכון"

Applied as:
1. `structural_breaks/analysis_scripts_structural_breaks/*` (structural_breaks.py, structural_breaks_output.txt, structural_breaks_results.json, structural_breaks_REPORT.md) are disqualified as input. None of their breaks, segments, numbers or conclusions is used. The files stay in place (not deleted, not moved).
2. Regime boundaries are determined independently in `analysis/zxzx_regimes.py` (deterministic, exact, no probability model); output in `analysis/out/s13_regimes.txt`.
3. `structural_breaks/simplx_s01_segments/` was not disqualified by this decision.
