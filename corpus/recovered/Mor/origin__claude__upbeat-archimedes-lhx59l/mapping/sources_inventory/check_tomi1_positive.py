# Raw checks of TOMI1_REPORT_POSITIVE (Mor99/Titi/angel/Tomi1) P-rows.
import csv, datetime as dt, itertools
from collections import Counter
A=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
cols=['Q','W','E','R','T','y']
X=lambda r: tuple(sorted(int(r[c]) for c in cols)); Cc=lambda r:int(r['Abc'])
seg=lambda s:[r for r in A if r['segment']==s]
for s in ('S9','S10','S11'): R=seg(s); print('P017',s,'R>=C:',sum(X(r)[3]>=Cc(r) for r in R),'/',len(R))
sp={s:(seg(s)[0]['N_A'],seg(s)[0]['K']) for s in sorted(set(r['segment'] for r in A),key=lambda q:int(q[1:]))}; print('P011/P023 (N_A,K):',sp)
dA=[dt.date.fromisoformat(r['date']) for r in A]; hA=[(b-a).days for a,b in zip(dA,dA[1:])]
print('P026 h values all file:',sorted(Counter(hA).items()))
phA=[(x.weekday()-1)%7 for x in dA]; print('P024 phase law all file:',sum((phA[i]+hA[i])%7==phA[i+1] for i in range(len(hA))),'/',len(hA))
# P028 weekday-set blocks: weekday of records per period
def wds(lo,hi): return Counter(x.strftime('%a') for x in dA if lo<=str(x)<=hi)
for lo,hi in (('1968-09-03','1985-09-10'),('1985-09-19','2000-07-04'),('2000-07-08','2004-01-06'),('2004-01-09','2004-03-12'),('2004-03-16','2017-06-13'),('2017-06-15','2026-11-07')): print('P028',lo,hi,dict(wds(lo,hi)))
ids=[int(r['id']) for r in A]
for s in sp: I=[int(r['id']) for r in seg(s)]; print('P030',s,'id contiguous:',all(b-a==1 for a,b in zip(I,I[1:])))
print('P031 K history:',[k for i,k in enumerate([r['K'] for r in A]) if i==0 or A[i-1]['K']!=k])
S=seg('S11'); d=[dt.date.fromisoformat(r['date']) for r in S]; n=len(S)
J=[sum(v<Cc(r) for v in X(r)) for r in S]; print('P102 j:',sorted(Counter(J).items()),' C:',sorted(Counter(Cc(r) for r in S).items()))
for k,c in enumerate(cols): v=[X(r)[k] for r in S]; print('P103',c,min(v),max(v),end='; ')
print()
h=[(d[t+1]-d[t]).days for t in range(n-1)]; ph=[x.strftime('%a') for x in d]
cl=Counter((ph[t],ph[t+1]) for t in range(n-1)); print('P123 classes:',cl.most_common(8))
print('P178 transitions h=3:',h.count(3),' h=4:',h.count(4))
tue=[x for x in d if x.weekday()==1]; pairs=list(zip(tue,tue[1:])); print('P122 consecutive Tuesday pairs:',len(pairs),' 7-day:',sum((b-a).days==7 for a,b in pairs))
# loops (Tue,4)∘(Sat,3): Tue record followed by Sat (h=4) then Tue (h=3)
loops=sum(1 for t in range(n-2) if d[t].weekday()==1 and h[t]==4 and h[t+1]==3); print('   Tue->Sat(4)->Tue(3) loops:',loops,' Tue records with a next record:',sum(1 for t in range(n-1) if d[t].weekday()==1))
thu=Counter(x.year for x in d if x.weekday()==3); print('P127 Thursdays per year:',sorted(thu.items()))
# P124 week decomposition: sequence of h within Tue-to-Tue spans
dec=Counter()
t=0
while t<n-1:
    if d[t].weekday()!=1: t+=1; continue
    u=t+1; parts=[]
    while u<n and d[u].weekday()!=1: parts.append(h[u-1]); u+=1
    if u<n: parts.append(h[u-1]); dec[tuple(parts)]+=1
    t=u
print('P124 Tue→Tue decompositions:',dec.most_common(8))
# P087 L3 isometry within cell (j=j')
def y(r): return sorted(list(X(r))+[Cc(r)])
same=[(a,b) for a,b,ja,jb in zip(S,S[1:],J,J[1:]) if ja==jb]
iso=sum(sum(abs(p-q) for p,q in zip(y(a),y(b)))==sum(abs(p-q) for p,q in zip(X(a),X(b)))+abs(Cc(a)-Cc(b)) for a,b in same); print('P087 steps with j=j\':',len(same),' isometric:',iso)
w=Counter((ph[t],ph[t+1],h[t]//7) for t in range(n-1)); print('P123 with ⌊h/7⌋: Tue→Sat w0',w[('Tue','Sat',0)],' Thu→Sat w0',w[('Thu','Sat',0)],' Sat→Tue w0',w[('Sat','Tue',0)])
