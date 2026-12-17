# analysis2/ (round 2: INSTRUCTIONS_2_VERBATIM.md + user decisions 2026-12-17)

Input: `../data_raw/jspreadsheet.xlsx` only. The derived CSV is not opened. No segment label is used. No random, shuffle, iid, uniform, null or permutation model and no random reference point.

| Script | Runtime | Outputs |
|---|---|---|
| `zxzx2_run.py` | 1133.6 s (computation only) | `out/s00_inputs`, `s01_irreducibility`, `s02_calendar_sunday`, `s03_reset_mod7`, `s04_partition`, `s05_slack`, `s06_structure`, `s07_markov`, `s99_run_log` |
| `zxzx2_checks.py` | ~1 s | `out/s08_decisions_by_check.txt` (D1, D5 decided by the check), `out/s08_forced_boundaries_RAW.tsv`, `out/s99_output_check.txt` (completeness of every output file of every run) |

The padding branch was removed from `zxzx2_run.py` after its run. The branch had not triggered, because computation took more than 180 s. The output is therefore what the current code produces.
`ERRATA_analysis1.md` lists what in `../analysis/` is superseded.
