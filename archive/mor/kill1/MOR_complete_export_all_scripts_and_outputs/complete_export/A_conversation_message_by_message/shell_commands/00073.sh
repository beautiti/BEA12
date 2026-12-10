# Render marked report, check every number, render final
# timestamp: 2026-11-13T20:57:28.299Z
cd /home/user/Mor/investigation3 && python3 -I i3_render.py results results/report_marked.md --mark && python3 -I i3_check.py results results/report_marked.md | tee results/check_output.txt | tail -15 && python3 -I i3_render.py results REPORT_investigation3_U1_U2.md && wc -l REPORT_investigation3_U1_U2.md
