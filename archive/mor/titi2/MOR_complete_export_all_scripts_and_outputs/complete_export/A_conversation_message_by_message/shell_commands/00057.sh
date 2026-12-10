# 
# timestamp: 2026-11-13T19:12:42.797Z
R=results && (time (python3 -I i3_order2.py $R 10000 order2.json > $R/order2_output.txt && python3 -I i3_selftest2.py $R 2000 > $R/selftest2_output.txt && python3 -I i3_render.py $R $R/report_marked.md --mark && python3 -I i3_check.py $R $R/report_marked.md > $R/check_output.txt; cat $R/check_output.txt; python3 -I i3_render.py $R REPORT_investigation3_U1_U2.md)) > $R/run2_log.txt 2>&1; tail -5 $R/run2_log.txt
