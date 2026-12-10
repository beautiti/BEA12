# Inspect full-file stage 1 results
# timestamp: 2026-11-14T07:05:20.755Z
cat results/FULL_stage01_time.txt; grep -E "S1_6_segments =|S1_6_space|S0_round|S1_7_rec" results/FULL_stage01_output.txt | cut -c1-300; python3 -c "
import json;d=json.load(open('results/FULL_stage01.json'))
for s in d['S1_6_space_regimes']: print(s)
for s in d['S1_6_weekly_pattern_segments']: print(s['first_week_sunday'],s['last_week_sunday'],s['weeks'],s['canonical_slots'])"
