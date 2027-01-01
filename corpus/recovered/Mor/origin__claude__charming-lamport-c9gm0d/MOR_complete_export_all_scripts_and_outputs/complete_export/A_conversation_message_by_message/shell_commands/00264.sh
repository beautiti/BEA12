# Wait for subset run to finish (re-armed)
# timestamp: 2026-11-14T10:32:45.234Z
until grep -qE "runner finished|Traceback|Error" /home/user/Mor/investigation7/outputs_subset150_log.txt; do sleep 30; done; tail -15 /home/user/Mor/investigation7/outputs_subset150_log.txt
