# Stop FULL stage 2 run
# timestamp: 2026-11-14T07:34:02.046Z
pkill -f "t_stage2.py FULL"; sleep 1; pgrep -af "t_stage2.py FULL" | head -2; echo killed
