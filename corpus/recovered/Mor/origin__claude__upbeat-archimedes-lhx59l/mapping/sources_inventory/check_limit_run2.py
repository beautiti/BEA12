"""C__LIMIT_RUN2_REPORT.md numeric claims on raw input_from_raw_S.csv (all S1-S11).
Readings (mine, stated): nominal slots = Tue (S1-S7), Tue+Sat (S8-S11); nominal transition = slot->next slot (h=7 in S1-S7; h in {3,4} Tue/Sat in S8-S11);
class rule = SMF 2.6 generalised per regime (week starts Saturday; missing = #slot weekdays - #slot weekdays present).
Hebrew 'version B' read as evening convention: slot/record on civil D belongs to Hebrew day D+1 (Israel Yom Tov list, functions from check_audit77.py)."""
import csv, datetime as dt, collections as co, math, itertools as it
src=open('check_audit77.py').read(); exec(src[src.index('EPOCH='):src.index('# sanity')])
IL=[(7,1),(7,2),(7,10),(7,15),(7,22),(1,15),(1,21),(3,6)]
YT={fixed(y,m,d):(m,d) for y in range(5725,5790) for m,d in IL}
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R:
    r['d']=dt.date.fromisoformat(r['date']); r['C']=int(r['Abc']); r['x']=sorted(int(r[c]) for c in 'Q W E R T y'.split()); r['NA']=int(r['N_A']); r['K']=int(r['K']); r['i']=int(r['id'])
two=lambda s:s in ('S8','S9','S10','S11'); slots=lambda s:(1,5) if two(s) else (1,)
T=[(R[i-1],R[i]) for i in range(1,len(R)) if R[i]['segment']==R[i-1]['segment']]
def nominal(a,b):
    h=(b['d']-a['d']).days; s=b['segment']
    if two(s): return a['d'].weekday() in (1,5) and b['d'].weekday() in (1,5) and h in (3,4)
    return a['d'].weekday()==1 and b['d'].weekday()==1 and h==7
nom=sum(nominal(a,b) for a,b in T); print('within-regime transitions',len(T),'| nominal',nom,'| shifted',len(T)-nom)
th=lambda s:7 if two(s) else 14
brk=sum((b['d']-a['d']).days>=th(b['segment']) for a,b in T); print('  of shifted: breaks',brk,'day shifts',len(T)-nom-brk)
cls={}
seg=co.OrderedDict()
for i,r in enumerate(R): seg.setdefault(r['segment'],[]).append(i)
for s,idx in seg.items():
    wk=co.defaultdict(list)
    for i in idx: wk[R[i]['d'].toordinal()-((R[i]['d'].weekday()+2)%7)].append(i)
    for w,L in wk.items():
        nm=[i for i in L if R[i]['d'].weekday() in slots(s)]; ot=sorted((i for i in L if i not in nm),key=lambda i:R[i]['d'])
        miss=len(slots(s))-len({R[i]['d'].weekday() for i in nm})
        for i in nm: cls[i]='regular'
        for k,i in enumerate(ot): cls[i]='replaced' if k<miss else 'added'
print('classes whole system',co.Counter(cls.values()))
def idf(r):
    if r['d']<=dt.date(1999,8,24):
        yy=r['d'].year%100; n=1+sum(1 for q in R if q['d'].year==r['d'].year and q['d']<r['d'])
        return 100*yy+n
    return R.index(r)-575  # 0-based row index n (1999-08-31 is n=1610 -> 1035)
bad=[(r['date'],r['i'],idf(r)) for r in R if idf(r)!=r['i']]
print('id formula holds',len(R)-len(bad),'/',len(R),'| exceptions',len(bad),'years',co.Counter(b[0][:4] for b in bad))
st=co.Counter()
for a,b in T: 
    d=b['i']-a['i']; st['+1' if d==1 else ('year reset' if b['d'].year>a['d'].year and b['d']<=dt.date(1999,8,24) else str(d))]+=1
print('id steps within regime',dict(st))
print('id at period change',[(R[i-1]['date'],R[i-1]['i'],R[i]['date'],R[i]['i']) for i in range(1,len(R)) if R[i-1]['d']<=dt.date(1999,8,24)<R[i]['d']])
print('C_{n+1}=C_n within regime:',sum(a['C']==b['C'] for a,b in T))
print('C<=x4 informative (x4<K): S11',sum(R[i]['x'][3]<7 for i in seg['S11']),'S10',sum(R[i]['x'][3]<8 for i in seg['S10']),'| S9 C<=x5 informative (x5<10):',sum(R[i]['x'][4]<10 for i in seg['S9']))
print('sum log2 K =',round(sum(math.log2(r['K']) for r in R),1),'| sum log2 |Omega| (type I = C(NA,6)*(NA-6), type II = C(NA,6)*K) =',round(sum(math.log2(math.comb(r['NA'],6)*((r['NA']-6) if r['NA']==r['K'] else r['K'])) for r in R),1))
print('type I |Omega| marked C(NA,6)*(NA-6):',{s:math.comb(R[seg[s][0]]['NA'],6)*(R[seg[s][0]]['NA']-6) for s in seg if R[seg[s][0]]['NA']==R[seg[s][0]]['K']})
# Yom Tov slots (evening convention)
ds={r['d'] for r in R}
for grp in (('S1','S2','S3'),('S4','S5'),('S6','S7','S8','S9','S10','S11')):
    d0,d1=R[seg[grp[0]][0]]['d'],R[seg[grp[-1]][-1]]['d']
    sl=[d0+dt.timedelta(k) for k in range((d1-d0).days+1)]
    sl=[d for d in sl if d.weekday() in slots([s for s in grp if R[seg[s][0]]['d']<=d][-1] if any(R[seg[s][0]]['d']<=d for s in grp) else grp[0])]
    yts=[d for d in sl if d.toordinal()+1 in YT]
    held=[d for d in yts if d in ds]; notheld=[(d.isoformat(),YT[d.toordinal()+1]) for d in yts if d not in ds]; heldl=[(d.isoformat(),YT[d.toordinal()+1]) for d in held]
    print('YT-evening nominal slots',grp[0]+'-'+grp[-1],len(yts),'held',len(held),'| not held:',notheld if len(notheld)<10 else str(len(notheld))+' (all)','| held:',heldl)
S11=[R[i] for i in seg['S11']]; s11d={r['d'] for r in S11}
d0,d1=S11[0]['d'],S11[-1]['d']
emp=[d0+dt.timedelta(k) for k in range((d1-d0).days+1) if (d0+dt.timedelta(k)).weekday() in (1,5) and (d0+dt.timedelta(k)) not in s11d]
ytn=lambda d:(d.toordinal()+1 in YT) or (d.toordinal() in YT)
print('S11 empty nominal slots',len(emp),'| not YT in either reading (D or D+1):',sum(not ytn(d) for d in emp))
def gaps(r): x=r['x']; return [x[0]-1]+[x[k+1]-x[k]-1 for k in range(5)]+[r['NA']-x[5]]
def mg(r):
    y=sorted(r['x']+[r['C']]); return [y[0]-1]+[y[k+1]-y[k] for k in range(6)]+[r['NA']-y[6]]
print('transitions preserving multiset of g:',sum(sorted(gaps(a))==sorted(gaps(b)) for a,b in T),'| of m:',sum(sorted(mg(a))==sorted(mg(b)) for a,b in T),'| sum m (8 parts) S11 =',set(sum(mg(R[i])) for i in seg['S11']))
