#!/usr/bin/env python3
"""Active facets of P_128 at every observed state, over all 1,749 states / 1,748 transitions.
Input: P128_facets.csv  (128 rows: a0..a6, b  with  a.(m0..m6) <= b),  s11.json."""
import json, csv, collections, numpy as np
NA=37
R=json.load(open("s11.json")); n=len(R)
def mvec(x,C):
    Y=sorted(list(x)+[C]); return [Y[0]-1]+[Y[i+1]-Y[i] for i in range(6)]+[NA-Y[6]]
M=np.array([mvec(r["x"],r["C"]) for r in R],dtype=np.int64)
rows=[]
with open("P128_facets.csv") as fh:
    next(fh)
    for line in fh:
        line=line.strip()
        if not line: continue
        rows.append([int(t) for t in line.split(",")])
A=np.array([r[:7] for r in rows],dtype=np.int64); b=np.array([r[7] for r in rows],dtype=np.int64)
print("facets loaded:",A.shape, "b:",b.shape)
P=M[:,:7]@A.T                                  # 1749 x 128
slack=b[None,:]-P                              # >= 0 means satisfied
print("every observed state satisfies all 128 inequalities:", bool((slack>=0).all()))
act=(slack==0)
cnt=act.sum(1)
print("\n=== active facets per state (slack == 0)")
print("  distribution of |A(m_n)| :", dict(sorted(collections.Counter(cnt.tolist()).items())))
print("  states with >=1 active facet :", int((cnt>0).sum()), "of", n)
print("  states strictly interior     :", int((cnt==0).sum()), "of", n)
print("\n=== how often each facet is active")
per=act.sum(0)
nz=[(int(i),int(v)) for i,v in enumerate(per) if v>0]
print("  facets ever active :", len(nz), "of 128")
for i,v in sorted(nz,key=lambda t:-t[1]): print(f"     facet {i:3d} active in {v:5d} states")
print("\n=== minimum slack per state")
ms=slack.min(1)
print("  min slack distribution (first 12):", dict(sorted(collections.Counter(ms.tolist()).items())[:12]))
print(f"  overall min {int(ms.min())}  max {int(ms.max())}  median {int(np.median(ms))}")
print("\n=== the last state m_1748")
print("  m_1748 =", M[n-1].tolist())
print("  active facets:", np.flatnonzero(act[n-1]).tolist())
print("  min slack    :", int(ms[n-1]))
np.save("slack.npy", slack)
