import pandas as pd, numpy as np, openpyxl
wb=openpyxl.load_workbook('R1/data/jspreadsheet.xlsx',read_only=True)
ws=wb.active
rows=list(ws.iter_rows(values_only=True))
print(rows[0]); 
types={}
for r in rows[1:]:
    types[type(r[1]).__name__]=types.get(type(r[1]).__name__,0)+1
print(types)
import collections
print([r[1] for r in rows[1:] if isinstance(r[1],str)][:5], [r[1] for r in rows[1:] if not isinstance(r[1],str)][-3:])
seg=pd.read_csv('R1/data/stage2_colex_formal.csv'); seg['date']=pd.to_datetime(seg.date)
seg=seg.sort_values('date'); print(seg.date.is_monotonic_increasing, seg.id.is_monotonic_increasing)
print(seg[['date','id']].head(3), seg[['date','id']].tail(3))
X=seg[['Q','W','E','R','T','y']].values; bad=~(np.diff(X,axis=1)>0).all(1); print('nonstrict rows',bad.sum()); print(seg[bad][['date','id','Q','W','E','R','T','y','Abc','segment']])
# compare raw vs seg
raw={r[0]:r for r in rows[1:]}
mis=[(i,raw[i][2:],tuple(seg.set_index('id').loc[i,['Q','W','E','R','T','y','Abc']])) for i in seg.id if tuple(raw[i][2:])!=tuple(seg.set_index('id').loc[i,['Q','W','E','R','T','y','Abc']])]
print('value mismatches',len(mis),mis[:3])
