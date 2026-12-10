# Inspect S11 stage 3 results
# timestamp: 2026-11-14T07:31:13.158Z
python3 -c "
import json;d=json.load(open('results/S11_stage3.json'))
for m,r in d['S3_1_by_difference'].items(): print(m, r['best_h'], r['best_h_pairs'], r['best_raw_gain_3dp'], r['differences_with_positive_raw_gain'], r['differences_tested'])
t=max(d['S3_2_by_projection'].items(), key=lambda kv: kv[1]['best_raw_gain']); print('3.2', t[0], t[1]['best_h'], t[1]['best_raw_gain_3dp'])
for k,v in d['S3_3_autonomous_laws'].items(): print(k, {a:b for a,b in v.items() if a!='hits'})
t=max(d['S3_5_6_skew_and_hidden_state'].items(), key=lambda kv: kv[1]['best_raw_gain']); print('3.5', t[0], t[1]['best_context'], t[1]['best_raw_gain_3dp'])
print(d['S3_5_affine_laws_per_step_type'])
"
