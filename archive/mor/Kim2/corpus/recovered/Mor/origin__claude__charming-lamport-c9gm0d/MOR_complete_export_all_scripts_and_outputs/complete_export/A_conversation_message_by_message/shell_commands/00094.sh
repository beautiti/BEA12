# Wait for run and show detailed results
# timestamp: 2026-11-13T22:50:38.269Z
cd /home/user/Mor/investigation3/results && until grep -q "^M_log2" structures_output.txt 2>/dev/null || grep -q Traceback structures_output.txt; do sleep 15; done; python3 -c "
import json;d=json.load(open('structures.json'))
print(d['I1_static_affine_invariants'])
for k,v in d['I3_affine_time_laws'].items(): print(k,v)
for k,v in d['R_residual_norm'].items(): print(k,v)
print(d['D_dilworth_mirsky'])
for k,v in d['C_coverings'].items(): print(k,{a:b for a,b in v.items() if a!='prefix_curve'}, v['prefix_curve'])
print({k:v for k,v in d['V_longest_monochromatic_AP'].items() if k=='Abc'})
import collections
print(sorted(d['I2_linear_complexity'].items(), key=lambda kv: float(kv[1]['log2_share_of_sequences_with_LC_at_most_this']))[:3])
print(sorted(d['E2_windows'], key=lambda e: min(float(e[k]) for k in e if k.startswith('log2')))[:2])
"
