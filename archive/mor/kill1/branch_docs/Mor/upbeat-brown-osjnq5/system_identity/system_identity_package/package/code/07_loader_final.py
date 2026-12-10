import pandas as pd, numpy as np, openpyxl, datetime as dt
ws=openpyxl.load_workbook('R1/data/jspreadsheet.xlsx',read_only=True).active
rows=list(ws.iter_rows(values_only=True))[1:]
def pdate(v): return v.date() if isinstance(v,dt.datetime) else dt.datetime.strptime(v.strip(),'%d/%m/%Y').date()
raw=pd.DataFrame([(int(str(r[0]).strip()),pdate(r[1]))+tuple(int(str(x).strip()) for x in r[2:9]) for r in rows],columns=['id','date','Q','W','E','R','T','y','Abc'])
raw['date']=pd.to_datetime(raw.date)
print('dup ids',raw.id.duplicated().sum(),'dup dates',raw.date.duplicated().sum())
seg=pd.read_csv('R1/data/stage2_colex_formal.csv'); seg['date']=pd.to_datetime(seg.date)
j=raw.merge(seg[['id','date','segment','N_A','K','Q','W','E','R','T','y','Abc']],on='id',suffixes=('','_s'))
print(len(j), (j.date!=j.date_s).sum(), sum((j[c]!=j[c+'_s']).sum() for c in 'Q W E R T y Abc'.split()))
print(raw[raw.date.duplicated(keep=False)])
j=j.sort_values(['date','id']).reset_index(drop=True)
j[['id','date','segment','N_A','K','Q','W','E','R','T','y','Abc']].to_pickle('work/m.pkl')
