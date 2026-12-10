# Render, check numbers, show validation section
# timestamp: 2026-11-13T22:12:39.553Z
sed -i 's/פעולה מודולו 37/פעולה מודולו `37`/' i4_render.py && python3 -I i4_render.py results results/report4_marked.md --mark && python3 -I i3_check.py results results/report4_marked.md | tee results/check4_output.txt | head; python3 -I i4_render.py results REPORT_investigation4_time_rules.md && sed -n '/## 4/,$p' REPORT_investigation4_time_rules.md
