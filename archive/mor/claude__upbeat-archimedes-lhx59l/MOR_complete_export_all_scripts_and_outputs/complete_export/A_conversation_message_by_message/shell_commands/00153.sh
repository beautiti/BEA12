# Launch FULL stage 2, check S11 stages 3 and 4-5
# timestamp: 2026-11-14T07:05:26.070Z
(time python3 -I t_stage2.py FULL results/FULL_stage01.json results/FULL_stage2.json > results/FULL_stage2_output.txt 2>&1) 2> results/FULL_stage2_time.txt & sleep 60; cat results/S11_stage45_output.txt | cut -c1-200; tail -3 results/S11_stage3_output.txt | cut -c1-200
