# Raw checks of AGENT1_POSITIVE_FINDINGS (three-agents analysis, mor99 copy in modest-cray) P-items.
import csv, datetime as dt, itertools
from math import comb
from collections import Counter
A=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
cols=['Q','W','E','R','T','y']
X=lambda r: tuple(sorted(int(r[c]) for c in cols)); Cc=lambda r:int(r['Abc'])
S=[r for r in A if r['segment']=='S11']; d=[dt.date.fromisoformat(r['date']) for r in S]; n=len(S)
print('P-013 first',S[0]['date'],S[0]['id'],d[0].strftime('%a'),X(S[0]),Cc(S[0]),sum(X(S[0])),' prev',A[A.index(S[0])-1]['id'],A[A.index(S[0])-1]['date'],'C',Cc(A[A.index(S[0])-1]))
ids=[int(r['id']) for r in S]; print('P-052 id=2234+n:',all(i==2234+k for k,i in enumerate(ids)),ids[0],ids[-1])
# P-053 id encoding before 1999-08-24
pre=[(r['date'],int(r['id'])) for r in A if r['date']<='1999-08-24']
ok=sum(1 for dd,i in pre if i//100==int(dd[2:4])); print('P-053 id//100==YY for records up to 1999-08-24:',ok,'of',len(pre),' first after:',[(r['date'],r['id']) for r in A if r['date']>'1999-08-24'][:2])
x1=[r for r in S if X(r)==(2,5,10,12,18,26)]; print('P-156 records with x=(2,5,10,12,18,26) in S11:',[(r['date'],r['id'],Cc(r)) for r in x1])
xs=Counter(X(r) for r in S); print('   distinct x in S11:',len(xs))
wd=Counter(x.strftime('%a') for x in d); print('P-161 weekdays S11 records:',dict(wd))
# P-093 isometries / contractions (L2): ||Δy||1 vs ||Δx||1+|ΔC|
def y(r): return sorted(list(X(r))+[Cc(r)])
iso=con=0
for a,b in zip(S,S[1:]):
    lhs=sum(abs(p-q) for p,q in zip(y(a),y(b))); rhs=sum(abs(p-q) for p,q in zip(X(a),X(b)))+abs(Cc(a)-Cc(b))
    iso+=lhs==rhs; con+=lhs<rhs
print('P-093 isometries',iso,'strict contractions',con)
def m_of(r):
    yy=y(r); return [yy[0]-1]+[yy[i+1]-yy[i] for i in range(6)]+[37-yy[6]]
print('P-097 telescoping m_last-m_0:',[p-q for p,q in zip(m_of(S[-1]),m_of(S[0]))])
x=lambda r,k: X(r)[k]
print('P-100 E3 R>=Abc:',sum(X(r)[3]>=Cc(r) for r in S),' E5 Y>=11:',sum(X(r)[5]>=11 for r in S))
print('P-105 max over Delta of min slack:',max(min([c[0]-1]+[c[i+1]-c[i]-1 for i in range(5)]+[37-c[5]]) for c in itertools.combinations(range(1,38),6)))
h=[(d[t+1]-d[t]).days for t in range(n-1)]; phi=[(x_.weekday()-1)%7 for x_ in d]
arcs=set(zip(phi[:-1],h)); print('P-114 arcs (φ_n,h):',len(arcs))
print('P-154 distinct (C,h,p):',len(set((Cc(S[t+1]),h[t],phi[t]) for t in range(n-1))),' variant (C,h,φ_{n+1}):',len(set((Cc(S[t+1]),h[t],phi[t+1]) for t in range(n-1))))
print('P-170 breaks >=7 days:',[(S[t]['date'],h[t]) for t in range(n-1) if h[t]>=7])
ov=Counter(len(set(X(a))&set(X(b))) for a,b in zip(S,S[1:])); print('P-178 overlap |x_t∩x_t+1|:',sorted(ov.items()))
J=[sum(v<Cc(r) for v in X(r)) for r in S]; jt=Counter(zip(J,J[1:])); print('P-185 (0,0)',jt[(0,0)],'(0,1)',jt[(0,1)],'(1,0)',jt[(1,0)],'(1,1)',jt[(1,1)])
print('P-187 C_{n+1}=C_n steps:',sum(Cc(a)==Cc(b) for a,b in zip(S,S[1:])))
pp=Counter(zip(h,h[1:])); print('P-188 distinct (Δd_{n-1},Δd_n):',len(pp),pp.most_common(4))
cls=set((phi[t],phi[t+1],h[t]//7) for t in range(n-1)); print('P-189 classes (φn,φn+1,⌊h/7⌋):',len(cls))
nx=d[-1]+dt.timedelta(days=3); print('P-200 next step',nx,nx.strftime('%a'),'φ ordinal mod7',nx.toordinal()%7)
# P-054 Tue/Sat slots in S11 range
slots=[d[0]+dt.timedelta(days=k) for k in range((d[-1]-d[0]).days+1) if (d[0]+dt.timedelta(days=k)).weekday() in (1,5)]
ds=set(d); print('P-054 Tue/Sat slots',len(slots),' with record',sum(s in ds for s in slots),' empty',sum(s not in ds for s in slots))
# P-066 N_A=max(y), K=max(Abc) per segment
seg=sorted(set(r['segment'] for r in A),key=lambda s:int(s[1:]))
print('P-066 per segment N_A==max(x), K==max(Abc):',[(s,all(int(r['N_A'])==max(max(X(q)) for q in A if q['segment']==s) and int(r['K'])==max(Cc(q) for q in A if q['segment']==s) for r in A if r['segment']==s)) for s in seg])
eq=[r for r in A if int(r['K'])==int(r['N_A'])]; print('P-067 rows with K=N_A:',len(eq),' Abc not in x among them:',sum(Cc(r) not in X(r) for r in eq))
br=[(a['date'],b['date'],a['K'],b['K']) for a,b in zip(A,A[1:]) if a['K']!=b['K']]; print('P-068 K changes:',br)
# P-156: fiber of Φ: alternative (x',C') with the same multiset y, for record id 2989
r=[q for q in S if q['id']=='2989'][0]; yy=sorted(list(X(r))+[Cc(r)])
alts=set()
for i in range(7):
    xr=tuple(yy[:i]+yy[i+1:])
    if all(xr[k]<xr[k+1] for k in range(5)) and 1<=yy[i]<=7: alts.add((xr,yy[i]))
print('P-156 record',r['date'],r['id'],X(r),Cc(r),' fiber alternatives:',alts)
