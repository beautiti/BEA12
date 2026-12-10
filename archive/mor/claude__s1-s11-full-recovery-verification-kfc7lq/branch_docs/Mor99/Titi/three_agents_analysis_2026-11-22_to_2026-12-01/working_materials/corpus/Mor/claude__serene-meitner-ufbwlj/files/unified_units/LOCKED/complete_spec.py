"""Clauses of the original spec that document 14 did not execute (functions identical to those whose controls passed in 14).
A. P3-ext.1/.2/.3 on the cls split: regular = nominal (1,283), added (144), replaced (88).
B. P3-ext.2 candidates of the original spec missing from 14: 16,211,398 and its prime factors 2, 7, 613, 1889.
C. P3-ext.3 on S11: Berlekamp-Massey per bit (global) and GF(2) ranks per regime: rank[v_n] and rank[v_n | v_{n+1}].
D. P2-fiber: f_valid distribution on edge (294) / interior (1,454); results on the cls split; edge/interior split of the results.
G_2 on the cls regimes uses consecutive quadruples (no locked scheme for them; in TUE/SAT the consecutive scheme gave the same G_2)."""
import sys, csv, collections
sys.path.insert(0,'/home/user/Mor/unified_units/EXT'); sys.path.insert(0,'/home/user/Mor/unified_units/LOCKED')
from common_ext import *
from math import gcd
import solvers as S
import importlib.util
def load(name,path):
    sp=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(sp); sys.argv=[path]; return sp,m
TR=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
PHI=[int(h['phi(Sun=0)']) for h in H]
REGB={'TUE':[t for t in range(N) if PHI[t+1]==2],'SAT':[t for t in range(N) if PHI[t+1]==6],'SHIFTED_OTHER':[t for t in range(N) if PHI[t+1] not in (2,6)],'all':list(range(N))}
REGC={'regular (nominal 1,283)':[t for t in range(N) if TR[t]['nominal']=='1'],'added (144)':[t for t in range(N) if CLS[t+1]=='added'],'replaced (88)':[t for t in range(N) if CLS[t+1]=='replaced']}
assert [len(v) for v in REGC.values()]==[1283,144,88]
out=[];P=out.append
def consec_gcd(pr):
    g=0
    for i in range(len(pr)-3):
        (xa,ya),(xb,yb),(xc,yc),(xd,yd)=pr[i:i+4]; g=gcd(g,abs((ya-yb)*(xc-xd)-(yc-yd)*(xa-xb)))
    return g
def G2c(pr):
    g=0
    for i in range(len(pr)-3): g=gcd(g,abs(S.det4([[pr[k][0]**2,pr[k][0],1,pr[k][1]] for k in range(i,i+4)])))
    return g
# A1
P('## A. ‏P3-ext על חלוקת cls'); P('### P3-ext.1'); P('| משטר | מעברים | gcd | M עקבי > max z |'); P('|---|---|---|---|')
for r,ts in REGC.items():
    pr=[(Z[t],Z[t+1]) for t in ts]; g=consec_gcd(pr); mx=max(max(p) for p in pr); Mr=None
    for d in sorted([d for d in S.divisors(g) if d>mx],reverse=True) if g>1 else []:
        if S.solve_mod_M([[x,1] for x,_ in pr],[v for _,v in pr],d): Mr=d; break
    P(f'| {r} | {len(ts)} | {g} | {Mr or "אין"} |')
# A2 + B
PP=[(2,1),(2,2),(2,3),(2,4),(3,1),(7,1),(7,2),(11,1),(17,1),(37,1),(613,1),(1889,1)]
P(''); P('### P3-ext.2: פתירות mod p^k')
P('**הסימונים:** ✓ = פתיר, ✗ = לא פתיר. העמודות 613 ו־1889 הן גורמי 16,211,398 מהמפרט המקורי. ‏16,211,398 עצמו קטן מ־max z = 16,271,725, ולכן אינו קביל כמודולוס של מחולל.')
P('')
P('| משטר | '+' | '.join(f'{p}^{e}' if e>1 else str(p) for p,e in PP)+' | G₂ |'); P('|---|'+'---|'*(len(PP)+1))
for r,ts in list(REGB.items())+list(REGC.items()):
    row=[]
    for p,e in PP:
        s=S.solve_mod_pe([[Z[t]**2,Z[t],1] for t in ts],[Z[t+1] for t in ts],p,e,cap=10**6); row.append('✓' if s else '✗')
    g=G2c([(Z[t],Z[t+1]) for t in ts])
    P(f'| {r} | '+' | '.join(row)+f' | {g} |')
