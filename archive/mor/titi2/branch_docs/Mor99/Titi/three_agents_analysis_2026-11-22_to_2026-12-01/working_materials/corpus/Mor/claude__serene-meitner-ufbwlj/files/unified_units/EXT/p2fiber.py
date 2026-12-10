"""P2-fiber: valid fiber of m_{n+1} in D (D_bounded, j<=3, TOOL4 vs step n) and the choice rule inside fibers with >= 2 candidates.
Rules: argmin/argmax of one feature, or of a feature pair (lexicographic), separately per regime; fitted on train (t+1<=1400),
scored on test.  Positive control first: planted chain with a weekday-dependent rule on the real fibers."""
import sys, csv, itertools, collections, random
sys.path.insert(0,'.')
from common_ext import *
out=[]; P=out.append
rnd=random.Random(17)
REGK=lambda t:(WDAY[t+1] if WDAY[t+1] in ('Tue','Sat') else 'other')
def valid_fiber(t, xprev, cprev, zprev):
    cand=psi_inverse(M[t+1]); keep=[]; drop={'bounded':0,'j':0,'tool4':0}
    for x,c in cand:
        z=7*colex(x)+c-1
        if not in_Dbounded(x,c): drop['bounded']+=1; continue
        if jfun(x,c)>3: drop['j']+=1; continue
        if (c-cprev-(z-zprev))%7: drop['tool4']+=1; continue
        keep.append((x,c,z))
    return cand,keep,drop
FEAT={
 'z′':lambda x,c,z,xp,cp:z,
 'ℓ₁(x′,x_n)':lambda x,c,z,xp,cp:sum(abs(a-b) for a,b in zip(x,xp)),
 'ℓ∞(x′,x_n)':lambda x,c,z,xp,cp:max(abs(a-b) for a,b in zip(x,xp)),
 '∣x′∩x_n∣':lambda x,c,z,xp,cp:len(set(x)&set(xp)),
 'j(x′,C′)':lambda x,c,z,xp,cp:jfun(x,c),
 'C′−C_n':lambda x,c,z,xp,cp:c-cp,
 '∣C′−C_n∣':lambda x,c,z,xp,cp:abs(c-cp),
}
RULES=[]
for f in FEAT:
    for d in ('min','max'): RULES.append(((f,d),))
for (f1,f2) in itertools.permutations(FEAT,2):
    for d1 in ('min','max'):
        for d2 in ('min','max'): RULES.append(((f1,d1),(f2,d2)))
def pick(rule,keep,xp,cp):
    """unique choice or None if tie remains"""
    cs=keep
    for f,d in rule:
        vals=[FEAT[f](x,c,z,xp,cp) for x,c,z in cs]; b=min(vals) if d=='min' else max(vals)
        cs=[k for k,v in zip(cs,vals) if v==b]
    return cs[0] if len(cs)==1 else None
def analyse(chain_x,chain_c,chain_z,label):
    """chain_* are the observed (or planted) sequences; fibers use M[t+1] of the real data (planted chain keeps the same m)."""
    rec=[]; drops=collections.Counter(); fdist=collections.Counter(); edge=collections.Counter()
    for t in range(N):
        cand,keep,drop=valid_fiber(t,chain_x[t],chain_c[t],chain_z[t])
        for k,v in drop.items(): drops[k]+=v
        chosen=(chain_x[t+1],chain_c[t+1],chain_z[t+1])
        assert chosen in keep, f'{label}: chosen state not in its own valid fiber at t={t}'
        isedge=chain_c[t+1] in chain_x[t+1]
        fdist[(isedge,len(keep))]+=1
        rec.append((t,keep,chosen,chain_x[t],chain_c[t],REGK(t),CLS[t+1]))
    multi=[r for r in rec if len(r[1])>=2]
    res={}
    for regkey in ('weekday','cls','weekday×cls'):
        groups=collections.defaultdict(list)
        for r in multi:
            g=r[5] if regkey=='weekday' else (r[6] if regkey=='cls' else (r[5],r[6]))
            groups[g].append(r)
        res[regkey]={}
        for g,rs in sorted(groups.items(),key=lambda kv:str(kv[0])):
            tr=[r for r in rs if TRAIN(r[0])]; te=[r for r in rs if not TRAIN(r[0])]
            best=None
            for rule in RULES:
                ok_tr=sum(pick(rule,r[1],r[3],r[4])==r[2] for r in tr)
                if best is None or ok_tr>best[1]: best=(rule,ok_tr)
                if ok_tr==len(tr): break
            rule,ok_tr=best
            ok_te=sum(pick(rule,r[1],r[3],r[4])==r[2] for r in te)
            res[regkey][g]=(len(tr),ok_tr,len(te),ok_te,rule)
    return drops,fdist,len(multi),res
