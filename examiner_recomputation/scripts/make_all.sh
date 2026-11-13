#!/bin/bash
# Full recomputation pipeline. Run from anywhere: bash examiner_recomputation/scripts/make_all.sh
# All paths are relative to the repository root.
#
# Inputs (read only):
#   analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx      raw data
#   analysis_scripts/blind_audit/agent_workspace/data/segments.csv           segmentation (used only for the conditional table, section 17)
#   analysis_scripts/blind_audit/agent_workspace/outputs/T01..T19.txt        blind agent outputs (cross-check)
#   analysis_scripts/blind_audit/submitted_findings/SUBMITTED_FINDINGS.txt   findings under review (verbatim quotes)
#   examiner_recomputation/inputs/structural_breaks_REPORT.md                structural-breaks report (verbatim quotes, section 17)
#
# Outputs (written):
#   examiner_recomputation/results/   stage0_core.json, c1..c5.json, sources.json, crosscheck.json, report_marked.md, *_output.txt
#   examiner_recomputation/REPORT_corrected_research.md
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
S="$ROOT/examiner_recomputation/scripts"
R="$ROOT/examiner_recomputation/results"
A="$ROOT/analysis_scripts/blind_audit"
X="$A/agent_workspace/data"
mkdir -p "$R"
python3 -I -W ignore "$S/stage0_core.py" "$X/jspreadsheet.xlsx" "$R/stage0_core.json" > "$R/stage0_core_output.txt"
python3 -I -W ignore "$S/c1_space.py" "$X/jspreadsheet.xlsx" "$X/segments.csv" "$R/c1.json" > "$R/c1_output.txt"
python3 -I -W ignore "$S/c2_sample.py" "$X/jspreadsheet.xlsx" "$R/c2.json" > "$R/c2_output.txt"
python3 -I -W ignore "$S/c3_structure.py" "$X/jspreadsheet.xlsx" "$R/c3.json" > "$R/c3_output.txt"
python3 -I "$S/c4_info.py" "$R/c4.json" > "$R/c4_output.txt"
python3 -I "$S/crosscheck.py" "$R" "$A/agent_workspace/outputs" "$R/stage0_core.json"
python3 -I "$S/c5_derived.py" "$R" > "$R/c5_output.txt"
merge() {  # merge a results json into sources.json; any conflicting value aborts
R="$R" F="$1" python3 -I - <<'PY'
import json, os
R = os.environ["R"]; F = os.environ["F"]
s = json.load(open(f"{R}/sources.json"))
for k, v in json.load(open(F)).items():
    if k in s and s[k]["value"] != v["value"]: raise SystemExit(f"CONTRADICTION on {k}")
    s[k] = v
json.dump(s, open(f"{R}/sources.json", "w"), ensure_ascii=False, indent=1); print("sources keys:", len(s))
PY
}
merge "$R/c5.json"
R="$R" python3 -I - <<'PY'
import json, os
R = os.environ["R"]; x = json.load(open(f"{R}/crosscheck.json"))
json.dump({"crosscheck_n": dict(value=x["n"], kind="PROOF", how="crosscheck.py"),
           "crosscheck_mismatches": dict(value=len(x["mismatches"]), kind="PROOF", how="crosscheck.py")}, open(f"{R}/cx.json", "w"))
PY
merge "$R/cx.json"
python3 -I -W ignore "$S/c6_completion.py" "$X/jspreadsheet.xlsx" "$X/segments.csv" "$R" > "$R/c6_output.txt"
merge "$R/c6.json"
python3 -I "$S/c7_claims.py" "$R/sources.json" "$A/submitted_findings/SUBMITTED_FINDINGS.txt" "$R/c7.json" > "$R/c7_output.txt"
merge "$R/c7.json"
python3 -I "$S/render.py" "$R/sources.json" "$R/report_marked.md" --mark
python3 -I "$S/check_report.py" "$R/sources.json" "$R/report_marked.md" "$A/submitted_findings/SUBMITTED_FINDINGS.txt" "$ROOT/examiner_recomputation/inputs/structural_breaks_REPORT.md"
python3 -I "$S/check_coverage.py" "$ROOT/examiner_recomputation/CHECKLIST.md" "$R/report_marked.md" "$R/sources.json"
python3 -I "$S/render.py" "$R/sources.json" "$ROOT/examiner_recomputation/REPORT_corrected_research.md"
