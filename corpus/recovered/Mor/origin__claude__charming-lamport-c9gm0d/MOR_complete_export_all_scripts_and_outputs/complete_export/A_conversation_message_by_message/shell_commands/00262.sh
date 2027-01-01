# Check run state
# timestamp: 2026-11-14T10:25:27.864Z
tail -6 /home/user/Mor/investigation7/outputs_subset150_log.txt; date +%H:%M; ps aux | grep "run.py" | grep -v grep | awk '{print $3,$10}'
