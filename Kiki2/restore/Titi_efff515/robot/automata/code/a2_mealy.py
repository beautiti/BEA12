#!/usr/bin/env python3
"""Rerun of Tomi2 t2_c1c_mealy_all.py (Mor99/Titi) with one change only: the source of cls_{t+1} in input v2.
Encoding is copied from t2_c1c (one-hot X(t,q), T(q,b,p), O(q,b,c); gap steps unconstrained; SB = first appearance).
args: VARIANT(v0|v2) K RESET(q0|free) CLS(comp1|canon) unified_06_records_full.csv titi2_records.csv
 CLS=comp1 : cls from 06_records_full.csv (date-order rule = comp1, what Tomi2/T4 used)
 CLS=canon : cls from titi2 records.csv (nearest-slot rule; canonical by the owner's decision)
Blocks: AP1, h >= 7 (8 blocks in S11). Output: C_{t+1}."""
import sys,csv,itertools,time
from pysat.solvers import Solver
from pysat.formula import IDPool
var,K,reset,clsrc,F06,FR=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5],sys.argv[6]
R=list(csv.DictReader(open(F06,encoding='utf-8-sig')))
canon=[r['cls'] for r in csv.DictReader(open(FR)) if r['seg']=='S11']; assert len(canon)==1749
if clsrc=='canon':
    for i in range(1749): R[i]['cls']=canon[i]
L=1748
def sym(t):
    a,b=R[t],R[t+1]
    return (int(a['phi']),int(b['h'])) if var=='v0' else (a['weekday'],b['weekday'],int(b['h']),b['cls'])
hh=[int(R[t+1]['h']) for t in range(L)]; gap=[h>=7 for h in hh]
starts=[0]+[t+1 for t in range(L) if gap[t]]
A=[sym(t) for t in range(L)]; S=sorted(set(A[t] for t in range(L) if not gap[t])); SI={s:i for i,s in enumerate(S)}
o=[int(R[t+1]['C'])-1 for t in range(L)]
P=IDPool(); X=lambda t,q:P.id(('x',t,q)); Tv=lambda q,b,p:P.id(('T',q,b,p)); Ov=lambda q,b,c:P.id(('O',q,b,c)); SE=lambda t,q:P.id(('s',t,q))
cl=[]
def eo(l):
    cl.append(list(l)); cl.extend([-i,-j] for i,j in itertools.combinations(l,2))
for t in range(L+1): eo([X(t,q) for q in range(K)])
for q in range(K):
    for b in range(len(S)): eo([Tv(q,b,p) for p in range(K)]); eo([Ov(q,b,c) for c in range(7)])
if reset=='q0':
    for s0 in starts: cl.append([X(s0,0)])
else: cl.append([X(0,0)])
nstep=0
for t in range(L):
    if gap[t]: continue
    nstep+=1; b=SI[A[t]]
    for q in range(K):
        cl.append([-X(t,q),Ov(q,b,o[t])])
        for p in range(K): cl.append([-X(t,q),-Tv(q,b,p),X(t+1,p)])
for t in range(L+1):
    for q in range(K):
        if t==0: cl+=[[-SE(0,q),X(0,q)],[SE(0,q),-X(0,q)]]
        else: cl+=[[-SE(t,q),SE(t-1,q),X(t,q)],[SE(t,q),-SE(t-1,q)],[SE(t,q),-X(t,q)]]
        if q>=1: cl.append([-X(t,q)]+([SE(t-1,q-1)] if t>0 else []))
import os,gzip; PR=os.environ.get('PROOF')
t0=time.time(); s=Solver(name='cadical153',bootstrap_with=cl,with_proof=bool(PR)); r=s.solve()
print(f"{var} cls={clsrc} K={K} reset={reset} AP1(h>=7): blocks={len(starts)} steps={nstep} symbols={len(S)} clauses={len(cl)} -> {'SAT' if r else 'UNSAT'} ({time.time()-t0:.0f}s)",flush=True)
if r:
    ms=set(v for v in s.get_model() if v>0); T={};O={}
    for q in range(K):
        for b in range(len(S)):
            T[q,b]=[p for p in range(K) if Tv(q,b,p) in ms][0]; O[q,b]=[c for c in range(7) if Ov(q,b,c) in ms][0]
    ok=0
    for t in range(L):
        if t in starts: q=[p for p in range(K) if X(t,p) in ms][0]
        if gap[t]: continue
        b=SI[A[t]]; ok+=O[q,b]==o[t]; q=T[q,b]
    print(f"  witness simulation reproduces {ok}/{nstep}",flush=True)
if PR and not r:
    with open(PR+'.cnf','w') as fh:
        fh.write(f"p cnf {P.top} {len(cl)}\n"); fh.writelines(' '.join(map(str,c))+' 0\n' for c in cl)
    with open(PR+'.drat','w') as fh: fh.writelines(l+'\n' for l in s.get_proof())
    print('  wrote',PR+'.cnf',PR+'.drat',flush=True)
