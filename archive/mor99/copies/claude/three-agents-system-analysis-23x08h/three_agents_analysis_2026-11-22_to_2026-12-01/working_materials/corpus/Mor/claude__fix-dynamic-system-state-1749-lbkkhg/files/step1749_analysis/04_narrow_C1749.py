#!/usr/bin/env python3
"""Narrow C_1749 by the exceptionless invariants found in 01_invariants.py.
Enumerates all of D and applies each invariant cumulatively."""
import json, itertools, numpy as np
from math import comb
NA,K=37,7
R=json.load(open("s11.json")); n=len(R)
def mvec(x,C):
    Y=sorted(list(x)+[C]); return [Y[0]-1]+[Y[i+1]-Y[i] for i in range(6)]+[NA-Y[6]]
base=np.array(mvec(R[-1]["x"],R[-1]["C"]),dtype=np.int64)
z48=R[-1]["z"]; rk48=R[-1]["rank"]; C48=R[-1]["C"]
print("m_1748 =",base.tolist()," sum",int(base.sum()))
print(f"z_1748 = {z48:,}  rank_1748 = {rk48:,}  C_1748 = {C48}")
combs=np.array(list(itertools.combinations(range(1,NA+1),6)),dtype=np.int64)
rank=np.zeros(len(combs),dtype=np.int64)
for k in range(1,7):
    tbl=np.array([comb(v-1,k) if v>=1 else 0 for v in range(0,NA+2)],dtype=np.int64)
    rank+=tbl[combs[:,k-1]]
mm=np.empty((len(combs)*K,8),dtype=np.int16); zz=np.empty(len(combs)*K,dtype=np.int64)
rr=np.empty(len(combs)*K,dtype=np.int64); cc=np.empty(len(combs)*K,dtype=np.int8)
jj=np.empty(len(combs)*K,dtype=np.int8)
for c in range(1,K+1):
    Y=np.sort(np.c_[combs,np.full(len(combs),c)],axis=1)
    m=np.c_[Y[:,0]-1,np.diff(Y,axis=1),NA-Y[:,6]]
    sl=slice((c-1)*len(combs),c*len(combs))
    mm[sl]=m.astype(np.int16); zz[sl]=K*rank+(c-1); rr[sl]=rank; cc[sl]=c; jj[sl]=(combs<c).sum(1)
v=mm.astype(np.int32)-base.astype(np.int32)
l1=np.abs(v).sum(1); linf=np.abs(v).max(1); nnz=(v!=0).sum(1)
dC=cc.astype(np.int32)-C48; drk=rr-rk48; dz=zz-z48
steps=[("||v||_1 in [6,60]",(l1>=6)&(l1<=60)),
       ("||v||_inf in [2,26]",(linf>=2)&(linf<=26)),
       ("nnz(v) in [4,8]",(nnz>=4)&(nnz<=8)),
       ("j <= 3",jj<=3),
       ("dC in [-6,6]",(dC>=-6)&(dC<=6)),
       ("|drank| in [287,2312724]",(np.abs(drk)>=287)&(np.abs(drk)<=2312724)),
       ("|dz| in [2009,16189066]",(np.abs(dz)>=2009)&(np.abs(dz)<=16189066)),
       ("dz = dC (mod 7)",((dz-dC)%7)==0)]
print(f"\n{'invariant':28s} {'alone':>14s} {'cumulative':>14s} {'% of D':>10s}")
cum=np.ones(len(zz),dtype=bool)
for nm,mask in steps:
    cum&=mask
    print(f"{nm:28s} {int(mask.sum()):14,} {int(cum.sum()):14,} {100*cum.sum()/len(zz):9.4f}%")
print(f"\n|C_1749| = {int(cum.sum()):,}   of |D| = {len(zz):,}   factor {len(zz)/cum.sum():.4f}")
