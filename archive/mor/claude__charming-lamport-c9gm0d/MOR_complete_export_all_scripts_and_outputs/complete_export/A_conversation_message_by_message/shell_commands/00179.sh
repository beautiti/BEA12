# Wait for FULL stage 3
# timestamp: 2026-11-14T07:32:30.408Z
until grep -q real /home/user/Mor/investigation6/results/FULL_stage3_time.txt 2>/dev/null; do sleep 30; done; cat /home/user/Mor/investigation6/results/FULL_stage3_time.txt; tail -5 /home/user/Mor/investigation6/results/FULL_stage3_output.txt | cut -c1-200
