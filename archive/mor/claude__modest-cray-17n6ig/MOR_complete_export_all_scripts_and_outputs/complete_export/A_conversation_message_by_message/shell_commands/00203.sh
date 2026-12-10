# Stop remaining stage 3 jobs
# timestamp: 2026-11-14T07:53:49.519Z
pkill -f "t_stage3.py"; sleep 1; pgrep -af "t_stage|t_valid" | head -3; echo ok
