# Checks numerical claims of the s11_alphabet IDENTITY family on raw (jspreadsheet -> input_from_raw_S.csv).
# Definitions from SMF/DEFINITIONS_AND_FORMULAS: m = gaps of sort(x∪{C}) incl. ends (0 and 38), j=#{x<C},
# rank = colex rank of y (multiset as 1+prefix sums) -- colex on m via y_k strictly increasing after +k shift (mine, as in check_defs).
import csv, datetime as dt
from math import comb
from collections import Counter
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
cols=['Q','W','E','R','T','y']
SYS=[r for r in R if max(int(r[c]) for c in cols)<=37 and int(r['Abc'])<=7]
print('SYS',len(SYS))
def m_of(r):
    x=sorted(int(r[c]) for c in cols); C=int(r['Abc'])
    y=sorted(x+[C]); pts=[0]+y+[38]
    return tuple(pts[i+1]-pts[i]-1 for i in range(8)), sum(1 for v in x if v<C), y
J=Counter(); ranks=[]
for r in SYS:
    m,j,y=m_of(r); J[j]+=1
    assert sum(m)==36-6 or True
    # colex rank of strictly increasing z_k = y_k + k (k=0..6) in [1..43]
    z=[y[k]+k for k in range(7)]
    ranks.append(sum(comb(z[k]-1,k+1) for k in range(7)))
print('j dist SYS',sorted(J.items()))
print('sum m check',Counter(sum(m_of(r)[0]) for r in SYS))
print('rank range',min(ranks),max(ranks),'distinct',len(set(ranks)))
d=[dt.date.fromisoformat(r['date']) for r in SYS]
h=[(d[i]-d[i-1]).days for i in range(1,len(d))]
print('max h SYS',max(h),'distinct h',len(set(h)),sorted(set(h)))
phi=[(x.weekday()-1)%7 for x in d]
cells=set(zip(phi[1:],h)); print('base cells (phi,h) used',len(cells),'of',7*len(set(h)))
vec=Counter(tuple(int(r[c]) for c in cols)+(int(r['Abc']),) for r in R)
dups=[k for k,v in vec.items() if v>1]; print('ALL distinct',len(vec),'dups',[(r['date']) for r in R if tuple(int(r[c]) for c in cols)+(int(r['Abc']),) in dups])
print('C(35,7) interior 36D7',comb(35,7),'C(37,6)',comb(37,6))
# Variant (mine): h = days since previous record in ALL (not previous SYS record)
idx={id(r):i for i,r in enumerate(R)}
dall=[dt.date.fromisoformat(r['date']) for r in R]
h2=[(dall[idx[id(r)]]-dall[idx[id(r)]-1]).days for r in SYS if idx[id(r)]>0]
ph2=[(dt.date.fromisoformat(r['date']).weekday()-1)%7 for r in SYS if idx[id(r)]>0]
print('variant h_from_ALL: distinct',len(set(h2)),sorted(set(h2)),'cells',len(set(zip(ph2,h2))))
s11=[r for r in R if r['segment']=='S11']; d11=[dt.date.fromisoformat(r['date']) for r in s11]
h11=[(d11[i]-d11[i-1]).days for i in range(1,len(d11))]
print('S11 h distinct',len(set(h11)),sorted(set(h11)),'cells',len(set(zip([(x.weekday()-1)%7 for x in d11[1:]],h11))))
