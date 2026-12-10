"""T6 check: L1 non-expansion and the 'isometry when j is preserved' are identities of the sort map, not dynamics.
Tested on consecutive S11 pairs AND on all pairs of S11 records. Input: titi2 records.csv"""
import csv,sys,itertools,random
R=[r for r in csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'records.csv')) if r['seg']=='S11']
X=[list(map(int,r['x'].split())) for r in R]; C=[int(r['C']) for r in R]; J=[int(r['j']) for r in R]
Y=[sorted(x+[c]) for x,c in zip(X,C)]
def d(a,b): return sum(abs(Y[a][k]-Y[b][k]) for k in range(7)), sum(abs(X[a][k]-X[b][k]) for k in range(6))+abs(C[a]-C[b])
def stats(pairs):
    s=dict(pairs=0,j_same=0,iso=0,iso_and_jsame=0,expansions=0)
    for a,b in pairs:
        dy,dx=d(a,b); s['pairs']+=1; js=J[a]==J[b]; s['j_same']+=js; s['iso']+=dy==dx; s['iso_and_jsame']+=(dy==dx and js); s['expansions']+=dy>dx
    return s
print('consecutive',stats([(i,i+1) for i in range(len(R)-1)]))
random.seed(0); allp=list(itertools.combinations(range(len(R)),2))
print('all pairs (N(N-1)/2=%d)'%len(allp),stats(allp))
