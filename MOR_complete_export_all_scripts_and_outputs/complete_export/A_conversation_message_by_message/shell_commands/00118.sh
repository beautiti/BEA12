# Full-file space summary by year
# timestamp: 2026-11-14T06:48:11.230Z
python3 -c "
import sys; sys.path.insert(0,'.'); from i3_lib import *
rows, s11 = load_s11('../analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx')
ch=sorted(rows,key=lambda r:(r['date'],r['id']))
out=[]
for y in range(1968,2027):
  rr=[r for r in ch if r['date'].year==y]
  if rr: out.append(f'{y}:{len(rr)}:{max(max(r[\"x\"]) for r in rr)}:{min(r[\"abc\"] for r in rr)}-{max(r[\"abc\"] for r in rr)}')
print('  '.join(out))
print(s11[0]['date'], ch.index(s11[0]))
"
