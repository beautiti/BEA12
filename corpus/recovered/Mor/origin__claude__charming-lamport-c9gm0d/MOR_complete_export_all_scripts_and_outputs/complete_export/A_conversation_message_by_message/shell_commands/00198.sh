# Get per-weekday coverage counts
# timestamp: 2026-11-14T07:46:50.330Z
cd /home/user/Mor/investigation6 && python3 -c "
import json
a=json.load(open('results/S11_stage01.json')); print(a['S1_4_weekday_counts'])
b=json.load(open('results/S11_stage67.json')); print({k:v['pairs'] for k,v in b['S7_1_same_week'].items()})
c=json.load(open('results/S11_stage45.json')); print({k:v['steps'] for k,v in c['S5_1_group_actions'].items()})
d=json.load(open('results/S11_stage3.json')); print(d['S3_1_pairs_total'])"
