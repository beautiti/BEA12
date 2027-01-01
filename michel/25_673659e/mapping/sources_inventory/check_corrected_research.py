"""C__REPORT_corrected_research.md claims checked on raw input_from_raw_S.csv (x sorted). Source uses jspreadsheet.xlsx; S11 here = segment column S11.
Also checks the report's model-free S11 definition (last chronological run with Abc<=7). rank(x)=sum_k C(x_k-1,k), z=7*rank+(Abc-1) as written (§09)."""
import csv, collections as co, itertools as it, random
from math import comb
from fractions import Fraction as F
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R: r['x']=sorted(int(r[c]) for c in 'Q W E R T y'.split()); r['C']=int(r['Abc'])
R.sort(key=lambda r:r['date'])
last=max(i for i,r in enumerate(R) if r['C']>7); S=R[last+1:]
print('§00 last Abc>7:',R[last]['date'],R[last]['id'],R[last]['x'],R[last]['C'],'| model-free S11 rows',len(S),S[0]['date'],S[-1]['date'],'| == segment S11 ids:',[r['id'] for r in S]==[r['id'] for r in R if r['segment']=='S11'])
print('§00 Abc counts',dict(sorted(co.Counter(r['C'] for r in S).items())),'| strictly increasing',sum(all(a<b for a,b in zip(r['x'],r['x'][1:])) for r in S))
X=[r['x'] for r in S]
print('§06 min/max per coord',[min(c) for c in zip(*X)],[max(c) for c in zip(*X)],'| sum min/max',min(map(sum,X)),max(map(sum,X)),'| mean',F(sum(map(sum,X)),len(X)))
def flt(x,a):
    Q,W,E,Rr,T,y=x; f=[]
    if a in (Rr,T,y): f.append('E2')
    if not Rr>=a: f.append('E3')
    if not Q<=23: f.append('E4')
    if not y>=11: f.append('E5')
    if not (T-Q>4 and y-W>4): f.append('E6')
    if not 41<=sum(x)<=182: f.append('E7')
    return f
bad=[(r['date'],r['x'],r['C'],flt(r['x'],r['C'])) for r in S if flt(r['x'],r['C'])]
print('§02 rows failing E2–E7:',len(bad)); [print('   ',b) for b in bad]
print('§03 closed forms: E4 C(14,6)=',comb(14,6),'x7=',7*comb(14,6),'| E5 C(10,6)=',comb(10,6),'| E6 528+528-32=',2*comb(32,1)*0+2*528-32)
# E6 exact count on Delta
e6=sum(1 for x in it.combinations(range(1,38),6) if not (x[4]-x[0]>4 and x[5]-x[1]>4)); print('§03 E6 rejects on Δ (full count)',e6,'| x7',7*e6)
# E7 DP
dp=co.Counter({(0,0):1})
for v in range(1,38):
    for (k,s),c in list(dp.items()):
        if k<6: dp[(k+1,s+v)]+=c
lo=sum(c for (k,s),c in dp.items() if k==6 and s<41); hi=sum(c for (k,s),c in dp.items() if k==6 and s>182); print('§03 E7 Σ<41',lo,'Σ>182',hi,'pass',comb(37,6)-lo-hi)
def rank(x): return sum(comb(x[k]-1,k+1) for k in range(6))
z=[7*rank(x)+r['C']-1 for x,r in zip(X,S)]
print('§09 distinct z',len(set(z)),'| endpoints',z[0],z[-1],'| mean dz',F(z[-1]-z[0],len(z)-1))
dz=[b-a for a,b in zip(z,z[1:])]
def corr(a,b):
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    return sum((p-ma)*(q-mb) for p,q in zip(a,b))/(sum((p-ma)**2 for p in a)*sum((q-mb)**2 for q in b))**.5
print('§10 S11 Corr(z,dz)=%.6f Corr(dz,dz+1)=%.6f Corr(z_t,z_t+1)=%.6f'%(corr(z[:-1],dz),corr(dz[:-1],dz[1:]),corr(z[:-1],z[1:])),'| dz min/max',min(dz),max(dz))
W=[ (x,r) for x,r in zip(X,S) if 3649<=int(r['id'])<=3976]; zw=[7*rank(x)+r['C']-1 for x,r in W]; dw=[b-a for a,b in zip(zw,zw[1:])]
print('§10 W328 rows',len(W),W[0][1]['date'],W[-1][1]['date'],'| Corr(z,dz)=%.6f Corr(dz,dz+1)=%.6f'%(corr(zw[:-1],dw),corr(dw[:-1],dw[1:])),'| ids after W328',[r['id'] for r in S if int(r['id'])>3976])
print('§08 unobserved in range: W',[v for v in range(min(c[1] for c in X),max(c[1] for c in X)+1) if v not in {c[1] for c in X}],'T',[v for v in range(7,37) if v not in {c[4] for c in X}],'y',[v for v in range(11,38) if v not in {c[5] for c in X}])
print('§08 distinct (Q,W)',len({(c[0],c[1]) for c in X}),'(Q,W,E)',len({tuple(c[:3]) for c in X}))
print('§11.7 rows with x1>=2 (39-x stays in range):',sum(c[0]>=2 for c in X),'| C(36,6)=',comb(36,6))
st=out=0
for x in X:
    for k in range(6):
        for d in (1,-1):
            y=list(x); y[k]+=d
            ok=1<=y[0] and y[5]<=37 and all(a<b for a,b in zip(y,y[1:])); st+=ok; out+=not ok
print('§16 ±1 perturbations: stay',st,'leave',out)
# §11.3 dual rank: colex(mu x) = C-1-lex(x) (corrected) vs colex(mu x)=C-1-colex(x) (findings)
C=comb(37,6); lex={x:i for i,x in enumerate(it.combinations(range(1,38),6))}
mu=lambda x: tuple(38-v for v in reversed(x))
a=sum(rank(mu(x))==C-1-lex[x] for x in lex); b=[x for x in lex if rank(mu(x))==C-1-rank(x)]
print('§11.3 corrected formula holds',a,'of',C,'| findings formula holds on',len(b),b)
print('§12 bits: Δ 22? ',2**21<C<=2**22,'| D 24?',2**23<7*C<=2**24)
