# Tomi2 C2: search for an exact combinatorial definition giving Omega_S = 14,821,216 (contract 2026.2, no source in repo)
# Exhaustive enumeration over D = C([37],6) x [7]; counts of natural sub-spaces defined by the contracts/laws.
from itertools import combinations
from math import comb
T=14821216
def fac(n):
    f=[];p=2
    while p*p<=n:
        while n%p==0: f.append(p); n//=p
        p+=1
    if n>1: f.append(n)
    return f
print("factor",T,fac(T))
cnt={}
def add(k): cnt[k]=cnt.get(k,0)+1
preds={
 'C_notin_x': lambda x,C: C not in x,
 'R>=C': lambda x,C: x[3]>=C,
 'R>C': lambda x,C: x[3]>C,
 'j<=3': lambda x,C: sum(v<C for v in x)<=3,
 'C_notin_x & R>=C': lambda x,C: C not in x and x[3]>=C,
 'C_notin_x & j<=3': lambda x,C: C not in x and sum(v<C for v in x)<=3,
 'C_notin {R,T,Y}': lambda x,C: C not in x[3:],
 'Q<=24 & Y>=11': lambda x,C: x[0]<=24 and x[5]>=11,
 'Q<=24 & Y>=11 & R>=C': lambda x,C: x[0]<=24 and x[5]>=11 and x[3]>=C,
 'obs ranges Q1-24,W2-32,E3-34,R4-35,T7-36,Y11-37': lambda x,C: x[0]<=24 and x[1]<=32 and x[2]<=34 and x[3]<=35 and x[4]>=7 and x[5]>=11,
 'obs ranges & R>=C': lambda x,C: x[0]<=24 and x[1]<=32 and x[2]<=34 and x[3]<=35 and x[4]>=7 and x[5]>=11 and x[3]>=C,
}
res={k:0 for k in preds}
for x in combinations(range(1,38),6):
    for C in range(1,8):
        for k,p in preds.items():
            if p(x,C): res[k]+=1
for k,v in res.items(): print(f"{k:55s} {v:>12,d} {'== Omega_S' if v==T else ''}")
print("7*C(37,6) - 7*C(36,5) =",7*comb(37,6)-7*comb(36,5))
