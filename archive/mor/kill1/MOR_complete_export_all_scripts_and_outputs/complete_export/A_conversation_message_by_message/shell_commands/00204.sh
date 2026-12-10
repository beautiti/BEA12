# Check validation completeness and file states
# timestamp: 2026-11-14T07:55:42.098Z
cd /home/user/Mor/investigation6 && python3 -c "
import json,collections
v=json.load(open('results/S11_validation.json'))
ok=collections.defaultdict(list); bad=collections.defaultdict(list)
for t,r in v.items():
  j=t.rsplit('_q',1)[0]; (bad if 'error' in r else ok)[j].append(t[-3:])
for j in sorted(set(ok)|set(bad)): print(j, 'ok', sorted(ok[j]), 'err', sorted(bad[j]))
"; ls -la --time-style=+%H:%M results/S11_stage3.json results/S11_stage3_output.txt results/S11_stage2.json results/FULL_stage3.json results/FULL_stage45.json results/FULL_stage67.json results/S11_stage45.json results/S11_stage67.json | awk '{print $6, $7, $5}'; head -c 300 results/S11_stage3_output.txt
