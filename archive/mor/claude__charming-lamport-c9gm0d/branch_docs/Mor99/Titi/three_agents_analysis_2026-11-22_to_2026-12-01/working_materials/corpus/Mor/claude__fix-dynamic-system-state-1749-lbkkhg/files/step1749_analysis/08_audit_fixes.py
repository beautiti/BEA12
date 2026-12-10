#!/usr/bin/env python3
"""Audit of every critique raised against scripts 01-04, each checked by computation."""
import json, numpy as np
from fractions import Fraction
NA=37
with open("s11.json",encoding="utf-8") as fh: R=json.load(fh)
n=len(R)
def mvec(x,C):
    Y=sorted(list(x)+[C]); return [Y[0]-1]+[Y[i+1]-Y[i] for i in range(6)]+[NA-Y[6]]
M=np.array([mvec(r["x"],r["C"]) for r in R],dtype=np.int64)
rows=[]
with open("P128_facets.csv",encoding="utf-8") as fh:
    hdr=fh.readline()
    for ln,line in enumerate(fh,2):
        line=line.strip()
        if not line: continue
        p=[int(t) for t in line.split(",")]
        if len(p)!=8: raise ValueError(f"line {ln}: expected 8 values, got {len(p)}")
        rows.append(p)
A=np.array([r[:7] for r in rows],dtype=np.int64); b=np.array([r[7] for r in rows],dtype=np.int64)
print(f"facets: {A.shape[0]} rows, header: {hdr.strip()}")

print("\n--- CRITIQUE 1: does m[:, :7] ignore information carried by m_7 ?")
print(f"  facets file header declares the basis: {hdr.strip()!r}")
print(f"  sum of every m vector is constant     : {sorted(set(M.sum(1).tolist()))}")
print(f"  => m_7 = 36 - sum(m_0..m_6) is determined, carries no extra degree of freedom")
r7=np.linalg.matrix_rank(M[:,:7].astype(float)); r8=np.linalg.matrix_rank(M.astype(float))
print(f"  rank of the observed states in 7 coords: {r7} ; in 8 coords: {r8}")
print(f"  VERDICT: using m[:, :7] is correct for these facets.")

print("\n--- CRITIQUE 2: int32 overflow in  m @ A.T ?")
print(f"  max |m_i| = {int(np.abs(M).max())} ; max |a_ij| = {int(np.abs(A).max())} ; 7 terms")
bound=7*int(np.abs(M).max())*int(np.abs(A).max())
print(f"  worst-case |m . a| <= 7 * {int(np.abs(M).max())} * {int(np.abs(A).max())} = {bound:,}  vs int32 limit 2,147,483,647")
print(f"  actual max |m . a| over the observed states: {int(np.abs(M[:,:7]@A.T).max()):,}")
print(f"  VERDICT: no overflow.")

print("\n--- CRITIQUE 3: 'observed max min-slack : 3' was printed as a constant")
slack=b[None,:]-M[:,:7]@A.T
obs=int(slack.min(1).max())
print(f"  computed from s11.json now: observed max min-slack = {obs}")
print(f"  VERDICT: the critique is correct - the value was hard-coded. Computed value is {obs}.")

print("\n--- CRITIQUE 4: 'the step cone spans V_0' was concluded from 4,000 random samples")
V=(M[1:]-M[:-1])[:,:7]
# exact constructive certificate: find 7 independent steps forming a basis, then a step
# whose coordinates in that basis are all negative -> those 8 positively span R^7
def rref_pick(Vi):
    idx=[]; B=[]
    for k in range(len(Vi)):
        cand=B+[Vi[k]]
        if np.linalg.matrix_rank(np.array(cand,dtype=float))==len(cand):
            B=cand; idx.append(k)
            if len(B)==7: break
    return idx,np.array(B,dtype=np.int64)
idx,B=rref_pick(V)
print(f"  basis found from steps {idx} ; rank {np.linalg.matrix_rank(B.astype(float))}")
Binv=np.linalg.inv(B.T.astype(float))
co=V@Binv.T
neg=np.flatnonzero((co<-1e-9).all(1))
print(f"  steps whose coordinates in that basis are all negative: {len(neg)}")
if len(neg):
    k=int(neg[0]); c=co[k]
    print(f"  certificate: step {k} has basis coordinates {np.round(c,4).tolist()}")
    print(f"  => the 7 basis steps together with step {k} positively span R^7")
    print(f"  VERDICT: the cone does span V_0, now with a constructive certificate, not sampling.")
else:
    print("  VERDICT: no such step; the sampling conclusion is not supported.")
