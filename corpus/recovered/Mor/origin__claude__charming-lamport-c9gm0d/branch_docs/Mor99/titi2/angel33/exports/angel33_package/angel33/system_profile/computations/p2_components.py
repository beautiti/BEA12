# Part 2: C, x, id over the whole system S1-S11: definitions checked, data facts, and practical tests of effects on next values.
import csv,sys,datetime as dt,collections as co,itertools as it
from math import gcd,comb
from fractions import Fraction
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
D=[dt.date.fromisoformat(r['date']) for r in R]; T=[d.toordinal() for d in D]
X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; I=[int(r['id']) for r in R]; S=[r['segment'] for r in R]
RANK=[sum(comb(X[n][k]-1,k+1) for k in range(6)) for n in range(N)]; Z=[K[n]*RANK[n]+C[n]-1 for n in range(N)]
G=[(x[0]-1,)+tuple(x[i]-x[i-1]-1 for i in range(1,6))+(NA[n]-x[5],) for n,x in enumerate(X)]
WEEKLY={'S1','S2','S3','S4','S5','S6','S7'}
seg=co.OrderedDict()
for n in range(N): seg.setdefault(S[n],[]).append(n)
# blocks = regime segments cut at long intervals
blk=[0]*N; b=0
for n in range(1,N):
    h=T[n]-T[n-1]
    if S[n]!=S[n-1] or (S[n] in WEEKLY and h>=14) or (S[n] not in WEEKLY and h>=7): b+=1
    blk[n]=b
TR=[n for n in range(N-1) if S[n]==S[n+1]]                 # transitions inside a regime
TRB=[n for n in TR if blk[n]==blk[n+1]]                     # transitions inside a block
P=print
P('## 2A. C — definitions checked on all rows')
P('z mod K == C-1:',sum(Z[n]%K[n]==C[n]-1 for n in range(N)),'of',N)
P('dC == dz (mod K) within regime:',sum(((C[n+1]-C[n])-(Z[n+1]-Z[n]))%K[n]==0 for n in TR),'of',len(TR))
P('\n## 2B. C — bound by chain elements: rows with C <= x_k, per regime (k=1..6); j = #{x<C} distribution; edge C in x')
for s,ns in seg.items():
    le=[sum(C[n]<=X[n][k] for n in ns) for k in range(6)]
    j=co.Counter(sum(v<C[n] for v in X[n]) for n in ns); edge=sum(C[n] in X[n] for n in ns)
    full=[k+1 for k in range(6) if le[k]==len(ns)]
    P(f"{s}| rows={len(ns)} C<=x_k counts {le} | always-bounding k: {full if full else 'none'} | j {dict(sorted(j.items()))} | edge C in x={edge}")
P('\n## 2C. x — unseen values per coordinate within law range, per regime (explicit when <=6)')
for s,ns in seg.items():
    out=[]
    for k in range(6):
        un=sorted(set(range(k+1,NA[ns[0]]-6+k+2))-{X[n][k] for n in ns}); out.append(f"x{k+1}:{un if len(un)<=6 else str(len(un))+' values'}")
    P(f"{s}| "+' ; '.join(out))
P('distinct 6-sets per regime:',{s:len({X[n] for n in ns}) for s,ns in seg.items()})
P('\n## 2D. id — order and counting')
P('id strictly increasing within each calendar-era block? yearly era rows:',sum(1 for n in range(N) if D[n]<dt.date(1999,8,31)),' counter era rows:',sum(1 for n in range(N) if D[n]>=dt.date(1999,8,31)))
inc=[(S[n],str(D[n]),str(D[n+1]),T[n+1]-T[n],I[n+1]-I[n]) for n in range(N-1) if (T[n+1]-T[n])>=14 or ((S[n] not in WEEKLY) and (T[n+1]-T[n])>=7)]
P('id step across every long interval (seg, from, to, h, id step):',inc)
# ---------------- practical tests ----------------
def perm_test(name,keyf,rows,use7=False):
    """Family T_key in Sym([1..N_A]) mapping x_n -> x_{n+1}. Necessary: same key => |a∩b| preserved. Counts violating pairs."""
    grp=co.defaultdict(list)
    for n in rows: grp[keyf(n)].append(n)
    st=(lambda n:frozenset(X[n])|{C[n]}) if use7 else (lambda n:frozenset(X[n]))
    pairs=viol=0; ex=None
    for k,ns in grp.items():
        for a,b in it.combinations(ns,2):
            pairs+=1
            if len(st(a)&st(b))!=len(st(a+1)&st(b+1)):
                viol+=1
                if ex is None: ex=(str(D[a]),str(D[b]))
    keys=len(grp); P(f"{name:58s} keys={keys:5d} testable_pairs={pairs:8d} violating={viol:8d} -> {'REFUTED' if viol else ('NOT REFUTED' if pairs else 'UNTESTABLE')} {('e.g. '+str(ex)) if ex else ''}")
