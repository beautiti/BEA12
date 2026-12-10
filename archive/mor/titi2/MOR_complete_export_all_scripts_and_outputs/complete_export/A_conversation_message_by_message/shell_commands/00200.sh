# Check what is uncommitted
# timestamp: 2026-11-14T07:50:14.305Z
git status --short | head -20; grep -q real investigation6/results/S11_stage3_time.txt && echo stage3done
