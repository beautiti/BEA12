# Wait for the structures run to finish
# timestamp: 2026-11-13T22:51:33.562Z
until grep -q "^M_log2\|Traceback" /home/user/Mor/investigation3/results/structures_output.txt 2>/dev/null; do sleep 5; done; tail -3 /home/user/Mor/investigation3/results/structures_output.txt
