import pandas as pd, numpy as np
m=pd.read_pickle('work/m.pkl')
m['h']=m.date.diff().dt.days
i0=m.index[m.segment=='S11'][0]; print(m.loc[i0-1:i0+1,['date','segment','h']])
S=m[m.segment=='S11'].copy()
S['phi']=((S.date-pd.Timestamp('2026-11-03')).dt.days)%7
S['wk']=((S.date-pd.Timestamp('2026-11-03')).dt.days)//7
print(pd.crosstab(S.phi,S.h))
wc=S.groupby('wk').size(); allw=np.arange(S.wk.min(),S.wk.max()+1)
cnt=pd.Series(0,index=allw); cnt[wc.index]=wc.values
print('events per week:',cnt.value_counts().sort_index().to_dict())
S['wkn']=S.wk.map(cnt)
print(pd.crosstab(S.h,S.wkn))
pat=S.groupby('wk').phi.apply(lambda v: tuple(sorted(v)))
print(pat.value_counts().head(15))
print(S.date.dt.year.groupby(S.wkn).value_counts().unstack(0).fillna(0).astype(int))
