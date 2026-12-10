# Inspect data file and library
# timestamp: 2026-11-13T22:08:43.787Z
cd /home/user/Mor/investigation3 && python3 -c "
import json;d=json.load(open('results/data.json'));print(list(d.keys()));
for k,v in d.items():
  print(k, type(v).__name__, (v[:3] if isinstance(v,list) else v) if not isinstance(v,dict) else list(v)[:5])" | cut -c1-300; sed -n 1,60p i3_lib.py
