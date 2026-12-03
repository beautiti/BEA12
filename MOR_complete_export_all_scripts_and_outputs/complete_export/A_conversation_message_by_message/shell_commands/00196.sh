# Wait for FULL stage 2 and validation chain
# timestamp: 2026-11-14T07:46:24.268Z
until [ -f /home/user/Mor/investigation6/results/chain_done.txt ] && grep -q "S2_rules_tried_total\|Traceback" /home/user/Mor/investigation6/results/FULL_stage2_output.txt; do sleep 60; done; cd /home/user/Mor/investigation6; tail -2 results/FULL_stage2_output.txt; cat results/FULL_stage2_time.txt; grep -v "'job'" results/S11_validation_output_part3.txt results/S11_validation_output_part4.txt | grep -E "^results.*P_" | head
