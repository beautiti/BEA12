#!/usr/bin/env python3
"""Tomi2 C1c: Mealy transducer on C with memory reset at gaps, all readings + planted controls.
args: VARIANT(v0|v2) K RESET(q0|free) GAPS(7|5) SB(on|off) DATA_DIR [planted]
 GAPS=7 : reset at every transition with h >= 7  (contract C003: 7 reset transitions, 8 blocks)
 GAPS=5 : reset only at the 5 transitions with h > 7 (the user's list: 39,33,21,9,11 days; 6 blocks)
 RESET=q0  : every block starts in the same state q0 (the machine is re-initialised)
 RESET=free: every block starts in an arbitrary state (only t=0 is labelled q0)
 planted: replace the outputs by those of a planted 3-state machine with the same reset rule
          (T(q,b) = (q+b) mod 3, O(q,b) = (2q+b) mod 7) -> must be SAT at K=3."""
import sys,csv,itertools,time
from pysat.solvers import Solver
from pysat.formula import IDPool
var,K,reset,gp,sb,D=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),sys.argv[5],sys.argv[6]
planted='planted' in sys.argv
R=list(csv.DictReader(open(D+'/06_records_full.csv',encoding='utf-8-sig')))
L=1748
def sym(t):
    a,b=R[t],R[t+1]
    return (int(a['phi']),int(b['h'])) if var=='v0' else (a['weekday'],b['weekday'],int(b['h']),b['cls'])
hh=[int(R[t+1]['h']) for t in range(L)]
gap=[(h>=7) if gp==7 else (h>7) for h in hh]
starts=[0]+[t+1 for t in range(L) if gap[t]]
A=[sym(t) for t in range(L)]; S=sorted(set(A[t] for t in range(L) if not gap[t])); SI={s:i for i,s in enumerate(S)}
o=[int(R[t+1]['C'])-1 for t in range(L)]
if planted:
    q=0
    for t in range(L):
        if t in starts: q=0
        if gap[t]: continue
        b=SI[A[t]]; o[t]=(2*q+b)%7; q=(q+b)%3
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
if sb=='on':
    for t in range(L+1):
        for q in range(K):
            if t==0: cl+=[[-SE(0,q),X(0,q)],[SE(0,q),-X(0,q)]]
            else: cl+=[[-SE(t,q),SE(t-1,q),X(t,q)],[SE(t,q),-SE(t-1,q)],[SE(t,q),-X(t,q)]]
            if q>=1: cl.append([-X(t,q)]+([SE(t-1,q-1)] if t>0 else []))
t0=time.time(); s=Solver(name='cadical153',bootstrap_with=cl); r=s.solve()
print(f"{var} K={K} reset={reset} gaps(h{'>=7' if gp==7 else '>7'}) sb={sb} planted={planted}: blocks={len(starts)} steps={nstep} symbols={len(S)} clauses={len(cl)} -> {'SAT' if r else 'UNSAT'} ({time.time()-t0:.0f}s)",flush=True)
