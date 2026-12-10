"""P1-cycle with the 233 shifted transitions into a regular record treated as the user answered (they belong to S11, not to a cls regime):
keys that contain cls_{n+1} are evaluated only on transitions that HAVE a cls label (1,283 + 144 + 88 = 1,515); keys without cls on all 1,748.
B_weekday = B_hebrew_weekday (a bijection of civil phi, verified: 7 pairs). Control per row: planted function of the key, same contexts."""
import sys, csv, itertools, collections, random
sys.path.insert(0,'/home/user/Mor/unified_units/EXT')
from common_ext import *
TR=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
TV=list(csv.DictReader(open(SRC+'time_variable_hebrew_S11.csv',encoding='utf-8-sig')))
def clsl(t):
    if TR[t]['nominal']=='1': return 'regular'
    return CLS[t+1] if CLS[t+1] in ('added','replaced') else None
COMP={'B_year_kind':lambda t:H[t+1]['B_year_kind'],'B_leap':lambda t:H[t+1]['B_leap'],'B_heb_month_no':lambda t:H[t+1]['B_heb_month_no(Nisan=1)'],
      'B_holiday_flag':lambda t:int(bool(H[t+1]['B_categories'])),'B_weekday':lambda t:TV[t+1]['B_hebrew_weekday'],'cls_{n+1}':clsl}
TG={'I_edge(n+1)':lambda t:int(C[t+1] in X[t+1]),'I_ΔC=0':lambda t:int(C[t+1]==C[t]),'j_{n+1}':lambda t:jfun(X[t+1],C[t+1])}
rnd=random.Random(3); out=[];P=out.append; allok=True; zero=[]
P('## P1-cycle: ‏233 המעברים לא שויכו לאף ערך של cls')
P('**מתחום הבדיקה:** במפתחות שמכילים cls נבדקו 1,515 מעברים, ובשאר המפתחות 1,748.')
P('')
P('| מפתח | מטרה | מעברים | הקשרים | חוזרים (מעברים) | סותרים | ביקורת |'); P('|---|---|---|---|---|---|---|')
for r in range(1,7):
    for cb in itertools.combinations(COMP,r):
        dom=[t for t in range(N) if 'cls_{n+1}' not in cb or clsl(t) is not None]
        for tn,tf in TG.items():
            d=collections.defaultdict(set);cnt=collections.Counter();tab={};dp=collections.defaultdict(set)
            for t in dom:
                k=tuple(COMP[c](t) for c in cb); d[k].add(tf(t)); cnt[k]+=1; tab.setdefault(k,rnd.randint(0,3)); dp[k].add(tab[k])
            rep=[k for k in d if cnt[k]>1]; bad=sum(len(d[k])>1 for k in rep); cb_=sum(len(dp[k])>1 for k in rep); allok&=cb_==0
            if rep and not bad: zero.append((cb,tn))
            P(f'| {" + ".join(cb)} | {tn} | {len(dom)} | {len(d)} | {len(rep)} ({sum(cnt[k] for k in rep)}) | {bad} | {"עברה" if cb_==0 else "נכשלה"} |')
P(f'**הביקורות:** {"כולן עברו" if allok else "יש ביקורת שנכשלה"}. **מפתחות עם 0 סתירות:** {zero if zero else "אין"}.')
open('out_p1_locked.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_p1.txt','w').write(repr(allok)); print(out[-1])
