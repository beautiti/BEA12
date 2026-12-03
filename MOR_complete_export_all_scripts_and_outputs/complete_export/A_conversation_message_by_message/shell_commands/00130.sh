# Run stage 2 on S11 in background
# timestamp: 2026-11-14T06:55:27.693Z
(time python3 -I t_stage2.py S11 results/S11_stage01.json results/S11_stage2.json > results/S11_stage2_output.txt 2>&1) 2> results/S11_stage2_time.txt & echo ok
