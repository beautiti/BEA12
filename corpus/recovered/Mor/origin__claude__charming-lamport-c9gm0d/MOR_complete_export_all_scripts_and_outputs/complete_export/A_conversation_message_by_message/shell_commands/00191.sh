# Check progress
# timestamp: 2026-11-14T07:45:41.081Z
cd /home/user/Mor/investigation6 && ls results/seq_done.txt 2>/dev/null; cat results/FULL_stage3_time.txt 2>/dev/null; wc -l < results/FULL_stage2_output.txt; grep -c job results/S11_validation_output_part3.txt; grep -v "'job'" results/S11_validation_output_part3.txt | head -5 | cut -c1-300