# C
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
    return L
def rank(vs):
    piv={};r=0
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
P(''); P('### P3-ext.3')
P('- **‏BM לכל ביט i = 0..23 (כל הסדרה, 1,749 ערכים):** '+str([bm([(z>>i)&1 for z in Z]) for i in range(24)]))
P('')
P('**הקריטריון:** אם rank[v_n | v_{n+1}] > rank[v_n], אין העתקה ליניארית L.')
P('')
P('| משטר | מעברים | rank[v_n] | rank[v_n ∣ v_{n+1}] (48 ביט) | ‏L קיימת |'); P('|---|---|---|---|---|')
for r,ts in list(REGB.items())+list(REGC.items()):
    r0=rank([Z[t] for t in ts]); r1=rank([Z[t]|(Z[t+1]<<24) for t in ts])
    P(f'| {r} | {len(ts)} | {r0} | {r1} | {"קיימת" if r1==r0 else "אין"} |')
# D
sp=importlib.util.spec_from_file_location('p2','/home/user/Mor/unified_units/LOCKED/p2_locked.py')
src=open('/home/user/Mor/unified_units/LOCKED/p2_locked.py',encoding='utf-8').read().split("out=[];P=out.append")[0]
ns={}; exec(compile(src,'p2_locked_defs','exec'),ns)
fd=collections.Counter(); multi=[]
for t in range(N):
    keep=ns['fiber'](t,X[t],C[t],Z[t]); e=C[t+1] in X[t+1]; fd[(e,len(keep))]+=1
    if len(keep)>=2: multi.append((t,keep,(X[t+1],C[t+1],Z[t+1]),X[t],C[t],e))
P(''); P('## D. P2-fiber: התפלגות f_valid, ותוצאות לפי cls ולפי שפה / פנים')
P('| n+1 | 1 | 2 | 3 | 4 | 5 |'); P('|---|---|---|---|---|---|')
for e,lab in ((True,'שפה (294)'),(False,'פנים (1,454)')): P(f'| {lab} | '+' | '.join(str(fd[(e,k)]) for k in range(1,6))+' |')
P(f'- **מעברים עם f_valid ≥ 2:** {len(multi)}. מתוכם על השפה: {sum(1 for r in multi if r[5])}. כלומר כל מעברי הסיב המרובה הם בפנים, ולכן לחלוקה לפי שפה / פנים אין חלק "שפה" בבדיקת הכלל.')
clsk=lambda t:'regular (nominal 1,283)' if TR[t]['nominal']=='1' else ({'added':'added (144)','replaced':'replaced (88)'}.get(CLS[t+1]))
P(''); P('**לפי cls (נכונים / לא מוכרע / סה״כ):**'); P('')
P('| כלל | '+' | '.join(f'{r} אימון | {r} מבחן' for r in REGC)+' |'); P('|---|'+'---|'*6)
for k in ns['RULES']:
    cells=[]
    for r in REGC:
        for part,cond in ((0,lambda t:t+1<=1400),(1,lambda t:t+1>1400)):
            rs=[x for x in multi if clsk(x[0])==r and cond(x[0])]; ok=und=0
            for t,keep,ch,xp,cp,_ in rs:
                p=ns['apply'](k,keep,xp,cp)
                if p=='UNDECIDED': und+=1
                elif p==ch: ok+=1
            cells.append(f'{ok}/{und}/{len(rs)}')
    P(f'| {k}: {ns["NAME"][k]} | '+' | '.join(cells)+' |')
open('out_complete_spec.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))
