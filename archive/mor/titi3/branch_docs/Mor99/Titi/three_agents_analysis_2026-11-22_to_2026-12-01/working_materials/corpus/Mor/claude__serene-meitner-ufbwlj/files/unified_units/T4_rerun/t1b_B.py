#!/usr/bin/env python3
"""T1B rerun (N_J1) on the bounded space with calendar version B classes.
Same model as step1749_rebuild/T1b_lp.py: f(y, c) = w(c).phi(y), phi = (m, m^2) in Z^16, chosen next state must beat
every alternative y in N(x_t) by >= 1.  Changes:
  N(x_t) = {y in D : |x_y cap x_t| >= 1} cap S_bounded, S_bounded = R>=C, j<=3, W notin 29..31, T!=8, Y notin {12,14},
           per-cell bounds Q1-24 W2-32 E3-34 R4-35 T7-36 Y11-37 (in-sample bounds of S11)
  classes  = calendar version B: nominal Tue->Sat, nominal Sat->Tue, shifted & cls=added, shifted & cls=replaced,
             shifted & cls=regular
  mode A: fit on ALL steps of the class (does any such w rationalise all 1,748 choices?)
  mode B: fit on t+1 <= 1400, predict the rest (argmax over N, ties -> smallest z)."""
import sys, os, io, contextlib, collections, time, csv
SRC='/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/deep/src/step1749_rebuild'
sys.path.insert(0, SRC); os.chdir(SRC)
from fractions import Fraction
import numpy as np, z3
from math import comb as _comb
from itertools import combinations
from common import mvec
with contextlib.redirect_stdout(io.StringIO()):
    import T1_garp as g
R=g.R; z=[r["z"] for r in R]; T=len(R)-1
combs=np.array(list(combinations(range(1,38),6)),dtype=np.int64)
crank=np.zeros(len(combs),dtype=np.int64)
for k in range(1,7): crank+=np.array([_comb(v-1,k) if v>=1 else 0 for v in range(39)],dtype=np.int64)[combs[:,k-1]]
NC=len(combs); ND=7*NC
cm=(np.int64(1)<<(combs-1)).sum(1)
lo=[1,2,3,4,7,11]; hi=[24,32,34,35,36,37]
okx=np.ones(NC,bool)
for k in range(6): okx&=(combs[:,k]>=lo[k])&(combs[:,k]<=hi[k])
okx&=~np.isin(combs[:,1],[29,30,31]); okx&=combs[:,4]!=8; okx&=~np.isin(combs[:,5],[12,14])
MASK=np.empty(ND,np.int64); BOUND=np.zeros(ND,bool); MM=np.empty((ND,8),np.int16)
for c in range(1,8):
    zz=7*crank+(c-1); MASK[zz]=cm
    j=(combs<c).sum(1); BOUND[zz]=okx&(combs[:,3]>=c)&(j<=3)
    Y=np.sort(np.c_[combs,np.full(NC,c)],axis=1)
    MM[zz]=np.c_[Y[:,0]-1,np.diff(Y,axis=1),37-Y[:,6]]
print(f"|S_bounded mask| = {BOUND.sum():,} of {ND:,}",flush=True)
for r in R: assert BOUND[r["z"]], "a record outside the bounded mask"
IDX=np.flatnonzero(BOUND); MMb=MM[IDX].astype(np.float64); PHI=np.c_[MMb,MMb**2]; MASKb=MASK[IDX]; ZB=IDX
pos={int(v):i for i,v in enumerate(IDX[np.isin(IDX,z)])}
del MM,MASK,combs
mk=[sum(1<<(v-1) for v in r["x"]) for r in R]
phi_s=lambda i: np.array(mvec(R[i]["x"],R[i]["C"])+[v*v for v in mvec(R[i]["x"],R[i]["C"])],dtype=np.int64)
def nbr(t):
    keep=np.bitwise_count(MASKb & mk[t])>=1
    keep[pos[z[t]]]=False
    return keep
def fit(train,tlimit,max_iter=300):
    w=[z3.Real(f"w{i}") for i in range(16)]; s=z3.Solver(); t0=time.time()
    for it in range(max_iter):
        if time.time()-t0>tlimit: return "undecided (time)",None,it
        if s.check()!=z3.sat: return "infeasible",None,it
        mdl=s.model(); wf=np.array([float(Fraction(str(mdl.eval(v,model_completion=True).as_fraction()))) for v in w])
        sc=PHI@wf; added=0
        for t in train:
            tgt=pos[z[t+1]]; st=sc[tgt]; m=nbr(t); m[tgt]=False
            viol=np.flatnonzero(m&(sc>=st-1+1e-9))
            if len(viol):
                for y in viol[np.argsort(-sc[viol])[:30]]:
                    d=phi_s(t+1)-np.r_[PHI[y,:8],PHI[y,:8]**2].astype(np.int64)
                    s.add(z3.Sum([w[i]*int(d[i]) for i in range(16)])>=1); added+=1
        if added==0: return "feasible",wf,it
    return "undecided (iterations)",None,max_iter
def predict(t,wf):
    sc=PHI@wf; cand=np.flatnonzero(nbr(t)); best=sc[cand].max(); top=cand[sc[cand]>=best-1e-9]
    return int(ZB[top].min())==z[t+1]
TR=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
def bcls(t):
    r=TR[t]
    if r['nominal']=='1': return 'nominal '+r['class']
    return 'shifted/'+r['cls_n1']
inN=g.NB["N_J1 (|x cap x_t| >= 1)"]; cov=[t for t in range(T) if inN(t,t+1)]
cls=collections.defaultdict(list)
for t in cov: cls[bcls(t)].append(t)
print(f"N_J1 coverage: {len(cov)} of {T} steps",flush=True)
TL=float(sys.argv[1]) if len(sys.argv)>1 else 3600
for c,ix in sorted(cls.items(),key=lambda kv:len(kv[1])):
    adj={t:[s for s in ix if s!=t and g.ST[s+1]!=g.ST[t+1] and inN(t,s+1)] for t in ix}
    cyc=[x for x in g.sccs(ix,adj) if len(x)>1]
    line=f"class {c:28s} steps {len(ix):4d}  revealed-preference cycles: {len(cyc)} (SCC sizes {[len(x) for x in cyc]})"
    if cyc: print(line+"  -> no utility of any form rationalises this class (stage A)",flush=True); continue
    stA,_,itA=fit(ix,TL)
    tr=[t for t in ix if t+1<=1400]; te=[t for t in ix if t+1>1400]
    stB,wf,itB=fit(tr,TL) if tr and te else ("no split",None,0)
    ok=sum(predict(t,wf) for t in te) if wf is not None else 0
    print(line+f"  | all steps: {stA} ({itA} rounds) | train {len(tr)}: {stB}; test {len(te)} correct {ok}",flush=True)
