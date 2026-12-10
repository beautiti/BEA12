"""Explicit checks: colex vs lex, z alignment, |D|, |Phi(D)| = |S|, bounded counts in D and in S, and the 1.0018 figure."""
import json,csv,numpy as np
from math import comb
from itertools import combinations
R=json.load(open('/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/deep/src/step1749_rebuild/s11.json'))
colex=lambda x:sum(comb(v-1,k) for k,v in enumerate(sorted(x),1))
def lex(x):  # standard lexicographic rank of a 6-subset of 1..37
    x=sorted(x); r=0; prev=0
    for i,v in enumerate(x):
        for u in range(prev+1,v): r+=comb(37-u,6-i-1)
        prev=v
    return r
print('stored rank == colex rank :',sum(r['rank']==colex(r['x']) for r in R),'of',len(R))
print('stored rank == lex rank   :',sum(r['rank']==lex(r['x']) for r in R),'of',len(R))
print('stored z == 7*colex+C-1    :',sum(r['z']==7*colex(r['x'])+r['C']-1 for r in R),'of',len(R))
print('example record 0: x',R[0]['x'],'colex',colex(R[0]['x']),'lex',lex(R[0]['x']))
# TOOL4 under both orders
zl=[7*lex(r['x'])+r['C']-1 for r in R]
print('TOOL4 dC == dz (mod 7) with colex z:',sum((R[t+1]['C']-R[t]['C']-(R[t+1]['z']-R[t]['z']))%7==0 for t in range(1748)),'; with lex z:',sum((R[t+1]['C']-R[t]['C']-(zl[t+1]-zl[t]))%7==0 for t in range(1748)))
# D and S
combs=np.array(list(combinations(range(1,38),6)),dtype=np.int64); NC=len(combs)
crank=np.zeros(NC,np.int64)
for k in range(1,7): crank+=np.array([comb(v-1,k) if v>=1 else 0 for v in range(39)],np.int64)[combs[:,k-1]]
assert sorted(crank.tolist())==list(range(NC))
lo=[1,2,3,4,7,11]; hi=[24,32,34,35,36,37]
okx=np.ones(NC,bool)
for k in range(6): okx&=(combs[:,k]>=lo[k])&(combs[:,k]<=hi[k])
okx&=~np.isin(combs[:,1],[29,30,31]); okx&=combs[:,4]!=8; okx&=~np.isin(combs[:,5],[12,14])
ND=7*NC; MM=np.empty((ND,8),np.int16); B=np.zeros(ND,bool); E3=np.zeros(ND,bool); MASK=np.empty(ND,np.int64)
cm=(np.int64(1)<<(combs-1)).sum(1)
for c in range(1,8):
    zz=7*crank+(c-1); Y=np.sort(np.c_[combs,np.full(NC,c)],axis=1)
    MM[zz]=np.c_[Y[:,0]-1,np.diff(Y,axis=1),37-Y[:,6]]; MASK[zz]=cm
    E3[zz]=combs[:,3]>=c; B[zz]=okx&(combs[:,3]>=c)
print('|D| =',ND,'= 7*C(37,6) =',7*comb(37,6))
for r in R:
    assert MASK[r['z']]==sum(1<<(v-1) for v in r['x']); y=sorted(r['x']+[r['C']])
    assert list(MM[r['z']])==[y[0]-1]+[y[i+1]-y[i] for i in range(6)]+[37-y[6]]
print('alignment z -> (x, m) checked on all 1,749 records: OK')
key=lambda M: np.unique(M.astype(np.int64)@ (64**np.arange(8,dtype=np.int64)))
print('|S| = |Phi(D)| distinct m :',len(key(MM)))
print('E3 only (R>=C) in D       :',int(E3.sum()),' its image in S:',len(key(MM[E3])))
print('bounded mask in D         :',int(B.sum()),' its image in S:',len(key(MM[B])))
print('records: distinct m',len({tuple(MM[r["z"]]) for r in R}))
print('1.0018 figure: 16,273,488 / 16,244,296 =',16273488/16244296)
