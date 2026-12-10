# 
# timestamp: 2026-11-13T19:12:43.755Z
cd /home/user/Mor/investigation3/results && until grep -qE "^real|Traceback|Error" run2_log.txt 2>/dev/null; do sleep 5; done; cat run2_log.txt; tail -6 order2_output.txt; cat selftest2_output.txt
