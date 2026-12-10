"""C__AUDIT_77.md numeric claims on raw input_from_raw_S.csv. Breaks per AP1 as written: h>=7 (S8-S11), h>=14 (S1-S7).
Hebrew calendar: own arithmetic implementation (Dershowitz-Reingold fixed-date formulas, written here; mine) to test
ZT3 'no record on Yom Tov' (N2: 0/3,404) and maps3 Q8(7) 'from S6 no draw on the eve of Yom Tov'. Yom Tov set (mine, stated):
Israel list 1-2 Tishrei, 10 Tishrei, 15 Tishrei, 22 Tishrei, 15 Nisan, 21 Nisan, 6 Sivan; diaspora adds 23 Tishrei, 16 Nisan, 22 Nisan, 7 Sivan."""
import csv, datetime as dt, collections as co, itertools as it, math
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R:
    r['d']=dt.date.fromisoformat(r['date']); r['C']=int(r['Abc']); r['x']=[int(r[c]) for c in 'Q W E R T y'.split()]
seg=co.OrderedDict()
for r in R: seg.setdefault(r['segment'],[]).append(r)
# breaks
tot=0
for s,L in seg.items():
    th=7 if s in ('S8','S9','S10','S11') else 14
    b=[(L[i]['date'],(L[i]['d']-L[i-1]['d']).days) for i in range(1,len(L)) if (L[i]['d']-L[i-1]['d']).days>=th]
    tot+=len(b); print(s,'breaks (h>=%d):'%th,len(b),b if s=='S11' else '')
print('total breaks S1-S11:',tot,'(doc E8: 15)')
S=seg['S11']
bl=[0]+[i for i in range(1,len(S)) if (S[i]['d']-S[i-1]['d']).days>=7]
print('S11 blocks:',len(bl),'(doc 8); break-crossing transitions:',len(bl)-1,'(doc E1: 7); h==7 breaks:',[S[i]['date'] for i in bl[1:] if (S[i]['d']-S[i-1]['d']).days==7])
wd=lambda d:d.strftime('%a')
starts=[(wd(S[i]['d']),(S[i+1]['d']-S[i]['d']).days if i+1<len(S) else None,S[i]['C'],S[i]['date']) for i in bl]
print('block starts (weekday, h to next, C, date):',starts)
# x6 holes S11, and per-coordinate holes
for k in range(6):
    vals={r['x'][k] for r in S}; lo,hi=min(vals),max(vals)
    print('S11 x%d range %d-%d holes'%(k+1,lo,hi),sorted(set(range(lo,hi+1))-vals))
# Hebrew calendar
EPOCH=-1373427  # fixed date of 1 Tishrei AM 1 (R.D.)
def leap(y): return (7*y+1)%19<7
def months(y): return 13 if leap(y) else 12
def elapsed(y):
    m=(235*y-234)//19; p=12084+13753*m; d=m*29+p//25920
    return d+1 if (3*(d+1))%7<3 else d
def ny_delay(y):
    a,b,c=elapsed(y-1),elapsed(y),elapsed(y+1)
    return 2 if c-b==356 else (1 if b-a==382 else 0)
def newyear(y): return EPOCH+elapsed(y)+ny_delay(y)
def ylen(y): return newyear(y+1)-newyear(y)
def mlen(y,m):
    if m in (2,4,6,10,13): return 29
    if m==12 and not leap(y): return 29
    if m==8 and ylen(y)%10!=5: return 29
    if m==9 and ylen(y)%10==3: return 29
    return 30
def fixed(y,m,d):
    f=newyear(y)+d-1
    if m<7:
        for mm in range(7,months(y)+1): f+=mlen(y,mm)
        for mm in range(1,m): f+=mlen(y,mm)
    else:
        for mm in range(7,m): f+=mlen(y,mm)
    return f
