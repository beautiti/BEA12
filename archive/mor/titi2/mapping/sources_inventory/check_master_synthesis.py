# Raw checks of MASTER_SYNTHESIS (Mor99 vigilant-einstein master_synthesis) layer III table.
import csv, datetime as dt
from collections import Counter
A=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
cols=['Q','W','E','R','T','y']
X=lambda r: tuple(sorted(int(r[c]) for c in cols)); Cc=lambda r:int(r['Abc'])
S=[r for r in A if r['segment']=='S11']; d=[dt.date.fromisoformat(r['date']) for r in S]; n=len(S)
h=Counter((d[t+1]-d[t]).days for t in range(n-1)); print('E5 h:',sorted(h.items()))
def m_of(r):
    y=sorted(list(X(r))+[Cc(r)]); return [y[0]-1]+[y[i+1]-y[i] for i in range(6)]+[37-y[6]]
M=[m_of(r) for r in S]
dM=lambda a,b: sum(abs(p-q) for p,q in zip(a,b))//2
steps=[dM(M[t],M[t+1]) for t in range(n-1)]; print('E7 d_M consecutive range',min(steps),max(steps))
# fibers f(m): number of (x,C) in D with Φ=m  (C in 1..7, x strictly increasing in [1,37])
def fiber(r):
    y=sorted(list(X(r))+[Cc(r)]); s=set()
    for i in range(7):
        xr=tuple(y[:i]+y[i+1:])
        if all(xr[k]<xr[k+1] for k in range(5)) and 1<=y[i]<=7: s.add((xr,y[i]))
    return len(s)
F=[fiber(r) for r in S]; print('E3 fibers:',sorted(Counter(F).items()),'sum',sum(F))
dup=sum(Cc(r) in X(r) for r in S); print('E3b dup',dup)
# E8: components of threshold graphs G_rho (edge if d_M<=rho) over all pairs
import itertools
par=list(range(n))
def find(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
pairs=sorted(((dM(M[i],M[j]),i,j) for i in range(n) for j in range(i+1,n)))
print('E7 min/max over all pairs',pairs[0][0],pairs[-1][0],' pairs',len(pairs))
comp=n; k=0; out=[]
for rho in range(1,8):
    while k<len(pairs) and pairs[k][0]<=rho:
        _,i,j=pairs[k]; a,b=find(i),find(j)
        if a!=b: par[a]=b; comp-=1
        k+=1
    out.append(comp)
print('E8 components rho=1..7:',out)
J=[sum(v<Cc(r) for v in X(r)) for r in S]
print('E10 f-graph arcs:',len(set(zip(F,F[1:]))))
