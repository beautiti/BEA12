"""C__01_DS_discrete_dynamical_systems.md (report 1, DS; registry ids M-B###/M-O###) — claims re-checked on raw S11 (x sorted).
Same definitions as check_ds01.py. Base point b_t=(weekday_t, h_t) with h_t = day gap INTO record t (my reading of 𝓑 = ℤ/7×H)."""
import csv, datetime as dt, collections as co, itertools as it, math
from math import comb
import numpy as np
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
for r in R:
    r['x']=sorted(int(r[c]) for c in 'Q W E R T y'.split()); r['C']=int(r['Abc']); r['d']=dt.date.fromisoformat(r['date'])
    y=sorted(r['x']+[r['C']]); r['y']=y; r['m']=[y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[37-y[6]]; r['j']=sum(v<r['C'] for v in r['x'])
    r['fib']=1 if r['C'] in r['x'] else sum(v<=7 for v in y)   # |π^{-1}(m)| as I read it
n=len(R)
print('M-B069 j values observed in S11:',dict(sorted(co.Counter(r['j'] for r in R).items())),'(source: "בנתונים רק j = 0..4")')
rank=lambda x: sum(comb(x[k]-1,k+1) for k in range(6))
dr=sum((rank(b['x'])-rank(a['x']))%7==(b['C']-a['C'])%7 for a,b in zip(R,R[1:])); print('M-B079 ΔRank mod 7 = ΔAbc mod 7 holds on',dr,'of',n-1)
f=1
for p in (2,2,2,2,3,7,7,11,17,37): f*=p
print('M-B104 2^4·3·7^2·11·17·37 =',f,'== |D|',f==7*comb(37,6))
print('M-B133 P(no repeat in 1749 draws from |D|) = %.4f'%math.prod(1-k/(7*comb(37,6)) for k in range(n)))
x=[2,27,28,32,35,36]
def m(x,c): y=sorted(x+[c]); return [y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[37-y[6]]
print('M-B132 witness:',[a-b for a,b in zip(m(x,2),m(x,1))],[a-b for a,b in zip(m(x,3),m(x,2))],'| is last S11 row:',R[-1]['x']==x)
print('M-B118 S11 pairs',comb(n,2),'distinct day gaps h',len({(b['d']-a['d']).days for a,b in it.combinations(R,2)}))
h=[None]+[(R[i]['d']-R[i-1]['d']).days for i in range(1,n)]
b=[(R[i]['d'].strftime('%a'),h[i]) for i in range(n)]; K={('Tue',3),('Sat',4)}
fromK=[i for i in range(1,n-1) if b[i] in K]; print('M-B146 transitions from K',len(fromK),'leaving K',sum(b[i+1] not in K for i in fromK))
print('M-B145 fibre transitions',len(co.Counter((a['fib'],c['fib']) for a,c in zip(R,R[1:]))),'pairs; (1,1),(1,2):',[co.Counter((a['fib'],c['fib']) for a,c in zip(R,R[1:]))[k] for k in ((1,1),(1,2))])
A=np.array([a['m'][:7]+b2['m'][:7]+[1] for a,b2 in zip(R,R[1:])],dtype=float); print('M-B122 affine rank of (m0..m6, m0+..m6+):',np.linalg.matrix_rank(A)-0,'columns',A.shape[1],'(14 of 14 + const ⇒ no affine relation iff rank 15)')
print('M-B137 φ_t = φ_{t-1}+h_t mod 7 (identity):',all((R[i]['d'].toordinal()-R[i-1]['d'].toordinal()-h[i])==0 for i in range(1,n)))
print('M-O019 T(x)=x+1 mod 37 on Δ: orbit lengths',co.Counter(len({tuple(sorted(((v-1+k)%37)+1 for v in xx)) for k in range(37)}) for xx in it.islice(it.combinations(range(1,38),6),0,None,997)),'(sampled every 997th)')
