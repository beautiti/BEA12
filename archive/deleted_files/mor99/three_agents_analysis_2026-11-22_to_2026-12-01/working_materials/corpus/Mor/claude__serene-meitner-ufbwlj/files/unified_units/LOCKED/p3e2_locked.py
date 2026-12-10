"""P3-ext.2 under the UPDATED LOCKED PARAMETERS (user, this session).
Regimes by civil phi(n+1): TUE phi=2, SAT phi=6, SHIFTED_OTHER otherwise.
Control: M_planted = 16211383 (prime); coefficients TUE (3,5,7), SAT (11,13,17), SHIFTED_OTHER (19,23,29).
Real data: exact solvability mod each prime power in [2,4,8,16,3,7,49,11,17,37]; unknown-M recovery
G_2 = gcd of det([z^2, z, 1, z']) over 5,000 deterministic quadruples (TUE, SAT) and all 229 consecutive quadruples (SHIFTED_OTHER).
Completions not fixed by the parameters (stated in the report): quadruple scheme for TUE/SAT = all consecutive
(i,i+1,i+2,i+3), then (i,i+s,i+2s,i+3s) for s = 2,3,... in index order until 5,000; planted z_0 = z_0 of S11."""
import sys, csv
sys.path.insert(0,'/home/user/Mor/unified_units/EXT')
from common_ext import *
from math import gcd
import importlib.util
spec=importlib.util.spec_from_file_location('solv','/home/user/Mor/unified_units/LOCKED/solvers.py'); S=importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
PHI=[int(h['phi(Sun=0)']) for h in H]
REG={'TUE':[t for t in range(N) if PHI[t+1]==2],'SAT':[t for t in range(N) if PHI[t+1]==6],'SHIFTED_OTHER':[t for t in range(N) if PHI[t+1] not in (2,6)]}
assert [len(v) for v in REG.values()]==[760,756,232]
def quads(n,regname):
    if regname=='SHIFTED_OTHER': return [(i,i+1,i+2,i+3) for i in range(n-3)]
    q=[];s=1
    while len(q)<5000:
        for i in range(n-3*s):
            q.append((i,i+s,i+2*s,i+3*s))
            if len(q)==5000: break
        s+=1
    return q
def G2(pairs,regname):
    g=0
    for qd in quads(len(pairs),regname):
        g=gcd(g,abs(S.det4([[pairs[i][0]**2,pairs[i][0],1,pairs[i][1]] for i in qd])))
    return g
out=[];P=out.append
MP=16211383; COEF={'TUE':(3,5,7),'SAT':(11,13,17),'SHIFTED_OTHER':(19,23,29)}
assert S.isprime(MP)
y=[Z[0]%MP]
reg_of={t:r for r,ts in REG.items() for t in ts}
for t in range(N):
    a2,a1,c=COEF[reg_of[t]]; y.append((a2*y[-1]**2+a1*y[-1]+c)%MP)
P('## P3-ext.2: מחולל קונגרואנטי ריבועי, לפי הפרמטרים הנעולים')
P(f'**הבקרה:** M = {MP}. נבדק שהוא ראשוני. המקדמים: TUE (3, 5, 7), ‏SAT (11, 13, 17), ‏SHIFTED_OTHER (19, 23, 29). ערך ההתחלה: z₀ של S11 mod M, כלומר {y[0]}.')
okc=True
for r,ts in REG.items():
    pr=[(y[t],y[t+1]) for t in ts]; g=G2(pr,r); mx=max(max(p) for p in pr)
    Mrec=None
    if g:
        for d in sorted([d for d in S.divisors(g) if d>mx],reverse=True):
            if S.solve_mod_M([[x*x,x,1] for x,_ in pr],[v for _,v in pr],d): Mrec=d; break
    sol=S.solve_mod_M([[x*x,x,1] for x,_ in pr],[v for _,v in pr],MP)
    ok= Mrec==MP and sol==[list(COEF[r])]
    okc&=ok
    P(f'- **ביקורת, {r} ({len(ts)} מעברים, {len(quads(len(pr),r))} רביעיות):** ‏G₂ = {g}. ‏M שחוזר: {Mrec}. המקדמים שחוזרו: {sol}. **{"עבר" if ok else "נכשל"}**.')
P(f'- **בקרת P3-ext.2:** {"**עברה (100%)**" if okc else "**נכשלה, ולכן התוצאה על S11 לא מדווחת**"}.')
if okc:
    PP=[2,4,8,16,3,7,49,11,17,37]
    P(''); P('### ‏S11: פתירות מדויקת mod p^k (אם קיימים a₂, a₁, c ב־ℤ/p^k עקביים בכל המשטר)')
    P('| משטר | מעברים | '+' | '.join(str(q) for q in PP)+' |'); P('|---|---|'+'---|'*len(PP))
    for r,ts in REG.items():
        row=[]
        for q in PP:
            p=next(pr_ for pr_ in (2,3,7,11,17,37) if q%pr_==0); e=0; qq=q
            while qq>1: qq//=p; e+=1
            s=S.solve_mod_pe([[Z[t]**2,Z[t],1] for t in ts],[Z[t+1] for t in ts],p,e,cap=10**6)
            row.append('**פתיר**' if s else 'לא פתיר')
        P(f'| {r} | {len(ts)} | '+' | '.join(row)+' |')
    P(''); P('### ‏S11: שחזור M לא ידוע')
    P('| משטר | רביעיות | G₂ | M > max z שעקבי |'); P('|---|---|---|---|')
    for r,ts in REG.items():
        pr=[(Z[t],Z[t+1]) for t in ts]; g=G2(pr,r); mx=max(max(p) for p in pr); Mr=None
        if g>mx:
            for d in sorted([d for d in S.divisors(g) if d>mx],reverse=True):
                if S.solve_mod_M([[x*x,x,1] for x,_ in pr],[v for _,v in pr],d): Mr=d; break
        P(f'| {r} | {len(quads(len(pr),r))} | {g} | {Mr if Mr else "אין"} |')
    # sensitivity of the completion: consecutive-only quadruples for TUE/SAT
    P(''); P('**בדיקת רגישות להשלמה שלי:** ‏G₂ על רביעיות עוקבות בלבד ב־TUE וב־SAT:')
    for r in ('TUE','SAT'):
        pr=[(Z[t],Z[t+1]) for t in REG[r]]; g=0
        for i in range(len(pr)-3): g=gcd(g,abs(S.det4([[pr[k][0]**2,pr[k][0],1,pr[k][1]] for k in range(i,i+4)])))
        P(f'- {r}: ‏G₂ = {g}')
open('out_p3e2_locked.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_p3e2.txt','w').write(repr(okc))
print('\n'.join(out))
