# Inspect full-file space changes by year
# timestamp: 2026-11-14T06:48:01.346Z
python3 -c "import matplotlib; print(matplotlib.__version__)"; cd /home/user/Mor/investigation3 && python3 -c "
import sys; sys.path.insert(0,'.'); from i3_lib import *
rows, s11 = load_s11('../analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx')
ch=sorted(rows,key=lambda r:(r['date'],r['id']))
import itertools
# segments by (max number, max abc) changes
prev=None
for i,r in enumerate(ch):
  pass
seg=[]
for y in range(1968,2027):
  rr=[r for r in ch if r['date'].year==y]
  if rr: seg.append((y,len(rr),max(max(r['x']) for r in rr),max(r['abc']) for r in [0]) if False else (y,len(rr),max(max(r['x']) for r in rr),max(r['abc'] for r in rr),min(r['abc'] for r in rr)))
for s in seg: print(s)
"
