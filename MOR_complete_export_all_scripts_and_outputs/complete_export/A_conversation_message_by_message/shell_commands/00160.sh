# Wait for S11 stage 3 to finish
# timestamp: 2026-11-14T07:09:20.832Z
until grep -q real /home/user/Mor/investigation6/results/S11_stage3_time.txt 2>/dev/null; do sleep 20; done; cat /home/user/Mor/investigation6/results/S11_stage3_time.txt
