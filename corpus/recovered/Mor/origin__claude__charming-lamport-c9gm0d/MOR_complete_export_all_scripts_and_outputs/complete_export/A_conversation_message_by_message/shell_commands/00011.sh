# 
# timestamp: 2026-11-13T15:49:18.147Z
cat > /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/work/perm.py <<'EOF'
import json, random, numpy as np
from math import comb
seq=json.load(open(__import__("sys").argv[1])); X=np.array(seq["x"]); n=len(X)
M=np.zeros((n,38),dtype=np.int8); 
for i,x in enumerate(X): M[i,x]=1
p=np.array([comb(6,k)*comb(31,6-k)/comb(37,6) for k in range(7)]); ex=np.array([p[0],p[1],p[2],p[3:].sum()])*(n-1)
def stat(Mo):
    ov=(Mo[:-1]&Mo[1:]).sum(1); c=np.bincount(ov,minlength=7); o=np.array([c[0],c[1],c[2],c[3:].sum()])
    return ((o-ex)**2/ex).sum(), ov.mean()
s0,m0=stat(M); rng=np.random.default_rng(1); B=20000; cs=0; cm=0
for _ in range(B):
    s,m=stat(M[rng.permutation(n)]); cs+=s>=s0; cm+=abs(m-36/37)>=abs(m0-36/37)
print("chi2",s0,"perm p",(cs+1)/(B+1)," mean overlap",m0,"expected",36/37,"perm p(mean)",(cm+1)/(B+1))
# split halves
for a,b in [(0,874),(874,n)]:
    print("half",a,b,stat(M[a:b]) if False else (M[a:b][:-1]&M[a:b][1:]).sum(1).mean())
# lag-k overlap means
for k in range(1,6): print("lag",k,(M[:-k]&M[k:]).sum(1).mean())
EOF
python3 /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/work/perm.py /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/np/examiner_recomputation/inv2/results/seq.json
