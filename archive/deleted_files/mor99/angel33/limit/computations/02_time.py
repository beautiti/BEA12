# חוק הזמן על כל S1-S11: משבצות נומינליות, החלפות, תוספות, משבצות ריקות, מועדי הלוח העברי, חמישי לסירוגין, פערים
from common import *
from collections import Counter, defaultdict
import datetime as dt
d=load()
H=holiday_table(1967,2027)
def hol_near(day,w=1):
    out=[]
    for k in range(-w,w+1):
        q=day+dt.timedelta(days=k)
        if q in H: out.append(f'{H[q]}({k:+d})')
    return out
print('== weekday counts per segment (exact) ==')
for s in SEGS:
    g=d[d.segment==s]; c=Counter(g.dow)
    print(s,{DOWN[k]:c[k] for k in sorted(c)}, '| h multiset',dict(sorted(Counter(g.h.dropna().astype(int)).items())))
# first Saturday / first Thursday per segment
print('first Sat record:',d[d.dow==5].date.min().date(),' first Thu record:',d[d.dow==3].date.min().date())
print('Thu records per year:',dict(Counter(d[d.dow==3].date.dt.year)))
print()
# nominal law: weekly Tue until first Saturday era; Tue+Sat afterwards
SATSTART=pd.Timestamp('2000-07-08')
def nominal(day):
    if day<SATSTART: return day.weekday()==1
    return day.weekday() in (1,5)
dates=set(d.date)
start,end=d.date.min(),d.date.max()
slots=[start+pd.Timedelta(days=i) for i in range((end-start).days+1)]
slots=[x for x in slots if nominal(x)]
seg_of=lambda day: d.segment[d.date<=day].iloc[-1] if (d.date<=day).any() else 'S1'
onslot=[x for x in slots if x in dates]; empty=[x for x in slots if x not in dates]
off=d[[not nominal(x) for x in d.date]]
print('nominal slots',len(slots),'| filled',len(onslot),'| empty',len(empty),'| off-slot records',len(off))
# pair each off-slot record with an empty nominal slot in the same Mon..Sun week window (|delta|<=3); deterministic greedy by distance
emp=set(empty); used=set(); rows=[]
for _,r in off.iterrows():
    cands=sorted([e for e in emp if abs((e-r.date).days)<=3 and e not in used],key=lambda e:(abs((e-r.date).days),e))
    if cands:
        e=cands[0]; used.add(e)
        rows.append((r.date.date(),DOWN[r.dow],r.segment,'SHIFT',e.date(),DOWN[e.weekday()],hol_near(e.date()),hol_near(r.date.date())))
    else:
        rows.append((r.date.date(),DOWN[r.dow],r.segment,'ADD',None,None,hol_near(r.date.date()),[]))
R=pd.DataFrame(rows,columns=['date','dow','seg','kind','emptied_slot','slot_dow','hol_at_slot','hol_at_record'])
R.to_csv('time_offslot_pairing.csv',index=False)
print('SHIFT',(R.kind=='SHIFT').sum(),'ADD',(R.kind=='ADD').sum())
sh=R[R.kind=='SHIFT']
expl=sh.hol_at_slot.map(len)>0
print('SHIFT with Hebrew-calendar date at emptied slot (+-1 day):',expl.sum(),'of',len(sh))
print('SHIFT per segment:',dict(Counter(sh.seg)),' explained per segment:',dict(Counter(sh[expl].seg)))
print('ADD by weekday:',dict(Counter(R[R.kind=='ADD'].dow)),' ADD per segment:',dict(Counter(R[R.kind=='ADD'].seg)))
print('ADD with Hebrew date at record (+-1):',(R[R.kind=='ADD'].hol_at_record.map(len)>0).sum())
print('\nSHIFT list without calendar date at slot (+-1):')
for r in sh[~expl].itertuples(): print('  ',r.date,r.dow,r.seg,'slot',r.emptied_slot,r.slot_dow, 'hol+-3:',hol_near(r.emptied_slot,3))
rem_empty=[e for e in empty if e not in used]
print('\nempty slots not compensated:',len(rem_empty))
for e in rem_empty: print('  ',e.date(),DOWN[e.weekday()],'hol:',hol_near(e.date()))
# Thursday alternation: weeks containing a Thursday record; spacing in weeks between consecutive Thursday records
thu=d[d.dow==3].date
wk=((thu-pd.Timestamp('1968-09-05')).dt.days//7).values
sp=np.diff(wk)
print('\nThursday spacing in weeks (consecutive Thursday records):',dict(sorted(Counter(sp).items())))
# Thursday runs: maximal runs with spacing 2 (alternating) vs 1
runs=[];cur=[thu.iloc[0]]
for a,b,s_ in zip(thu.iloc[:-1],thu.iloc[1:],sp):
    if s_ in (1,2): cur.append(b)
    else: runs.append(cur); cur=[b]
runs.append(cur)
print('Thursday clusters (spacing<=2 weeks):',len(runs))
for r in runs:
    ws=[(x-pd.Timestamp('1968-09-05')).days//7 for x in r]
    pat=''.join(str(b-a) for a,b in zip(ws[:-1],ws[1:]))
    print('  ',r[0].date(),'->',r[-1].date(),'n=',len(r),'spacing',pat)
# gaps above nominal period
print('\n== intervals above nominal (weekly era: h>7; Tue/Sat era: h>4) ==')
for i in range(1,len(d)):
    a,b=d.date.iloc[i-1],d.date.iloc[i]; h=(b-a).days
    lim=7 if b<SATSTART else 4
    if h>lim:
        miss=[x.date() for x in slots if a<x<b]
        print(f'  {a.date()} -> {b.date()} h={h} seg {d.segment.iloc[i-1]}->{d.segment.iloc[i]} missed_slots={len(miss)} hol:{sorted(set(sum([hol_near(m) for m in miss],[])))}')
