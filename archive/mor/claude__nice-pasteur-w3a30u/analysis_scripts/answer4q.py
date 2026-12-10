import csv,sys
from math import comb
R=[tuple(int(r[c]) for c in ['Q','W','E','R','T','Y','ABC']) for r in csv.DictReader(open(sys.argv[1]))]
n=len(R); z=[7*sum(comb(r[k]-1,k+1) for k in range(6))+r[6]-1 for r in R]
f={z[i]:z[i+1] for i in range(n-1)}
print('Q1 f reproduces transitions:',sum(f[z[i]]==z[i+1] for i in range(n-1)),'of',n-1)
dz=[z[i+1]-z[i] for i in range(n-1)]
print('Q2 distinct dz:',len(set(dz)),'of',len(dz),'| min',min(dz),'max',max(dz),'| up',sum(d>0 for d in dz),'down',sum(d<0 for d in dz))
per=[p for p in range(1,164) if all(dz[i]==dz[i+p] for i in range(len(dz)-p))]
print('Q2 periods p in 1..163 with dz_i==dz_(i+p):',per)
gaps=lambda a:(a[0]-1,)+tuple(a[k+1]-a[k] for k in range(5))+(37-a[5],)
slack=lambda a:(a[0]-1,)+tuple(a[k+1]-a[k]-1 for k in range(5))+(37-a[5],)
inv={'sum gaps=36':lambda r:sum(gaps(r[:6]))==36,'sum slack=31':lambda r:sum(slack(r[:6]))==31,
 'sum A + sum A^c = 703':lambda r:sum(r[:6])+sum(set(range(1,38))-set(r[:6]))==703,
 'sum A + sum mu(A) = 228':lambda r:sum(r[:6])+sum(38-x for x in r[:6])==228,
 'z mod 7 = ABC-1':lambda r:(7*sum(comb(r[k]-1,k+1) for k in range(6))+r[6]-1)%7==r[6]-1}
for k,g in inv.items(): print('Q3',k,'| rows',sum(map(g,R)),'/',n,'| transitions',sum(g(R[i]) and g(R[i+1]) for i in range(n-1)),'/',n-1)
def chain(a):
    out=[comb(37,6)]
    for t in range(1,7):
        out.append(comb(37-a[t-1],6-t) if t<6 else 1)
    return out
print('Q3 nested chain ends in 1 for all rows:',all(chain(r)[-1]==1 for r in R),'| row 328:',chain(R[-1]))
print('Q4 row index i increasing:',n-1,'of',n-1)
for name,key in [('z',lambda i:z[i]),('Q',lambda i:R[i][0]),('Y',lambda i:R[i][5]),('ABC',lambda i:R[i][6]),('sum',lambda i:sum(R[i][:6])),('lex',lambda i:R[i][:6])]:
    print('Q4 order by',name,': non-decreasing in',sum(key(i+1)>=key(i) for i in range(n-1)),'of',n-1)
