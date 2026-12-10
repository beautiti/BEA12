# Debug Fine-Wilf mismatch
# timestamp: 2026-11-14T09:22:03.777Z
python3 -I -c "
import sys; sys.path.insert(0,'.')
import random, numpy as np, math
from s01 import *
rng = random.Random(7)
import tests
" 2>&1 | tail -2; python3 -I - <<'EOF'
import sys, math, random; sys.path.insert(0,'/home/user/Mor/investigation7')
import numpy as np, s01, datetime
rng=random.Random(1)
g=[rng.choice([3,4]) for _ in range(25)]; d=np.cumsum([0]+g)+1000
data=dict(dataset='T',dates=[datetime.date.fromordinal(int(x)) for x in d],d=d,X=np.tile(np.arange(1,7),(26,1)),Abc=np.ones(26,dtype=int),ids=[],n=26,N=37,Amax=7,rows_reordered=0)
r,_=s01.i1_2(data); L=len(g)
nontriv=sorted(int(p) for p in r["longest_factor_by_period"])
fwb=[]
for i,p in enumerate(nontriv):
  for q in nontriv[i+1:]:
    need=p+q-math.gcd(p,q)
    if any(all(g[s+j]==g[s+j+p] for j in range(l-p)) and all(g[s+j]==g[s+j+q] for j in range(l-q)) for s in range(L) for l in range(need,L-s+1)): fwb.append([p,q,math.gcd(p,q)])
print(r["fine_wilf_pairs"]); print(fwb)
EOF
