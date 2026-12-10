"""C__02_PG_polytopes_lattice_points.md — full-count checks on 𝒟 and S=Φ(𝒟) (Φ as in check_ds01.py), plus S11 j-layers.
Face dim of Q for m = (#nonzero coords) − 1. Internal description of S (M-B030) checked on S (⊆ direction) and by counting all of Q∩Λ (⊇ direction) via DP."""
import itertools as it, collections as co, csv
from math import comb
cnt=co.Counter(); Dj=co.Counter()
for x in it.combinations(range(1,38),6):
    for c in range(1,8):
        y=sorted(x+(c,)); m=(y[0]-1,)+tuple(y[i]-y[i-1] for i in range(1,7))+(37-y[6],); cnt[m]+=1; Dj[sum(v<c for v in x)]+=1
print('M-B031 fibre sizes over S',dict(sorted(co.Counter(cnt.values()).items())),'(source {1: 6,795,369, 2: 2,992,626, 3: 959,175, 4: 142,100, 5: 9,135, 6: 210, 7: 1})')
print('M-B032 |D_j|',dict(sorted(Dj.items())),'sum',sum(Dj.values()))
print('M-B045 S by face dim of Q',dict(sorted(co.Counter(sum(v>0 for v in m)-1 for m in cnt).items())),'| Q vertices in S:',sum(sum(v>0 for v in m)==1 for m in cnt))
def desc(m):
    if m[0]>6: return False
    z=[t for t in range(1,7) if m[t]==0]
    if len(z)>1: return False
    return all(sum(m[:t])<=6 for t in z)
print('M-B030 description holds on all of S:',all(desc(m) for m in cnt))
# ⊇: count points of Q∩Λ (8 coords ≥0, Σ=36) satisfying desc, by enumeration of (m0..m6) with m7 = 36 - sum ≥ 0
tot=0
def rec(pref,s):
    global tot
    k=len(pref)
    if k==7:
        if desc(pref+[36-s]): tot+=1
        return
    hi=6 if k==0 else 36-s
    for v in range(0,hi+1):
        if k>=1 and v==0:
            if any(pref[t]==0 for t in range(1,k)) or s>6: continue
        rec(pref+[v],s+v)
rec([],0); print('M-B030 #points of Q∩Λ satisfying the description',tot,'== |S|',tot==len(cnt))
print('M-B005 Q lattice points by face dim',{k:comb(8,k+1)*comb(35,k) for k in range(8)})
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
print('M-B008 S11 j-layers',dict(sorted(co.Counter(sum(int(r[c])<int(r['Abc']) for c in 'Q W E R T y'.split()) for r in R).items())))
