# Check current run state
# timestamp: 2026-11-14T10:06:09.374Z
tail -3 /home/user/Mor/investigation7/outputs_subset150_log.txt; date +%H:%M; ps aux | grep "run.py" | grep -v grep | wc -l
