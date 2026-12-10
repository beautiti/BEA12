# 
# timestamp: 2026-11-13T15:49:03.558Z
mkdir -p /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/work && cat > /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/work/audit.py <<'EOF'
import json, sys, math, itertools
from math import comb, lgamma, log, exp, sqrt
from collections import Counter
sys.path.insert(0, sys.argv[2])
from i2_lib import bits, affine_gf2_rows, berlekamp_massey
seq = json.load(open(sys.argv[1]))
z=seq["z"]; S=seq["S"]; X=seq["x"]; A=seq["Abc"]; n=len(z); N=7*comb(37,6)
print("n",n,"N",N,"distinct",len(set(z)), "dates", seq["date"][0], seq["date"][-1])
# 1. birthday probability all distinct under uniform
lp=sum(math.log1p(-k/N) for k in range(n)); print("P(all distinct | iid uniform) =", exp(lp))
# distinct sets ignoring Abc
print("distinct 6-sets", len(set(map(tuple,X))), " P(all 6-sets distinct)=", exp(sum(math.log1p(-k/comb(37,6)) for k in range(n))))
# 2. full GF(2) rank of train system (no early stop)
def rank_gf2(rows):
    piv={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in piv: r^=piv[p]
            else: piv[p]=r; break
    return len(piv)
TR1=list(range(873))
rows=[affine_gf2_rows(bits(z[t])) for t in TR1]
print("true rank of 25-col train design (order1):", rank_gf2(rows))
rows2=[affine_gf2_rows(bits(z[t])+bits(z[t-1])) for t in range(1,873)]
print("true rank of 49-col train design (order2):", rank_gf2(rows2))
# augmented rank per bit -> shows inconsistency: rank(A|b)=rank(A)+1
aug=[]
for j in range(24):
    r=[(affine_gf2_rows(bits(z[t]))<<1)|bits(z[t+1])[j] for t in TR1]; aug.append(rank_gf2(r))
print("augmented ranks per bit:", aug)
# 3. BM linear complexity vs n/2 ; expected for random: n/2 + (4+ (n&1))/18
Ls=[]
for j in range(24):
    b=[bits(v)[j] for v in z]; Ls.append(berlekamp_massey(b[:874])[0])
print("BM L: mean", sum(Ls)/24, " expected random ~", 874/2+4/18)
# 4. proper statistical tests: overlap between consecutive draws vs hypergeometric
ov=[len(set(X[t])&set(X[t+1])) for t in range(n-1)]
c=Counter(ov); exp_p={k: comb(6,k)*comb(31,6-k)/comb(37,6) for k in range(7)}
chi=0; print("overlap k: obs / expected")
for k in range(7):
    e=exp_p[k]*(n-1); o=c.get(k,0); print(" ",k,o,round(e,1))
# pool k>=3
obs=[c.get(0,0),c.get(1,0),c.get(2,0),sum(c.get(k,0) for k in range(3,7))]
ex=[exp_p[0],exp_p[1],exp_p[2],sum(exp_p[k] for k in range(3,7))]
chi=sum((o-e*(n-1))**2/(e*(n-1)) for o,e in zip(obs,ex)); print("chi2 overlap (df=3) =",round(chi,3))
# Abc uniformity and Abc serial repeat
ca=Counter(A); chiA=sum((ca[a]-n/7)**2/(n/7) for a in range(1,8)); print("Abc counts",dict(sorted(ca.items())),"chi2 df=6",round(chiA,3))
rep=sum(A[t]==A[t+1] for t in range(n-1)); print("Abc repeats",rep,"expected",round((n-1)/7,1))
# ball frequencies
cb=Counter(b for x in X for b in x); e=6*n/37; chiB=sum((cb[b]-e)**2/e for b in range(1,38)); print("ball chi2 df=36 =",round(chiB,2))
# 5. MSB expectation
print("P(bit0=1) under uniform on [0,N):", (N-2**23)/N, " observed", sum(v>=2**23 for v in z)/n)
# 6. encoding dependence: lex rank vs colex; correlation of increments
def lexrank(x):
    r=0; prev=0
    for i,v in enumerate(x):
        for u in range(prev+1,v): r+=comb(37-u,5-i)
        prev=v
    return r
lx=[7*lexrank(x)+a-1 for x,a in zip(X,A)]
print("example z vs lex-z:", z[:3], lx[:3])
# 7. information: log2 N per draw vs baseline
print("log2|D| =", math.log2(N), "bits; n*log2|D| =", n*math.log2(N), "vs baseline 24n =",24*n)
print("plug-in H(dz) = log2(1748)=", math.log2(1748))
# 8. dates/weekday gaps
import datetime
d=[datetime.date.fromisoformat(s) for s in seq["date"]]; print("date gaps", Counter((b-a).days for a,b in zip(d,d[1:])).most_common(6))
EOF
cd /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/np/examiner_recomputation/inv2 && python3 /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/work/audit.py results/seq.json $(pwd)
