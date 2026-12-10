# Wait for subset run to finish
# timestamp: 2026-11-14T09:32:32.818Z
until grep -qE "runner finished|Traceback|Error" /home/user/Mor/investigation7/outputs_subset150_log.txt; do sleep 20; done; tail -15 /home/user/Mor/investigation7/outputs_subset150_log.txt
