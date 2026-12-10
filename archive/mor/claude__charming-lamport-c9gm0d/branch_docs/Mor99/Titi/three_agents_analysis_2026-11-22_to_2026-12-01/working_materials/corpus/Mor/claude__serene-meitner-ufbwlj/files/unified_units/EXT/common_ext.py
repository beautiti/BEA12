"""Shared loaders and exact definitions for the EXT modules (colex only; D vs S kept separate)."""
import csv, json, sys, itertools
from math import comb
SRC='/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/deep/src/step1749_rebuild/'
R=json.load(open(SRC+'s11.json')); N=len(R)-1
H=list(csv.DictReader(open(SRC+'hebrew_timeline_S11.csv',encoding='utf-8-sig')))
REC=list(csv.DictReader(open('/home/user/Mor/unified_units/06_records_full.csv',encoding='utf-8-sig')))
assert N==1748 and len(H)==1749 and len(REC)==1749
colex=lambda x: sum(comb(v-1,k) for k,v in enumerate(sorted(x),1))
X=[tuple(r['x']) for r in R]; C=[r['C'] for r in R]; Z=[r['z'] for r in R]
for i in range(1749):
    assert Z[i]==7*colex(X[i])+C[i]-1, 'z must be colex'
    assert H[i]['civil_date']==R[i]['date']==REC[i]['date']
assert len(set(X))==1749
def mvec(x,c):
    y=sorted(list(x)+[c]); return tuple([y[0]-1]+[y[i+1]-y[i] for i in range(6)]+[37-y[6]])
M=[mvec(X[i],C[i]) for i in range(1749)]
assert all(sum(m)==36 for m in M)
LO=[1,2,3,4,7,11]; HI=[24,32,34,35,36,37]
def in_Dbounded(x,c):
    return all(LO[k]<=x[k]<=HI[k] for k in range(6)) and x[1] not in (29,30,31) and x[4]!=8 and x[5] not in (12,14) and x[3]>=c
jfun=lambda x,c: sum(v<c for v in x)
assert all(in_Dbounded(X[i],C[i]) and jfun(X[i],C[i])<=3 for i in range(1749))
assert all((C[t+1]-C[t]-(Z[t+1]-Z[t]))%7==0 for t in range(N))
def psi_inverse(m):
    y=[m[0]+1]
    for k in range(1,7): y.append(y[-1]+m[k])
    out=set()
    for i,c in enumerate(y):
        if c>7: continue
        x=y[:i]+y[i+1:]
        if all(x[t]<x[t+1] for t in range(5)): out.add((tuple(x),c))
    return sorted(out)
CLS=[REC[i]['cls'] for i in range(1749)]
WDAY=[REC[i]['weekday'] for i in range(1749)]   # civil weekday of the record (Tue/Sat/...). In version B the Hebrew weekday label is the next day; the partition is identical.
REG={
 'all':list(range(N)),
 'to Tue (n+1)':[t for t in range(N) if WDAY[t+1]=='Tue'],
 'to Sat (n+1)':[t for t in range(N) if WDAY[t+1]=='Sat'],
 'to other day (n+1)':[t for t in range(N) if WDAY[t+1] not in ('Tue','Sat')],
 'cls regular':[t for t in range(N) if CLS[t+1]=='regular'],
 'cls added':[t for t in range(N) if CLS[t+1]=='added'],
 'cls replaced':[t for t in range(N) if CLS[t+1]=='replaced'],
}
TRAIN=lambda t: t+1<=1400
