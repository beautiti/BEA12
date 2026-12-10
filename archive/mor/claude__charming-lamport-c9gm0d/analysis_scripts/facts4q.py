import csv,sys,statistics as st
from math import comb
R=[tuple(int(r[c]) for c in ['Q','W','E','R','T','Y','ABC']) for r in csv.DictReader(open(sys.argv[1]))]
n=len(R); z=[7*sum(comb(r[k]-1,k+1) for k in range(6))+r[6]-1 for r in R]; N=16273488
dz=[z[i+1]-z[i] for i in range(n-1)]
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
print('F1 distinct z among 328 rows:',len(set(z)))
print('F1 f injective (distinct images):',len(set(z[1:]))==n-1,'| fixed points f(z)=z:',sum(z[i]==z[i+1] for i in range(n-1)))
print('F1 z range: min',min(z),'max',max(z),'| mean',round(st.mean(z)),'| N/2',N//2)
print('F1 corr(z_i,z_(i+1)) =',round(corr(z[:-1],z[1:]),4))
print('F2 sum dz =',sum(dz),'= z328-z1 =',z[-1]-z[0])
print('F2 mean dz',round(st.mean(dz),1),'| median',st.median(dz),'| mean |dz|',round(st.mean(map(abs,dz))))
print('F2 corr(dz_i,dz_(i+1)) =',round(corr(dz[:-1],dz[1:]),4))
print('F2 corr(z_i,dz_i) =',round(corr(z[:-1],dz),4))
lo=[d for zi,d in zip(z,dz) if zi<N/2]; hi=[d for zi,d in zip(z,dz) if zi>=N/2]
print('F2 z_i below N/2:',len(lo),'transitions, up',sum(d>0 for d in lo),'| z_i above N/2:',len(hi),'transitions, down',sum(d<0 for d in hi))
sg=[d>0 for d in dz]; runs=1+sum(sg[i]!=sg[i+1] for i in range(len(sg)-1))
print('F2 sign runs:',runs,'| sign changes:',runs-1)
dabc=[R[i+1][6]-R[i][6] for i in range(n-1)]
print('F2 dz mod 7 == dABC mod 7 in',sum((d%7)==(a%7) for d,a in zip(dz,dabc)),'of',n-1)
srt=sorted(range(n),key=lambda i:z[i])
print('F3 row 328 rank in z order:',srt.index(n-1)+1,'of',n)
print('F4 row index strictly increasing:',n-1,'of',n-1,'| within-row Q<W<E<R<T<Y:',sum(all(r[k]<r[k+1] for k in range(5)) for r in R),'of',n)
