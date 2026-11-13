# Examiner recomputation

## Status
Coverage is tracked item by item in `examiner_recomputation/CHECKLIST.md`: 112 requirements derived from the blind-audit package
(`TEST_SPEC.md` T01–T19 and every claim in `SUBMITTED_FINDINGS.txt`). The pipeline fails if any checklist item is not mapped to
evidence shown in the report (`check_coverage.py`), if any number in the report has no source (`check_report.py`), or if two
computations disagree (consistency constraints, and `merge` in `make_all.sh`). Read the checklist for the exact status of every item;
this README makes no coverage claim of its own.

## Running
From the repository root (or from anywhere):

    bash examiner_recomputation/scripts/make_all.sh

Requirements: Python 3 with numpy and openpyxl. Run time is about one minute. All paths are relative to the repository root.

## Inputs (read only)
| Path | Role |
|---|---|
| `analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx` | Raw data (the only source for S11 claims) |
| `analysis_scripts/blind_audit/agent_workspace/data/segments.csv` | Segmentation. Used only for the conditional table in section 17 |
| `analysis_scripts/blind_audit/agent_workspace/outputs/T01.txt` … `T19.txt` | Blind agent outputs, used for the cross-check |
| `analysis_scripts/blind_audit/submitted_findings/SUBMITTED_FINDINGS.txt` | Findings under review. Every quote in the report is checked against it verbatim |
| `examiner_recomputation/inputs/structural_breaks_REPORT.md` | Structural-breaks report. Quotes used in section 17 |

## Scripts (`examiner_recomputation/scripts/`)
| Script | Role |
|---|---|
| `xcommon.py` | Shared exact-arithmetic helpers, loader, and model-free S11 definition |
| `stage0_core.py` | Stage 0 (date format, S11 definition) and the core layer Δ (count, simplex, volume, bounds) |
| `c1_space.py` | Sections 01–06: space, filters, counts over D, gap operator, coordinate-value counts, bounds |
| `c2_sample.py` | Sections 07, 08, 10, 13: transfer, marginals, transitions (50-digit spectral), matrices (certified singular values) |
| `c3_structure.py` | Sections 09, 11, 14, 15, 16: bijection, symmetry and Aut, lattice and Möbius, rigidity, perturbation |
| `c4_info.py` | Section 12: code lengths |
| `c5_derived.py` | Closed-form quantities used in the proofs |
| `c6_completion.py` | Second-round items: cell types, id jumps, row-by-row date proof, whole-file encode/decode, per-row G/S, Möbius disagreement list, multiplication table, per-segment minima, parity by 1-based index, coordinate means over Δ, float determinant cross-check |
| `c7_claims.py` | Claim-by-claim verdicts for every numeric and verbal claim in `SUBMITTED_FINDINGS.txt` (numeric verdicts computed) |
| `check_coverage.py` | Coverage checker: every checklist item must map to evidence shown in the report |
| `crosscheck.py` | Merges results into `sources.json` and cross-checks against T01–T19 |
| `render.py` | Generates the report from `sources.json` only |
| `check_report.py` | Automatic checker: values, verbatim quotes, no hand-typed numbers, consistency constraints |
| `make_all.sh` | Runs the whole pipeline in order |

## Outputs
| Path | Content |
|---|---|
| `examiner_recomputation/REPORT_corrected_research.md` | The corrected research report |
| `examiner_recomputation/results/sources.json` | Every value cited in the report, with its kind and method |
| `examiner_recomputation/results/crosscheck.json` | Cross-check result (132 checks) |
| `examiner_recomputation/results/report_marked.md` | Report with provenance markers, as read by the checker |
| `examiner_recomputation/results/S11_G_S_per_row.csv` | G and S for every S11 row (checklist F3.4) |
| `examiner_recomputation/results/stage0_core.json`, `c1.json` … `c5.json`, `*_output.txt` | Raw outputs of each step |
