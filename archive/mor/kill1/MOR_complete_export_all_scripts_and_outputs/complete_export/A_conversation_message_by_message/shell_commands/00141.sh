# Test stage 4 sections
# timestamp: 2026-11-14T07:00:35.455Z
wc -l < results/S11_stage2_output.txt; time T_SECTIONS=4.1,4.2 python3 -I t_stage45.py S11 /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t45.json 2>&1 | tail -3; python3 -c "
import json;d=json.load(open('/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/t45.json'))
for s,v in d['S4_1_ordinal_patterns'].items(): print(s, {k:(x['windows'],x['missing'],x['forced_missing'],x['raw_gain_3dp']) for k,x in v.items()})
print(d['S4_2_forbidden_words']['b7']['k10'], d['S4_2_forbidden_words']['Abc'])"
