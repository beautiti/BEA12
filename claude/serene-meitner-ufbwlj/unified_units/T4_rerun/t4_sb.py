#!/usr/bin/env python3
"""T4 rerun: smallest Mealy machine consistent with the S11 trace, with value-symmetry breaking.
Usage: t4_sb.py VARIANT K [--split]
  VARIANT v0: input (phi_t, Delta_{t+1})  [the original T4 input]
          v2: input (weekday_t -> weekday_{t+1}, h, cls_{t+1})  [calendar version B classification]
  output: C_{t+1}.  Default: all 1,748 transitions.  --split: only t+1 <= 1400 constrained (original T4 split).
Encoding (CNF, CaDiCaL): x[t][q] state before step t (q0 = 0), T[q][a][p], O[q][a][c], exactly-one each.
Symmetry breaking: state q >= 1 may be used at step t only if state q-1 was used at some step < t
(states numbered in order of first appearance) -> removes all k!-1 renamings of every machine.
If SAT: prints the machine and, for every unconstrained step, whether its output is forced
(the same in every consistent k-state machine)."""
import sys, json, csv, datetime as dt, itertools, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
REC='/home/user/Mor/unified_units/06_records_full.csv'
R=list(csv.DictReader(open(REC,encoding='utf-8-sig')))
n=len(R); assert n==1749
var=sys.argv[1]; K=int(sys.argv[2]); split='--split' in sys.argv
def sym(t):
    a,b=R[t],R[t+1]
    if var=='v0': return (int(a['phi']), int(b['h']))
    return (a['weekday'], b['weekday'], int(b['h']), b['cls'])
A=[sym(t) for t in range(n-1)]; S=sorted(set(A)); SI={s:i for i,s in enumerate(S)}
a=[SI[s] for s in A]; o=[int(R[t+1]['C'])-1 for t in range(n-1)]
L=len(a); con=[t for t in range(L) if (not split or t+1<=1400)]
P=IDPool()
X=lambda t,q:P.id(('x',t,q)); Tv=lambda q,b,p:P.id(('T',q,b,p)); Ov=lambda q,b,c:P.id(('O',q,b,c)); SE=lambda t,q:P.id(('s',t,q))
cl=[]
def eo(lits):
    cl.append(list(lits))
    for i,j in itertools.combinations(lits,2): cl.append([-i,-j])
for t in range(L+1): eo([X(t,q) for q in range(K)])
used=sorted(set(a))
for q in range(K):
    for b in used: eo([Tv(q,b,p) for p in range(K)]); eo([Ov(q,b,c) for c in range(7)])
cl.append([X(0,0)])
cset=set(con)
for t in range(L):
    for q in range(K):
        if t in cset: cl.append([-X(t,q),Ov(q,a[t],o[t])])
        for p in range(K): cl.append([-X(t,q),-Tv(q,a[t],p),X(t+1,p)])
# symmetry breaking: seen[t][q] = OR_{s<=t} x[s][q]
for t in range(L+1):
    for q in range(K):
        if t==0: cl += [[-SE(0,q),X(0,q)],[SE(0,q),-X(0,q)]]
        else:
            cl += [[-SE(t,q),SE(t-1,q),X(t,q)],[SE(t,q),-SE(t-1,q)],[SE(t,q),-X(t,q)]]
        if q>=1: cl.append([-X(t,q)] + ([SE(t-1,q-1)] if t>0 else []))
t0=time.time()
s=Solver(name='cadical153',bootstrap_with=cl)
r=s.solve()
print(f"variant={var} K={K} split={split} symbols={len(S)} steps_constrained={len(con)} vars={P.top} clauses={len(cl)} result={'SAT' if r else 'UNSAT'} time={time.time()-t0:.0f}s",flush=True)
if r:
    m=set(l for l in s.get_model() if l>0)
    st=[next(q for q in range(K) if X(t,q) in m) for t in range(L+1)]
    pred=[next(c for c in range(7) if Ov(st[t],a[t],c) in m) for t in range(L)]
    free=[t for t in range(L) if t not in cset]
    fz=0;okf=0;ok=0
    for t in free:
        ok+=pred[t]==o[t]
        # forced? exists consistent machine with different output at step t
        f = not s.solve(assumptions=[]) if False else None
        s2=Solver(name='cadical153',bootstrap_with=cl+[[-X(t,q),-Ov(q,a[t],pred[t])] for q in range(K)])
        forced = not s2.solve(); s2.delete()
        fz+=forced; okf+=forced and pred[t]==o[t]
    if free: print(f"  held-out steps {len(free)}: forced {fz}, forced&correct {okf}; this machine correct {ok}",flush=True)
    # next step 1749 under nominal continuation
    last=R[-1]; wd=last['weekday']
    nxt=('Sat',4) if wd=='Tue' else (('Tue',3) if wd=='Sat' else None)
    if nxt:
        cand=(int((int(last['phi'])+nxt[1])%7) if False else None)
        s_next = (( (dt.date.fromisoformat(last['date'])+dt.timedelta(nxt[1])).toordinal()%7, nxt[1]) if var=='v0' else (wd,nxt[0],nxt[1],'regular'))
        if s_next in SI:
            b=SI[s_next]; qL=st[L]; c0=next((c for c in range(7) if Ov(qL,b,c) in m),None)
            print(f"  step 1749 (nominal {wd}->{nxt[0]}, symbol {s_next}): this machine outputs C={c0+1 if c0 is not None else '-'}",flush=True)
            # forced: is O[state_L][b] the same value in every machine? test each alternative value
            alts=[]
            for c in range(7):
                s3=Solver(name='cadical153',bootstrap_with=cl+[[-X(L,q),Ov(q,b,c)] for q in range(K)])
                if s3.solve(): alts.append(c+1)
                s3.delete()
            print(f"  step 1749: C values possible over all consistent {K}-state machines: {alts}",flush=True)
    print("  machine (state, symbol -> next state / output C):",flush=True)
    for q in range(K):
        row=[]
        for b in used:
            p=next((p for p in range(K) if Tv(q,b,p) in m),None); c=next((c for c in range(7) if Ov(q,b,c) in m),None)
            row.append(f"{b}:{p}/{c+1}")
        print(f"   q{q}: "+' '.join(row))
