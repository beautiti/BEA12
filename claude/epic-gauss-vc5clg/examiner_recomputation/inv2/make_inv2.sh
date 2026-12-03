#!/bin/bash
# Investigation 2 pipeline. Run from anywhere: bash examiner_recomputation/inv2/make_inv2.sh
# Inputs: analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx ; examiner_recomputation/results/sources.json (investigation 1)
# Outputs: examiner_recomputation/inv2/results/* ; examiner_recomputation/REPORT_investigation2.md
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; I="$ROOT/examiner_recomputation/inv2"; R="$I/results"; mkdir -p "$R"
python3 -I -W ignore "$I/i2_data.py" "$ROOT/analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx" "$ROOT/examiner_recomputation/results/sources.json" "$R" > "$R/m0_output.txt"
python3 -I "$I/i2_selftest.py" "$R/selftest.json" "$R/S_train.json" > "$R/selftest_output.txt"
python3 -I "$I/i2_modules.py" "$R/seq.json" "$ROOT/examiner_recomputation/results/sources.json" "$R/modules.json" > "$R/modules_output.txt"
python3 -I "$I/render2.py" "$R" "$R/report2_marked.md" --mark
python3 -I "$I/check2.py" "$R/sources2.json" "$R/report2_marked.md" "$ROOT/examiner_recomputation/CHECKLIST.md"
python3 -I "$I/render2.py" "$R" "$ROOT/examiner_recomputation/REPORT_investigation2.md"
