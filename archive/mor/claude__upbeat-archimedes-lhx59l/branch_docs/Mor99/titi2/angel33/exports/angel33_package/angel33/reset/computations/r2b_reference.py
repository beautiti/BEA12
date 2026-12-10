# Empirical reference for cos(Δu_{n-1}, Δu_n): the same statistic on triples of records that are NOT consecutive
# (b = record n, a = record n-L, c = record n+L, same regime, L in {50,100,200}). If consecutive steps carry continuity,
# the consecutive value differs from these references.
import csv,sys,math,collections as co
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]; C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; S=[r['segment'] for r in R]
def u(n):
    y=sorted(list(X[n])+[C[n]]); v=[y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[NA[n]-y[6]]; return [a/(NA[n]-1) for a in v]
U=[u(n) for n in range(N)]
def cos(a,b):
    na=math.sqrt(sum(x*x for x in a)); nb=math.sqrt(sum(x*x for x in b)); return None if na==0 or nb==0 else sum(x*y for x,y in zip(a,b))/(na*nb)
def stat(L):
    v=[]
    for n in range(L,N-L):
        if S[n-L]==S[n]==S[n+L]:
            c=cos([p-q for p,q in zip(U[n],U[n-L])],[p-q for p,q in zip(U[n+L],U[n])])
            if c is not None: v.append(c)
    m=sum(v)/len(v); sd=math.sqrt(sum((c-m)**2 for c in v)/(len(v)-1)); return len(v),m,sd
for L in (1,50,100,200):
    n,m,sd=stat(L); print(f"L={L:3d} triples={n} mean cos={m:+.4f} sd={sd:.4f} standard error={sd/math.sqrt(n):.4f}")
print('DONE')
