# Wait for S11 stage 3
# timestamp: 2026-11-14T07:19:40.265Z
until grep -q real /home/user/Mor/investigation6/results/S11_stage3_time.txt 2>/dev/null; do sleep 20; done; cat /home/user/Mor/investigation6/results/S11_stage3_time.txt; grep -v "^ " /home/user/Mor/investigation6/results/S11_stage3_output.txt | cut -c1-200
