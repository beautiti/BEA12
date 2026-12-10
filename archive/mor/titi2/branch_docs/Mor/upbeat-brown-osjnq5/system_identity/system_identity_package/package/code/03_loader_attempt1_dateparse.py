import pandas as pd, numpy as np
d=pd.read_excel('R1/data/jspreadsheet.xlsx')
d.columns=['id','date','Q','W','E','R','T','y','Abc']
d['date']=pd.to_datetime(d['date'].astype(str).str.slice(0,10),format='mixed',dayfirst=False,errors='coerce')
print(d['date'].isna().sum())
seg=pd.read_csv('R1/data/stage2_colex_formal.csv')
m=d.merge(seg[['id','date','segment','N_A','K']],on='id',how='left',suffixes=('','_s'))
print(m.segment.isna().sum(), (pd.to_datetime(m.date_s)!=m.date).sum())
m=m.sort_values('date').reset_index(drop=True)
X=m[['Q','W','E','R','T','y']].values
s=np.column_stack([X[:,0]-1, np.diff(X,axis=1)-1, m.N_A.values-X[:,5]])
s37=np.column_stack([X[:,0]-1, np.diff(X,axis=1)-1, 37-X[:,5]])
print('sorted rows ok',(np.diff(X,axis=1)>0).all())
print(m.groupby('segment').agg(n=('id','size'),NA=('N_A','first'),K=('K','first'),ymax=('y','max'),abcmax=('Abc','max'),d0=('date','min'),d1=('date','max')))
print('s37 sum==31 all?', (s37.sum(1)==31).all(), 'rows with y>37:',(X[:,5]>37).sum(),' rows Abc>7:',(m.Abc>7).sum())
print('rows where s37>=0 and Abc<=7:',((s37>=0).all(1)&(m.Abc<=7)).sum())
h=m.date.diff().dt.days
print('h values full:',h.value_counts().sort_index().to_dict())
phi=((m.date-pd.Timestamp('2026-11-03')).dt.days)%7  # Tuesday anchor
print('2026-11-03 weekday',pd.Timestamp('2026-11-03').day_name())
print('phi full:',phi.value_counts().sort_index().to_dict())
s11=m.segment=='S11'
print('S11 h:',h[s11].value_counts().sort_index().to_dict(),' phi:',phi[s11].value_counts().sort_index().to_dict())
m.to_pickle('work/m.pkl')
