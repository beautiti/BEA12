# tomi1 C6 controls: every test must detect a planted law
import sys; sys.path.insert(0,sys.argv[1])
from c6_lib import *
import itertools
# planted QCG mod 1009
z=[5]
for i in range(60): z.append((7*z[-1]**2+3*z[-1]+11)%1009)
print("QCG planted mod 1009: G2 % 1009 == 0:",qcg_G2(z)%1009==0)
# planted affine over GF(37) on 8-vectors
A=[[ (3*i+j*j)%37 for j in range(8)] for i in range(1,40)]
L=[[(i*7+j*3+1)%37 for j in range(8)] for i in range(8)]
B=[[ (sum(L[i][k]*a[k] for k in range(8))+5)%37 for i in range(8)] for a in A]
print("affine GF(37) planted: consistent coords",affine_consistent(A,B,37)[0],"of 8")
print("affine over Q, same data (not affine over Q): consistent",affine_consistent(A,B)[0],"of 8")
# planted GF(2) affine on 24 bits: v -> v xor (v<<1 & mask) xor c
mask=(1<<24)-1; zs=[(i*2654435761)&mask for i in range(1,300)]; zt=[(v^((v<<1)&mask)^0xABCDE)&mask for v in zs]
print("GF2 planted: consistent bits",gf2_affine(zs,zt,24)[0],"of 24")
# planted permutation of {1..37}
s={a:((a*5)%37)+1 for a in range(1,38)}
xs=[tuple(sorted(((i*k)%37)+1 for k in (1,2,3,5,8,13))) for i in range(1,60)]
xs=[x for x in xs if len(set(x))==6]
pairs=[(x,tuple(sorted(s[a] for a in x))) for x in xs]
print("S37 planted: exists",perm_exists(pairs,range(1,38)))
m=[(1,2,3,4,5,6,7,8),(8,7,6,5,4,3,2,1),(1,1,2,2,3,3,4,20)]
P=[3,0,1,2,7,4,5,6]; pr=[(a,tuple(a[P[i]] for i in range(8))) for a in m]
print("S8 planted: exists",coordperm_exists(pr,8))
