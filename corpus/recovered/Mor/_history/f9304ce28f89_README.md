# Examiner recomputation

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
| `examiner_recomputation/results/stage0_core.json`, `c1.json` … `c5.json`, `*_output.txt` | Raw outputs of each step |
