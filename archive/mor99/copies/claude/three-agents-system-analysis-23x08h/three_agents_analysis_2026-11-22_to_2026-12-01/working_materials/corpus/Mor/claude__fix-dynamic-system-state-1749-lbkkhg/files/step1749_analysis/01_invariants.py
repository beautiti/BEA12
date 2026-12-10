#!/usr/bin/env python3
"""Exceptionless deterministic invariants on the 1,748 transitions of S11.
Keeps only conditions that hold in 1748/1748 with no exception."""
import json, itertools, collections, numpy as np
NA=37
R=json.load(open("s11.json")); n=len(R)
def mvec(x,C):
    Y=sorted(list(x)+[C]); return [Y[0]-1]+[Y[i+1]-Y[i] for i in range(6)]+[NA-Y[6]]
M=np.array([mvec(r["x"],r["C"]) for r in R],dtype=np.int64)
assert (M.sum(1)==36).all(), "Sigma m = 36 must hold on every state"
C=np.array([r["C"] for r in R]); rk=np.array([r["rank"] for r in R]); z=np.array([r["z"] for r in R])
j=np.array([sum(1 for v in r["x"] if v<r["C"]) for r in R])
V=M[1:]-M[:-1]; dz=z[1:]-z[:-1]; dr=rk[1:]-rk[:-1]; dC=C[1:]-C[:-1]
print("=== A. invariants on the step vector v_n = m_(n+1) - m_n, over all 1,748 steps")
print("steps:",len(V))
print("  Sigma v = 0                 :", bool((V.sum(1)==0).all()))
print("  v != 0                      :", bool((np.abs(V).sum(1)>0).all()))
print("  ||v||_1  range              :", int(np.abs(V).sum(1).min()),"..",int(np.abs(V).sum(1).max()))
print("  ||v||_inf range             :", int(np.abs(V).max(1).min()),"..",int(np.abs(V).max(1).max()))
print("  nonzero coords distribution :", dict(sorted(collections.Counter((V!=0).sum(1)).items())))
print("\n=== B. global step cone over all 1,748 steps")
U=V[:,:7]
print("  affine rank in V_0 :", int(np.linalg.matrix_rank(U.astype(float))),"of 7")
rng=np.random.default_rng(0); found=0; tested=0
for _ in range(4000):
    a=rng.integers(-9,10,7)
    if not a.any(): continue
    tested+=1
    s=U@a
    if (s>0).sum()==0 or (s<0).sum()==0: found+=1
print(f"  random integer half-spaces tested: {tested}")
print(f"  half-spaces with all steps on one side: {found}")
print(f"  => the step cone spans all of V_0: {found==0}")
print("\n=== C. exceptionless congruences on v,  m = 2..37")
hits=[]
for m in range(2,38):
    for i in range(8):
        s={int(t)%m for t in V[:,i]}
        if len(s)==1: hits.append(f"v_{i} = {s.pop()} (mod {m})")
    s={int(t)%m for t in (V@np.arange(8))}
    if len(s)==1: hits.append(f"sum i*v_i = {s.pop()} (mod {m})")
print("  found:",len(hits))
for h in hits: print("   ",h)
print("\n=== D. exceptionless bounds on the derived quantities")
print(f"  dz    in [{int(dz.min()):,} , {int(dz.max()):,}]   |dz|    >= {int(np.abs(dz).min()):,}")
print(f"  drank in [{int(dr.min()):,} , {int(dr.max()):,}]   |drank| >= {int(np.abs(dr).min()):,}")
print(f"  dC    in [{int(dC.min())} , {int(dC.max())}]")
print("  dz = dC (mod 7) on every step :", bool(((dz-dC)%7==0).all()))
print("  j <= 3 on every state         :", bool((j<=3).all()))
eq=[i for i in range(len(V)) if j[i]==j[i+1]]
L=lambda i: int(np.abs(np.array(R[i+1]["x"])-np.array(R[i]["x"])).sum())+abs(C[i+1]-C[i])
print(f"  j_n = j_(n+1) steps: {len(eq)} ; of them with ||v||_1 == L1(x)+|dC| : "
      f"{sum(1 for i in eq if int(np.abs(V[i]).sum())==L(i))}")
