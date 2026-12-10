# Wait for FULL stage 2
# timestamp: 2026-11-14T07:32:32.106Z
until grep -q "S2_rules_tried_total\|Traceback" /home/user/Mor/investigation6/results/FULL_stage2_output.txt 2>/dev/null; do sleep 30; done; tail -3 /home/user/Mor/investigation6/results/FULL_stage2_output.txt | cut -c1-200; cat /home/user/Mor/investigation6/results/FULL_stage2_time.txt
