"""Exact solvers used by the LOCKED modules (copied from EXT/p3ext.py so that importing them runs nothing else)."""
import itertools
def isprime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for p,e in factor(n).items(): ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds)
def det4(m):
    m=[r[:] for r in m]; n=4; prev=1; sign=1
    for k in range(n-1):
        if m[k][k]==0:
            sw=next((i for i in range(k+1,n) if m[i][k]!=0),None)
            if sw is None: return 0
            m[k],m[sw]=m[sw],m[k]; sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n): m[i][j]=(m[i][j]*m[k][k]-m[i][k]*m[k][j])//prev
        prev=m[k][k]
    return sign*m[n-1][n-1]
def solve_mod_p(A,b,p,maxfree=3):
    n=len(A[0]); Mx=[[v%p for v in r]+[bb%p] for r,bb in zip(A,b)]; piv=[]; r=0
    for c in range(n):
        k=next((i for i in range(r,len(Mx)) if Mx[i][c]),None)
        if k is None: continue
        Mx[r],Mx[k]=Mx[k],Mx[r]; iv=pow(Mx[r][c],-1,p); Mx[r]=[(v*iv)%p for v in Mx[r]]
        for i in range(len(Mx)):
            if i!=r and Mx[i][c]: f=Mx[i][c]; Mx[i]=[(a-f*bb)%p for a,bb in zip(Mx[i],Mx[r])]
        piv.append(c); r+=1
    if any(not any(row[:-1]) and row[-1] for row in Mx): return []
    free=[c for c in range(n) if c not in piv]
    if len(free)>maxfree: return None
    sols=[]
    for vals in itertools.product(range(p),repeat=len(free)):
        u=[0]*n
        for c,v in zip(free,vals): u[c]=v
        for i,c in enumerate(piv): u[c]=(Mx[i][-1]-sum(Mx[i][fc]*u[fc] for fc in free))%p
        sols.append(u)
    return sols
def solve_mod_pe(A,b,p,e,cap=64):
    sols=solve_mod_p(A,b,p)
    if sols is None: return None
    pk=p
    for k in range(1,e):
        new=[]
        for s in sols:
            res=[(bb-sum(a*u for a,u in zip(row,s))) for row,bb in zip(A,b)]
            if any(r_%pk for r_ in res): continue
            ts=solve_mod_p(A,[r_//pk for r_ in res],p)
            if ts is None: return None
            new+=[[(si+pk*ti)%(pk*p) for si,ti in zip(s,t)] for t in ts]
            if len(new)>cap: return None
        sols=new; pk*=p
    return sols
def solve_mod_M(A,b,Mod):
    parts=[]
    for p,e in factor(Mod).items():
        s=solve_mod_pe(A,b,p,e)
        if s is None: return None
        if not s: return []
        parts.append((p**e,s))
    sols=[[0]*len(A[0])]; mod=1
    for q,ss in parts:
        new=[]
        for u in sols:
            for v in ss: new.append([ui+mod*(((vi-ui)*pow(mod,-1,q))%q) for ui,vi in zip(u,v)])
        sols=new; mod*=q
        if len(sols)>256: return None
    return sols
