#!/usr/bin/env python3
"""Is  min_r slack_r(m) <= 3  an exceptionless invariant of the observed states,
and how much of S satisfies it?  Enumerates all of D = Delta x {1..7}."""
import json, itertools, numpy as np
from math import comb
NA,K=37,7
rows=[]
with open("P128_facets.csv") as fh:
    next(fh)
    for line in fh:
        line=line.strip()
        if line: rows.append([int(t) for t in line.split(",")])
A=np.array([r[:7] for r in rows],dtype=np.int32); b=np.array([r[7] for r in rows],dtype=np.int32)

combs=np.array(list(itertools.combinations(range(1,NA+1),6)),dtype=np.int64)
print("enumerating D ...")
mins=np.empty(len(combs)*K,dtype=np.int32)
for c in range(1,K+1):
    Y=np.sort(np.c_[combs,np.full(len(combs),c)],axis=1)
    m=np.c_[Y[:,0]-1,np.diff(Y,axis=1),NA-Y[:,6]][:,:7].astype(np.int32)
    s=(b[None,:]-m@A.T)
    mins[(c-1)*len(combs):c*len(combs)]=s.min(1)
    print(f"  C={c} done")
print("\n=== min_r slack_r over all of D")
print("  |D| =",len(mins))
print("  states violating P_128 (min slack < 0):", int((mins<0).sum()))
import collections
cnt=collections.Counter(mins.tolist())
print("  distribution of min slack (value: count), first 15:")
for v,k in sorted(cnt.items())[:15]: print(f"     {v:4d} : {k:12,}  ({100*k/len(mins):7.4f}%)")
print(f"  max min-slack over D : {int(mins.max())}")
for t in (0,1,2,3,4,5):
    c=int((mins<=t).sum())
    print(f"  states with min slack <= {t} : {c:12,}  ({100*c/len(mins):7.4f}% of D)")
print("\n=== comparison with the 1,749 observed states")
print("  observed max min-slack : 3")
c3=int((mins<=3).sum())
print(f"  D states with min slack <= 3 : {c3:,}  ({100*c3/len(mins):.4f}% of D)")
print(f"  narrowing factor if 'min slack <= 3' is imposed : {len(mins)/c3:.4f}")
np.save("minslack_D.npy",mins)
