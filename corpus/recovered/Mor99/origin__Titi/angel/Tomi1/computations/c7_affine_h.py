# tomi1 computation C7 (3a.3 for affine generators): if F(z)=a z+c mod M then F^h(z)=A_h z+B_h mod M.
# On the transitions with a fixed h, (z_n, z_{n+1}) must satisfy one affine map mod M:
# M divides det[[u_i-u_0, v_i-v_0],[u_k-u_0, v_k-v_0]] for all i,k. gcd = 1 => no M > 1.
import sys; sys.path.insert(0,sys.argv[1])
from c6_lib import *
from math import gcd
R=[r for r in load(sys.argv[2]) if r['seg']=='S11']
for key in ('z','rank'):
    for hh in (2,3,4,5):
        P=[(a[key],b[key]) for a,b in zip(R,R[1:]) if b['h']==hh]
        u0,v0=P[0]; g=0
        for i in range(1,len(P)-1):
            a1,b1=P[i][0]-u0,P[i][1]-v0; a2,b2=P[i+1][0]-u0,P[i+1][1]-v0
            g=gcd(g,a1*b2-a2*b1)
        print(key,"h =",hh,"transitions",len(P),"gcd",g)
# control: planted F^h with F(z)=12345 z+678 mod 1000003
Fz=lambda z:(12345*z+678)%1000003
pairs=[]; z=7
for i in range(50):
    w=z
    for _ in range(3): w=Fz(w)
    pairs.append((z,w)); z=(z*31+5)%1000003
u0,v0=pairs[0]; g=0
for i in range(1,len(pairs)-1):
    a1,b1=pairs[i][0]-u0,pairs[i][1]-v0; a2,b2=pairs[i+1][0]-u0,pairs[i+1][1]-v0; g=gcd(g,a1*b2-a2*b1)
print("control planted F^3 mod 1000003: gcd divisible",g%1000003==0)
