# Wait for stage 3 on S11
# timestamp: 2026-11-14T07:08:52.515Z
until [ -s results/S11_stage3_time.txt ] && grep -q real results/S11_stage3_time.txt; do sleep 15; done; cat results/S11_stage3_time.txt; grep -v "^ " results/S11_stage3_output.txt | cut -c1-250 | head -40
