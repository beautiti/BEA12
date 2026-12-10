# 
# timestamp: 2026-11-13T16:40:42.144Z
python3 -W ignore -c "
import openpyxl,json
wb=openpyxl.load_workbook('analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx',data_only=True); ws=wb.worksheets[0]
rows=[r for r in list(ws.iter_rows(values_only=True))[1:] if any(v is not None for v in r)]
def I(v): return int(str(v).strip())
u=[r for r in rows if [I(v) for v in r[2:8]]!=sorted(I(v) for v in r[2:8])]; print('rows',len(rows),'unsorted',len(u))
s=json.load(open('/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/np/examiner_recomputation/inv2/results/seq.json'))
ids=set(s['id']); print('S11 unsorted', sum(1 for r in u if I(r[0]) in ids))
from collections import Counter; print('same-date ties in S11', sum(1 for k,v in Counter(s['date']).items() if v>1))
"
