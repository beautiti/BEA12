# Unified structure of S1-S11: law checks, C-vs-x relation, reset blocks, per-block linear complexity.
import csv,sys,datetime as dt,collections as co
sys.path.insert(0,sys.path[0]); from cp2_lc import bm
R=list(csv.DictReader(open(sys.argv[1])))
D=[dt.date.fromisoformat(r['date']) for r in R]
X=[tuple(int(r[k]) for k in ('Q','W','E','R','T','y')) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; S=[r['segment'] for r in R]
# Law 2: chain and range k <= x_k <= N_A-6+k
bad=[n for n in range(len(R)) if not (all(X[n][i]<X[n][i+1] for i in range(5)) and all(i+1<=X[n][i]<=NA[n]-6+i+1 for i in range(6)))]
print('Law2 (ascending chain, k<=x_k<=N_A-6+k) violations:',len(bad))
# Law 3: 1<=C<=K
print('Law3 (1<=C<=K) violations:',sum(1 for n in range(len(R)) if not 1<=C[n]<=K[n]))
# C in x by regime type
by=co.OrderedDict()
for n in range(len(R)): by.setdefault(S[n],[0,0,NA[n],K[n]]); by[S[n]][0]+=1; by[S[n]][1]+= C[n] in X[n]
for s,(t,inn,na,k) in by.items(): print(f"{s}: N_A={na} K={k} type={'I (K=N_A)' if k==na else 'II (K<N_A)'} rows={t} C_in_x={inn}")
# reset blocks: segment boundary OR day gap h>=7 in semiweekly regimes (S8-S11) OR h>=14 in weekly regimes
blocks=[[0]]
for n in range(1,len(R)):
    h=(D[n]-D[n-1]).days; weekly = S[n] in ('S1','S2','S3','S4','S5','S6','S7')
    if S[n]!=S[n-1] or (not weekly and h>=7) or (weekly and h>=14): blocks.append([n])
    else: blocks[-1].append(n)
print('reset blocks:',len(blocks))
mx=0
for b in blocks:
    if len(b)<8: print(f"  block {S[b[0]]} {D[b[0]]}..{D[b[-1]]} len={len(b)} (too short for recurrence test)"); continue
    Ls=[]
    for p in (2,7,37):
        for seq in ([C[n] for n in b],[X[n][0] for n in b],[X[n][5] for n in b]):
            Ls.append(bm([v%p for v in seq],p))
    print(f"  block {S[b[0]]} {D[b[0]]}..{D[b[-1]]} len={len(b)} LC(C,x1,x6 over GF2,GF7,GF37) min={min(Ls)} max={max(Ls)} len/2={len(b)/2}")
print('DONE')
