# Summarize stage 2 S11, launch stages 3 and 4-5
# timestamp: 2026-11-14T07:05:12.379Z
tail -2 results/S11_stage2_output.txt; cat results/S11_stage2_time.txt; python3 -c "
import json;d=json.load(open('results/S11_stage2.json'))
import collections
best=collections.defaultdict(lambda:(-1e9,None))
for p,v in d['S2_projections'].items():
  for c,r in v['classes'].items():
    if r['raw_gain']>best[c][0]: best[c]=(r['raw_gain'],p,r['rule'])
for c,v in sorted(best.items()): print(c, round(v[0],3), v[1], v[2])
"
# launch S11 stage3 and stage45 now, FULL stage2 after
(time python3 -I t_stage3.py S11 results/S11_stage01.json results/S11_stage3.json results/S11_recurrence_plot.png > results/S11_stage3_output.txt 2>&1) 2> results/S11_stage3_time.txt &
(time python3 -I t_stage45.py S11 results/S11_stage45.json > results/S11_stage45_output.txt 2>&1) 2> results/S11_stage45_time.txt &
echo launched
