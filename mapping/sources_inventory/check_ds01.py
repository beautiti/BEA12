"""C__01_DS.md (secondary catalog of repo quotes, file:line) — numeric claims re-checked on raw (S11, x sorted).
Definitions as written in the quoted rows: y = sorted(x ∪ {C}) (multiset); m0=y0-1, m_i=y_i-y_{i-1}, m7=37-y6 (Σm=36); j=#{x_k<C};
Δ_n = (‖Δx‖₁+|ΔC|) − ‖Δy‖₁ ; ρ1_n = ‖Δy‖₁/(‖Δx‖₁+|ΔC|) (my reading of 'ρ ≤ 1' = L1 on y); v_n = m_{n+1} − m_n; h_{n+1} = day gap."""
import csv, datetime as dt, collections as co, itertools as it
from math import comb
from fractions import Fraction as F
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
for r in R:
    r['x']=sorted(int(r[c]) for c in 'Q W E R T y'.split()); r['C']=int(r['Abc']); r['d']=dt.date.fromisoformat(r['date'])
    r['y']=sorted(r['x']+[r['C']]); y=r['y']; r['m']=[y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[37-y[6]]; r['j']=sum(v<r['C'] for v in r['x'])
n=len(R); L1=lambda a,b: sum(abs(p-q) for p,q in zip(a,b))
inx=sum(r['C'] in r['x'] for r in R); print('C∈x rows',inx,'| C∉x',n-inx,'| D states with C∈x',7*comb(36,5),'| n·share = %.1f'%(n*7*comb(36,5)/(7*comb(37,6))))
T=co.Counter((R[i]['j'],R[i+1]['j']) for i in range(n-1)); same={a:c for (a,b),c in T.items() if a==b}
print('j transitions',dict(sorted(T.items())),'| same-cell',sum(same.values()),same)
D=[];rho=[]
for a,b in zip(R,R[1:]):
    u=L1(a['x'],b['x'])+abs(a['C']-b['C']); w=L1(a['y'],b['y']); D.append(u-w); rho.append(F(w,u))
print('Δ distribution',dict(sorted(co.Counter(D).items())),'| ρ1≤1 all:',all(p<=1 for p in rho),'| isometries',D.count(0))
iso_same=sum(1 for i in range(n-1) if R[i]['j']==R[i+1]['j'] and D[i]==0); print('isometries in same cell',iso_same,'of',sum(same.values()))
viol=0
for a,b in it.combinations(R,2):
    if L1(a['y'],b['y'])>L1(a['x'],b['x'])+abs(a['C']-b['C']): viol+=1
print('L1 non-expansion on all',comb(n,2),'pairs: violations',viol)
H=co.defaultdict(list)
for i in range(n-1): H[(R[i+1]['d']-R[i]['d']).days].append(D[i])
print('per h_{n+1}: n, isometries',{h:(len(v),v.count(0)) for h,v in sorted(H.items())})
sv=[a-b for a,b in zip(R[-1]['m'],R[0]['m'])]; print('Σv = m_last − m_0 =',sv,'| each Σ_i v_n,i = 0:',all(sum(b['m'][k]-a['m'][k] for k in range(8))==0 for a,b in zip(R,R[1:])))
V=[[b['m'][k]-a['m'][k] for k in range(8)] for a,b in zip(R,R[1:])]
def cos(a,b):
    num=sum(p*q for p,q in zip(a,b)); den=(sum(p*p for p in a)*sum(q*q for q in b))**.5; return num/den if den else None
cs=[c for c in (cos(V[i],V[i+1]) for i in range(len(V)-1)) if c is not None]; print('mean cos(v_n,v_{n+1}) = %.6f over %d'%(sum(cs)/len(cs),len(cs)))
st=co.Counter((a['d'].strftime('%a'),b['d'].strftime('%a')) for a,b in zip(R,R[1:])); print('step types (top)',st.most_common(6))
w=[(b['d']-a['d']).days for a,b in zip(R,R[1:])]
def maxrep(w):
    for k in range(1,len(w)):
        s=set(); dup=False
        for i in range(len(w)-k+1):
            t=tuple(w[i:i+k])
            if t in s: dup=True; break
            s.add(t)
        if not dup: return k
print('gap word length',len(w),'| first k with no repeated factor',maxrep(w),'| smallest period',next(p for p in range(1,len(w)+1) if all(w[i]==w[i+p] for i in range(len(w)-p))))
succ=[L1(a['x'],b['x']) for a,b in zip(R,R[1:])]; print('mean d_L1x successive',F(sum(succ),len(succ)),'= %.6f'%(sum(succ)/len(succ)))
tot=sum(L1(a['x'],b['x']) for a,b in it.combinations(R,2)); print('mean d_L1x all pairs',F(tot,comb(n,2)))
S=lambda x:[x[0]-1]+[x[k]-x[k-1]-1 for k in range(1,6)]+[37-x[5]]
tot=sum(L1(S(a['x']),S(b['x'])) for a,b in it.combinations(R,2)); print('mean d_L1S all pairs',F(tot,comb(n,2)),'| successive %.6f'%(sum(L1(S(a['x']),S(b['x'])) for a,b in zip(R,R[1:]))/(n-1)))
dc=co.Counter((b['C']-a['C'])%7 for a,b in zip(R,R[1:])); print('ΔC mod 7',dict(sorted(dc.items())),'| share of 1: %.3f'%(dc[1]/(n-1)))
# |S| = number of distinct m over D
Sset=set()
for x in it.combinations(range(1,38),6):
    for c in range(1,8):
        y=sorted(x+(c,)); Sset.add((y[0]-1,)+tuple(y[i]-y[i-1] for i in range(1,7)))
print('|S| distinct m over D',len(Sset),'| points of 36·Δ7 = C(43,7) =',comb(43,7))
