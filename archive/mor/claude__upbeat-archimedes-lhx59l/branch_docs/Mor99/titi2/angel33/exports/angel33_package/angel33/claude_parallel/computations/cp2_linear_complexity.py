# Berlekamp-Massey over GF(p): shortest linear recurrence generating each sequence of the WHOLE system S1-S11.
# Linear complexity L ~ n/2 means no linear recurrence (LFSR) shorter than half the sequence exists.
import csv,sys
R=list(csv.DictReader(open(sys.argv[1])))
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
seqs={'C':[int(r['Abc']) for r in R]}
for k in ('Q','W','E','R','T','y'): seqs['x_'+k]=[int(r[k]) for r in R]
seqs['id']=[int(r['id']) for r in R]
seqs['rank']=[int(r['rank']) for r in R]
n=len(R); print('n =',n,' n/2 =',n/2)
for name,s in seqs.items():
    out=[]
    for p in (2,3,5,7,11,13,37,41,43,47,53):
        out.append(f"p={p}:L={bm([v%p for v in s],p)}")
    print(f"{name:6s} "+'  '.join(out))
print('DONE')
