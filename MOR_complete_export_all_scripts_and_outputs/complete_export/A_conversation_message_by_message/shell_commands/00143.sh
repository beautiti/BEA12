# Check stage 2 progress
# timestamp: 2026-11-14T07:00:57.001Z
wc -l < results/S11_stage2_output.txt; cat results/S11_stage2_time.txt; ps aux | grep -c "t_stage2"
