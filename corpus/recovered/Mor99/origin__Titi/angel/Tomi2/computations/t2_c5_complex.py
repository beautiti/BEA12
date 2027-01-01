# Tomi2 C5: recheck the f-vector of the record complex K (downward closure of the observed 6-sets) of S11 and of S1..S11
# x is sorted first (row 1983-04-19 is stored unsorted). (research_mapping/topology/TOPOLOGY_REPORT.md, Mor, determined-hamilton) and completeness of the pair graph.
import sys; sys.path.insert(0,sys.argv[2]); from c6_lib import load
from itertools import combinations
from math import comb
rows=load(sys.argv[1])
for name,R in (('S11',[r for r in rows if r['seg']=='S11']),('S1-S11',rows)):
    f=[set() for _ in range(6)]
    for r in R:
        for k in range(1,7):
            for s in combinations(sorted(r['x']),k): f[k-1].add(s)
    V=len(f[0]); print(name,"records",len(R),"distinct 6-sets",len(f[5]),"f-vector",[len(s) for s in f],"pairs complete:",len(f[1])==comb(V,2),"chi=",sum((-1)**k*len(f[k]) for k in range(6)))
