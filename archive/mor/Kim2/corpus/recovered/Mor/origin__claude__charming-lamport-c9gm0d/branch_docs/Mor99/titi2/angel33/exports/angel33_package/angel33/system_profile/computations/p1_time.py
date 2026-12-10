# Part 1: TIME LAW over the whole system S1-S11 (definitions, data, Hebrew calendar version B).
import csv,sys,datetime as dt,collections as co
from pyluach import dates as hd
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
D=[dt.date.fromisoformat(r['date']) for r in R]; S=[r['segment'] for r in R]; C=[int(r['Abc']) for r in R]
WD=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
WEEKLY={'S1','S2','S3','S4','S5','S6','S7'}
def nominal_days(s): return {1} if s in WEEKLY else {1,5}          # Tue ; Tue+Sat
def nominal_tr(s,a,b,h):
    if s in WEEKLY: return a==1 and b==1 and h==7
    return (a==1 and b==5 and h==4) or (a==5 and b==1 and h==3)
seg=co.OrderedDict()
for n in range(N): seg.setdefault(S[n],[]).append(n)
print('## 1A. Transition class per regime (within regime): nominal / shifted ; freezes dC=0 in each')
tot=co.Counter()
for s,ns in seg.items():
    nom=sh=fn=fs=0
    for n in ns:
        if n==0 or S[n-1]!=s: continue
        h=(D[n]-D[n-1]).days; isn=nominal_tr(s,D[n-1].weekday(),D[n].weekday(),h)
        if isn: nom+=1; fn+= C[n]==C[n-1]
        else: sh+=1; fs+= C[n]==C[n-1]
    tot['nom']+=nom; tot['sh']+=sh; tot['fn']+=fn; tot['fs']+=fs
    print(f"{s}| nominal={nom} shifted={sh} | dC=0: nominal {fn}, shifted {fs}")
print('TOTAL|',dict(tot))
print('\n## 1B. cls of target record per regime (TUE / SAT / SHIFTED_OTHER), transitions within regime')
for s,ns in seg.items():
    c=co.Counter()
    for n in ns:
        if n==0 or S[n-1]!=s: continue
        w=D[n].weekday(); c['TUE' if w==1 else 'SAT' if (w==5 and s not in WEEKLY) else 'SHIFTED_OTHER']+=1
    print(f"{s}| {dict(c)}")
print('\n## 1C. Record classification per Hebrew week (version B: week = civil Sat..Fri), regular / added / replaced')
def wk(d): return d-dt.timedelta(days=(d.weekday()+2)%7)
tot=co.Counter(); cls=[None]*N
for s,ns in seg.items():
    weeks=co.OrderedDict()
    for n in ns: weeks.setdefault(wk(D[n]),[]).append(n)
    c=co.Counter()
    for w,ms in weeks.items():
        nd=nominal_days(s); present={D[n].weekday() for n in ms if D[n].weekday() in nd}
        missing=len(nd-present); off=[n for n in ms if D[n].weekday() not in nd]
        for n in ms:
            if D[n].weekday() in nd: cls[n]='regular'
        for i,n in enumerate(off): cls[n]='replaced' if i<missing else 'added'
        for n in ms: c[cls[n]]+=1
    tot.update(c); print(f"{s}| {dict(c)} | weeks={len(weeks)}")
print('TOTAL|',dict(tot))
print('\n## 1D. Hebrew calendar, version B (Hebrew date = civil date + 1): records on Yom Tov (Israel) and on Shabbat')
for s,ns in seg.items():
    yt=[];sh=[]
    for n in ns:
        g=hd.GregorianDate.from_pydate(D[n]+dt.timedelta(days=1)); h=g.to_heb()
        f=h.festival(israel=True,include_working_days=False)
        if f: yt.append(f"{D[n]}:{f}")
        if (D[n]+dt.timedelta(days=1)).weekday()==5: sh.append(f"{D[n]}:{h.hebrew_date_string() if hasattr(h,'hebrew_date_string') else h}")
    print(f"{s}| yom-tov records={len(yt)} {yt[:12]} | shabbat records={len(sh)} {sh[:6]}")
print('\n## 1E. Long intervals (resets): weekly regimes h>=14, two-slot regimes h>=7')
for n in range(1,N):
    if S[n]!=S[n-1]: continue
    h=(D[n]-D[n-1]).days
    if (S[n] in WEEKLY and h>=14) or (S[n] not in WEEKLY and h>=7): print(f"{S[n]}| {D[n-1]} -> {D[n]} h={h}")
open(sys.argv[2],'w').write('\n'.join(f"{R[n]['id']},{cls[n]}" for n in range(N)))
print('DONE')
