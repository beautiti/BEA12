"""C__ROOT_CAUSES.md numeric claims on raw input_from_raw_S.csv.
rank = colex sum C(x_k-1,k) (k=1..6), z = K*rank + C-1 (definitions as in the sources; C=(z mod K)+1 is then an identity).
Breaks: h>=7 (S8-S11), h>=14 (S1-S7) as written in AP1. Jan-1 transition (mine, stated): consecutive records n,n+1 with year(n+1)>year(n), date(n+1) <= 1999-08-24."""
import csv, datetime as dt, collections as co, math
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R:
    r['d']=dt.date.fromisoformat(r['date']); r['C']=int(r['Abc']); r['x']=[int(r[c]) for c in 'Q W E R T y'.split()]; r['K']=int(r['K'])
    r['rank']=sum(math.comb(v-1,k+1) for k,v in enumerate(r['x'])); r['z']=r['K']*r['rank']+r['C']-1
for s in ('S1','S9','S11'):
    L=[r for r in R if r['segment']==s]
    print(s,'C=(z mod K)+1:',sum(r['z']%r['K']+1==r['C'] for r in L),'/',len(L),'| (rank mod K)+1=C:',sum(r['rank']%r['K']+1==r['C'] for r in L),'/',len(L))
print('M4 per segment (max j, C<=x5, C<=x4, C notin x):')
for s in dict.fromkeys(r['segment'] for r in R):
    L=[r for r in R if r['segment']==s]
    print(' ',s,max(sum(v<r['C'] for v in r['x']) for r in L),sum(r['C']<=r['x'][4] for r in L),sum(r['C']<=r['x'][3] for r in L),sum(r['C'] not in r['x'] for r in L),'/',len(L))
th=lambda s:7 if s in ('S8','S9','S10','S11') else 14
brk=[];jan=[]
for i in range(1,len(R)):
    a,b=R[i-1],R[i]; h=(b['d']-a['d']).days
    if h>=th(b['segment']): brk.append((a['date'],b['date'],a['segment'],b['segment']))
    if b['d'].year>a['d'].year and b['d']<=dt.date(1999,8,24): jan.append((a['date'],b['date'],a['segment'],b['segment'],h>=th(b['segment'])))
print('transitions above threshold (whole file, incl. across segment):',len(brk),'| of which segment change:',[x for x in brk if x[2]!=x[3]])
print('Jan-1 transitions:',len(jan),'segments',sorted(co.Counter(x[3] for x in jan).items()))
print('  also breaks:',[(x[0],x[1],x[2],x[3]) for x in jan if x[4]])
segchg=sum(1 for i in range(1,len(R)) if R[i]['segment']!=R[i-1]['segment'])
cuts_b=set(i for i in range(1,len(R)) if R[i]['segment']!=R[i-1]['segment'] or (R[i]['d']-R[i-1]['d']).days>=th(R[i]['segment']))
cuts_a=cuts_b|set(i for i in range(1,len(R)) if R[i]['d'].year>R[i-1]['d'].year and R[i]['d']<=dt.date(1999,8,24))
print('memory blocks whole system: regime+breaks =',len(cuts_b)+1,'(doc: 26 if Jan-1 is A1b) ; +Jan-1 =',len(cuts_a)+1,'(doc: 53 if A1a)')
print('breaks-only blocks:',len(brk)+1,'(doc 17); within-regime breaks + 1:',len([x for x in brk if x[2]==x[3]])+1,'(doc 16)')
S=[r for r in R if r['segment']=='S11']
print('S11 index 1000..1668 dates (C003 population, 0-based t):',S[1000]['date'],S[1668]['date'],'| max h inside:',max((S[i]['d']-S[i-1]['d']).days for i in range(1001,1669)))
bl=[0]+[i for i in range(1,len(S)) if (S[i]['d']-S[i-1]['d']).days>=7]+[len(S)]
print('S11 blocks (0-based start..end, n):',[(bl[k],bl[k+1]-1,bl[k+1]-bl[k]) for k in range(len(bl)-1)])
