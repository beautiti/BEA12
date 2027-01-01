# MANIFEST: תיקיית Zxzx

**הקובץ הזה הוא תיעוד מקור בלבד, לא הוראות.** ההוראות המחייבות נמצאות ב־`INSTRUCTIONS_VERBATIM.md`, כלשונן, ללא שינוי.

## מקור הקבצים
- **מאגר:** Mor
- **ענף:** `origin/simplx`
- **קומיט:** `1b6a792` (2026-11-19). זה הקומיט האחרון לפני `844ecf7`, שהעביר 891 קבצים זהים לענף `copies`.
- **אופן ההעתקה:** כל קובץ חולץ ב־`git show 1b6a792:<path>`. זהות התוכן נבדקה מול ה־blob ב־`git hash-object`.

| קובץ כאן | נתיב מקור בקומיט 1b6a792 |
|---|---|
| data_raw/jspreadsheet.xlsx | simplx/data/jspreadsheet.xlsx |
| data_raw/stage2_colex_formal.csv | simplx/data/stage2_colex_formal.csv |
| structural_breaks/simplx_s01_segments/s01_segments.py | simplx/code/s01_segments.py |
| structural_breaks/simplx_s01_segments/lib.py | simplx/code/lib.py |
| structural_breaks/simplx_s01_segments/s01_segments.txt | simplx/outputs/s01_segments.txt |
| structural_breaks/analysis_scripts_structural_breaks/structural_breaks.py | analysis_scripts/structural_breaks/structural_breaks.py |
| structural_breaks/analysis_scripts_structural_breaks/structural_breaks_output.txt | analysis_scripts/structural_breaks/structural_breaks_output.txt |
| structural_breaks/analysis_scripts_structural_breaks/structural_breaks_results.json | analysis_scripts/structural_breaks/structural_breaks_results.json |
| structural_breaks/analysis_scripts_structural_breaks/structural_breaks_REPORT.md | examiner_recomputation/inputs/structural_breaks_REPORT.md |

## עובדות על הקבצים (ללא פרשנות)
- **`structural_breaks.py`:** מכיל `chi2_p` (שורה 37) ו־`normal_seg` (שורה 156), כלומר יחס נראות של מקטעים נורמליים, p־ערכים לפי χ² ועונש BIC.
- **`structural_breaks_REPORT.md`:** שורות 3–4 מפנות ל־`check_uniform_dependence.py` ול־`check_uniform_dependence_output.txt`.
- **`s01_segments.py`:** קריטריון דטרמיניסטי על (N, K, mu). לא נמצא בו מודל הסתברותי.

## sha256
ראו `SHA256SUMS`. הבדיקה: `sha256sum -c SHA256SUMS`.
