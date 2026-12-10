# Spot checks of FINDINGS.md (stoic-cannon mapping) rows on raw S11. z = K*rank + C - 1, rank colex of sorted x (as in check_defs).
import csv
from math import comb
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
cols=['Q','W','E','R','T','y']
for c in cols:
    v=[int(r[c]) for r in R]; print('F0012',c,'unobserved in [min,max]:',sorted(set(range(min(v),max(v)+1))-set(v)))
def rank(x): return sum(comb(x[k]-1,k+1) for k in range(6))
z=[7*rank(sorted(int(r[c]) for c in cols))+int(r['Abc'])-1 for r in R]
dz=[z[t+1]-z[t] for t in range(len(z)-1)]
def corr(a,b):
    n=len(a);ma=sum(a)/n;mb=sum(b)/n
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
print('F0014 corr(z_t,dz_t) S11:',round(corr(z[:-1],dz),6),' W328:',round(corr(z[-329:-1],dz[-328:]),6))
print('F0015 corr(dz_t,dz_t+1) S11:',round(corr(dz[:-1],dz[1:]),6))
s=[sum(int(r[c]) for c in cols) for r in R]; n=len(s); m=sum(s)/n
print('F0010 mean row sum',round(m,4),'sd0',round((sum((x-m)**2 for x in s)/n)**.5,4))
# W328 window variants (mine): pairs inside the last 328 records (327 dz)
zw=z[-328:]; dw=[zw[t+1]-zw[t] for t in range(327)]
print('F0014 W328 variant inside-window:',round(corr(zw[:-1],dw),6))