# sanity: known dates (Rosh Hashana 5785 = 2024-10-03; Pesach 5784 = 2024-04-23; Shavuot 5786 = 2026-05-22)
rd=lambda g:g.toordinal()
for (y,m,d),g in [((5785,7,1),dt.date(2024,10,3)),((5784,1,15),dt.date(2024,4,23)),((5786,3,6),dt.date(2026,5,22)),((5729,7,10),dt.date(1968,10,2))]:
    print('sanity',y,m,d,dt.date.fromordinal(fixed(y,m,d)),'expected',g,fixed(y,m,d)==rd(g))
IL=[(7,1),(7,2),(7,10),(7,15),(7,22),(1,15),(1,21),(3,6)]; DI=IL+[(7,23),(1,16),(1,22),(3,7)]
def ytset(lst):
    s=set()
    for y in range(5725,5790):
        for m,d in lst: s.add(fixed(y,m,d))
    return s
for name,lst in (('Israel',IL),('diaspora',DI)):
    yt=ytset(lst); eve={f-1 for f in yt}
    for grp in (('S1','S2','S3','S4','S5'),('S6','S7','S8','S9','S10','S11')):
        recs=[r for g in grp for r in seg[g]]
        on=[r['date'] for r in recs if rd(r['d']) in yt]; ev=[r['date'] for r in recs if rd(r['d']) in eve and rd(r['d']) not in yt]
        print(name,grp[0]+'-'+grp[-1],'records',len(recs),'on Yom Tov:',len(on),on[:8],'| on eve (not itself YT):',len(ev),ev[:8])
    # slots (Tue/Sat) in S6-S11 that fall on Yom Tov: how many such nominal slots exist in the date span
    d0,d1=seg['S6'][0]['d'],seg['S11'][-1]['d']
    sl=[d0+dt.timedelta(k) for k in range((d1-d0).days+1) if (d0+dt.timedelta(k)).weekday() in (1,5)]
    print(name,'Tue/Sat slots S6..end falling on Yom Tov:',sum(rd(d) in yt for d in sl),'| on eve:',sum(rd(d) in eve for d in sl))
print('-- evening-draw reading (mine, stated): an evening record on civil date D belongs to Hebrew day D+1; count records with D+1 in Yom Tov (incl. D itself YT)')
for name,lst in (('Israel',IL),('diaspora',DI)):
    yt=ytset(lst)
    for grp in (('S1','S2','S3','S4','S5'),('S6','S7','S8','S9','S10','S11')):
        recs=[r for g in grp for r in seg[g]]
        hits=[r['date'] for r in recs if rd(r['d'])+1 in yt]
        print(name,grp[0]+'-'+grp[-1],'records with Hebrew day (evening) = Yom Tov:',len(hits),'/',len(recs),hits[:20])
    first=[r['date'] for r in R if rd(r['d'])+1 in yt]
    print(name,'last such record in the whole file:',first[-1] if first else None)
print('-- 5 conflicting start pairs: blocks whose first transition has input (Sat, h=3); output C of the 2nd record')
outs=[S[i+1]['C'] for i in bl if i+1<len(S) and wd(S[i]['d'])=='Sat' and (S[i+1]['d']-S[i]['d']).days==3]
print('outputs',outs,'conflicting pairs',sum(a!=b for a,b in it.combinations(outs,2)),'(doc: C = 3/1/6/6, 5 pairs)')
print('-- |Omega_S11| variants (doc N1: 16,211,398 with x6 holes, 16,222,857 without; maps3: 16,273,488)')
X=[r['x'] for r in S]; rng=[(min(x[k] for x in X),max(x[k] for x in X)) for k in range(6)]
H={1:{29,30,31},4:{8},5:{12,14}}; res=co.Counter()
for x in it.combinations(range(1,38),6):
    inr=all(rng[k][0]<=x[k]<=rng[k][1] for k in range(6))
    for C in range(1,8):
        j=sum(v<C for v in x)
        for key,ok in (('all',True),('range&j<=3',inr and j<=3)):
            if not ok: continue
            for hk,hs in (('noholes',{}),('holes x2,x5',{1:H[1],4:H[4]}),('holes x2,x5,x6',H)):
                if not any(x[k] in v for k,v in hs.items()): res[(key,hk)]+=1
for k,v in sorted(res.items()): print(k,v)
print('S6 first date',seg['S6'][0]['date'])
