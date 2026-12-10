# מבנה מאוחד S1-S11: מרחבי מצבים, טווחים, צורה (5 פערים פנימיים) מול הזזה, C, יחס מיזוג, זהויות אלגבריות
from common import *
from collections import Counter
d=load()
print('rows',len(d))
# 1. law-2 bounds: k <= x_k <= N_A-6+k  (math), and the user's form 31+k is N_A=37
viol=0
for k in range(1,7):
    viol+=((d[f'x{k}']<k)|(d[f'x{k}']>d.N_A-6+k)).sum()
print('LAW2 violations of k<=x_k<=N_A-6+k :',viol)
print('strictly increasing chain all rows:',bool((np.diff(d[['x1','x2','x3','x4','x5','x6']].values,axis=1)>0).all()))
print('rows where raw order != sorted order:',(d[['Q','W','E','R','T','y']].values!=d[['x1','x2','x3','x4','x5','x6']].values).any(axis=1).sum(),
      d.loc[(d[['Q','W','E','R','T','y']].values!=d[['x1','x2','x3','x4','x5','x6']].values).any(axis=1),['date','Q','W','E','R','T','y']].values.tolist())
print('LAW3 violations of 1<=C<=K :',((d.C<1)|(d.C>d.K)).sum())
print()
print('seg rows first last N_A K |Delta(N)|=C(N,6) |D|=K*C(N,6) obsRange x1..x6 | C range | C in X count | span x6-x1 range')
for s in SEGS:
    g=d[d.segment==s]; N=g.N_A.iloc[0]; K=g.K.iloc[0]
    rng=' '.join(f"{g[f'x{k}'].min()}-{g[f'x{k}'].max()}" for k in range(1,7))
    cin=sum(int(c in row) for c,row in zip(g.C,g[['x1','x2','x3','x4','x5','x6']].values))
    print(s,len(g),g.date.min().date(),g.date.max().date(),N,K,comb(N,6),K*comb(N,6),'|',rng,'| C',g.C.min(),'-',g.C.max(),'| CinX',cin,'| span',(g.x6-g.x1).min(),'-',(g.x6-g.x1).max())
print()
# 2. shape/translation decomposition: X=(x1; d1..d5), d_i=x_{i+1}-x_i>=1, span s=sum d_i. Identity C(N,6)=sum_s (N-s)*C(s-1,4)
for N in sorted(d.N_A.unique()):
    lhs=comb(N,6); rhs=sum((N-s)*comb(s-1,4) for s in range(5,N))
    print(f'identity N={N}: C(N,6)={lhs}  sum_s (N-s)C(s-1,4)={rhs} equal={lhs==rhs}')
D5=np.diff(d[['x1','x2','x3','x4','x5','x6']].values,axis=1)
d['shape']=[tuple(r) for r in D5]
shapes_by_seg={s:set(d[d.segment==s]['shape']) for s in SEGS}
allsh=set(d['shape'])
print('distinct 5-gap shapes overall',len(allsh),'of rows',len(d))
# shape admissibility is regime-free: a shape with span s is admissible in regime N iff s<=N-1; translation range 1..N-s
print('shapes observed in a regime that would be inadmissible in the smallest regime N=34 (span>33):',sum(1 for sh in allsh if sum(sh)>33))
# count shapes shared between regimes
inter=Counter()
for sh in allsh:
    inter[sum(1 for s in SEGS if sh in shapes_by_seg[s])]+=1
print('number of regimes in which a shape occurs -> #shapes:',dict(sorted(inter.items())))
# 3. full states repeat across whole system
st=Counter(zip(map(tuple,d[['x1','x2','x3','x4','x5','x6']].values)))
rep=[(k,v) for k,v in st.items() if v>1]
print('X (6-set) occurring more than once in whole system:',len(rep))
for k,v in rep:
    rows=d[(d[['x1','x2','x3','x4','x5','x6']].values==np.array(k[0])).all(axis=1)]
    print('  ',k[0],rows[['date','segment','C']].astype(str).values.tolist())
# 4. colex rank is N-independent; rank < C(N_A,6) per row
d['rk']=[colex_rank(r) for r in d[['x1','x2','x3','x4','x5','x6']].values]
print('recomputed rank == file rank:',(d.rk==d['rank']).all(),' rank<C(N_A,6):',(d.rk<d['C(N_A,6)']).all())
print('z==K*rank+C-1 all rows:',(d['z=K*rank+d']==d.K*d.rk+d.C-1).all())
# 5. merge relation: K==N_A segments: C not in X in every row -> state = 7-subset with marked element
for s in SEGS:
    g=d[d.segment==s]
    if g.K.iloc[0]==g.N_A.iloc[0]:
        N=g.N_A.iloc[0]
        print(f'{s}: K=N_A={N}; space of (X,C) with C notin X = C(N,6)*(N-6) = 7*C(N,7) =',comb(N,6)*(N-6),7*comb(N,7))
# 6. position j of C inside X (number of x_k < C), across system
d['j']=[(r<c).sum() for r,c in zip(d[['x1','x2','x3','x4','x5','x6']].values,d.C)]
for s in SEGS:
    g=d[d.segment==s]; print(s,'j values',dict(sorted(Counter(g.j).items())))
d[['date','id','segment','N_A','K','x1','x2','x3','x4','x5','x6','C','dow','h','rk','j']].to_csv('unified_table.csv',index=False)
print('wrote unified_table.csv')
