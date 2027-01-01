# Tomi2 C3c: x values that occur more than once anywhere in S1..S11 and their successors (one global autonomous map G: x_n -> x_{n+1})
import sys; sys.path.insert(0,sys.argv[2]); from c6_lib import load
from collections import defaultdict
rows=load(sys.argv[1]); occ=defaultdict(list)
for i,r in enumerate(rows): occ[r['x']].append(i)
bad=0
for x,v in occ.items():
    if len(v)<2: continue
    succ=[rows[i+1]['x'] if i+1<len(rows) else None for i in v]
    contra=len(set(s for s in succ if s))>1; bad+=contra
    print(x,[(rows[i]['date'],rows[i]['seg'],rows[i]['C']) for i in v],"successors",succ,"contradiction",contra)
print("repeated x values:",sum(len(v)>1 for v in occ.values()),"with contradicting successors:",bad)
