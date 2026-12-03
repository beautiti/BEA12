# Wait for FULL stages 4-7
# timestamp: 2026-11-14T07:32:18.966Z
until ! pgrep -f "t_stage45.py FULL" >/dev/null && [ -s /home/user/Mor/investigation6/results/FULL_stage45_output.txt ]; do sleep 20; done; tail -3 /home/user/Mor/investigation6/results/FULL_stage45_output.txt | cut -c1-200; tail -3 /home/user/Mor/investigation6/results/FULL_stage67_output.txt | cut -c1-200
