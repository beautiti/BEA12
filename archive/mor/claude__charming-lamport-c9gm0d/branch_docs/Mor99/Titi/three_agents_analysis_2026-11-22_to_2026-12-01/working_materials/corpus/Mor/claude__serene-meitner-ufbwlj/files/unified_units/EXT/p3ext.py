"""P3-ext.1 LCG modulus recovery per regime; P3-ext.2 quadratic congruential; P3-ext.3 GF(2) linearity (BM + 24x24 map).
Each sub-module is first run on a planted sequence of 1,748 transitions; S11 results are reported only if the control passes 100%."""
import sys, csv, random, itertools
sys.path.insert(0,'.')
from common_ext import *
from math import gcd, prod
TR=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
REG['nominal (1,283)']=[t for t in range(N) if TR[t]['nominal']=='1']
REG['shifted (465)']=[t for t in range(N) if TR[t]['nominal']=='0']
rnd=random.Random(20261201)
out=[]; P=out.append; ctrl={}
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    f=factor(n); ds=[1]
    for p,e in f.items(): ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds)
# ---------- linear algebra mod prime power (Hensel) + CRT
def solve_mod_p(A,b,p):
    """all solutions (list) of A u = b mod p, or [] ; enumerates if nullity <= 3"""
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
    if len(free)>3: return None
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
    """solutions mod Mod via CRT over prime powers; returns list (capped) or None if too many"""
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
            for v in ss:
                w=[]
                for ui,vi in zip(u,v):
                    # CRT: x = ui mod mod, x = vi mod q
                    t=((vi-ui)*pow(mod,-1,q))%q; w.append(ui+mod*t)
                new.append(w)
        sols=new; mod*=q
        if len(sols)>256: return None
    return sols
# ---------- P3-ext.1
def det_gcd(pairs,limit=3000):
    g=0; n=len(pairs)
    idx=list(range(n))
    quads=[tuple(idx[i:i+4]) for i in range(0,n-3)]
    for _ in range(limit): quads.append(tuple(rnd.sample(idx,4)))
    for a,b,c,d in quads[:limit+n]:
        (xa,ya),(xb,yb),(xc,yc),(xd,yd)=pairs[a],pairs[b],pairs[c],pairs[d]
        g=gcd(g,abs((ya-yb)*(xc-xd)-(yc-yd)*(xa-xb)))
        if g==1: break
    return g
def lcg_recover(pairs):
    """largest divisor d of the det-gcd with d > max value such that y = a x + c (mod d) is consistent; returns (g, d, solutions)"""
    if len(pairs)<5: return None
    g=det_gcd(pairs); mx=max(max(x,y) for x,y in pairs)
    if g==0: return (0,None,None)
    for d in sorted([d for d in divisors(g) if d>mx],reverse=True) if g<10**13 else []:
        s=solve_mod_M([[x,1] for x,_ in pairs],[y for _,y in pairs],d)
        if s: return (g,d,s)
    return (g,None,None)
P('## P3-ext.1: שחזור מודולוס של LCG לכל משטר בנפרד')
Mc=2324784; regs=[REG['to Tue (n+1)'],REG['to Sat (n+1)']]
a1,c1,a2,c2=rnd.randrange(Mc),rnd.randrange(Mc),rnd.randrange(Mc),rnd.randrange(Mc)
while gcd(a1,Mc)!=1: a1+=1
while gcd(a2,Mc)!=1: a2+=1
y=[rnd.randrange(Mc)]; tue=set(regs[0])
for t in range(N): y.append(((a1 if t in tue else a2)*y[-1]+(c1 if t in tue else c2))%Mc)
okc=True
for nm,rg,(aa,cc) in (('Tue',regs[0],(a1,c1)),('Sat',regs[1],(a2,c2))):
    g,d,s=lcg_recover([(y[t],y[t+1]) for t in rg])
    hit= d==Mc and any(u==[aa,cc] for u in s)
    okc&=hit
    P(f'- **ביקורת, המשטר {nm}:** gcd = {g}. המודולוס שחוזר: {d} (צריך להיות {Mc}). (a, c) שוחזרו: {hit}.')