def fmt_rule(rule): return ' ואז '.join(f'{d} {f}' for f,d in rule)
# ---------- planted control: Tue -> max |x'∩x_n| (tie: min z'); Sat -> min z'; other -> max z'
PL={'Tue':(('∣x′∩x_n∣','max'),('z′','min')),'Sat':(('z′','min'),),'other':(('z′','max'),)}
px=[X[0]];pc=[C[0]];pz=[Z[0]]
for t in range(N):
    _,keep,_=valid_fiber(t,px[t],pc[t],pz[t])
    ch=pick(PL[REGK(t)],keep,px[t],pc[t]) if len(keep)>1 else keep[0]
    px.append(ch[0]);pc.append(ch[1]);pz.append(ch[2])
d_,f_,nm_,res_=analyse(px,pc,pz,'control')
okc=all(v[1]==v[0] and v[3]==v[2] for v in res_['weekday'].values())
P('## P2-fiber: הסיב החוקי וכלל הבחירה בתוכו')
P('**הביקורת:** שרשרת שתולה על אותם סיבים אמיתיים, כלומר אותם m_{n+1}. הכלל: ביום שלישי נבחר max ∣x′∩x_n∣, ושוויון נשבר לפי min z′. בשבת נבחר min z′. בשאר הימים נבחר max z′.')
for g,(ntr,oktr,nte,okte,rule) in res_['weekday'].items():
    P(f'- **ביקורת, {g}:** באימון {oktr}/{ntr}, במבחן {okte}/{nte}. הכלל שנמצא: {fmt_rule(rule)}.')
P(f'- **הביקורת:** {"עברה (100%)" if okc else "**נכשלה**"}.')
ctrl=okc
if okc:
    drops,fdist,nmulti,res=analyse(X,C,Z,'S11')
    P(''); P('### S11: הסיב החוקי')
    P(f'- **מה סוננו מכל הסיבים ‏Φ⁻¹(m_{{n+1}}):** חוץ ל־D_bounded {drops["bounded"]}; ‏j > 3 {drops["j"]}; ‏TOOL4 ביחס לצעד n: {drops["tool4"]}.')
    P('  - **‏TOOL4 לא מסנן כלום, וזו זהות:** ‏z′ mod 7 = C′ − 1 ו־z_n mod 7 = C_n − 1. לכן ‏(C′ − C_n) ≡ (z′ − z_n) (mod 7) מתקיים לכל מועמד.')
    P('  - **‏j ≤ 3 לא מסנן כלום:** הוא נובע מ־R′ ≥ C′.')
    P('')
    P('| נקודה n+1 | f_valid=1 | 2 | 3 | 4 | 5 |'); P('|---|---|---|---|---|---|')
    for e,nm in ((True,'שפה (294)'),(False,'פנים (1,454)')):
        P(f'| {nm} | '+' | '.join(str(fdist[(e,k)]) for k in range(1,6))+' |')
    P(f'- **מעברים עם f_valid ≥ 2:** {nmulti}.')
    P(''); P('### S11: כלל הבחירה בתוך הסיב, לכל משטר')
    P(f'**הבדיקה:** {len(RULES)} כללים: argmin או argmax של תכונה אחת, או של זוג תכונות בסדר לקסיקוגרפי. התכונות: z′, ‏ℓ₁, ‏ℓ∞, ‏∣x′∩x_n∣, ‏j′, ‏C′−C_n, ‏∣C′−C_n∣. בכל משטר נבחר הכלל הטוב ביותר באימון (1,400), ונמדד על המבחן (348). שוויון שנשאר בסוף נספר ככישלון.')
    P('')
    for regkey in ('weekday','cls','weekday×cls'):
        P(f'**החלוקה: {regkey}**'); P('')
        P('| משטר | אימון: נכונים / סה״כ | מבחן: נכונים / סה״כ | הכלל הטוב ביותר באימון |'); P('|---|---|---|---|')
        for g,(ntr,oktr,nte,okte,rule) in res[regkey].items():
            P(f'| {g} | {oktr}/{ntr} | {okte}/{nte} | {fmt_rule(rule)} |')
        P('')
    zero=[(rk,g) for rk in res for g,v in res[rk].items() if v[1]==v[0] and v[3]==v[2] and v[0]+v[2]>=10]
    P(f'**כללים עם 0 טעויות גם באימון וגם במבחן, במשטר עם 10 מעברים לפחות:** {zero if zero else "אין"}.')
open('out_p2fiber.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_p2fiber.txt','w').write(repr({'P2-fiber':ctrl}))
print('\n'.join(out))
