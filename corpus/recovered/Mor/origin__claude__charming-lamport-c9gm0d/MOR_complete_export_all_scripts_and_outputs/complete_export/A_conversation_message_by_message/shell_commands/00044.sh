# 
# timestamp: 2026-11-13T18:47:57.724Z
until grep -qE "^real|Error|Traceback" run_log.txt; do sleep 5; done; cat run_log.txt; cat selftest_output.txt; cat check_output.txt
