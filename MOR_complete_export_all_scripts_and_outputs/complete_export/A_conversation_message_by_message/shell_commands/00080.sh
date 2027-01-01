# Run deterministic rule-description analysis
# timestamp: 2026-11-13T22:10:13.559Z
sed -i 's/len(rules_for(res and \[0\] \* n, DATES))/len(rules_for([0] * n, DATES))/' i4_rules.py && time python3 -I i4_rules.py results results/rules.json > results/rules_output.txt; grep -E "^T0|^T1|^T2_proj.*information|^T2_max|^T2_projection_with" results/rules_output.txt; python3 -c "
import json;d=json.load(open('results/rules.json'))
for k,v in d['T2_projection_results'].items(): print(k,v['alphabet'],v['L_free_3dp'],v['best_rule'],v['L_best_3dp'],v['gain_3dp'],v['conflict_free_rules_with_repeats'])
print(d['V1_smallest_fraction_detected'])"
