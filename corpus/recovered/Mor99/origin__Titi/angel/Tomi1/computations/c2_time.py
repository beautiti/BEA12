# tomi1 computation C2: time layer facts on S1-S11, gaps>=7 and E_valid blocks
import csv,sys,datetime
from collections import Counter,defaultdict
rows=list(csv.DictReader(open(sys.argv[1]))); rows.sort(key=lambda r:r['date'])
D=lambda s:datetime.date.fromisoformat(s)
wd=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
seg=defaultdict(list)
for r in rows: seg[r['segment']].append(r)
# gaps across whole file
allg=[(rows[i-1]['date'],rows[i]['date'],(D(rows[i]['date'])-D(rows[i-1]['date'])).days,rows[i-1]['segment'],rows[i]['segment']) for i in range(1,len(rows))]
print("h values whole file:",dict(sorted(Counter(g[2] for g in allg).items())))
for s in sorted(seg,key=lambda k:int(k[1:])):
    R=seg[s]; w=Counter(wd[D(r['date']).weekday()] for r in R)
    g=[(D(R[i]['date'])-D(R[i-1]['date'])).days for i in range(1,len(R))]
    big=[(R[i-1]['date'],R[i]['date'],g[i-1],R[i-1]['id'],R[i]['id']) for i in range(1,len(R)) if g[i-1]>=7]
    ids=[int(r['id']) for r in R]; cont=all(ids[i]==ids[i-1]+1 for i in range(1,len(ids)))
    print(s,"weekdays",dict(w),"h",dict(sorted(Counter(g).items())),"id_contiguous",cont,"n_gaps>=7",len(big))
    if s=='S11':
        for b in big: print("  S11 gap>=7:",b)
        # blocks
        cuts=[0]+[i for i in range(1,len(R)) if g[i-1]>=7]+[len(R)]
        for a,b in zip(cuts,cuts[1:]): print("  block",R[a]['date'],R[b-1]['date'],"records",b-a,"transitions",b-a-1,"ids",R[a]['id'],R[b-1]['id'])
        th=Counter(D(r['date']).year for r in R if D(r['date']).weekday()==3)
        print("  Thursday per year:",dict(sorted(th.items())))
