"""P3-ext.1 and P3-ext.3 on S11 with the LOCKED regime partition (civil phi of n+1: TUE / SAT / SHIFTED_OTHER).
Controls are those of EXT/exact_spec.py (passed in document 12): P3-ext.1 two-regime planted LCG mod 2,324,784 with unique (a,c);
P3-ext.3 Xorshift24 and LFSR24 with exact matrix and minimal polynomial on 24/24 bits. They are re-run here, unchanged."""
import sys, random
sys.path.insert(0,'/home/user/Mor/unified_units/EXT')
from common_ext import *
from math import gcd
import importlib.util
sp=importlib.util.spec_from_file_location('S','/home/user/Mor/unified_units/LOCKED/solvers.py'); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
PHI=[int(h['phi(Sun=0)']) for h in H]
REG={'TUE':[t for t in range(N) if PHI[t+1]==2],'SAT':[t for t in range(N) if PHI[t+1]==6],'SHIFTED_OTHER':[t for t in range(N) if PHI[t+1] not in (2,6)],'all':list(range(N))}
def consec_gcd(pr):
    g=0
    for i in range(len(pr)-3):
        (xa,ya),(xb,yb),(xc,yc),(xd,yd)=pr[i:i+4]; g=gcd(g,abs((ya-yb)*(xc-xd)-(yc-yd)*(xa-xb)))
    return g
def lcg_M(pr):
    g=consec_gcd(pr); mx=max(max(p) for p in pr)
    for d in sorted([d for d in S.divisors(g) if d>mx],reverse=True) if g else []:
        s=S.solve_mod_M([[x,1] for x,_ in pr],[v for _,v in pr],d)
        if s: return g,d,s
    return g,None,None
out=[];P=out.append; rnd=random.Random(99)
# --- P3-ext.1 control (same construction as exact_spec.py)
Mc=2324784
def unit():
    a=rnd.randrange(Mc)
    while gcd(a,Mc)!=1: a=rnd.randrange(Mc)
    return a
a1,c1,a2,c2=unit(),rnd.randrange(Mc),unit(),rnd.randrange(Mc)
tue=set(REG['TUE']); y=[rnd.randrange(Mc)]
for t in range(N): y.append(((a1 if t in tue else a2)*y[-1]+(c1 if t in tue else c2))%Mc)
ok1=True
for nm,ts,(aa,cc) in (('TUE',REG['TUE'],(a1,c1)),('לא TUE',[t for t in range(N) if t not in tue],(a2,c2))):
    g,d,s=lcg_M([(y[t],y[t+1]) for t in ts]); h= d==Mc and s==[[aa,cc]]; ok1&=h
    P(f'- **ביקורת P3-ext.1, {nm}:** gcd = {g}. ‏M = {d}. ‏(a, c) יחיד: {h}.')
P(f'- **בקרת P3-ext.1:** {"עברה" if ok1 else "נכשלה"}.')
if ok1:
    P('| משטר | מעברים | gcd (רביעיות עוקבות) | M עקבי > max z |'); P('|---|---|---|---|')
    for r,ts in REG.items():
        g,d,_=lcg_M([(Z[t],Z[t+1]) for t in ts]); P(f'| {r} | {len(ts)} | {g} | {d if d else "אין"} |')
# --- P3-ext.3 control + real
MASK=(1<<24)-1
def xorshift24(v): v^=(v<<7)&MASK; v^=v>>9; v^=(v<<8)&MASK; return v
def lfsr24(v): b=((v>>23)^(v>>22)^(v>>21)^(v>>16))&1; return ((v<<1)&MASK)|b
def bm(s):
    n=len(s); c=[1]+[0]*n; b=[1]+[0]*n; L=0; m=-1
    for i in range(n):
        d=s[i]
        for j in range(1,L+1): d^=c[j]&s[i-j]
        if d:
            t=c[:]
            for j in range(n-i+m):
                if i-m+j<=n: c[i-m+j]^=b[j]
            if 2*L<=i: L=i+1-L; m=i; b=t
    return L,c[:L+1]
def gf2_solve(rows,rhs,nv):
    piv={}
    for r,b in zip(rows,rhs):
        v=r|(b<<nv)
        for bit in range(nv):
            if not (v>>bit)&1: continue
            if bit in piv: v^=piv[bit]
            else: piv[bit]=v; break
        else:
            if (v>>nv)&1: return None
    sol=0
    for bit in sorted(piv,reverse=True):
        v=piv[bit]; val=(v>>nv)&1
        for b2 in range(bit+1,nv):
            if (v>>b2)&1 and (sol>>b2)&1: val^=1
        if val: sol|=1<<bit
    return sol
def matmap(seq,idx):
    L=[]
    for bit in range(24):
        s=gf2_solve([seq[t] for t in idx],[(seq[t+1]>>bit)&1 for t in idx],24)
        if s is None: return None
        L.append(s)
    return L
def matrix_of(f):
    cols=[f(1<<j) for j in range(24)]; return [sum(((cols[j]>>i)&1)<<j for j in range(24)) for i in range(24)]
def minpoly(L):
    def mul(A,B):
        o=[]
        for i in range(24):
            r=0;a=A[i];j=0
            while a:
                if a&1: r^=B[j]
                a>>=1;j+=1
            o.append(r)
        return o
    vec=lambda A:sum(A[i]<<(24*i) for i in range(24)); pw=[[1<<i for i in range(24)]]; basis={}
    for d in range(25):
        v=vec(pw[-1]); comb=1<<d
        while v:
            p=v.bit_length()-1
            if p in basis: v^=basis[p][0]; comb^=basis[p][1]
            else: basis[p]=(v,comb); break
        else: return [(comb>>k)&1 for k in range(d+1)]
        pw.append(mul(L,pw[-1]))
ok3=True
for nm,f in (('Xorshift24',xorshift24),('LFSR24',lfsr24)):
    Lt=matrix_of(f); mp=minpoly(Lt); y=[rnd.getrandbits(24) or 1]
    for t in range(N): y.append(f(y[-1]))
    good=matmap(y,range(N))==Lt
    nb=sum([bm([(v>>i)&1 for v in y])[1][::-1]==mp for i in range(24)])
    ok3&=good and nb==24
    P(f'- **ביקורת P3-ext.3, {nm}:** המטריצה מדויקת: {good}. הפולינום המינימלי ב־{nb}/24 ביטים.')
P(f'- **בקרת P3-ext.3:** {"עברה" if ok3 else "נכשלה"}.')
if ok3:
    P('| משטר | מעברים | ‏L קיימת |'); P('|---|---|---|')
    for r,ts in REG.items(): P(f'| {r} | {len(ts)} | {"**קיים**" if matmap(Z,ts) else "אין"} |')
open('out_p3e13_locked.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_p3e13.txt','w').write(repr((ok1,ok3)))
print('\n'.join(out))
