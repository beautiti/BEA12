"""P2-fiber and P1-cycle EXACTLY per the user's spec (see exact_spec.py header for regimes).
Two completions the spec leaves undefined are stated in the output: tie-break of the planted Tue rule (min z'),
and the planted choice on the 232 transitions to days other than Tue/Sat (min z'; they belong to no weekday regime)."""
import sys, csv, itertools, collections, random
sys.path.insert(0,'.')
from common_ext import *
TR=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
TV=list(csv.DictReader(open(SRC+'time_variable_hebrew_S11.csv',encoding='utf-8-sig')))
def clsreg(t):
    if TR[t]['nominal']=='1': return 'regular (nominal)'
    if CLS[t+1] in ('added','replaced'): return CLS[t+1]
    return None   # 233 shifted transitions into a regular record: no label in the spec
WK=lambda t: WDAY[t+1] if WDAY[t+1] in ('Tue','Sat') else None
out=[];P=out.append;CTRL={}
def valid_fiber(t,xp,cp,zp):
    keep=[];drop=collections.Counter()
    for x,c in psi_inverse(M[t+1]):
        z=7*colex(x)+c-1
        if not in_Dbounded(x,c): drop['D_bounded']+=1; continue
        if jfun(x,c)>3: drop['j']+=1; continue
        if (c-cp-(z-zp))%7: drop['TOOL4']+=1; continue
        keep.append((x,c,z))
    return keep,drop
FEAT={"z′":lambda x,c,z,xp,cp:z,"ℓ₁":lambda x,c,z,xp,cp:sum(abs(a-b) for a,b in zip(x,xp)),"ℓ∞":lambda x,c,z,xp,cp:max(abs(a-b) for a,b in zip(x,xp)),
      "∣x′∩x_n∣":lambda x,c,z,xp,cp:len(set(x)&set(xp)),"j′":lambda x,c,z,xp,cp:jfun(x,c),"C′−C_n":lambda x,c,z,xp,cp:c-cp}
RULES=[((f,d),) for f in FEAT for d in ('min','max')]+[((f1,d1),(f2,d2)) for f1,f2 in itertools.permutations(FEAT,2) for d1 in ('min','max') for d2 in ('min','max')]
def pick(rule,keep,xp,cp):
    cs=keep
    for f,d in rule:
        v=[FEAT[f](x,c,z,xp,cp) for x,c,z in cs]; b=min(v) if d=='min' else max(v); cs=[k for k,w in zip(cs,v) if w==b]
    return cs[0] if len(cs)==1 else None
fr=lambda r:' ואז '.join(f'{d} {f}' for f,d in r)
def run(cx,cc,cz):
    recs=[];drops=collections.Counter();fd=collections.Counter()
    for t in range(N):
        keep,dr=valid_fiber(t,cx[t],cc[t],cz[t]); drops.update(dr)
        ch=(cx[t+1],cc[t+1],cz[t+1]); assert ch in keep
        fd[(cc[t+1] in cx[t+1],len(keep))]+=1; recs.append((t,keep,ch,cx[t],cc[t]))
    multi=[r for r in recs if len(r[1])>=2]; res={}
    for split,kf in (('weekday B',WK),('cls',clsreg)):
        g=collections.defaultdict(list)
        for r in multi:
            k=kf(r[0])
            if k is not None: g[k].append(r)
        res[split]={}
        for k,rs in sorted(g.items()):
            tr=[r for r in rs if TRAIN(r[0])]; te=[r for r in rs if not TRAIN(r[0])]
            best=max(RULES,key=lambda ru:sum(pick(ru,r[1],r[3],r[4])==r[2] for r in tr))
            a=sum(pick(best,r[1],r[3],r[4])==r[2] for r in tr); b=sum(pick(best,r[1],r[3],r[4])==r[2] for r in te)
            res[split][k]=(len(tr),a,len(te),b,best)
    return drops,fd,len(multi),res
# control
PL={'Tue':(("∣x′∩x_n∣",'max'),("z′",'min')),'Sat':(("z′",'min'),),None:(("z′",'min'),)}
px,pc,pz=[X[0]],[C[0]],[Z[0]]
for t in range(N):
    keep,_=valid_fiber(t,px[t],pc[t],pz[t]); ch=keep[0] if len(keep)==1 else pick(PL[WK(t)],keep,px[t],pc[t])
    px.append(ch[0]);pc.append(ch[1]);pz.append(ch[2])
