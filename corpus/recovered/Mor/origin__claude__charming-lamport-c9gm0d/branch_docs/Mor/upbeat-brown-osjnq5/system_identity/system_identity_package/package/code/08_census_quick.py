import pandas as pd, numpy as np
m=pd.read_pickle('work/m.pkl')
X=m[['Q','W','E','R','T','y']].values
s=np.column_stack([X[:,0]-1, np.diff(X,axis=1)-1, 37-X[:,5]])
h=m.date.diff().dt.days
phi=((m.date-pd.Timestamp('2026-11-03')).dt.days)%7
inS=(s>=0).all(1); inC=m.Abc.between(1,7)
print('N=',len(m),' s sum=31 all:',(s.sum(1)==31).all())
print('s>=0 (in 31Δ6):',inS.sum(),' C in 1..7:',inC.sum(),' both:',(inS&inC).sum())
print(pd.crosstab(m.segment,[inS&inC]))
print('h all:',h.value_counts().sort_index().to_dict())
s11=m.segment=='S11'
print('h S11 (within):',h[s11].iloc[1:].value_counts().sort_index().to_dict())
print('phi all',phi.value_counts().sort_index().to_dict())
tup=[tuple(r) for r in np.column_stack([s,m.Abc,phi,h.fillna(-1)])]
print('distinct X all:',len(set(tup)))
tS=[tuple(r) for r in np.column_stack([s,m.Abc])]; print('distinct (s,C) all:',len(set(tS)))
t11=[t for t,k in zip(tS,s11) if k]; print('distinct (s,C) S11:',len(set(t11)),'of',len(t11))
