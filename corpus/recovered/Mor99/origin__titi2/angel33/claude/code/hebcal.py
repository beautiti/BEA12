import sys; sys.path.insert(0,'.')
from lib import *
import collections as c
from pyluach import dates
R=load(); S=bysegs(R)
def yomtov(d):
    h=dates.GregorianDate(d.year,d.month,d.day).to_heb()
    m,dd=h.month,h.day
    # Israel: 1-2 Tishrei, 10 Tishrei, 15 & 22 Tishrei, 15 & 21 Nisan, 6 Sivan
    if m==7 and dd in (1,2,10,15,22): return h
    if m==1 and dd in (15,21): return h
    if m==3 and dd==6: return h
    return None
def yomkippur_or_erev(d):
    h=dates.GregorianDate(d.year,d.month,d.day).to_heb(); return h
out={}
for s in SEGS:
    A=[(r['id'],str(r['date']),str(yomtov(r['date']))) for r in S[s] if yomtov(r['date'])]
    B=[(r['id'],str(r['date']),str(yomtov(r['date']+dt.timedelta(1)))) for r in S[s] if yomtov(r['date']+dt.timedelta(1))]
    out[s]=dict(n=len(S[s]),A_count=len(A),B_count=len(B),A=A,B=B)
    print(s,len(S[s]),'A',len(A),'B',len(B))
print('S6-S11 B total',sum(out[s]['B_count'] for s in SEGS[5:]),'of',sum(out[s]['n'] for s in SEGS[5:]))
print(dump('hebcal_yomtov.json',out))
for s in SEGS[:5]: print(s,'A',out[s]['A']); print(s,'B',out[s]['B'])
TUE,SAT=1,5
tset={r['t'] for r in R}
def slots(seg): return (TUE,) if int(seg[1:])<=7 else (TUE,SAT)
tab={}
for s in SEGS:
    v=S[s]; cnt=c.Counter()
    for k in range(v[0]['t'],v[-1]['t']+1):
        d=dt.date.fromordinal(k)
        if d.weekday() not in slots(s): continue
        for ver,dd in (('A',d),('B',d+dt.timedelta(1))):
            y=yomtov(dd) is not None
            cnt[f'{ver}_yt={int(y)}_held={int(k in tset)}']+=1
    tab[s]=dict(sorted(cnt.items())); print(s,tab[s])
print(dump('hebcal_slot_table.json',tab))