ctrl['P3-ext.1']=okc
P(f'- **הביקורת:** {"עברה" if okc else "**נכשלה**"}.')
if okc:
    P(''); P('| משטר | מעברים | gcd של הדטרמיננטות | מודולוס עקבי > max z |'); P('|---|---|---|---|')
    for nm,rg in REG.items():
        r=lcg_recover([(Z[t],Z[t+1]) for t in rg])
        P(f'| {nm} | {len(rg)} | {r[0] if r else "—"} | {r[1] if r and r[1] else "אין"} |')
    P(''); P('**מודולוסים קבועים, לפי בקשתך, על כל המשטרים:** תוצאה בטבלה שלהלן.')
    P('| משטר | '+' | '.join(['M=16,273,488','M=16,211,398','M=2^24'])+' |'); P('|---|---|---|---|')
    for nm,rg in REG.items():
        row=[]
        for Mod in (16273488,16211398,2**24):
            s=solve_mod_M([[Z[t],1] for t in rg],[Z[t+1] for t in rg],Mod)
            row.append('**עקבי**' if s else ('אין' if s==[] else 'לא הוכרע'))
        P(f'| {nm} | '+' | '.join(row)+' |')
# ---------- P3-ext.2 quadratic
def det4(rows):
    import fractions
    m=[r[:] for r in rows]; n=4; det=1
    # exact integer Bareiss
    prev=1; sign=1
    for k in range(n-1):
        if m[k][k]==0:
            sw=next((i for i in range(k+1,n) if m[i][k]!=0),None)
            if sw is None: return 0
            m[k],m[sw]=m[sw],m[k]; sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                m[i][j]=(m[i][j]*m[k][k]-m[i][k]*m[k][j])//prev
        prev=m[k][k]
    return sign*m[n-1][n-1]
def qcg_gcd(pairs,limit=2000):
    g=0; n=len(pairs); idx=list(range(n))
    sets=[tuple(idx[i:i+4]) for i in range(n-3)]+[tuple(rnd.sample(idx,4)) for _ in range(limit)]
    for s in sets[:n+limit]:
        rows=[[pairs[i][0]**2,pairs[i][0],1,pairs[i][1]] for i in s]
        g=gcd(g,abs(det4(rows)))
        if g==1: break
    return g
def qcg_recover(pairs,cands):
    g=qcg_gcd(pairs); mx=max(max(x,y) for x,y in pairs); res={}
    for Mod in cands:
        if Mod<=mx: res[Mod]='M ≤ max z (לא קביל)'; continue
        if g%Mod: res[Mod]=f'נשלל (M ∤ gcd)'; continue
        s=solve_mod_M([[x*x,x,1] for x,_ in pairs],[y for _,y in pairs],Mod)
        res[Mod]=('עקבי: '+str(s[:2])) if s else ('אין' if s==[] else 'לא הוכרע')
    return g,res
P(''); P('## P3-ext.2: מחולל קונגרואנטי ריבועי, z_{n+1} ≡ a₂z² + a₁z + c (mod M)')
P('**השיטה:** אם הקשר מתקיים, אז M מחלק כל דטרמיננטה 4×4 של השורות [z², z, 1, z_{n+1}]. ה־gcd שלהן מגביל כל M אפשרי, ידוע או לא ידוע. זו ההכללה לסדר שני של ה־gcd של ההפרשים.')
Mq=16273488; A2,A1,Cq=rnd.randrange(Mq),rnd.randrange(Mq),rnd.randrange(Mq)
y=[rnd.randrange(Mq)]
for t in range(N): y.append((A2*y[-1]**2+A1*y[-1]+Cq)%Mq)
g,res=qcg_recover([(y[t],y[t+1]) for t in range(N)],[Mq])
sol=solve_mod_M([[y[t]**2,y[t],1] for t in range(N)],[y[t+1] for t in range(N)],Mq)
okq= g%Mq==0 and sol is not None and [A2,A1,Cq] in sol
P(f'- **ביקורת:** gcd = {g}, ‏gcd mod M = {g%Mq}. המקדמים (a₂, a₁, c) שוחזרו בדיוק: {okq}. מספר הפתרונות mod M: {len(sol) if sol else sol}.')
ctrl['P3-ext.2']=okq
P(f'- **הביקורת:** {"עברה" if okq else "**נכשלה**"}.')
if okq:
    f1=factor(16273488); f2=factor(16211398)
    cands=[16273488,16211398]+sorted(set(f1)|set(f2))
    P(f'- **המודולוסים המועמדים:** 16,273,488 = {"·".join(f"{p}^{e}" for p,e in f1.items())}; 16,211,398 = {"·".join(f"{p}^{e}" for p,e in f2.items())}. בנוסף הגורמים הראשוניים שלהם.')
    P(''); P('| משטר | gcd | '+' | '.join(str(c) for c in cands)+' |'); P('|---|---|'+'---|'*len(cands))
    for nm,rg in REG.items():
        pr=[(Z[t],Z[t+1]) for t in rg]
        g,res=qcg_recover(pr,[c for c in cands if c>max(Z)])
        row=[]
        for c in cands:
            if c>max(Z): row.append(res[c].split(':')[0])
            else:
                s=solve_mod_M([[x*x%c,x%c,1] for x,_ in pr],[yy%c for _,yy in pr],c)
                row.append('עקבי mod p' if s else ('אין' if s==[] else 'לא הוכרע'))
        P(f'| {nm} | {g} | '+' | '.join(row)+' |')
    P('- **הערה:** מודולוס קטן מ־max z (למשל גורם ראשוני p) נבדק כתנאי הכרחי בלבד, mod p. הוא אינו יכול להיות המודולוס של המחולל, כי ערכי z גדולים ממנו.')
