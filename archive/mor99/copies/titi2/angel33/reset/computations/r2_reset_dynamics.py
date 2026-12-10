# Reset tests, second version (following the user's specification). Whole system S1-S11.
# Transition kinds (n -> n+1): B regime boundary, G long interval, Y 1-January (yearly id era), W new Hebrew week (version B), none.
# m = Phi(x,C): y = sort(x ∪ {C}) (multiset, 7 entries), m = (y1-1, y2-y1, ..., y7-y6, N_A-y7), 8 coords, sum N_A-1.
# To compare regimes, m is normalised: u = m/(N_A-1) (so sum(u)=1). Step: Δu_n = u_{n+1} - u_n.
import csv,sys,datetime as dt,collections as co,math
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
D=[dt.date.fromisoformat(r['date']) for r in R]; T=[d.toordinal() for d in D]
X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; S=[r['segment'] for r in R]
J=[sum(v<C[n] for v in X[n]) for n in range(N)]
WEEKLY={'S1','S2','S3','S4','S5','S6','S7'}
def kind(n):
    h=T[n+1]-T[n]
    if S[n]!=S[n+1]: return 'B'
    if (S[n] in WEEKLY and h>=14) or (S[n] not in WEEKLY and h>=7): return 'G'
    if D[n+1].year!=D[n].year and D[n+1]<dt.date(1999,8,31): return 'Y'
    wk=lambda d:d-dt.timedelta(days=(d.weekday()+2)%7)
    return 'W' if wk(D[n+1])!=wk(D[n]) else 'none'
KD=[kind(n) for n in range(N-1)]
def m(n):
    y=sorted(list(X[n])+[C[n]]); v=[y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[NA[n]-y[6]]
    s=NA[n]-1; return [a/s for a in v]
U=[m(n) for n in range(N)]
dU=[[a-b for a,b in zip(U[n+1],U[n])] for n in range(N-1)]
def cos(a,b):
    na=math.sqrt(sum(x*x for x in a)); nb=math.sqrt(sum(x*x for x in b))
    return None if na==0 or nb==0 else sum(x*y for x,y in zip(a,b))/(na*nb)
norm=lambda a:math.sqrt(sum(x*x for x in a))
P=print
P('kinds:',dict(co.Counter(KD)))
P('\nA. Carry-over vs space reference 36/N_A (from r1, repeated with C∈x and j):')
for kd in ('none','W','Y','G','B'):
    ns=[n for n in range(N-1) if KD[n]==kd]
    ov=sum(len(set(X[n])&set(X[n+1])) for n in ns); ref=sum(36/NA[n+1] for n in ns)
    P(f"  {kd:4s} n={len(ns):5d} shared values={ov:5d} reference={ref:8.1f} difference={ov-ref:+7.1f} | per transition: data {ov/len(ns):.3f} reference {ref/len(ns):.3f}")
P('\nB. Dynamic continuity: cos(Δu_{n-1}, Δu_n). Pairs are classified by the kind of the MIDDLE record boundary:')
P('   "none→none": both steps ordinary; "after K": step n-1→n is a reset of kind K (the dynamic chain is cut there).')
P('   Structural reference: if consecutive states were unrelated, Δu_{n-1}=u_n-u_{n-1} and Δu_n=u_{n+1}-u_n share u_n with opposite sign -> mean cos = -0.5 exactly in expectation over independent states.')
grp=co.defaultdict(list); nrm=co.defaultdict(list)
for n in range(1,N-1):
    c=cos(dU[n-1],dU[n])
    if c is None: continue
    key='none→none' if (KD[n-1]=='none' and KD[n]=='none') else ('after '+KD[n-1] if KD[n-1]!='none' else 'before '+KD[n])
    grp[key].append(c)
for n in range(N-1): nrm[KD[n]].append(norm(dU[n]))
for k in sorted(grp):
    v=grp[k]; neg=sum(1 for c in v if c<0)
    P(f"  {k:12s} pairs={len(v):5d} mean cos={sum(v)/len(v):+.4f} | cos<0: {neg}  cos>=0: {len(v)-neg}")
P('\nC. Step size |Δu_n| by kind of step (mean, min, max):')
for k in ('none','W','Y','G','B'):
    v=nrm[k]; P(f"  {k:4s} n={len(v):5d} mean={sum(v)/len(v):.4f} min={min(v):.4f} max={max(v):.4f}")
P('\nD. C-rules immediately after a reset (first record after B and G) vs all records of the same regime:')
def rules(n):
    t1=K[n]==NA[n]
    return ('I' if t1 else 'II', C[n] in X[n], J[n], C[n]<=X[n][3], C[n]<=X[n][4])
for kd in ('B','G'):
    for n in [n for n in range(N-1) if KD[n]==kd]:
        f=n+1; s=S[f]; same=[q for q in range(N) if S[q]==s]
        ok_all=all(C[q] not in X[q] for q in same) if K[f]==NA[f] else None
        P(f"  {kd} {D[n]}→{D[f]} {S[n]}→{s}: first record type={rules(f)[0]} C∈x={rules(f)[1]} j={rules(f)[2]} C<=x4={rules(f)[3]} C<=x5={rules(f)[4]} | regime rule holds on all its records: "
          +("C∉x on all" if ok_all else ('C<=x4 on all' if all(C[q]<=X[q][3] for q in same) else ('C<=x5 on all' if all(C[q]<=X[q][4] for q in same) else 'no chain bound'))))
P('\nE. j and C∈x continuity: j_{n+1}=j_n and (C∈x at n and n+1), by kind, type II regimes only:')
for kd in ('none','W','Y','G','B'):
    ns=[n for n in range(N-1) if KD[n]==kd and K[n]<NA[n] and K[n+1]<NA[n+1]]
    if ns: P(f"  {kd:4s} n={len(ns):5d} j kept={sum(J[n]==J[n+1] for n in ns)} edge kept={sum((C[n] in X[n]) and (C[n+1] in X[n+1]) for n in ns)} edge at n={sum(C[n] in X[n] for n in ns)}")
P('DONE')
