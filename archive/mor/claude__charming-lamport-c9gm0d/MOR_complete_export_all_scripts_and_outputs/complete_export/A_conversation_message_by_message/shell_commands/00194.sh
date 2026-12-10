# Relaunch FULL stage 2
# timestamp: 2026-11-14T07:46:05.967Z
(time python3 -I t_stage2.py FULL results/FULL_stage01.json results/FULL_stage2.json > results/FULL_stage2_output.txt 2>&1) 2> results/FULL_stage2_time.txt &
sleep 2; pgrep -af "t_validate" | head -2; grep real results/S11_stage3_time.txt
