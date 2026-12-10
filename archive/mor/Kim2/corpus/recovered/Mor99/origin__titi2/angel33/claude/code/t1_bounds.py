import sys; sys.path.insert(0,'.')
from derive import *
from math import comb
import collections as c
out={}
for s in SEGS:
    v=S[s]; N=v[0]['N']; K=v[0]['K']; typ=v[0]['typ']
    zid=all(r['z']%K==r['C']-1 for r in v)
    Cin=sum(r['C'] in r['x'] for r in v)
    jd=dict(sorted(c.Counter(r['j'] for r in v).items()))
    jmax=max(jd)
    # tightest bound: C <= x_{jmax+1}  (j = #x_i<C ; C<=x_{j+1} always when C not below... )
    ex={k:[r['id'] for r in v if r['j']==k] for k in jd if k>=4}
    # space count: pairs (x,C) in D_regime with j<=jmax  vs all
    if typ=='I':
        Dall=comb(N,6)*(N-6); Dj=None
    else:
        Dall=comb(N,6)*K
        Dj={jj:sum(comb(Cc-1,jj)*comb(N-Cc+ (1 if False else 0),0)*0 for Cc in range(1,K+1)) for jj in range(7)}
        # exact: #x with exactly jj elements < C : comb(C-1,jj)*comb(N-(C-1),6-jj)
        Dj={jj:sum(comb(Cc-1,jj)*comb(N-Cc+1,6-jj) for Cc in range(1,K+1)) for jj in range(7)}
    out[s]=dict(n=len(v),N_A=N,K=K,type=typ,z_mod_K_eq_C_minus_1=zid,C_in_x=Cin,j_counts=jd,j_max=jmax,
               tight_bound=f"C <= x_{jmax+1}" if jmax<6 else 'none',records_j_ge_4=ex,
               D_size=Dall,D_by_j=Dj,C_range=[min(r['C'] for r in v),max(r['C'] for r in v)])
    print(s,typ,'N',N,'K',K,'zid',zid,'C in x',Cin,'j',jd,'bound',out[s]['tight_bound'],ex if ex else '')
print(dump('t1_bounds.json',out))
# id rule
miss=[];bad=[]
for a,b in zip(R,R[1:]):
    if b['id']-a['id']!=1:
        same_year = a['date'].year==b['date'].year
        if same_year: bad.append((a['id'],b['id'],str(a['date']),str(b['date'])))
print('id jumps within a calendar year:',bad)
