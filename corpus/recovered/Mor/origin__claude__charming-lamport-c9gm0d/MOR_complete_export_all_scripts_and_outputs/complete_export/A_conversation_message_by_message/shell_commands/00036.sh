# 
# timestamp: 2026-11-13T18:28:28.177Z
kill 524; cd /home/user/Mor/investigation3 && python3 -I i3_order.py results 20 > /dev/null && timeout 900 python3 -I i3_selftest.py results 20 && python3 -I i3_render.py results results/report_marked.md --mark && python3 -I i3_check.py results results/report_marked.md | head -30
