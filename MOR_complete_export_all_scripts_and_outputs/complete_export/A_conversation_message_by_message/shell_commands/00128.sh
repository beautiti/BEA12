# Inspect stage 2 test output
# timestamp: 2026-11-14T06:54:38.240Z
python3 -c "
import json;d=json.load(open('/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t2test.json'))
for k,v in d['S2_projections'].items():
  print(k, v['baseline_bits_3dp'])
  for c,r in v['classes'].items(): print('   ',c,r)
"
