"""C__02_GAP_UNITS_v2.md checkable claims on raw. Hebrew calendar from check_audit77.py; 'version B' = civil date + 1 (owner wording O35)."""
import csv, datetime as dt, collections as co
src=open('check_audit77.py').read(); exec(src[src.index('EPOCH='):src.index('# sanity')])
def heb(o):
    y=dt.date.fromordinal(o).year+3760
    while newyear(y+1)<=o: y+=1
    while newyear(y)>o: y-=1
    for m in list(range(7,months(y)+1))+list(range(1,7)):
        if fixed(y,m,1)<=o<fixed(y,m,1)+mlen(y,m): return (y,m,o-fixed(y,m,1)+1)
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv'))); S=[r for r in R if r['segment']=='S11']
for r in S: r['d']=dt.date.fromisoformat(r['date'])
sab=[(r['date'],r['d'].strftime('%a')) for r in S if (r['d']+dt.timedelta(1)).weekday()==5]
print('NG4 S11 records whose version-B day is Shabbat (civil Friday):',sab)
q24=[r['date'] for r in S if int(r['Q'])==24]; print('NG7 S11 records with Q=24:',q24)
nxt=dt.date(2026,11,10); print('G003 next nominal slot after 2026-11-07:',nxt,nxt.strftime('%a'),'| version-B Hebrew date (y,m,d) [m 9 = Kislev]:',heb(nxt.toordinal()+1),'| civil-date Hebrew:',heb(nxt.toordinal()))
print('NG3 non-Tue/Sat/Thu S11 records:',sum(r['d'].weekday() not in (1,3,5) for r in S))
