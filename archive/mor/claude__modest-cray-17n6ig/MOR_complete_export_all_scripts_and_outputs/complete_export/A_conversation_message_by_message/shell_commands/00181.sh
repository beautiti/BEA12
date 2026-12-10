# Wait for validation part 3
# timestamp: 2026-11-14T07:32:33.757Z
until ! pgrep -f "t_validate.py results P_periodic_c1" >/dev/null; do sleep 30; done; grep -c "job" /home/user/Mor/investigation6/results/S11_validation_output_part3.txt; grep -v "'job'" /home/user/Mor/investigation6/results/S11_validation_output_part3.txt | head -20 | cut -c1-300
