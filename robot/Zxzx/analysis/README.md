# analysis/

- `zxzx_run.py`: steps 0–12 (first and main run of the session, 180.5 s wall, of which 16.7 s compute). Outputs in `out/s00_*` … `out/s12_*` and `out/rows_raw_annotated.csv`.
- `zxzx_regimes.py`: own determination of regime boundaries (user decision 2026-12-17) plus errata of the first run (`out/s13_regimes.txt`, `out/s14_errata.txt`, `out/s13_run_log.txt`).
- Every output line is tagged `[Ω]` or `[O]` and ends with `sha256=` of the tagged line. Every row of `rows_raw_annotated.csv` carries the sha256 of its fields.
- Read `out/s14_errata.txt` together with the first-run files. Those files were not changed.
- Not used: `../structural_breaks/analysis_scripts_structural_breaks/*` (disqualified; see ../USER_DECISIONS.md).
