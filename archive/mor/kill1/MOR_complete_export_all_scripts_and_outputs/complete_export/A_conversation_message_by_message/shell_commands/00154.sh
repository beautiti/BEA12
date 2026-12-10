# Inspect stage 5 results and stage 3 progress
# timestamp: 2026-11-14T07:06:34.043Z
python3 -c "
import json;d=json.load(open('results/S11_stage45.json'))
for k,v in d['S5_1_group_actions'].items(): print(k,v['steps'],v['a'],v['b'],v['counts'],v['raw_gain_3dp'])
for k,v in d['S5_2_cellular_automata'].items(): print(k,v['raw_gain_3dp'],v['contexts'])
"; cat results/S11_stage3_output.txt | cut -c1-250
