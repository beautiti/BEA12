# Inspect subset outputs and process state
# timestamp: 2026-11-14T09:29:28.369Z
cd /home/user/Mor/investigation7 && ls outputs/S11_subset150/ | sed 's/__.*//' | sort | uniq -c; grep -c "light" outputs_subset150_log.txt; ps aux --sort=-%cpu | grep "run.py" | grep -v grep | awk '{print $3,$4,$10}' | head -5
