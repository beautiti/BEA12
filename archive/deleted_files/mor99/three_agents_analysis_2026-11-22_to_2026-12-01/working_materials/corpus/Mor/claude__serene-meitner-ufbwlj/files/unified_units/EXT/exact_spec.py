"""Rerun of P3-ext / P2-fiber / P1-cycle EXACTLY as the user's spec states.
Regimes: all; to Tue; to Sat (B weekday split); cls regular := nominal (1,283); added (144); replaced (88).
P3-ext.1: gcd of determinants from CONSECUTIVE quadruples within the regime only.
P3-ext.2: candidates 16,273,488, 16,211,398, their prime factors, and M from gcd of second-order differences;
          control passes only if the planted coefficients are recovered UNIQUELY (full recovery).
P3-ext.3: controls Xorshift24 and LFSR24; pass only if the transition matrix is recovered exactly AND
          Berlekamp-Massey returns the minimal polynomial (of the planted map) on every one of the 24 bits.
P2-fiber: regimes Tue / Sat, and cls (regular=nominal, added, replaced); control = spec example rule.
P1-cycle: keys = combinations of (year_kind, leap, month, holiday_flag, B_weekday, cls); targets edge, dC=0, j.
A module's S11 result is printed only if its control passes 100%; otherwise it is withheld."""
import sys, csv, itertools, collections, random
sys.path.insert(0,'.')
from common_ext import *
from math import gcd
import p3ext as X3   # reuse solvers (module re-runs its own report on import; output file is separate)
TR=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
REGS={'all':list(range(N)),'Tue':[t for t in range(N) if WDAY[t+1]=='Tue'],'Sat':[t for t in range(N) if WDAY[t+1]=='Sat'],
      'regular (nominal 1,283)':[t for t in range(N) if TR[t]['nominal']=='1'],
      'added (144)':[t for t in range(N) if CLS[t+1]=='added'],'replaced (88)':[t for t in range(N) if CLS[t+1]=='replaced']}
rnd=random.Random(99); out=[]; P=out.append; CTRL={}
def consec_gcd(pairs):
    g=0
    for i in range(len(pairs)-3):
        (xa,ya),(xb,yb),(xc,yc),(xd,yd)=pairs[i:i+4]
        g=gcd(g,abs((ya-yb)*(xc-xd)-(yc-yd)*(xa-xb)))
    return g
# ---- P3-ext.1
P('## P3-ext.1: LCG, עם gcd מרביעיות עוקבות בתוך המשטר')
Mc=2324784
def unit(): 
    a=rnd.randrange(Mc)
    while gcd(a,Mc)!=1: a=rnd.randrange(Mc)
    return a
a1,c1,a2,c2=unit(),rnd.randrange(Mc),unit(),rnd.randrange(Mc)
tue=set(REGS['Tue']); y=[rnd.randrange(Mc)]
for t in range(N): y.append(((a1 if t in tue else a2)*y[-1]+(c1 if t in tue else c2))%Mc)
ok=True
for nm,(aa,cc) in (('Tue',(a1,c1)),('Sat',(a2,c2))):
    pr=[(y[t],y[t+1]) for t in REGS[nm]]; g=consec_gcd(pr); mx=max(max(p) for p in pr)
    dd=[d for d in X3.divisors(g) if d>mx] if g else []
    found=None
    for d in sorted(dd,reverse=True):
        s=X3.solve_mod_M([[x,1] for x,_ in pr],[v for _,v in pr],d)
        if s: found=(d,s); break
    hit=found is not None and found[0]==Mc and found[1]==[[aa,cc]]
    ok&=hit; P(f'- **ביקורת, {nm}:** gcd = {g}. ‏M שחוזר: {found[0] if found else None}. ‏(a, c) שוחזרו באופן יחיד: {hit}.')
CTRL['P3-ext.1']=ok; P(f'- **הביקורת:** {"עברה" if ok else "**נכשלה, ולכן התוצאה על S11 לא מדווחת**"}.')
if ok:
    P('| משטר | מעברים | gcd (רביעיות עוקבות) | M עקבי > max z |'); P('|---|---|---|---|')
    for nm,rg in REGS.items():
        pr=[(Z[t],Z[t+1]) for t in rg]; g=consec_gcd(pr); mx=max(max(p) for p in pr)
        res='אין'
        if g>1:
            for d in sorted([d for d in X3.divisors(g) if d>mx],reverse=True):
                if X3.solve_mod_M([[x,1] for x,_ in pr],[v for _,v in pr],d): res=str(d); break
        P(f'| {nm} | {len(rg)} | {g} | {res} |')
