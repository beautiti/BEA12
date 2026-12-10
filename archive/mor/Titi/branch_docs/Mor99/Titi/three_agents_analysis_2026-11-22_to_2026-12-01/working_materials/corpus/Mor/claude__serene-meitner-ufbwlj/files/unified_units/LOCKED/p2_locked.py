"""P2-fiber under the UPDATED LOCKED PARAMETERS.
Regimes by civil phi(n+1): TUE (2), SAT (6), SHIFTED_OTHER. Exactly 12 rules. Atomic rules 1..6: any tie = UNDECIDED.
Domain: transitions with f_valid(n+1) >= 2. Valid fiber: Phi^-1(m_{n+1}) in D, D_bounded, j <= 3, TOOL4 vs step n.
Control: TUE -> rule 9, SAT -> rule 8, SHIFTED_OTHER -> rule 12, on a planted chain over the same m_{n+1}; start (x_0, C_0) of S11."""
import sys, collections
sys.path.insert(0,'/home/user/Mor/unified_units/EXT')
from common_ext import *
PHI=[int(h['phi(Sun=0)']) for h in H]
REGK=lambda t:'TUE' if PHI[t+1]==2 else ('SAT' if PHI[t+1]==6 else 'SHIFTED_OTHER')
F={'z′':lambda x,c,z,xp,cp:z,'L1':lambda x,c,z,xp,cp:sum(abs(a-b) for a,b in zip(x,xp)),
   'inter':lambda x,c,z,xp,cp:len(set(x)&set(xp)),'j′':lambda x,c,z,xp,cp:jfun(x,c),'dC':lambda x,c,z,xp,cp:abs(c-cp)}
RULES={1:(('z′','min'),),2:(('z′','max'),),3:(('L1','min'),),4:(('inter','max'),),5:(('j′','min'),),6:(('dC','min'),),
       7:(('L1','min'),('z′','min')),8:(('L1','min'),('z′','max')),9:(('inter','max'),('z′','min')),10:(('inter','max'),('z′','max')),
       11:(('j′','min'),('z′','min')),12:(('dC','min'),('z′','min'))}
NAME={1:'min z′',2:'max z′',3:'min L1(x′,x_n)',4:'max ∣x′∩x_n∣',5:'min j′',6:'min ∣C′−C_n∣',7:'(min L1, min z′)',8:'(min L1, max z′)',
      9:'(max ∣x′∩x_n∣, min z′)',10:'(max ∣x′∩x_n∣, max z′)',11:'(min j′, min z′)',12:'(min ∣C′−C_n∣, min z′)'}
def fiber(t,xp,cp,zp):
    keep=[]
    for x,c in psi_inverse(M[t+1]):
        z=7*colex(x)+c-1
        if in_Dbounded(x,c) and jfun(x,c)<=3 and (c-cp-(z-zp))%7==0: keep.append((x,c,z))
    return keep
def apply(r,keep,xp,cp):
    cs=keep
    for f,d in RULES[r]:
        v=[F[f](x,c,z,xp,cp) for x,c,z in cs]; b=min(v) if d=='min' else max(v); cs=[k for k,w in zip(cs,v) if w==b]
    return cs[0] if len(cs)==1 else 'UNDECIDED'
def evaluate(cx,cc,cz):
    rows=[]
    for t in range(N):
        keep=fiber(t,cx[t],cc[t],cz[t]); ch=(cx[t+1],cc[t+1],cz[t+1]); assert ch in keep
        if len(keep)>=2: rows.append((t,keep,ch,cx[t],cc[t]))
    tab={}
    for reg in ('TUE','SAT','SHIFTED_OTHER'):
        for part,cond in (('אימון',lambda t:t+1<=1400),('מבחן',lambda t:t+1>1400)):
            rs=[r for r in rows if REGK(r[0])==reg and cond(r[0])]
            for k in RULES:
                ok=und=0
                for t,keep,ch,xp,cp in rs:
                    p=apply(k,keep,xp,cp)
                    if p=='UNDECIDED': und+=1
                    elif p==ch: ok+=1
                tab[(reg,part,k)]=(len(rs),ok,und)
    return len(rows),tab
out=[];P=out.append
PL={'TUE':9,'SAT':8,'SHIFTED_OTHER':12}
px,pc,pz=[X[0]],[C[0]],[Z[0]]
for t in range(N):
    keep=fiber(t,px[t],pc[t],pz[t]); ch=keep[0] if len(keep)==1 else apply(PL[REGK(t)],keep,px[t],pc[t])
    px.append(ch[0]);pc.append(ch[1]);pz.append(ch[2])
nc,tc=evaluate(px,pc,pz)
P('## P2-fiber, לפי הפרמטרים הנעולים')
P(f'**הבקרה:** שרשרת שתולה על אותם m_{{n+1}}, עם מצב ההתחלה של S11. הכללים: TUE → כלל 9, ‏SAT → כלל 8, ‏SHIFTED_OTHER → כלל 12. מעברים עם f_valid ≥ 2: {nc}.')
okc=True
for reg,k in PL.items():
    a=tc[(reg,'אימון',k)]; b=tc[(reg,'מבחן',k)]; good=a[1]==a[0] and b[1]==b[0]; okc&=good
    full=[r for r in RULES if tc[(reg,'אימון',r)][1]==tc[(reg,'אימון',r)][0] and tc[(reg,'מבחן',r)][1]==tc[(reg,'מבחן',r)][0]]
    P(f'- **ביקורת, {reg}:** כלל {k} נותן באימון {a[1]}/{a[0]} ובמבחן {b[1]}/{b[0]}. כללים עם 100% בשני החלקים: {full}. **{"עבר" if good else "נכשל"}**.')
P(f'- **בקרת P2-fiber:** {"**עברה (100%)**" if okc else "**נכשלה, ולכן התוצאה על S11 לא מדווחת**"}.')
if okc:
    ns,ts=evaluate(X,C,Z)
    P(''); P(f'### ‏S11: מעברים עם f_valid ≥ 2: {ns}')
    for reg in ('TUE','SAT','SHIFTED_OTHER'):
        P(f'**{reg}** (נכונים / לא מוכרע / סה״כ, ובסוגריים אחוז נכונים)'); P('')
        P('| כלל | אימון | מבחן |'); P('|---|---|---|')
        for k in RULES:
            a=ts[(reg,'אימון',k)]; b=ts[(reg,'מבחן',k)]
            pa=f'{100*a[1]/a[0]:.1f}' if a[0] else '—'; pb=f'{100*b[1]/b[0]:.1f}' if b[0] else '—'
            P(f'| {k}: {NAME[k]} | {a[1]} / {a[2]} / {a[0]} ({pa}%) | {b[1]} / {b[2]} / {b[0]} ({pb}%) |')
        P('')
    zero=[(reg,k) for reg in ('TUE','SAT','SHIFTED_OTHER') for k in RULES if ts[(reg,'אימון',k)][1]==ts[(reg,'אימון',k)][0] and ts[(reg,'מבחן',k)][1]==ts[(reg,'מבחן',k)][0]]
    P(f'**כללים עם 0 סתירות באימון ובמבחן:** {zero if zero else "אין"}.')
open('out_p2_locked.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_p2.txt','w').write(repr(okc))
print('\n'.join(out))
