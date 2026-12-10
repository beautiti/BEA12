"""P1-cycle: cyclic calendar keys (no running counters, no x_n, no months_since_epoch): all non-empty subsets of
(B_year_kind, B_leap, B_heb_month_no, B_holiday_flag, weekday(n+1), cls(n+1)); targets: edge(n+1), dC=0, j(n+1).
Each row is paired with a planted control on exactly the same contexts (target = fixed function of the key)."""
import sys, itertools, collections, random
sys.path.insert(0,'.')
from common_ext import *
rnd=random.Random(5)
COMP={'year_kind':lambda t:H[t+1]['B_year_kind'],'leap':lambda t:H[t+1]['B_leap'],'month':lambda t:H[t+1]['B_heb_month_no(Nisan=1)'],
      'holiday':lambda t:int(bool(H[t+1]['B_categories'])),'weekday':lambda t:WDAY[t+1],'cls':lambda t:CLS[t+1]}
TG={'I_edge(n+1)':lambda t:int(C[t+1] in X[t+1]),'I_ΔC=0':lambda t:int(C[t+1]==C[t]),'j_{n+1}':lambda t:jfun(X[t+1],C[t+1])}
out=[];P=out.append
P('## P1-cycle: מפתחות לוח מחזוריים')
P('**המפתחות:** כל 63 הצירופים של (סוג שנה, מעוברת, חודש עברי, דגל מועד, יום בשבוע של n+1, ‏cls_{n+1}). אין בהם מונים רצים, ‏x_n או months_since_epoch.')
P('')
P('**הביקורת בכל שורה:** מטרה שתולה שהיא פונקציה קבועה של המפתח, על אותם הקשרים בדיוק. היא חייבת לתת 0 סתירות.')
P('')
P('| מפתח | מטרה | הקשרים | חוזרים (מעברים) | סותרים | ביקורת |'); P('|---|---|---|---|---|---|')
allok=True; zero=[]
for r in range(1,7):
    for comb_ in itertools.combinations(COMP,r):
        key=lambda t,cb=comb_:tuple(COMP[c](t) for c in cb)
        for tn,tf in TG.items():
            d=collections.defaultdict(set);cnt=collections.Counter();tab={};dp=collections.defaultdict(set)
            for t in range(N):
                k=key(t); d[k].add(tf(t)); cnt[k]+=1
                if k not in tab: tab[k]=rnd.randint(0,3)
                dp[k].add(tab[k])
            rep=[k for k in d if cnt[k]>1]; bad=sum(1 for k in rep if len(d[k])>1); cov=sum(cnt[k] for k in rep)
            cbad=sum(1 for k in rep if len(dp[k])>1); ok=cbad==0; allok&=ok
            if rep and bad==0: zero.append((comb_,tn,len(rep),cov))
            P(f'| {" + ".join(comb_)} | {tn} | {len(d)} | {len(rep)} ({cov}) | {bad} | {"עברה" if ok else "נכשלה"} |')
P('')
P(f'**ביקורות:** {"כולן עברו" if allok else "**יש ביקורת שנכשלה**"}.')
P(f'**מפתחות עם 0 סתירות, כשיש לפחות הקשר חוזר אחד:** {zero if zero else "אין"}.')
open('out_p1cycle.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open('ctrl_p1cycle.txt','w').write(repr({'P1-cycle':allok}))
print('\n'.join(out[-3:])); print(len([l for l in out if l.startswith('| ') and 'סותרים' not in l]))
