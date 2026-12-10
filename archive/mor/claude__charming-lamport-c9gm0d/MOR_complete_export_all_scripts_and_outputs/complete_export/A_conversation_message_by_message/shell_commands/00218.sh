# Show automaton cost by base
# timestamp: 2026-11-14T08:47:43.076Z
python3 -c "
import json;d=json.load(open('cost_estimate.json'))
for ds in d: print(ds, {k: round(v,2) for k,v in d[ds]['items']['2.7']['per_base_cpu_hours'].items()})"
