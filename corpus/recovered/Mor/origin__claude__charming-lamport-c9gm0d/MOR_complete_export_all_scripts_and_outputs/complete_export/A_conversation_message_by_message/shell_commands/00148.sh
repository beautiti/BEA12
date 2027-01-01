# Wait for stage 2 S11 to finish
# timestamp: 2026-11-14T07:03:20.270Z
until grep -q "S2_rules_tried_total\|Traceback" results/S11_stage2_output.txt; do sleep 10; done; tail -2 results/S11_stage2_output.txt; cat results/S11_stage2_time.txt
