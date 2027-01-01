# Reproduce IDENTITY_SKEW r1/r2/r3 = 1138/447/164 on S11 (raw). Week convention is NOT stated in the doc:
# both Saturday-start (SMF 2.6) and Tuesday-start (phi=0) are computed side by side (mine).
import csv, datetime as dt
from collections import Counter
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
d=[dt.date.fromisoformat(r['date']) for r in R]
def phi(x): return (x.weekday()-1)%7   # Tue=0
for name,start in (('week_sat',5),('week_tue',1)):
    wk=[(x-dt.timedelta(days=(x.weekday()-start)%7)) for x in d]
    cnt=Counter(wk); wset=set(wk)
    c=Counter()
    for i in range(len(d)):
        h=(d[i]-d[i-1]).days if i else None
        p=phi(d[i])
        prev_empty=(wk[i]-dt.timedelta(days=7)) not in wset
        shifted=p not in (0,4)
        if h is None or h>=5 or prev_empty or shifted: c['r3']+=1
        elif cnt[wk[i]]==3: c['r2']+=1
        elif (p,h) in ((0,3),(4,4)): c['r1']+=1
        else: c['r3']+=1
    print(name,dict(c))
# Variants (mine): toggle each r3 condition; report any that hit 1138/447/164
import itertools
hits=[]
for start in range(7):
    wk=[(x-dt.timedelta(days=(x.weekday()-start)%7)) for x in d]; cnt=Counter(wk); wset=set(wk)
    for use_h,use_pe,use_sh in itertools.product([0,1],repeat=3):
        c=Counter()
        for i in range(len(d)):
            h=(d[i]-d[i-1]).days if i else 99
            p=phi(d[i])
            r3=(use_h and h>=5) or (use_pe and (wk[i]-dt.timedelta(days=7)) not in wset) or (use_sh and p not in (0,4))
            if r3: c['r3']+=1
            elif cnt[wk[i]]==3: c['r2']+=1
            elif (p,h) in ((0,3),(4,4)): c['r1']+=1
            else: c['r3']+=1
        t=(c['r1'],c['r2'],c['r3'])
        if t==(1138,447,164): hits.append((start,use_h,use_pe,use_sh))
        if start in (1,5): print('start',start,'h,pe,sh',use_h,use_pe,use_sh,t)
print('exact hits:',hits)
