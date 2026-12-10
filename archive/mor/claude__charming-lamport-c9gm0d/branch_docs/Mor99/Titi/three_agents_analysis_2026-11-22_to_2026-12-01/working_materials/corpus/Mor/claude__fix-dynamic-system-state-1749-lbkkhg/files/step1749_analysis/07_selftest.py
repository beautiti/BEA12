#!/usr/bin/env python3
"""Positive controls for the search code.  Plants known laws in synthetic data
and checks that the same search routines recover them."""
import numpy as np, itertools, collections
ok=lambda b: "PASS" if b else "FAIL"

print("="*70)
print("TEST 1  order-3 affine recurrence search  (the routine used in 06)")
print("="*70)
def search_rec(Y,A1,A2,A3,m):
    yy=Y%m; a1=A1%m; a2=A2%m; a3=A3%m; sols=[]
    probe=min(10,len(yy))
    for a in range(m):
        for b in range(m):
            for c in range(m):
                r=(yy[:probe]-a*a1[:probe]-b*a2[:probe]-c*a3[:probe])%m
                if r.min()!=r.max(): continue
                d=int(r[0])
                if ((yy-a*a1-b*a2-c*a3-d)%m).max()==0: sols.append((a,b,c,d))
    return sols
for (m,A,B,C,Dd) in [(49,3,5,2,11),(7,2,0,6,3),(16,9,4,13,7),(37,30,1,22,5)]:
    N=1746; rng=np.random.default_rng(1)
    z=list(rng.integers(0,m,3).tolist())
    for i in range(N): z.append((A*z[-1]+B*z[-2]+C*z[-3]+Dd)%m)
    z=np.array(z,dtype=np.int64)
    Y=z[3:]; A1=z[2:-1]; A2=z[1:-2]; A3=z[0:-3]
    s=search_rec(Y,A1,A2,A3,m)
    print(f"  m={m:3d}  planted (a,b,c,d)=({A},{B},{C},{Dd})  -> found {len(s)} solution(s)"
          f"  contains planted: {ok((A,B,C,Dd) in s)}")

print("\n  negative control: pure noise, no law planted")
for m in (7,16,49):
    rng=np.random.default_rng(2); z=rng.integers(0,m,1749).astype(np.int64)
    s=search_rec(z[3:],z[2:-1],z[1:-2],z[0:-3],m)
    print(f"  m={m:3d}  random sequence -> found {len(s)} solution(s)   {ok(len(s)==0)}")

print("\n"+"="*70)
print("TEST 2  exceptionless congruence scan  (the routine used in 01)")
print("="*70)
def scan_cong(V):
    hits=[]
    for m in range(2,38):
        for i in range(V.shape[1]):
            s={int(t)%m for t in V[:,i]}
            if len(s)==1: hits.append((i,m,s.pop()))
    return hits
rng=np.random.default_rng(3)
V=rng.integers(-20,21,(1748,8))
V[:,3]=(V[:,3]//5)*5+2                      # plant  v_3 = 2 (mod 5)
h=scan_cong(V)
print(f"  planted: v_3 = 2 (mod 5)   -> found {len(h)} congruence(s): {h[:4]}")
print(f"  contains the planted one: {ok((3,5,2) in h)}")
V2=rng.integers(-20,21,(1748,8))
print(f"  negative control, no plant -> found {len(scan_cong(V2))}   {ok(len(scan_cong(V2))==0)}")

print("\n"+"="*70)
print("TEST 3  pipeline against facts independently recorded in the repository")
print("="*70)
from math import comb
import json
NA,K=37,7
combs=np.array(list(itertools.combinations(range(1,NA+1),6)),dtype=np.int64)
POW=(37**np.arange(8)).astype(np.int64); codes=[]
for c in range(1,K+1):
    Y=np.sort(np.c_[combs,np.full(len(combs),c)],axis=1)
    m=np.c_[Y[:,0]-1,np.diff(Y,axis=1),NA-Y[:,6]]
    codes.append(m@POW)
S=np.unique(np.concatenate(codes))
print(f"  |D| = 7*C(37,6)            computed {7*comb(37,6):,}   repo 16,273,488   {ok(7*comb(37,6)==16273488)}")
print(f"  |S| = |Phi(D)|             computed {len(S):,}   repo 10,898,616   {ok(len(S)==10898616)}")
R=json.load(open("s11.json"))
print(f"  S11 records                computed {len(R):,}        repo 1,749        {ok(len(R)==1749)}")
print(f"  first S11 date             computed {R[0]['date']}  repo 2011-03-05   {ok(R[0]['date']=='2011-03-05')}")
print(f"  z = 7*rank+(C-1) all       {ok(all(r['z']==7*r['rank']+r['C']-1 for r in R))}")