P('\n## 2E. PRACTICAL TEST — permutation families x_{n+1} = T_key(x_n), T_key ∈ Sym([1..N_A]) (whole system, key includes N_A)')
slot=lambda n:(D[n].weekday(),D[n+1].weekday())
h=lambda n:T[n+1]-T[n]
for rows,lab in ((TR,'regime'),(TRB,'block (reset at long intervals)')):
    P(f'-- transitions inside {lab}: {len(rows)}')
    perm_test('single T per N_A',lambda n:(NA[n],) if lab=='regime' else (blk[n],),rows)
    perm_test('T_{C_n}  (C selects the map)',lambda n:(NA[n] if lab=='regime' else blk[n],C[n]),rows)
    perm_test('F^{h_n} (same h -> same map)',lambda n:(NA[n] if lab=='regime' else blk[n],h(n)),rows)
    perm_test('T_slot (weekday_n -> weekday_{n+1})',lambda n:(NA[n] if lab=='regime' else blk[n],slot(n)),rows)
    perm_test('T_{C_n, h_n}',lambda n:(NA[n] if lab=='regime' else blk[n],C[n],h(n)),rows)
    perm_test('T_{C_n, slot}',lambda n:(NA[n] if lab=='regime' else blk[n],C[n],slot(n)),rows)
    perm_test('T_{id_n mod 7}',lambda n:(NA[n] if lab=='regime' else blk[n],I[n]%7),rows)
    perm_test('type I: 7-set x∪{C}, single T',lambda n:(NA[n] if lab=='regime' else blk[n],),[n for n in rows if K[n]==NA[n]],use7=True)
    perm_test('type I: 7-set x∪{C}, F^{h_n}',lambda n:(NA[n] if lab=='regime' else blk[n],h(n)),[n for n in rows if K[n]==NA[n]],use7=True)
P('\n## 2F. PRACTICAL TEST — C driven by time: C_{n+1} ≡ a·C_n + c·h_n + e (mod K), per regime and per block; also C_{n+1} = f(C_n, h_n, slot)')
def c_affine(rows):
    k=K[rows[0]]; sols=[]
    for a in range(k):
        for c in range(k):
            e={(C[n+1]-a*C[n]-c*h(n))%k for n in rows}
            if len(e)==1: sols.append((a,c,e.pop()))
    return sols
for s,ns in seg.items():
    rows=[n for n in TR if S[n]==s]
    if not rows: continue
    bl=co.defaultdict(list)
    for n in TRB:
        if S[n]==s: bl[blk[n]].append(n)
    bsol=[len(c_affine(v)) for v in bl.values() if len(v)>=3]
    m=co.defaultdict(set)
    for n in rows: m[(C[n],h(n),slot(n))].add(C[n+1])
    clash=sum(len(v)>1 for v in m.values())
    P(f"{s}| affine solutions whole regime: {len(c_affine(rows))} | per block (blocks with >=3 transitions) solutions: {bsol} | f(C_n,h,slot) conflicting keys={clash} of {len(m)}")
P('\n## 2G. PRACTICAL TEST — values as direct affine function of time: y_n ≡ a·t_n + b (mod M). gcd of all 2x2 determinants; gcd=1 => no M>1 (per regime)')
def gdet(ys,ts):
    g=0; y0,t0=ys[0],ts[0]
    for i in range(1,len(ys)):
        for j in range(i+1,len(ys)):
            g=gcd(g,(ys[i]-y0)*(ts[j]-t0)-(ys[j]-y0)*(ts[i]-t0))
            if g==1: return 1
    return g
tgt={'z':Z,'rank':RANK,'C':C,'x1':[x[0] for x in X],'x6':[x[5] for x in X],'g0':[g[0] for g in G]}
for s,ns in seg.items():
    if len(ns)<3: P(f"{s}| too few rows"); continue
    out=[]
    for tn,tv in (('day',T),('id',I)):
        for yn,yv in tgt.items():
            out.append(f"{yn}~{tn}:gcd={gdet([yv[n] for n in ns],[tv[n] for n in ns])}")
    P(f"{s}| "+' '.join(out))
P('\n## 2H. PRACTICAL TEST — gap vector g (7 coords): (a) permutation of gaps g_{n+1}=π(g_n) needs equal multisets; (b) affine g_{n+1}=A·g_n+b over Q, exact, per block')
eq=sum(sorted(G[n])==sorted(G[n+1]) for n in TR); P('(a) transitions with equal gap multiset:',eq,'of',len(TR))
def rank_q(M):
    M=[[Fraction(v) for v in row] for row in M]; r=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
bl=co.defaultdict(list)
for n in TRB: bl[blk[n]].append(n)
res=co.Counter()
for bb,rows in bl.items():
    A=[list(G[n][:6])+[1] for n in rows]           # g6 is determined by the sum; 7 unknowns per output
    if len(rows)<=7: res['too short']+=1; continue
    rA=rank_q(A); ok=all(rank_q([A[i]+[G[rows[i]+1][c]] for i in range(len(rows))])==rA for c in range(6))
    res['solvable' if ok else 'no solution']+=1
P('(b) blocks:',dict(res))
P('DONE')
