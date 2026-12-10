#!/usr/bin/env python3
# Variant of T4_rerun/t4_exact13.py: input symbol = calendar-B class + one Hebrew-calendar parameter of date n+1 (argv[6] = column name).
"""T4 at k = 13 ONLY, as specified by the user.
args: VARIANT(v0|v2) MODE(full|split) CONSTR(on|off) SB(on|off) SOLVER(cadical153|glucose4|maplechrono) [proof]
 v0: input (phi_t, Delta_{t+1})   v2: input calendar B (weekday_t->weekday_{t+1}, h, cls_{t+1}: nominal/shifted, added/replaced)
 output C_{t+1}.  CONSTR on: per step the output must lie in Adm_t = {c : c <= R_{t+1}, #{x_{t+1} < c} <= 3}
   and on the 232 transitions with dC = 0 (dz = 0 mod 7) the output must equal C_t.
 SB on: states numbered by first appearance (q0 = 0, new state = max seen + 1).
 proof: write DIMACS CNF and DRAT proof (for an UNSAT answer) to files."""
import sys,csv,itertools,time,gzip
from pysat.solvers import Solver
from pysat.formula import IDPool
H=list(csv.DictReader(open('/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/deep/src/step1749_rebuild/hebrew_timeline_S11.csv',encoding='utf-8-sig')))
R=list(csv.DictReader(open('/home/user/Mor/unified_units/06_records_full.csv',encoding='utf-8-sig')))
TR=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
var,mode,constr,sb,solver,PARAM=sys.argv[1:7]; proof='proof' in sys.argv; K=13
def sym(t):
    a,b=R[t],R[t+1]
    return (a['weekday'],b['weekday'],int(b['h']),b['cls'],H[t+1][PARAM])
A=[sym(t) for t in range(1748)]; S=sorted(set(A)); SI={s:i for i,s in enumerate(S)}
a=[SI[s] for s in A]; o=[int(R[t+1]['C'])-1 for t in range(1748)]; L=1748
con=[t for t in range(L) if mode=='full' or t+1<=1400]; cset=set(con)
def adm(t):
    x=list(map(int,R[t+1]['x'].split()))
    return [c for c in range(7) if c+1<=x[3] and sum(v<c+1 for v in x)<=3]
P=IDPool(); X=lambda t,q:P.id(('x',t,q)); Tv=lambda q,b,p:P.id(('T',q,b,p)); Ov=lambda q,b,c:P.id(('O',q,b,c)); SE=lambda t,q:P.id(('s',t,q))
cl=[]
def eo(l):
    cl.append(list(l)); cl.extend([-i,-j] for i,j in itertools.combinations(l,2))
for t in range(L+1): eo([X(t,q) for q in range(K)])
for q in range(K):
    for b in set(a): eo([Tv(q,b,p) for p in range(K)]); eo([Ov(q,b,c) for c in range(7)])
cl.append([X(0,0)])
nadm=0;nfreeze=0
for t in range(L):
    for q in range(K):
        if t in cset: cl.append([-X(t,q),Ov(q,a[t],o[t])])
        if constr=='on':
            for c in range(7):
                if c not in adm(t): cl.append([-X(t,q),-Ov(q,a[t],c)]); nadm+=(q==0)
            if TR[t]['in_dC0']=='1': cl.append([-X(t,q),Ov(q,a[t],int(R[t]['C'])-1)]); nfreeze+=(q==0)
        for p in range(K): cl.append([-X(t,q),-Tv(q,a[t],p),X(t+1,p)])
if sb=='on':
    for t in range(L+1):
        for q in range(K):
            if t==0: cl+=[[-SE(0,q),X(0,q)],[SE(0,q),-X(0,q)]]
            else: cl+=[[-SE(t,q),SE(t-1,q),X(t,q)],[SE(t,q),-SE(t-1,q)],[SE(t,q),-X(t,q)]]
            if q>=1: cl.append([-X(t,q)]+([SE(t-1,q-1)] if t>0 else []))
tag=f"k13_{PARAM}_{var}_{mode}_constr-{constr}_sb-{sb}_{solver}"
t0=time.time()
s=Solver(name=solver,bootstrap_with=cl,with_proof=proof)
r=s.solve()
print(f"{tag}: symbols={len(S)} constrained_steps={len(con)} excluded(step,value)={nadm} freeze_steps={nfreeze} vars={P.top} clauses={len(cl)} -> {'SAT' if r else 'UNSAT'} in {time.time()-t0:.0f}s",flush=True)
if proof:
    with gzip.open(f'{tag}.cnf.gz','wt') as fh:
        fh.write(f"p cnf {P.top} {len(cl)}\n"); fh.writelines(' '.join(map(str,c))+' 0\n' for c in cl)
    if not r:
        with gzip.open(f'{tag}.drat.gz','wt') as fh: fh.writelines(l+'\n' for l in s.get_proof())
        print(f"  wrote {tag}.cnf.gz and {tag}.drat.gz",flush=True)
