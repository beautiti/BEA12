"""Extents (rows / regimes) for the binary audit of the 77 files. S11 only unless stated.
args: titi2 records.csv  06_records_full.csv"""
import csv,sys,datetime as dt
A=list(csv.DictReader(open(sys.argv[1]))); U=list(csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')))
S=[r for r in A if r['seg']=='S11']; D=[dt.date.fromisoformat(r['date']) for r in S]
h=[None]+[(D[i]-D[i-1]).days for i in range(1,1749)]
brk=[t for t in range(1748) if h[t+1]>=7]              # transition t: record t -> t+1 crosses an AP1 break
print('E1 S11 transitions 1748; AP1 break transitions (h>=7):',len(brk),brk)
X=[set(map(int,r['x'].split())) for r in S]
print('E2 break transitions inside N_J1 (|x_t ∩ x_t+1|>=1, T1B coverage):',sum(len(X[t]&X[t+1])>=1 for t in brk),'of',len(brk))
first=brk[0]+1; print('E3 records whose cumulative counters carry state across >=1 break (hidden.py):',1749-first,'(records',first,'..1748)')
st=[0]+[t+1 for t in brk]
win=[n for n in range(2,1748) if any(s in (n-1,n,n+1) for s in st[1:])]
print('E4 11_transducer 3-step windows crossing a break:',len(win),'of 1746; train (n<1500):',sum(n<1500 for n in win),'test:',sum(n>=1500 for n in win))
dif=[i for i in range(1749) if S[i]['cls']!=U[i]['cls']]
print('E5 records with comp1 class != canonical records.csv class:',len(dif),'; transitions whose input cls_{n+1} differs:',len([i for i in dif if i>=1]))
sh=sum(1 for t in range(1748) if not ((D[t].weekday(),D[t+1].weekday(),h[t+1]) in [(1,5,4),(5,1,3)]))
print('E6 shifted transitions (Def 2.2), input v0 carries no hd_{n+1}:',sh,'of 1748')
print('E7 regimes pooled by c8 global mode: 11 (S1..S11), records',len(A),'; regime boundaries crossed:',sum(A[i]['seg']!=A[i+1]['seg'] for i in range(len(A)-1)))
allbrk=sum(1 for i in range(len(A)-1) if A[i]['seg']==A[i+1]['seg'] and (int(A[i+1]['t'])-int(A[i]['t']))>=(7 if A[i]['seg'] in ('S8','S9','S10','S11') else 14))
print('E8 within-regime breaks S1..S11 ignored by per_segment_reset:',allbrk)
print('E9 row splits: T4 1400 / 348; 11_transducer 1500 / 248 -> split rows that are not block starts')
from itertools import combinations
lo=[1,2,3,4,7,11]; hi=[24,32,34,35,36,37]; Hol={1:{29,30,31,33},4:{5,6,8},5:{12,14}}
tot=0; ok=0
for c in combinations(range(1,38),6):
    tot+=1; ok+=all(lo[k]<=c[k]<=hi[k] and c[k] not in Hol.get(k,()) for k in range(6))
print(f'E10 x-part: D (any 6-subset of 1..37) = {tot:,}; after M1-M2 (ranges + holes incl. x6 {{12,14}}) = {ok:,} ({ok/tot:.4f})')