_,_,_,rc=run(px,pc,pz)
P('## P2-fiber, לפי המפרט')
P('**השלמות שהמפרט לא מגדיר:**')
P('- **שוויון בכלל של יום שלישי:** נשבר לפי min z′.')
P('- **232 המעברים לימים שאינם שלישי או שבת:** אינם שייכים לאף משטר של יום בשבוע. בשרשרת השתולה נבחר בהם min z′.')
P('- **החלוקה לפי cls:** ‏regular = 1,283 המעברים הנומינליים; ‏added = 144; ‏replaced = 88. ל־233 המעברים המוזזים שמגיעים לרשומה רגילה אין תווית במפרט, ולכן הם לא נכללו.')
okc=all(v[1]==v[0] and v[3]==v[2] for v in rc['weekday B'].values())
for k,v in rc['weekday B'].items(): P(f'- **ביקורת, {k}:** באימון {v[1]}/{v[0]}, במבחן {v[3]}/{v[2]}. הכלל שזוהה: {fr(v[4])}.')
CTRL['P2-fiber']=okc; P(f'- **הביקורת:** {"עברה (100%)" if okc else "**נכשלה, ולכן התוצאה לא מדווחת**"}.')
if okc:
    drops,fd,nm,res=run(X,C,Z)
    P(f'- **מה הסננים הוציאו מכל הסיבים:** D_bounded {drops["D_bounded"]}; ‏j {drops["j"]}; ‏TOOL4 {drops["TOOL4"]}.')
    P('| n+1 | f_valid=1 | 2 | 3 | 4 | 5 |'); P('|---|---|---|---|---|---|')
    for e,lab in ((True,'שפה (294)'),(False,'פנים (1,454)')): P(f'| {lab} | '+' | '.join(str(fd[(e,k)]) for k in range(1,6))+' |')
    P(f'- **מעברים עם f_valid ≥ 2:** {nm}.')
    for sp,d in res.items():
        P(f'**{sp}**'); P('| משטר | אימון | % | מבחן | % | הכלל הטוב ביותר באימון |'); P('|---|---|---|---|---|---|')
        for k,(a,b,c_,d_,ru) in d.items(): P(f'| {k} | {b}/{a} | {100*b/a:.1f} | {d_}/{c_} | {100*d_/c_ if c_ else 0:.1f} | {fr(ru)} |')
# P1-cycle
COMP={'B_year_kind':lambda t:H[t+1]['B_year_kind'],'B_leap':lambda t:H[t+1]['B_leap'],'B_heb_month_no':lambda t:H[t+1]['B_heb_month_no(Nisan=1)'],
      'B_holiday_flag':lambda t:int(bool(H[t+1]['B_categories'])),'B_weekday':lambda t:TV[t+1]['B_hebrew_weekday'],'cls_{n+1}':lambda t:clsreg(t) or 'unlabeled'}
TG={'I_edge(n+1)':lambda t:int(C[t+1] in X[t+1]),'I_ΔC=0':lambda t:int(C[t+1]==C[t]),'j_{n+1}':lambda t:jfun(X[t+1],C[t+1])}
P(''); P('## P1-cycle, לפי המפרט')
P('**השדות:** ‏B_weekday הוא B_hebrew_weekday. ב־cls_{n+1}, ‏233 המעברים שאין להם תווית במפרט סומנו unlabeled.')
P('')
P('| מפתח | מטרה | הקשרים | חוזרים (מעברים) | סותרים | ביקורת |'); P('|---|---|---|---|---|---|')
rnd=random.Random(3); allok=True; zero=[]
for r in range(1,7):
    for cb in itertools.combinations(COMP,r):
        for tn,tf in TG.items():
            d=collections.defaultdict(set);cnt=collections.Counter();tab={};dp=collections.defaultdict(set)
            for t in range(N):
                k=tuple(COMP[c](t) for c in cb); d[k].add(tf(t)); cnt[k]+=1; tab.setdefault(k,rnd.randint(0,3)); dp[k].add(tab[k])
            rep=[k for k in d if cnt[k]>1]; bad=sum(len(d[k])>1 for k in rep); cbad=sum(len(dp[k])>1 for k in rep)
            allok&=cbad==0
            if rep and not bad: zero.append((cb,tn))
            P(f'| {" + ".join(cb)} | {tn} | {len(d)} | {len(rep)} ({sum(cnt[k] for k in rep)}) | {bad} | {"עברה" if cbad==0 else "נכשלה"} |')
CTRL['P1-cycle']=allok
P(f'**הביקורות:** {"כולן עברו" if allok else "יש ביקורת שנכשלה"}.')
P(f'**מפתחות עם 0 סתירות:** {zero if zero else "אין"}.')
open('out_exact_spec_p2p1.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_exact_p2p1.txt','w').write(repr(CTRL))
print('\n'.join(l for l in out if not l.startswith('| B_') and not l.startswith('| cls')))
