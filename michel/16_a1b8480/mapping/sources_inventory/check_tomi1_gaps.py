"""C__TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md (Tomi1) numeric claims on raw input_from_raw_S.csv.
Part C row 8 reading (mine, stated): transitions inside a segment; key = (id_n mod q, C_n); target = C_{n+1}; a key is
'conflicting' if it has >1 distinct target. Count conflicting/total keys."""
import csv, datetime as dt, collections as co
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R: r['C']=int(r['Abc']); r['i']=int(r['id']); r['x']=[int(r[c]) for c in 'Q W E R T y'.split()]
print('G1.2 C in x by segment:',{s:sum(r['C'] in r['x'] for r in R if r['segment']==s) for s in dict.fromkeys(r['segment'] for r in R)})
s10=[r for r in R if r['segment']=='S10']; s11=[r for r in R if r['segment']=='S11']
print('G4.1 last S10 record:',s10[-1]['date'],s10[-1]['id'],'C',s10[-1]['C'],'| first S11:',s11[0]['date'],s11[0]['id'])
for s in ('S7','S8','S9','S10','S11'):
    L=[r for r in R if r['segment']==s]; print('G8.2',s,'K',L[0]['K'],L[0]['date'],'..',L[-1]['date'])
T=[(R[i-1],R[i]) for i in range(1,len(R)) if R[i]['segment']==R[i-1]['segment']]
for q in (2,3,7,14,49):
    for withC in (False,True):
        d=co.defaultdict(set)
        for a,b in T: d[(a['i']%q,a['C']) if withC else a['i']%q].add(b['C'])
        print('row8 q=%d'%q,'with C_n' if withC else 'alone','conflicting keys %d/%d'%(sum(len(v)>1 for v in d.values()),len(d)))
th=co.Counter(r['date'][:4] for r in s11 if dt.date.fromisoformat(r['date']).weekday()==3)
print('G2.2 S11 Thursdays per year:',dict(sorted(th.items())))
D=[r['date'] for r in R]
print('G8.3 counts: <=2004-03-31',sum(d<='2004-03-31' for d in D),'| 2004-04-01..2011-12-31',sum('2004-04-01'<=d<='2011-12-31' for d in D),'| >=2012-01-01',sum(d>='2012-01-01' for d in D))
