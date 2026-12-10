# Raw checks of explanatory/law claims found in reports (ex_lines). Raw = input_from_raw_S.csv (jspreadsheet.xlsx).
import csv, datetime as dt, itertools
from math import comb
from collections import Counter, defaultdict
A=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
cols=['Q','W','E','R','T','y']
X=lambda r: tuple(sorted(int(r[c]) for c in cols)); Cc=lambda r:int(r['Abc'])
S=[r for r in A if r['segment']=='S11']
print('1 Abc in x, S11:',sum(Cc(r) in X(r) for r in S))
# 2/3 repeats in ALL
nxt=defaultdict(set); nxs=defaultdict(set)
for a,b in zip(A,A[1:]):
    nxt[(X(a),Cc(a))].add((X(b),Cc(b))); nxs[X(a)].add(X(b))
xc=Counter(X(r) for r in A); print('2 x values appearing twice in ALL:',sum(1 for v in xc.values() if v>1),' with different successor x:',sum(1 for k,v in xc.items() if v>1 and len(nxs[k])>1))
print('3 states (x,C) with >1 distinct successor:',[k for k,v in nxt.items() if len(v)>1])
# 4 id vs row
ids=[int(r['id']) for r in A]
diff=Counter(i-n for n,i in enumerate(ids)); print('4 id-row (0-based) most common:',diff.most_common(4))
seg=[r['segment'] for r in A]
for s in ('S8','S9','S10','S11'):
    I=[int(r['id']) for r in A if r['segment']==s]; print('  ',s,'id step +1 on all:',all(b-a==1 for a,b in zip(I,I[1:])),Counter(b-a for a,b in zip(I,I[1:])).most_common(3))
print('  overall id step counter',Counter(b-a for a,b in zip(ids,ids[1:])).most_common(4))
# 5 rho identities on S11 z
rank=lambda x: sum(comb(x[k]-1,k+1) for k in range(6))
z=[7*rank(X(r))+Cc(r)-1 for r in S]
def corr(a,b):
    n=len(a);ma=sum(a)/n;mb=sum(b)/n
    return sum((p-ma)*(q-mb) for p,q in zip(a,b))/(sum((p-ma)**2 for p in a)*sum((q-mb)**2 for q in b))**.5
r1=corr(z[:-1],z[1:]); r2=corr(z[:-2],z[2:]); dz=[b-a for a,b in zip(z,z[1:])]
print('5 rho1 %.4f rho2 %.4f  corr(dz,dz+1) %.4f  formula (2r1-r2-1)/(2(1-r1)) %.4f  corr(z,dz) %.4f  -sqrt((1-r1)/2) %.4f'%(r1,r2,corr(dz[:-1],dz[1:]),(2*r1-r2-1)/(2*(1-r1)),corr(z[:-1],dz),-((1-r1)/2)**.5))
# 6 m permutation steps
def m_of(r):
    y=sorted(list(X(r))+[Cc(r)]); p=[1]+y+[38]
    return tuple([y[0]-1]+[y[i+1]-y[i] for i in range(6)]+[37-y[6]])
M=[m_of(r) for r in S]
print('6 steps where m_{n+1} is a permutation of m_n (S11):',sum(sorted(a)==sorted(b) for a,b in zip(M,M[1:])),'  m sum',set(map(sum,M)))
# 7
print('7 6-subsets of [37] with sum<46:',sum(1 for c in itertools.combinations(range(1,38),6) if sum(c)<46))
# 8 q0
y0=sorted(list(X(S[0]))+[Cc(S[0])]); print('8 first S11',S[0]['date'],'m0',M[0],'j0',sum(v<Cc(S[0]) for v in X(S[0])))
# 11 j graph within blocks (block break at h>6)
d=[dt.date.fromisoformat(r['date']) for r in S]; J=[sum(v<Cc(r) for v in X(r)) for r in S]
arcs=Counter((J[t],J[t+1]) for t in range(len(S)-1) if (d[t+1]-d[t]).days<=6)
print('11 j arcs within blocks:',len(arcs),' 3->3 present:',(3,3) in arcs, sorted(arcs))
# 12 Abc missing values per segment
for s in ('S1','S6'):
    R=[r for r in A if r['segment']==s]; K=int(R[0]['K']); print('12',s,'K',K,'missing Abc values:',sorted(set(range(1,K+1))-set(Cc(r) for r in R)))
# 13 best permutation F in S7 for C_{n+1}=F(C_n)
C=[Cc(r) for r in S]; pairs=Counter(zip(C,C[1:]))
best=max(sum(pairs[(a,p[a-1])] for a in range(1,8)) for p in itertools.permutations(range(1,8)))
print('13 best F in S7, C_{n+1}=F(C_n):',best,'of',len(C)-1)
# 14 D5 c<=y(max)
for s in sorted(set(seg),key=lambda q:int(q[1:])):
    R=[r for r in A if r['segment']==s]; f=sum(Cc(r)>max(X(r)) for r in R); print('14',s,'c>max(x):',f,'of',len(R),'%.1f%%'%(100*f/len(R)))
# 6b permutation of slack vector s (7 gaps of x) -- variant (mine)
def s_of(r):
    x=X(r); return tuple([x[0]-1]+[x[i+1]-x[i]-1 for i in range(5)]+[37-x[5]])
Sv=[s_of(r) for r in S]; print('6b steps where s_{n+1} is a permutation of s_n (S11):',sum(sorted(a)==sorted(b) for a,b in zip(Sv,Sv[1:])))
# 13b F^{h_n}
h=[(d[t+1]-d[t]).days for t in range(len(S)-1)]
def powp(p,k,a):
    for _ in range(k): a=p[a-1]
    return a
best=0
for p in itertools.permutations(range(1,8)):
    sc=sum(1 for t in range(len(h)) if powp(p,h[t]%420 if False else h[t],C[t])==C[t+1])
    best=max(best,sc)
print('13b best F in S7 with C_{n+1}=F^{h_n}(C_n):',best)
# 4b which segments satisfy id = row-575
print('4b segments with id=row-575:',Counter(r['segment'] for n,r in enumerate(A) if int(r['id'])-n==-575))
# 10 regime transition matrix (r1/r2/r3 rule reproduced in check_identity_regimes.py: Tuesday-start weeks, r3 = remainder)
wk=[(x-dt.timedelta(days=(x.weekday()-1)%7)) for x in d]; cnt=Counter(wk)
phi=lambda x:(x.weekday()-1)%7
reg=[]
for i in range(len(d)):
    hh=(d[i]-d[i-1]).days if i else 99
    reg.append('r2' if cnt[wk[i]]==3 else 'r1' if (phi(d[i]),hh) in ((0,3),(4,4)) else 'r3')
T=Counter(zip(reg,reg[1:]))
for a in ('r1','r2','r3'): print('10',a,'->',[T[(a,b)] for b in ('r1','r2','r3')])
# 41 all 1,748 step vectors (s or m) distinct; 26 last transition weekdays
ds=[tuple(b-a for a,b in zip(Sv[t],Sv[t+1])) for t in range(len(Sv)-1)]; dm=[tuple(b-a for a,b in zip(M[t],M[t+1])) for t in range(len(M)-1)]
print('41 distinct δs',len(set(ds)),'distinct δm',len(set(dm)),'of',len(ds))
print('26 last transition',S[-2]['date'],d[-2].strftime('%a'),'->',S[-1]['date'],d[-1].strftime('%a'))