# ---- P3-ext.2
P(''); P('## P3-ext.2: מחולל קונגרואנטי ריבועי')
P('**תנאי המעבר:** שחזור מלא, כלומר המקדמים השתולים הם הפתרון היחיד mod M.')
okq=True
for Mq in (16273488,16211398):
    A2,A1,Cq=rnd.randrange(Mq),rnd.randrange(Mq),rnd.randrange(Mq); y=[rnd.randrange(Mq)]
    for t in range(N): y.append((A2*y[-1]**2+A1*y[-1]+Cq)%Mq)
    s=X3.solve_mod_M([[y[t]**2,y[t],1] for t in range(N)],[y[t+1] for t in range(N)],Mq)
    uniq= s is not None and s==[[A2,A1,Cq]]
    okq&=uniq
    P(f'- **ביקורת, M = {Mq}:** מספר הפתרונות mod M: {len(s) if s is not None else "יותר מ־256"}. שחזור יחיד: {uniq}.')
    if not uniq and s:
        P(f'  - **הסיבה:** {Mq} = {"·".join(f"{p}^{e}" for p,e in X3.factor(Mq).items())}. ב־ℤ/2 ‏z² ≡ z, ולכן a₂ ו־a₁ נקבעים שם רק דרך הסכום שלהם. גם בגורמים 3 ו־7 יש ערכים של z שעבורם z² ו־z לא מפרידים בין המקדמים. כל הפתרונות נותנים את אותה פונקציה על הערכים שנצפו.')
CTRL['P3-ext.2']=okq
P(f'- **הביקורת:** {"עברה" if okq else "**נכשלה לפי הקריטריון שלך (שחזור מלא), ולכן התוצאה של P3-ext.2 על S11 לא מדווחת**"}.')
if okq:
    pass
# ---- P3-ext.3
P(''); P('## P3-ext.3: GF(2), עם בקרות Xorshift24 ו־LFSR24')
MASK=(1<<24)-1
def xorshift24(v): v^=(v<<7)&MASK; v^=v>>9; v^=(v<<8)&MASK; return v
def lfsr24(v):  # Fibonacci LFSR, polynomial x^24+x^23+x^22+x^17+1 (primitive)
    b=((v>>23)^(v>>22)^(v>>21)^(v>>16))&1; return ((v<<1)&MASK)|b
def matrix_of(f): # columns: image of basis vectors -> rows as masks (row i = which input bits feed output bit i)
    cols=[f(1<<j) for j in range(24)]
    return [sum(((cols[j]>>i)&1)<<j for j in range(24)) for i in range(24)]
def minpoly(L):
    """minimal polynomial of L over GF(2) as coefficient list [c0..cd] (monic), via first linear dependence of I, L, L^2,..."""
    def mul(A,B):  # rows masks; (AB)_i = XOR of rows of B selected by A_i
        out=[]
        for i in range(24):
            r=0;a=A[i];j=0
            while a:
                if a&1: r^=B[j]
                a>>=1;j+=1
            out.append(r)
        return out
    vec=lambda A:sum(A[i]<<(24*i) for i in range(24))
    I=[1<<i for i in range(24)]; pw=[I]; basis={}  # basis: pivot bit -> (vector, combination mask)
    for d in range(25):
        v=vec(pw[-1]); comb=1<<d
        while v:
            p=v.bit_length()-1
            if p in basis: v^=basis[p][0]; comb^=basis[p][1]
            else: basis[p]=(v,comb); break
        else:
            return [(comb>>k)&1 for k in range(d+1)]
        pw.append(mul(L,pw[-1]))
    return None
ok3=True
for nm,f in (('Xorshift24',xorshift24),('LFSR24',lfsr24)):
    Lt=matrix_of(f); mp=minpoly(Lt); y=[rnd.getrandbits(24) or 1]
    for t in range(N): y.append(f(y[-1]))
    Lr,rk=X3.matmap(y,range(N),False)
    bm_ok=0
    for i in range(24):
        Lc,cp=X3.bm([(v>>i)&1 for v in y])
        # BM connection poly c(x)=1+c1 x+..+cL x^L ; the minimal polynomial of the sequence is its reciprocal x^L c(1/x)
        rec=[cp[Lc-k] for k in range(Lc+1)]
        bm_ok+= rec==mp
    good= Lr==Lt and bm_ok==24
    ok3&=good
    P(f'- **ביקורת, {nm}:** המטריצה שוחזרה בדיוק: {Lr==Lt} (דרגת המצבים {rk}). ‏deg minpoly(L) = {len(mp)-1}. ‏BM החזיר את minpoly(L) ב־{bm_ok}/24 ביטים.')
CTRL['P3-ext.3']=ok3
P(f'- **הביקורת:** {"עברה" if ok3 else "**נכשלה, ולכן התוצאה של P3-ext.3 על S11 לא מדווחת**"}.')
if ok3:
    LS=[X3.bm([(z>>i)&1 for z in Z])[0] for i in range(24)]
    P(f'- **‏S11, ‏BM לכל ביט:** {LS}.')
    P('| משטר | מעברים | דרגת המצבים | ‏L קיימת |'); P('|---|---|---|---|')
    for nm,rg in REGS.items():
        l0,r0=X3.matmap(Z,rg,False); P(f'| {nm} | {len(rg)} | {r0} | {"**קיים**" if l0 else "אין"} |')
open('out_exact_spec_p3.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_exact_p3.txt','w').write(repr(CTRL))
print('\n'.join(out))
