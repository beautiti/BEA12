# Check libraries and full-file basics
# timestamp: 2026-11-14T06:47:50.458Z
python3 -c "import scipy, matplotlib; print(scipy.__version__, matplotlib.__version__)"; nproc; cd /home/user/Mor/investigation3 && python3 -c "
import sys; sys.path.insert(0,'.'); from i3_lib import *
rows, s11 = load_s11('../analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx')
import collections
print(len(rows)); ch=sorted(rows,key=lambda r:(r['date'],r['id'])); print(ch[0]['date'],ch[-1]['date'])
print(collections.Counter(r['abc'] for r in rows).most_common(20))
print(collections.Counter(len(set(r['x'])) for r in rows), max(max(r['x']) for r in rows), min(min(r['x']) for r in rows))
d=[r['date'] for r in ch]; print(sum(1 for i in range(len(d)-1) if d[i]==d[i+1]))
"
