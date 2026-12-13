#!/bin/bash
# Investigation 3, first stage (U1 metrics, U2 time order). Run from the repository root.
# Optional 1st argument: path to investigation 2's seq.json for the cross-check.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; I="$ROOT/investigation3"; R="$I/results"; mkdir -p "$R"
XLSX="$ROOT/analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx"
python3 -I "$I/i3_data.py" "$XLSX" "$R" $1 > "$R/data_output.txt"
python3 -I "$I/i3_metrics.py" "$R" > "$R/metrics_output.txt"
python3 -I "$I/i3_order.py" "$R" 2000 > "$R/order_output.txt"
python3 -I "$I/i3_selftest.py" "$R" 500 > "$R/selftest_output.txt"
python3 -I "$I/i3_order2.py" "$R" 10000 order2.json > "$R/order2_output.txt"
python3 -I "$I/i3_selftest2.py" "$R" 2000 > "$R/selftest2_output.txt"
python3 -I "$I/i3_space.py" "$R" 2000 space.json > "$R/space_output.txt"
python3 -I "$I/i3_selftest3.py" "$R" 1400 4 > "$R/selftest3_output.txt"
python3 -I "$I/i3_render.py" "$R" "$R/report_marked.md" --mark
python3 -I "$I/i3_check.py" "$R" "$R/report_marked.md" | tee "$R/check_output.txt"
python3 -I "$I/i3_render.py" "$R" "$I/REPORT_investigation3_U1_U2.md"
