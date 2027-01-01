"""C__REPORT_maps2.md claims on raw (x sorted). m = (y1-1, y_{k+1}-y_k-1, N_A-y7) per maps2 §0 (Sigma m = N_A-7; type II tie: C before equal x_i, gap -1).
M3: pairs n<n' within a regime with h_n = h_n'; violation iff d(s_{n+1},s_{n'+1}) > d(s_n,s_{n'}); type I s=m, type II s=(m^x, C) (L1 on concatenation — my reading)."""
import csv, datetime as dt, collections as co, itertools as it
from fractions import Fraction as F
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R:
    r['d']=dt.date.fromisoformat(r['date']); r['C']=int(r['Abc']); r['x']=sorted(int(r[c]) for c in 'Q W E R T y'.split()); r['NA']=int(r['N_A']); r['K']=int(r['K'])
    x=r['x']; j=sum(v<r['C'] for v in x); r['j']=j; y=x[:j]+[r['C']]+x[j:]
    r['m']=[y[0]-1]+[y[k+1]-y[k]-1 for k in range(6)]+[r['NA']-y[6]]
    r['mx']=[x[0]-1]+[x[k+1]-x[k]-1 for k in range(5)]+[r['NA']-x[5]]
seg=co.OrderedDict()
for r in R: seg.setdefault(r['segment'],[]).append(r)
print('Sigma m = N_A-7 all:',all(sum(r['m'])==r['NA']-7 for r in R),'| min m component type II:',min(min(r['m']) for r in R if r['NA']!=r['K']))
for s,L in seg.items():
    keys=[tuple(r['mx']) for r in L[:-1]]
    dj=co.Counter(L[i]['j']-L[i-1]['j'] for i in range(1,len(L)))
    print(s,'M1a transitions',len(keys),'distinct m^x keys',len(set(keys)),'| M2 |dj|>1:',sum(v for k,v in dj.items() if abs(k)>1))
L=seg['S1']; print('M2 S1 first transition ids',L[0]['id'],L[1]['id'],'j',L[0]['j'],'->',L[1]['j'],'| 6806->6807 j',[ (r['id'],r['j']) for r in L if r['id'] in ('6806','6807')], 'phi(6801)',L[0]['d'].weekday())
def l1(a,b): return sum(abs(p-q) for p,q in zip(a,b))
for s in ('S1','S11'):
    L=seg[s]; st=[(r['m'] if r['NA']==r['K'] else r['mx']+[r['C']]) for r in L]
    byh=co.defaultdict(list)
    for i in range(len(L)-1): byh[(L[i+1]['d']-L[i]['d']).days].append(i)
    viol=tot=0; Lmax=F(0); worst=None
    for h,I in byh.items():
        for a,b in it.combinations(I,2):
            din=l1(st[a],st[b]); dout=l1(st[a+1],st[b+1]); tot+=1
            if dout>din: viol+=1
            if din>0 and F(dout,din)>Lmax: Lmax=F(dout,din); worst=(L[a]['id'],L[a+1]['id'],L[b]['id'],L[b+1]['id'],din,dout)
    print('M3',s,'L1 violations',viol,'/',tot,'L =',Lmax,'worst',worst)
