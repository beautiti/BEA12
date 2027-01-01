# tomi1 computation C1: per-segment structural facts on S1-S11 (4,558 rows)
import csv,sys,datetime
from collections import Counter,defaultdict
rows=list(csv.DictReader(open(sys.argv[1])))
rows.sort(key=lambda r:r['date'])
seg=defaultdict(list)
for r in rows: seg[r['segment']].append(r)
print("total",len(rows))
for s in sorted(seg,key=lambda k:int(k[1:])):
    R=seg[s]; NA={r['N_A'] for r in R}; K={r['K'] for r in R}
    xs=[[int(r[c]) for c in 'QWERTy'] for r in R]; C=[int(r['Abc']) for r in R]
    inc=sum(all(x[i]<x[i+1] for i in range(5)) for x in xs)
    cin=sum(c in x for x,c in zip(xs,C))
    mx=[max(x[i] for x in xs) for i in range(6)]; mn=[min(x[i] for x in xs) for i in range(6)]
    j=Counter(sum(v<c for v in x) for x,c in zip(xs,C))
    RgeC=sum(x[3]>=c for x,c in zip(xs,C))
    ids=[int(r['id']) for r in R]
    print(s,len(R),"NA",NA,"K",K,"incr",inc,"C_in_x",cin,"Cmin",min(C),"Cmax",max(C),"xmin",mn,"xmax",mx,"j",dict(sorted(j.items())),"R>=C",RgeC,"dates",R[0]['date'],R[-1]['date'])
