# השוואה אלגברית בין המשטרים, תת-המרחב המשותף, מצבים בתחילת בלוק, תת-משטר יום שישי, id mod q, QCG, חבורת השיקופים
from common import *
from math import gcd
from collections import Counter, defaultdict
d=load(); B=blocks(d); d['blk']=B
X=d[['x1','x2','x3','x4','x5','x6']].values.astype(int); C=d.C.values.astype(int); seg=d.segment.values
d['rk']=[colex_rank(r) for r in X]; d['z']=d.K*d.rk+d.C-1
print('== 1. regime parameter table and type ==')
prev=None
for s in SEGS:
    g=d[d.segment==s]; N=int(g.N_A.iloc[0]); K=int(g.K.iloc[0])
    typ='I  (K=N: 7-subset with marked element, C notin X)' if K==N else 'II (K<N: 6-subset x separate wheel, C in X allowed)'
    print(f'  {s:3s} N={N} K={K} type {typ}; start {g.date.min().date()} {DOWN[g.date.min().weekday()]}; rows {len(g)}' + (f'; dN={N-prev[0]:+d} dK={K-prev[1]:+d}' if prev else ''))
    prev=(N,K)
print('  rows type I:',int((d.K==d.N_A).sum()),' rows type II:',int((d.K!=d.N_A).sum()))
print('\n== 2. common core admissible in every regime: X in Delta(34), C in [1..7] ==')
core=(d.x6<=34)&(d.C<=7)
print('  rows in core per segment:',{s:int(core[d.segment==s].sum()) for s in SEGS},' total',int(core.sum()))
print('  rows with X in Delta(34) (any C):',{s:int((d.x6<=34)[d.segment==s].sum()) for s in SEGS})
print('\n== 3. reflection group: rho_N(x)=N+1-x ; rho_N o rho_M = translation by N-M ==')
Ns=sorted(set(d.N_A)); diffs=sorted({a-b for a in Ns for b in Ns if a>b})
g0=0
for v in diffs: g0=gcd(g0,v)
print('  regime N values',Ns,' translation lengths generated',diffs,' gcd',g0,'-> translations by every integer: group = D_inf')
sh=[tuple(np.diff(r)) for r in X]; shr=[min(t,t[::-1]) for t in sh]
print('  shape (d1..d5) invariant under translations, reversed under reflection: distinct shapes',len(set(sh)),' up to reversal',len(set(shr)))
print('\n== 4. state at block starts (does a gap reset the STATE to a fixed value?) ==')
starts=[int(np.where(B==b)[0][0]) for b in range(B.max()+1)]
for i in starts:
    print(f'  block {B[i]:2d} {d.date.iloc[i].date()} {seg[i]:3s} X={tuple(X[i])} C={C[i]} rank={d.rk.iloc[i]}')
print('  distinct C at block starts:',sorted(Counter(C[starts]).items()),' distinct X:',len({tuple(X[i]) for i in starts}),'of',len(starts))
print('\n== 5. Friday records (sub-regime) ==')
fr=d[d.dow==4]; print('  ',[(str(x.date()),s) for x,s in zip(fr.date,fr.segment)])
print('\n== 6. id mod q -> C (whole system, per segment): contradictions = same key, different C ==')
idv=d.id.values
for q in [2,3,4,5,6,7,8,9,10,11,12,13,14,21,28,49,52,53,100]:
    out=[]; tot=0
    for withC in (False,True):
        m=defaultdict(set)
        for j in range(1,len(d)):
            if seg[j]!=seg[j-1]: continue
            key=(seg[j],idv[j]%q)+((C[j-1],) if withC else ())
            m[key].add(C[j])
        contra=sum(1 for v in m.values() if len(v)>1); out.append(f"{'with C_n' if withC else 'alone'}: keys {len(m)} contradictory {contra}")
    print(f'  q={q:3d}: ',' | '.join(out))
print('\n== 7. QCG v_{n+1} = a2 v_n^2 + a1 v_n + c (mod M): gcd of 4x4 determinants det[v_t^2, v_t, 1, v_{t+1}] over 4 consecutive t ==')
def det(M):
    M=[row[:] for row in M]; n=len(M); sign=1; prev=1
    for k in range(n-1):
        if M[k][k]==0:
            sw=next((i for i in range(k+1,n) if M[i][k]!=0),None)
            if sw is None: return 0
            M[k],M[sw]=M[sw],M[k]; sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev=M[k][k]
    return sign*M[n-1][n-1]
for var in ['z','rk']:
    v=[int(x) for x in d[var].values]
    res=[]
    for s in SEGS:
        idx=[i for i in np.where(seg==s)[0]]
        G=0; cnt=0
        for a in range(len(idx)-4):
            ii=idx[a:a+5]
            if len({B[i] for i in ii})>1: continue
            M=[[v[i]*v[i],v[i],1,v[i+1]] for i in ii[:4]]
            G=gcd(G,abs(det(M))); cnt+=1
            if G==1: break
        res.append(f'{s}:G={G}(maxv {max(v[i] for i in idx)})')
    print(f'  [{var}] per segment within blocks:',' '.join(res))
