# Block until S11 stage 3 completes
# timestamp: 2026-11-14T07:19:47.653Z
until grep -q real /home/user/Mor/investigation6/results/S11_stage3_time.txt 2>/dev/null; do sleep 20; done; echo done
