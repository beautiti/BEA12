# Run cost estimation
# timestamp: 2026-11-14T08:47:21.667Z
timeout 900 python3 -I t_cost.py cost_estimate.json 2>&1 | tail -45
