#!/usr/bin/env python3
"""Order-3 affine recurrence over Z_m:
   z_(n+1) = a*z_n + b*z_(n-1) + c*z_(n-2) + d   (mod m)
Exhaustive over (a,b,c,d) for every prime power of |D| = 2^4*3*7^2*11*17*37,
globally and inside each of the 22 time classes."""
import json, itertools, collections, numpy as np
R=json.load(open("s11.json")); n=len(R)
z=np.array([r["z"] for r in R],dtype=np.int64)
phi=np.array([r["phi"] for r in R]); D=np.array([0]+[R[i]["Delta"] for i in range(1,n)])
idx=np.arange(3,n)                       # predict z[i] from z[i-1],z[i-2],z[i-3]
Y=z[idx]; A1=z[idx-1]; A2=z[idx-2]; A3=z[idx-3]
cls=np.array([(phi[i-1]*7+phi[i])*8+D[i]//7 for i in idx])
print(f"equations available: {len(Y)}  (n = 3..{n-1})")
MODS=[2,3,4,7,8,9,11,16,17,37,49]
def search(mask,label,mod_list=MODS):
    y=Y[mask]%1; 
    out=[]
    for m in mod_list:
        yy=(Y[mask]%m).astype(np.int32); a1=(A1[mask]%m).astype(np.int32)
        a2=(A2[mask]%m).astype(np.int32); a3=(A3[mask]%m).astype(np.int32)
        k=len(yy)
        if k<4: continue
        probe=min(10,k)
        sols=0; first=None
        for a in range(m):
            for b in range(m):
                for c in range(m):
                    r=(yy[:probe]-a*a1[:probe]-b*a2[:probe]-c*a3[:probe])%m
                    if r.min()!=r.max(): continue
                    d=int(r[0])
                    full=(yy-a*a1-b*a2-c*a3-d)%m
                    if full.max()==0:
                        sols+=1
                        if first is None: first=(a,b,c,d)
        out.append((m,k,sols,first))
    return out
print("\n=== global, all equations")
print(f"{'m':>4s} {'eqs':>6s} {'solutions':>10s}  first (a,b,c,d)")
for m,k,s,f in search(np.ones(len(Y),bool),"global"):
    print(f"{m:4d} {k:6d} {s:10d}  {f}")
print("\n=== per time class  c = (phi_n, phi_(n+1), w)")
cc=collections.Counter(cls.tolist())
NAM=['Tue','Wed','Thu','Fri','Sat','Sun','Mon']
print(f"{'class':18s} {'eqs':>5s} " + " ".join(f"m={m:<4d}" for m in MODS))
for c,_ in cc.most_common():
    mask=(cls==c); k=int(mask.sum())
    if k<8: continue
    res=search(mask,"")
    p=(c//8)//7; q=(c//8)%7; w=c%8
    print(f"{NAM[p]+'->'+NAM[q]+',w='+str(w):18s} {k:5d} " + " ".join(f"{s:<6d}" for _,_,s,_ in res))
