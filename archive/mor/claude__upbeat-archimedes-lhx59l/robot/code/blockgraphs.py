"""Recompute small S11 transition graphs (j, C, class, phi) with all 1,748 transitions vs the 1,741 in-block (AP1) transitions."""
import csv,sys,collections
R=[r for r in csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'records.csv')) if r['seg']=='S11']
t=[int(r['t']) for r in R]; brk={i for i in range(len(R)-1) if t[i+1]-t[i]>=7}
def g(key):
    allE=collections.Counter((key(R[i]),key(R[i+1])) for i in range(len(R)-1))
    inE=collections.Counter((key(R[i]),key(R[i+1])) for i in range(len(R)-1) if i not in brk)
    lost=[e for e in allE if e not in inE]
    return len(set(k for e in allE for k in e)),len(allE),len(inE),lost
for name,key in [('j',lambda r:int(r['j'])),('C',lambda r:int(r['C'])),('class',lambda r:r['cls']),('phi(Def2.1)',lambda r:(int(r['t'])-1)%7),('(j,class)',lambda r:(int(r['j']),r['cls']))]:
    v,a,b,lost=g(key); print(f'{name:12s} vertices {v:3d}  edges all-1748 {a:3d}  edges in-block-1741 {b:3d}  edges that exist only via cross-block transitions: {lost}')
print('cross-block transitions (index, h, j->j, C->C):',[(i,t[i+1]-t[i],R[i]['j']+'->'+R[i+1]['j'],R[i]['C']+'->'+R[i+1]['C']) for i in sorted(brk)])
