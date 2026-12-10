"""C__18_SUMMARY_EPISTEMIC.md numeric claims on raw. Uses the Hebrew-calendar functions of check_audit77.py (imported by exec of
its function block only). '68 shifts not on Thursday' read (mine) as S11 records on a weekday other than Tue/Sat/Thu.
'nearby holiday date' is not defined in the source: I report the distance to the nearest Israel Yom Tov day for each of them
and the count with no Yom Tov within +-d days for d = 1..7 (window is mine; no window is adopted)."""
import csv, datetime as dt, collections as co
src=open('check_audit77.py').read()
exec(src[src.index('EPOCH='):src.index('# sanity')])
IL=[(7,1),(7,2),(7,10),(7,15),(7,22),(1,15),(1,21),(3,6)]
yt=set(fixed(y,m,d) for y in range(5725,5790) for m,d in IL)
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv'))); S=[r for r in R if r['segment']=='S11']
for r in S: r['d']=dt.date.fromisoformat(r['date'])
print('5 gaps h>7 with endpoints:',[(S[i-1]['date'],S[i]['date'],(S[i]['d']-S[i-1]['d']).days,S[i-1]['id'],S[i]['id']) for i in range(1,len(S)) if (S[i]['d']-S[i-1]['d']).days>7])
odd=[r for r in S if r['d'].weekday() not in (1,5,3)]
print('S11 records not Tue/Sat/Thu:',len(odd),co.Counter(r['d'].strftime('%a') for r in odd))
dist=[min(abs(r['d'].toordinal()-f) for f in yt) for r in odd]
print('distance to nearest Israel Yom Tov:',sorted(co.Counter(dist).items()))
for w in range(1,8): print(' no Yom Tov within +-%d days:'%w,sum(x>w for x in dist))
def heb(o):
    y=dt.date.fromordinal(o).year+3760
    while newyear(y+1)<=o: y+=1
    while newyear(y)>o: y-=1
    for m in list(range(7,months(y)+1))+list(range(1,7)):
        if fixed(y,m,1)<=o<fixed(y,m,1)+mlen(y,m): return (y,m,o-fixed(y,m,1)+1)
far=[(r['date'],r['d'].strftime('%a'),heb(r['d'].toordinal()),d) for r,d in zip(odd,dist) if d>2]
print('the records with no Israel Yom Tov within +-2 days (date, weekday, Hebrew y/m/d [m: 1=Nisan..7=Tishrei..12/13=Adar], distance):')
for f in far: print(' ',f)
X=[[int(r[c]) for c in 'Q W E R T y'.split()] for r in S]
print('law 2 math bounds k<=x_k<=31+k on S11:',sum(all(k+1<=x[k]<=32+k for k in range(6)) for x in X),'/',len(X),'| strictly increasing:',sum(all(x[k]<x[k+1] for k in range(5)) for x in X))
print('law 2 observed ranges per coordinate:',[(min(x[k] for x in X),max(x[k] for x in X)) for k in range(6)])
print('law 3 C in 1..7:',sum(1<=int(r['Abc'])<=7 for r in S),'/',len(S))
from math import comb,log2
from fractions import Fraction as F
print('Wendel W(9,7) =',F(sum(comb(8,k) for k in range(7)),2**8),'| 1748*log2(7) =',round(1748*log2(7),1))
