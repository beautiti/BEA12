# Wait for FULL stages 6-7 and 4-5
# timestamp: 2026-11-14T07:31:26.159Z
until [ -s results/FULL_stage45_output.txt ] && grep -q "S45_dataset\|Traceback" results/FULL_stage45_output.txt && ! pgrep -f "t_stage45.py FULL" >/dev/null; do sleep 20; done; tail -4 results/FULL_stage67_output.txt | cut -c1-200; tail -4 results/FULL_stage45_output.txt | cut -c1-200
