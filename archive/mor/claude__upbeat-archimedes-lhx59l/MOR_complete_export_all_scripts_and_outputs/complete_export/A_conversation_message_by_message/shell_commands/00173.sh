# Test aggregation on current results
# timestamp: 2026-11-14T07:31:33.282Z
mkdir -p /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/rt && python3 -I t_aggregate.py results /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/rt/agg.json 2>&1 | grep -E "R_total|selection|tests_with|undecided|V_jobs|C9|Traceback|Error" | cut -c1-300