# ---------- P3-ext.3 GF(2)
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
    """rows: list of int bitmasks (nv bits); returns solution int or None"""
    piv={}; 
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
def gf2_rank(rows):
    piv={};r=0
    for v in rows:
        for bit in range(64):
            if not (v>>bit)&1: continue
            if bit in piv: v^=piv[bit]
            else: piv[bit]=v; r+=1; break
    return r
def matmap(seq,idx,affine):
    """find L (24x24) [+ constant] with v_{t+1} = L v_t (+ c) over GF(2) for t in idx; returns list of row masks or None"""
    nv=25 if affine else 24
    rows=[(seq[t] | ((1<<24) if affine else 0)) for t in idx]
    L=[]
    for bit in range(24):
        s=gf2_solve(rows,[(seq[t+1]>>bit)&1 for t in idx],nv)
        if s is None: return None,gf2_rank(rows)
        L.append(s)
    return L,gf2_rank(rows)
P(''); P('## P3-ext.3: ליניאריות מעל GF(2) על 24 הביטים של z')
Lp=[0]*24
while True:
    Lp=[rnd.getrandbits(24) for _ in range(24)]
    if gf2_rank(Lp)==24: break
def apply(L,v): return sum(((bin(L[i]&v).count('1'))&1)<<i for i in range(24))
y=[rnd.getrandbits(24)]
for t in range(N): y.append(apply(Lp,y[-1]))
Lrec,rk=matmap(y,range(N),False)
okm= Lrec==Lp
bmok=True; Ls=[]
for i in range(24):
    s=[(v>>i)&1 for v in y]; L,cp=bm(s); Ls.append(L)
    bmok &= L<=24 and all(sum(cp[j]&s[k-j] for j in range(L+1))%2==0 for k in range(L,len(s)))
ctrl['P3-ext.3']=okm and bmok
P(f'- **ביקורת:** מפה ליניארית שתולה בגודל 24×24 (מדרגה מלאה) מעל GF(2), ‏1,748 מעברים. המטריצה שוחזרה בדיוק: {okm} (דרגת המצבים {rk}). ‏BM: לכל ביט סיבוכיות ליניארית ≤ 24, והפולינום שנמצא מאפס את כל הסדרה: {bmok}. סיבוכיות ליניארית לפי ביט: {Ls}.')
P(f'- **הביקורת:** {"עברה" if ctrl["P3-ext.3"] else "**נכשלה**"}.')
if ctrl['P3-ext.3']:
    LS=[bm([(z>>i)&1 for z in Z])[0] for i in range(24)]
    P(f'- **‏S11, ‏Berlekamp–Massey לכל ביט (i = 0..23), על 1,749 ערכים:** סיבוכיות ליניארית {LS}. **מינימום {min(LS)}, מקסימום {max(LS)}.** לסדרה שנוצרת מרגיסטר של 24 ביט הסיבוכיות ≤ 24.')
    P(''); P('| משטר | מעברים | דרגת המצבים | ‏v_{n+1} = L·v_n | ‏v_{n+1} = L·v_n + c |'); P('|---|---|---|---|---|')
    for nm,rg in REG.items():
        l0,r0=matmap(Z,rg,False); l1,r1=matmap(Z,rg,True)
        P(f'| {nm} | {len(rg)} | {r0} | {"**קיים**" if l0 else "אין"} | {"**קיים**" if l1 else "אין"} |')
open('out_p3ext.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
open('ctrl_p3ext.txt','w').write(repr(ctrl))
print('\n'.join(out))
