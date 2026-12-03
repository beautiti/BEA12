#!/bin/bash
# Investigation 6 - work protocol v2. Runs every stage in order, then validation, aggregation, report and package.
# Run from anywhere; outputs go to investigation6/results/.
set -e
I="$(cd "$(dirname "$0")" && pwd)"; R="$I/results"; mkdir -p "$R"
for DS in S11 FULL; do
  python3 -I "$I/t_stage01.py" $DS "$R/${DS}_stage01.json"            > "$R/${DS}_stage01_output.txt"
  python3 -I "$I/t_stage2.py"  $DS "$R/${DS}_stage01.json" "$R/${DS}_stage2.json"  > "$R/${DS}_stage2_output.txt"
  python3 -I "$I/t_stage3.py"  $DS "$R/${DS}_stage01.json" "$R/${DS}_stage3.json" "$R/${DS}_recurrence_plot.png" > "$R/${DS}_stage3_output.txt"
  python3 -I "$I/t_stage45.py" $DS "$R/${DS}_stage45.json"            > "$R/${DS}_stage45_output.txt"
  python3 -I "$I/t_stage67.py" $DS "$R/${DS}_stage01.json" "$R/${DS}_stage67.json" > "$R/${DS}_stage67_output.txt"
done
python3 -I "$I/t_validate.py" "$R"                                   > "$R/S11_validation_output.txt"
python3 -I "$I/t_aggregate.py" "$R" "$R/aggregate.json"               > "$R/aggregate_output.txt"
python3 -I "$I/t_render.py" "$R" "$R/report_marked.md" --mark
python3 -I "$I/t_check.py" "$R" "$R/report_marked.md" | tee "$R/check_output.txt"
python3 -I "$I/t_render.py" "$R" "$I/REPORT_investigation6_time.md"
