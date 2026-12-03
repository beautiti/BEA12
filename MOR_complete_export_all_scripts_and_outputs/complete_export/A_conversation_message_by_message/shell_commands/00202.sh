# Stop all running jobs before code changes
# timestamp: 2026-11-14T07:53:41.675Z
pkill -f "t_validate.py" ; pkill -f "t_stage2.py"; pkill -f "while pgrep -f" ; sleep 2; pgrep -af "t_stage|t_valid" | head; echo stopped
