"""C__TOMI2_REPORT2_POSITIVE_ADDITIONS.md (Tomi2 N01-N30) numeric claims on raw input_from_raw_S.csv.
Breaks as AP1 (h>=7 S8-S11, h>=14 S1-S7). Record complex = downward closure of the 6-sets (vertex = number; identifying numbers
across regimes is a modelling assumption, as the source says)."""
import csv, datetime as dt, collections as co, itertools as it, math
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R:
    r['d']=dt.date.fromisoformat(r['date']); r['C']=int(r['Abc']); r['raw_x']=tuple(int(r[c]) for c in 'Q W E R T y'.split()); r['x']=tuple(sorted(r['raw_x'])); r['NA']=int(r['N_A']); r['K']=int(r['K'])
seg=co.OrderedDict()
for r in R: seg.setdefault(r['segment'],[]).append(r)
sp={(L[0]['NA'],L[0]['K']) for L in seg.values()}
print('RAW NOTE records whose Q..y are not strictly increasing:',[(r['date'],r['segment'],r['id'],r['raw_x']) for r in R if list(r['raw_x'])!=sorted(set(r['raw_x']))])
print('N01 distinct spaces',len(sp),'| sum over distinct C(NA,6)*K =',sum(math.comb(n,6)*k for n,k in sp),'| over 11 segments =',sum(math.comb(L[0]['NA'],6)*L[0]['K'] for L in seg.values()))
print('N03 distinct states (x,C):',len({(r['x'],r['C']) for r in R}),'distinct 6-sets:',len({r['x'] for r in R}),'of',len(R))
S=seg['S11']
D=[(x,C) for x in it.combinations(range(1,38),6) for C in range(1,8)]
cnt=co.Counter()
for x,C in D:
    cnt['C notin x']+=C not in x; cnt['R>=C']+=x[3]>=C; cnt['j<=3']+=sum(v<C for v in x)<=3; cnt['R>C']+=x[3]>C
    cnt['C notin {R,T,Y}']+=C not in x[3:]; cnt['C notin x & R>=C']+=(C not in x and x[3]>=C); cnt['R>=C xor j<=3']+=((x[3]>=C)!=(sum(v<C for v in x)<=3))
print('N10/N11',dict(cnt),'| 7*C(36,6) =',7*math.comb(36,6))
print('N12 max z S11 =',max(7*sum(math.comb(v-1,k+1) for k,v in enumerate(r['x']))+r['C']-1 for r in S))
th=lambda s:7 if s in ('S8','S9','S10','S11') else 14
brk=[(s,L[i-1]['date'],L[i]['date'],(L[i]['d']-L[i-1]['d']).days) for s,L in seg.items() for i in range(1,len(L)) if (L[i]['d']-L[i-1]['d']).days>=th(s)]
print('N14 within-segment breaks',len(brk),[b for b in brk if b[0]!='S11'])
blocks=[]
for s,L in seg.items():
    st=0
    for i in range(1,len(L)):
        if (L[i]['d']-L[i-1]['d']).days>=th(s): blocks.append(i-st); st=i
    blocks.append(len(L)-st)
print('N15 blocks',len(blocks),'with >=6 records',sum(b>=6 for b in blocks),'| short ones (<6 excluded) sizes sorted',sorted(blocks)[:6])
def fvec(sets):
    f=[]
    for k in range(1,7): f.append(len({c for s in sets for c in it.combinations(s,k)}))
    return f
for name,L in (('S11',S),('all',R)):
    f=fvec([r['x'] for r in L]); chi=sum((-1)**i*v for i,v in enumerate(f))
    print('N27/N29',name,'f =',f,'chi =',chi)
print('-- TOMI2 REPORT1 checks')
hS=co.Counter((S[i]['d']-S[i-1]['d']).days for i in range(1,len(S)))
print('Z05 S11 h distribution',dict(sorted(hS.items())),'| h=5:',hS[5])
bl6=[0]+[i for i in range(1,len(S)) if (S[i]['d']-S[i-1]['d']).days>7]+[len(S)]
print('Z02 blocks with h>7:',[bl6[k+1]-bl6[k] for k in range(len(bl6)-1)])
for s,L in seg.items():
    st=0; idx=[i for i in range(1,len(L)) if (L[i]['d']-L[i-1]['d']).days>=th(s)]+[len(L)]
    for e in idx:
        if e-st<30 : print('Z06 short block',s,L[st]['date'],'..',L[e-1]['date'],e-st)
        st=e
print('Z14 rows (1-based) 4223,4224,4551:',R[4222]['date'],R[4223]['date'],R[4550]['date'],'| dates strictly increasing:',all(R[i]['d']>R[i-1]['d'] for i in range(1,len(R))))
print('-- TOMI2 REPORT3 §ה.2: Thursday records in S11 and neighbours (Tue = Thu-2, Sat = Thu+2 present as records)')
ds={r['d'] for r in S}; thu=[r['d'] for r in S if r['d'].weekday()==3]
b=co.Counter(((d-dt.timedelta(2)) in ds, (d+dt.timedelta(2)) in ds) for d in thu)
print('Thursdays',len(thu),'| both Tue and Sat:',b[(True,True)],'only Tue:',b[(True,False)],'only Sat:',b[(False,True)],'neither:',b[(False,False)])
