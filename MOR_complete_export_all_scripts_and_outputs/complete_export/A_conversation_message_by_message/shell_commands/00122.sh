# Run stages 0-1 on S11
# timestamp: 2026-11-14T06:51:12.172Z
cd /home/user/Mor/investigation6 && time python3 -I t_stage01.py S11 results/S11_stage01.json > results/S11_stage01_output.txt 2>&1; tail -5 results/S11_stage01_output.txt; grep -E "S0_round|S0_days|S1_1_first|S1_2_small|S1_3_max|S1_3_bal|S1_6_seg|S1_6_bits|S1_7_rec|S1_4_weekday|S1_5_distinct" results/S11_stage01_output.txt; python3 -c "
import json;d=json.load(open('results/S11_stage01.json'));[print(s) for s in d['S1_6_weekly_pattern_segments']];print(d['S1_2_longest_factor_with_period_p']['7'],d['S1_2_longest_factor_with_period_p']['2'])"
