#!/usr/bin/env python3
"""Tomi2 C1: Mealy transducer on C that RESETS to q0 at the start of every E_valid block
(C003: reset at every transition with h >= 7; 7 reset transitions, 8 blocks in S11).
Same encoding as unified_units/T4_rerun/t4_exact13.py (Mor, serene-meitner), except:
  - state at the first record of every block is forced to q0 (reset);
  - the 7 gap transitions (h >= 7) carry no constraint (memory is erased there).
One machine (one transition table T and one output table O) shared by all blocks.
args: VARIANT(v0|v2) K SB(on|off) [CONSTR on|off]
 v0: input (phi_t, h_{t+1});  v2: input calendar B (weekday_t, weekday_{t+1}, h, cls_{t+1}).
Output: C_{t+1}. No constraints beyond the data unless CONSTR=on (then same Adm/freeze as t4_exact13)."""
import sys,csv,itertools,time
from pysat.solvers import Solver
from pysat.formula import IDPool
D=sys.argv[5] if len(sys.argv)>5 else '.'
R=list(csv.DictReader(open(D+'/06_records_full.csv',encoding='utf-8-sig')))
TR=list(csv.DictReader(open(D+'/06_transitions_full.csv',encoding='utf-8-sig')))
var=sys.argv[1]; K=int(sys.argv[2]); sb=sys.argv[3]; constr=sys.argv[4] if len(sys.argv)>4 else 'off'
L=1748
def sym(t):
    a,b=R[t],R[t+1]
    return (int(a['phi']),int(b['h'])) if var=='v0' else (a['weekday'],b['weekday'],int(b['h']),b['cls'])
gap=[int(R[t+1]['h'])>=7 for t in range(L)]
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
cl.append([X(0,0)])   # FREE restart state per block (only t=0 fixed to q0 by relabeling)
def adm(t):
    x=list(map(int,R[t+1]['x'].split()))
    return [c for c in range(7) if c+1<=x[3] and sum(v<c+1 for v in x)<=3]
nstep=0
for t in range(L):
    if gap[t]: continue                          # memory erased across the gap
    nstep+=1; b=SI[A[t]]
    for q in range(K):
        cl.append([-X(t,q),Ov(q,b,o[t])])
        if constr=='on':
            for c in range(7):
                if c not in adm(t): cl.append([-X(t,q),-Ov(q,b,c)])
            if TR[t]['in_dC0']=='1': cl.append([-X(t,q),Ov(q,b,int(R[t]['C'])-1)])
        for p in range(K): cl.append([-X(t,q),-Tv(q,b,p),X(t+1,p)])
if sb=='on':   # first-appearance numbering over the whole state sequence (q0 appears first)
    for t in range(L+1):
        for q in range(K):
            if t==0: cl+=[[-SE(0,q),X(0,q)],[SE(0,q),-X(0,q)]]
            else: cl+=[[-SE(t,q),SE(t-1,q),X(t,q)],[SE(t,q),-SE(t-1,q)],[SE(t,q),-X(t,q)]]
            if q>=1: cl.append([-X(t,q)]+([SE(t-1,q-1)] if t>0 else []))
t0=time.time()
s=Solver(name='cadical153',bootstrap_with=cl)
r=s.solve()
print(f"freestart_{var} K={K} sb={sb} constr={constr}: blocks={len(starts)} block_starts={starts} constrained_steps={nstep} symbols={len(S)} vars={P.top} clauses={len(cl)} -> {'SAT' if r else 'UNSAT'} in {time.time()-t0:.0f}s",flush=True)
if r:
    M=s.get_model(); ms=set(v for v in M if v>0)
    used=sorted(set(q for t in range(L+1) for q in range(K) if X(t,q) in ms))
    # verify the found machine by direct simulation
    T={};O={}
    for q in range(K):
        for b in range(len(S)):
            T[q,b]=[p for p in range(K) if Tv(q,b,p) in ms][0]; O[q,b]=[c for c in range(7) if Ov(q,b,c) in ms][0]
    ok=0; q=0
    for t in range(L):
        if t in starts: q=[p for p in range(K) if X(t,p) in ms][0]
        if gap[t]: continue
        b=SI[A[t]]; ok+= O[q,b]==o[t]; q=T[q,b]
    print(f"  states used {len(used)}; simulation reproduces {ok}/{nstep} constrained outputs",flush=True)
