# Check running processes
# timestamp: 2026-11-14T07:29:53.002Z
ps aux --sort=-%cpu | grep -E "t_stage|t_valid" | grep -v grep | awk '{print $3, $10, $12, $13, $14, $15, $16}' | head; wc -l < /home/user/Mor/investigation6/results/FULL_stage2_output.txt; cat /home/user/Mor/investigation6/results/S11_validation_output_part2.txt | cut -c1-200
