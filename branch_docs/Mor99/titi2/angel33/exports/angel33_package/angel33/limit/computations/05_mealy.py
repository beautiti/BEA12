# מכונת Mealy על C, לכל משטר בנפרד, עם איפוס למצב q0 בתחילת כל בלוק (פער = משבצת ריקה, או גבול משטר).
# קלט = חוק הזמן של הרשומה הבאה (סוג היום, h). פלט = C של הרשומה הבאה. חיפוש k=1..KMAX (תחום מוגדר מראש, בלי מגבלת זמן).
import sys
from common import *
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
s=sys.argv[1]; KMAX=int(sys.argv[2]) if len(sys.argv)>2 else 20
d=load(); B=blocks(d)
dowc=lambda j: {1:'Tue',5:'Sat',3:'Thu'}.get(int(d.dow.iloc[j]),'oth')
hh=d.h.fillna(0).astype(int).values; C=d.C.values.astype(int); seg=d.segment.values
idx=np.where(seg==s)[0]
runs=[]  # list of blocks: list of (u, o)
for b in sorted(set(B[idx])):
    ib=[i for i in idx if B[i]==b]
    steps=[((dowc(j),hh[j]),C[j]) for j in ib[1:]]
    if steps: runs.append(steps)
U=sorted({u for r in runs for u,o in r}); Ui={u:k for k,u in enumerate(U)}
O=sorted({o for r in runs for u,o in r})
nsteps=sum(len(r) for r in runs)
print(f'segment {s}: blocks {len(runs)}, output steps {nsteps}, inputs {len(U)}, output alphabet {len(O)}',flush=True)
def solve(k):
    P=IDPool(); cl=[]
    S=lambda r,t,q: P.id(('s',r,t,q)); D=lambda q,u,q2: P.id(('d',q,u,q2)); L=lambda q,u,o: P.id(('l',q,u,o))
    def exactly1(lits):
        cl.append(lits)
        for a in range(len(lits)):
            for b in range(a+1,len(lits)): cl.append([-lits[a],-lits[b]])
    for q in range(k):
        for u in range(len(U)):
            exactly1([D(q,u,q2) for q2 in range(k)])
            lits=[L(q,u,o) for o in O]
            for a in range(len(lits)):
                for b in range(a+1,len(lits)): cl.append([-lits[a],-lits[b]])
    for r,steps in enumerate(runs):
        cl.append([S(r,0,0)])                       # reset to q0 at block start
        for t,(u,o) in enumerate(steps):
            exactly1([S(r,t,q) for q in range(k)])
            for q in range(k):
                cl.append([-S(r,t,q),L(q,Ui[u],o)])  # output
                if t+1<len(steps):
                    for q2 in range(k):
                        cl.append([-S(r,t,q),-D(q,Ui[u],q2),S(r,t+1,q2)])
    with Cadical153(bootstrap_with=cl) as sv:
        res=sv.solve()
    return res,P.top,len(cl)
KMIN=int(sys.argv[3]) if len(sys.argv)>3 else 1
for k in range(KMIN,KMAX+1):
    t0=pd.Timestamp.now()
    res,nv,nc=solve(k)
    print(f'  k={k}: {"SAT" if res else "UNSAT"}  vars={nv} clauses={nc}  time={(pd.Timestamp.now()-t0).total_seconds():.1f}s',flush=True)
    if res:
        print(f'RESULT {s}: minimal k = {k}  (output steps {nsteps})'); break
else:
    print(f'RESULT {s}: no machine with {KMIN} <= k <= {KMAX} states (all UNSAT, solver)')
