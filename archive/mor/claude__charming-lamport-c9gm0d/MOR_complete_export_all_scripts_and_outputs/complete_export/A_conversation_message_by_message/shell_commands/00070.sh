# 
# timestamp: 2026-11-13T19:46:39.663Z
cd /home/user/Mor/investigation3/results && until grep -qE "^real|Traceback|Error" run3_log.txt 2>/dev/null; do sleep 20; done; cat run3_log.txt; cat selftest3_output.txt | cut -c1-260; grep -E "W3_rows|W3_fam|W3_stat" space_output.txt | cut -c1-600
