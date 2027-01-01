# Run stages 6-7 on S11
# timestamp: 2026-11-14T06:59:46.326Z
time python3 -I t_stage67.py S11 results/S11_stage01.json results/S11_stage67.json > results/S11_stage67_output.txt 2>&1; tail -25 results/S11_stage67_output.txt | cut -c1-300
