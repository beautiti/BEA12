# tomi1 computation C3:
#  (a) LCG modulus recovery z_{n+1} = a z_n + c (mod M): M must divide every
#      d_n = t_{n+2} t_n - t_{n+1}^2, t_n = z_{n+1}-z_n. gcd = 1 => no M > 1.
#      Run per segment S1..S11 (regime-adapted z = K*rank+(Abc-1) from the csv) and
#      per E_valid block of S11 (C003: reset at every transition with h >= 7).
#      Same for rank_colex.
#  (b) Berlekamp-Massey over GF(7) on c_n = C_n - 1 (S11 whole and per block).
import csv,sys,datetime
from math import gcd
from collections import defaultdict
rows=list(csv.DictReader(open(sys.argv[1]))); rows.sort(key=lambda r:r['date'])
D=lambda s:datetime.date.fromisoformat(s)
def lcg_gcd(z):
    t=[z[i+1]-z[i] for i in range(len(z)-1)]
    g=0
    for i in range(len(t)-2): g=gcd(g,t[i+2]*t[i]-t[i+1]**2)
    return g, max(0,len(t)-2)
def bm(s,p):
    C=[1];B=[1];L=0;m=1;b=1
    for n in range(len(s)):
        d=s[n]
        for i in range(1,L+1): d=(d+C[i]*s[n-i])%p
        if d==0: m+=1; continue
        T=C[:]; coef=d*pow(b,p-2,p)%p
        C=C+[0]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]=(C[i+m]-coef*B[i])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return L
seg=defaultdict(list)
for r in rows: seg[r['segment']].append(r)
print("== (a) LCG gcd per segment: segment, records, #determinants, gcd(z), gcd(rank)")
for s in sorted(seg,key=lambda k:int(k[1:])):
    R=seg[s]; z=[int(r['z=K*rank+d']) for r in R]; rk=[int(r['rank']) for r in R]
    gz,nz=lcg_gcd(z); gr,_=lcg_gcd(rk)
    print(s,len(R),nz,gz,gr)
R=seg['S11']; h=[(D(R[i]['date'])-D(R[i-1]['date'])).days for i in range(1,len(R))]
cuts=[0]+[i for i in range(1,len(R)) if h[i-1]>=7]+[len(R)]
print("== (a') LCG gcd per S11 E_valid block (C003): start,end,records,#det,gcd(z),gcd(rank)")
for a,b in zip(cuts,cuts[1:]):
    B=R[a:b]; z=[int(r['z=K*rank+d']) for r in B]; rk=[int(r['rank']) for r in B]
    gz,nz=lcg_gcd(z); gr,_=lcg_gcd(rk)
    print(B[0]['date'],B[-1]['date'],len(B),nz,gz if nz else 'n/a',gr if nz else 'n/a')
print("== (b) Berlekamp-Massey over GF(7) on C-1: segment/block, length, linear complexity L")
c=[int(r['Abc'])-1 for r in R]
print("S11 whole",len(c),bm(c,7))
for a,b in zip(cuts,cuts[1:]):
    if b-a>1: print("block",R[a]['date'],b-a,bm(c[a:b],7))
# control: planted order-3 recurrence over GF(7) must give L=3
ctl=[1,5,2]
for i in range(1746): ctl.append((3*ctl[-1]+2*ctl[-2]+6*ctl[-3])%7)
print("control planted order-3 recurrence, L =",bm(ctl,7))
# controls (added): irreducible x^3-3 over GF(7): s_n = 3 s_{n-3}; expect L=3
ctl=[1,5,2]
for i in range(1746): ctl.append((3*ctl[-3])%7)
print("control2 planted s_n=3s_{n-3} over GF(7) (x^3-3 irreducible), L =",bm(ctl,7))
# planted mixed-length: first 1000 by recurrence, then free C-1 values -> L should jump
# LCG control: z_{n+1} = 12345 z_n + 678 mod 1000003, 200 terms; gcd must be multiple of 1000003
z=[42]
for i in range(199): z.append((12345*z[-1]+678)%1000003)
g,_=lcg_gcd(z); print("control LCG mod 1000003: gcd =",g,"divisible:",g%1000003==0)
