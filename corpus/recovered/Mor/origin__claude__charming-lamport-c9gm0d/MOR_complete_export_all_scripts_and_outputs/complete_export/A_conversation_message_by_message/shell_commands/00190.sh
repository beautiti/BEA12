# Block until reruns complete
# timestamp: 2026-11-14T07:35:36.013Z
until [ -f /home/user/Mor/investigation6/results/seq_done.txt ] && grep -q real /home/user/Mor/investigation6/results/S11_stage3_time.txt 2>/dev/null; do sleep 30; done; echo done
