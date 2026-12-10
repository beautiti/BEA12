# Wait for reruns and show FULL results
# timestamp: 2026-11-14T07:35:31.641Z
until [ -f /home/user/Mor/investigation6/results/seq_done.txt ] && grep -q real /home/user/Mor/investigation6/results/S11_stage3_time.txt 2>/dev/null; do sleep 30; done; cd /home/user/Mor/investigation6; cat results/FULL_stage3_time.txt results/S11_stage3_time.txt; python3 -c "
import json;d=json.load(open('results/FULL_stage3.json'))
for m,r in d['S3_1_by_difference'].items(): print(m, r['best_h'], r['best_raw_gain_3dp'])
t=max(d['S3_2_by_projection'].items(), key=lambda kv: kv[1]['best_raw_gain']); print('3.2', t[0], t[1]['best_h'], t[1]['best_raw_gain_3dp'])
t=max(d['S3_5_6_skew_and_hidden_state'].items(), key=lambda kv: kv[1]['best_raw_gain']); print('3.5', t[0], t[1]['best_context'], t[1]['best_raw_gain_3dp'])
e=json.load(open('results/FULL_stage45.json')); print(max((x['raw_gain'],p,k) for p,v in e['S4_2_forbidden_words'].items() for k,x in v.items()))
f=json.load(open('results/FULL_stage67.json')); print(f['S6_1_max_raw_gain_3dp'], f['S6_1_top_implications'][0]['premise'], f['S6_1_top_implications'][0]['conclusion'], f['S7_1_same_week']['all_same_week_pairs']['raw_gain_3dp'])"
