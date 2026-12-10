# Show FULL stage 3 results and progress
# timestamp: 2026-11-14T07:33:40.471Z
cat /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/tasks/buuku9n6p.output | cut -c1-200; cd /home/user/Mor/investigation6 && python3 -c "
import json;d=json.load(open('results/FULL_stage3.json'))
for m,r in d['S3_1_by_difference'].items(): print(m, r['best_h'], r['best_raw_gain_3dp'], r['differences_tested'])
t=max(d['S3_2_by_projection'].items(), key=lambda kv: kv[1]['best_raw_gain']); print('3.2', t[0], t[1]['best_h'], t[1]['best_raw_gain_3dp'])
t=max(d['S3_5_6_skew_and_hidden_state'].items(), key=lambda kv: kv[1]['best_raw_gain']); print('3.5', t[0], t[1]['best_context'], t[1]['best_raw_gain_3dp'])"; wc -l < results/FULL_stage2_output.txt; grep -c job results/S11_validation_output_part3.txt
