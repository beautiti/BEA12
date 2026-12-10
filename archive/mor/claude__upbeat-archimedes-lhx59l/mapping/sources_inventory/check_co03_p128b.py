"""Part 2: |T(m)| over all of S with the 128 facets from check_co03_p128.py; and the 'step momentum law' dz_{t+1}=a·dz_t+b (CO-M2) under several readings (mine)."""
import numpy as np, collections as co, csv
from math import comb
FA=[];FB=[]
for l in open('/tmp/claude-0/s/773924516103/scratchpad/p128/facets.tsv'):
    a,b=l.split('\t'); FA.append(list(map(int,a.split()))); FB.append(int(b))
FA=np.array(FA,np.int32); FB=np.array(FB,np.int32)
def comps(n,k):
    # all compositions of n into k parts >=0, as int8 array
    if k==1: return np.array([[n]],np.int16)
    out=[]
    for f in range(n+1):
        r=comps(n-f,k-1); out.append(np.hstack([np.full((len(r),1),f,np.int16),r]))
    return np.vstack(out)
cnt=co.Counter(); tot=0
def add(M):
    global tot
    T=(M[:,:7].astype(np.int32)@FA.T==FB).sum(1); cnt.update(co.Counter(T.tolist())); tot+=len(M)
base=comps(30,8)                    # A: m1..m6 >=1  -> subtract 1 from six parts
A=base.copy(); A[:,1:7]+=1; add(A[A[:,0]<=6]); del A
base5=comps(31,8)                   # B_t: five of m1..m6 >=1, m_t=0
for t in range(1,7):
    B=base5[base5[:,t]==0].copy()
    for i in range(1,7):
        if i!=t: B[:,i]+=1
    B=B[B[:,:t].sum(1)<=6]; add(B)
print('|S| enumerated:',tot,'(expected 10,898,616)')
print('S by |T(m)|:',dict(sorted(cnt.items())))
# momentum law readings
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv'))]
R.sort(key=lambda r:(r['date'],int(r['id'])))
def rank(r):
    x=sorted(int(r[c]) for c in 'Q W E R T y'.split()); return sum(comb(v-1,k+1) for k,v in enumerate(x))
def fit(z,lab):
    d=np.diff(np.array(z,float)); X=d[:-1]; Y=d[1:]; a,b=np.polyfit(X,Y,1); r=np.corrcoef(X,Y)[0,1]
    print(f'{lab}: a={a:.4f} b={b:.2f} r={r:.4f} R2={100*r*r:.2f}%  n={len(d)}')
for pop,rows in [('all 4558',R),('S11',[r for r in R if r['segment']=='S11'])]:
    fit([rank(r) for r in rows],pop+' z=rank'); fit([7*rank(r)+int(r['Abc'])-1 for r in rows],pop+' z=7rank+C-1')
w=[r for r in R if r['segment']=='S11'][-328:]
fit([rank(r) for r in w],'last328 z=rank'); fit([rank(r) for r in w[::-1]],'last328 reversed z=rank')
