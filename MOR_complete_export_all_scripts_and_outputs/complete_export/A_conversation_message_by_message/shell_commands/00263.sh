# Check run state after waiter timeout
# timestamp: 2026-11-14T10:32:38.638Z
tail -4 /home/user/Mor/investigation7/outputs_subset150_log.txt; date +%H:%M; ps aux | grep "run.py" | grep -v grep | wc -l
