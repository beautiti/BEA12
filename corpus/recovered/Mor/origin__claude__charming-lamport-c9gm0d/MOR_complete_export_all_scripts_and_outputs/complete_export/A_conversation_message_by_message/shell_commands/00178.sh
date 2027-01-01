# Launch FULL stage 3
# timestamp: 2026-11-14T07:32:24.964Z
(time python3 -I t_stage3.py FULL results/FULL_stage01.json results/FULL_stage3.json /dev/null > results/FULL_stage3_output.txt 2>&1) 2> results/FULL_stage3_time.txt & echo ok
