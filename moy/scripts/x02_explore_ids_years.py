# x02 (exploration): ID jumps, date monotonicity, per-year observed ranges, unsorted rows, I-in-six
import csv,datetime,sys
from collections import Counter,defaultdict
rows=defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'):
    rows[int(r['row'])][r['col']]=(r['type'],r['v'])
def d(t,v):
    if t=='n': return datetime.date(1899,12,30)+datetime.timedelta(int(v))
    dd,mm,yy=v.split('/'); return datetime.date(int(yy),int(mm),int(dd))
R=[]
for i in range(2,max(rows)+1):
    x=rows[i]; R.append((i,int(x['A'][1]),d(*x['B']),[int(x[c][1]) for c in 'CDEFGH'],int(x['I'][1])))
for k in range(1,len(R)):
    if R[k][1]-R[k-1][1]!=-1: print('ID jump row',R[k][0],R[k-1][1],'->',R[k][1],R[k][2])
bad=[(R[k][0],R[k-1][2],R[k][2]) for k in range(1,len(R)) if not R[k][2]<R[k-1][2]]
print('date non-decreasing violations',bad[:10],len(bad))
by=defaultdict(lambda:[99,0,99,0,Counter()])
for r in R:
    y=r[2].year;b=by[y];b[0]=min(b[0],min(r[3]));b[1]=max(b[1],max(r[3]));b[2]=min(b[2],r[4]);b[3]=max(b[3],r[4]);b[4][len(set(r[3]))]+=1
for y in sorted(by): print(y,by[y][:4],dict(by[y][4]))
print('unsorted rows',[r[0] for r in R if r[3]!=sorted(r[3])])
print('I in six',sum(1 for r in R if r[4] in r[3]))
