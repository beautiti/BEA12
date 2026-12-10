# 
# timestamp: 2026-11-13T19:12:23.324Z
cd /home/user/Mor/investigation3/results/selftest2 && for d in */; do echo "$d: $(tail -1 $d/order2_output.txt | cut -c1-100)"; done; uptime
