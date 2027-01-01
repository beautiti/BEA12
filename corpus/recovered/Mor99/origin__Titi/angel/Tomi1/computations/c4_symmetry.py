# tomi1 computation C4: Z2xZ2 = <mu_x, mu_K> on the two regime types.
# Type I (K = N_A): space D_I(N) = {(x,C): x in C([N],6), C in [N], C not in x}.
# Type II (K < N_A): space D_II = C([N],6) x [K] (product).
# mu_x(x) = N+1 - x (reversed), mu_K(C) = K+1-C.
from math import comb
from itertools import combinations
def check(N,K,typeI,limit=None):
    tot=0; inv_x=inv_k=inv_j=0
    for x in combinations(range(1,N+1),6):
        mx=set(N+1-v for v in x)
        for C in range(1,K+1):
            if typeI and C in x: continue
            tot+=1
            mC=K+1-C
            # image under mu_x alone: (mx, C); under mu_K alone: (x, mC); joint: (mx, mC)
            if not typeI or C not in mx: inv_x+=1
            if not typeI or mC not in x: inv_k+=1
            if not typeI or mC not in mx: inv_j+=1
    return tot,inv_x,inv_k,inv_j
for N in (39,40,42,45,49):
    print("type I N=K=",N,"|D_I| =",comb(N,6)*(N-6),"= 7*C(N,7) =",7*comb(N,7))
print("exhaustive N=K=12 (type I):",check(12,12,True))
print("exhaustive N=12,K=5 (type II):",check(12,5,False))
print("exhaustive N=K=39 (type I, S1/S3):",check(39,39,True))
