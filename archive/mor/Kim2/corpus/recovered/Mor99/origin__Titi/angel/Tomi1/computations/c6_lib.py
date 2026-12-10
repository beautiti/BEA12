# tomi1 library for computation C6 (exact algebra only; no randomness)
import csv,datetime
from fractions import Fraction
from math import gcd
D=lambda s:datetime.date.fromisoformat(s)
WD=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
def load(path):
    rows=list(csv.DictReader(open(path))); rows.sort(key=lambda r:r['date'])
    out=[]
    for r in rows:
        x=tuple(int(r[c]) for c in 'QWERTy'); C=int(r['Abc']); N=int(r['N_A']); K=int(r['K'])
        out.append(dict(date=r['date'],id=int(r['id']),seg=r['segment'],N=N,K=K,x=x,C=C,
            rank=int(r['rank']),z=int(r['z=K*rank+d']),wd=WD[D(r['date']).weekday()]))
    for i,r in enumerate(out):
        r['h']=(D(r['date'])-D(out[i-1]['date'])).days if i else None
        y=sorted(list(r['x'])+[r['C']]); r['m']=tuple([y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[r['N']-y[6]])
        r['g']=tuple([r['x'][0]-1]+[r['x'][i]-r['x'][i-1] for i in range(1,6)]+[r['N']-r['x'][5]])
        r['j']=sum(v<r['C'] for v in r['x'])
    return out
def lcg_gcd(z):
    t=[z[i+1]-z[i] for i in range(len(z)-1)]; g=0
    for i in range(len(t)-2): g=gcd(g,t[i+2]*t[i]-t[i+1]**2)
    return g
def det(M):
    M=[[Fraction(v) for v in row] for row in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return int(d)
def qcg_G2(z):
    g=0
    for i in range(len(z)-4):
        M=[[z[k]**2,z[k],1,z[k+1]] for k in range(i,i+4)]
        g=gcd(g,det(M))
    return g
def qcg_solvable_mod(z,M):
    # brute force over Z/M (only for small M)
    pairs=set((a%M,b%M) for a,b in zip(z,z[1:]))
    for a2 in range(M):
        for a1 in range(M):
            for c in range(M):
                if all((a2*u*u+a1*u+c)%M==v for u,v in pairs): return (a2,a1,c)
    return None
def affine_consistent(A,B,p=None):
    """exists matrix L, vector b with B_n = L A_n + b for all n (over Q if p None, else GF(p))?
    returns number of target coordinates that are consistent (all must be for existence)."""
    na=len(A[0])+1; nb=len(B[0])
    if p is None: R=[[Fraction(v) for v in list(a)+[1]+list(b)] for a,b in zip(A,B)]
    else: R=[[v%p for v in list(a)+[1]+list(b)] for a,b in zip(A,B)]
    row=0
    for c in range(na):
        piv=next((r for r in range(row,len(R)) if R[r][c]!=0),None)
        if piv is None: continue
        R[row],R[piv]=R[piv],R[row]
        inv=(1/R[row][c]) if p is None else pow(R[row][c],p-2,p)
        R[row]=[(v*inv) if p is None else (v*inv)%p for v in R[row]]
        for r in range(len(R)):
            if r!=row and R[r][c]!=0:
                f=R[r][c]
                R[r]=[(u-f*w) if p is None else (u-f*w)%p for u,w in zip(R[r],R[row])]
        row+=1
    bad=set()
    for r in range(row,len(R)):
        for k in range(nb):
            if R[r][na+k]!=0: bad.add(k)
    return nb-len(bad), row
def gf2_affine(zs,zt,b):
    """exists affine L over GF(2) on b-bit vectors with bits(zt)=L bits(zs)+c? returns #consistent output bits"""
    rows=[]
    for u,v in zip(zs,zt): rows.append(((u<<1)|1, v))
    basis={}  # pivot bit -> (vec,target)
    bad=0
    for vec,t in rows:
        while vec:
            hb=vec.bit_length()-1
            if hb in basis: bv,bt=basis[hb]; vec^=bv; t^=bt
            else: basis[hb]=(vec,t); break
        if vec==0: bad|=t
    return b-bin(bad).count('1'), len(basis)
def matching(cand):
    """cand: dict a -> set of b. perfect matching exists? (Kuhn)"""
    match={}
    def aug(a,seen):
        for b in cand[a]:
            if b in seen: continue
            seen.add(b)
            if b not in match or aug(match[b],seen): match[b]=a; return True
        return False
    return all(aug(a,set()) for a in cand)
def perm_exists(pairs,U):
    """exists bijection s of U with s(X)=Y for all (X,Y) in pairs?"""
    cand={a:set(U) for a in U}
    for X,Y in pairs:
        X=set(X);Y=set(Y)
        for a in U:
            cand[a]&= Y if a in X else (set(U)-Y)
    empty=sum(1 for a in U if not cand[a])
    if empty: return False,empty
    return matching(cand),0
def coordperm_exists(pairs,n):
    cand={i:set(range(n)) for i in range(n)}
    for a,b in pairs:
        for i in range(n): cand[i]={j for j in cand[i] if b[i]==a[j]}
    empty=sum(1 for i in range(n) if not cand[i])
    if empty: return False,empty
    return matching(cand),0
def bm(s,p):
    C=[1];B=[1];L=0;m=1;b=1
    for n in range(len(s)):
        d=s[n]
        for i in range(1,L+1): d=(d+C[i]*s[n-i])%p
        if d==0: m+=1; continue
        T=C[:]; coef=d*pow(b,p-2,p)%p
        C=C+[0]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]=(C[i+m]-coef*B[i])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return L
def fd_contradictions(keys,vals):
    seen={};bad=set()
    for k,v in zip(keys,vals):
        if k in seen and seen[k]!=v: bad.add(k)
        seen.setdefault(k,v)
    return len(bad),len(seen)
