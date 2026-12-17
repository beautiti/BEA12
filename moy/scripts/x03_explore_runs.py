# x03 (exploration): all tight maximal runs for every (M,K); 30 longest printed
import csv,sys
from collections import defaultdict
rows=defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'):
    rows[int(r['row'])][r['col']]=r['v']
R=[(i,[int(rows[i][c]) for c in 'CDEFGH'],int(rows[i]['I'])) for i in range(max(rows),1,-1)]
Ms=sorted({max(x) for _,x,_ in R}); Ks=sorted({k for *_,k in R})
print(len(Ms),Ms); print(len(Ks),Ks)
tight=[]
for M in Ms:
  for K in Ks:
    run=[]
    def flush():
        if run and max(max(R[j][1]) for j in run)==M and max(R[j][2] for j in run)==K: tight.append((M,K,run[0],run[-1],len(run)))
    for j,(i,x,k) in enumerate(R):
        if max(x)<=M and k<=K and x==sorted(x) and len(set(x))==6: run.append(j)
        else: flush(); run=[]
    flush()
print(len(tight))
for t in sorted(tight,key=lambda t:-t[4])[:30]: print(t, R[t[2]][0], R[t[3]][0])
