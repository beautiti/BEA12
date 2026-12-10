# Does time RESET the state (x,C)? Whole system S1-S11. Three exact tests.
# Reset points: (B) regime boundary, (G) long interval (h>=14 weekly / h>=7 two-slot), (Y) 1 January (yearly id era), (W) start of Hebrew week (version B).
import csv,sys,datetime as dt,collections as co
from math import comb
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
D=[dt.date.fromisoformat(r['date']) for r in R]; T=[d.toordinal() for d in D]; PH=[d.weekday() for d in D]
X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; S=[r['segment'] for r in R]
J=[sum(v<C[n] for v in X[n]) for n in range(N)]
WEEKLY={'S1','S2','S3','S4','S5','S6','S7'}
def kind(n):   # kind of transition n -> n+1
    h=T[n+1]-T[n]
    if S[n]!=S[n+1]: return 'B'
    if (S[n] in WEEKLY and h>=14) or (S[n] not in WEEKLY and h>=7): return 'G'
    if D[n+1].year!=D[n].year and D[n+1]<dt.date(1999,8,31): return 'Y'
    wk=lambda d:d-dt.timedelta(days=(d.weekday()+2)%7)
    if wk(D[n+1])!=wk(D[n]): return 'W'
    return 'none'
K_=[kind(n) for n in range(N-1)]
P=print
P('transition kinds:',dict(co.Counter(K_)))
# ---- TEST 1: reset to a FIXED initial state. If time resets (x,C) to one state q0 and the next state is a deterministic function of (q0, first input),
# then reset points with the same first input (phi_{n+1}, h_n) and the same space must produce the same record n+1.
P('\nTEST 1 — reset to one fixed initial state, deterministic in the first input (φ_{n+1}, h_n), same space (N_A,K):')
for kd in ('B','G','Y','W'):
    grp=co.defaultdict(set)
    for n in range(N-1):
        if K_[n]==kd: grp[(NA[n+1],K[n+1],PH[n+1],T[n+1]-T[n])].add((X[n+1],C[n+1]))
    pairs=sum(1 for v in grp.values() if len(v)>1)
    P(f"  {kd}: reset points={sum(1 for k in K_ if k==kd)} groups with same input={sum(1 for v in grp.values())} groups with DIFFERENT outputs={pairs} -> {'REFUTED' if pairs else 'not refuted (no group with 2 points)' }")
# ---- TEST 2: are first records after a reset identical or share anything beyond other records?
P('\nTEST 2 — first records after resets: identical states / identical C / identical j among them')
for kd in ('B','G','Y'):
    firsts=[n+1 for n in range(N-1) if K_[n]==kd]
    P(f"  {kd}: n={len(firsts)} distinct x={len({X[m] for m in firsts})} distinct C={len({C[m] for m in firsts})} C values={sorted(C[m] for m in firsts)}")
# ---- TEST 3: carry-over across reset transitions vs ordinary transitions (exact counts) + combinatorial reference 36/N_A
P('\nTEST 3 — carry-over |x_n ∩ x_{n+1}|, C kept, j kept: by transition kind (counts)')
for kd in ('none','W','Y','G','B'):
    ns=[n for n in range(N-1) if K_[n]==kd]
    if not ns: continue
    ov=co.Counter(len(set(X[n])&set(X[n+1])) for n in ns)
    tot=sum(len(set(X[n])&set(X[n+1])) for n in ns)
    ref=sum(36/NA[n+1] for n in ns)   # exact average overlap of x_n with ALL 6-subsets of [1..N_A] = 36/N_A, summed
    P(f"  {kd}: transitions={len(ns)} overlap counts={dict(sorted(ov.items()))} total shared values={tot} | space reference (Σ 36/N_A)={ref:.1f} | C kept={sum(C[n]==C[n+1] for n in ns if S[n]==S[n+1])} j kept={sum(J[n]==J[n+1] for n in ns if S[n]==S[n+1])}")
P('DONE')
