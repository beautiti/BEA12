import csv,sys,numpy as np
from scipy.spatial import ConvexHull, Delaunay
rows=[r for r in csv.DictReader(open(sys.argv[1])) if r['segment']=='S11']
NA=int(rows[0]['N_A']); print('S11 rows',len(rows),'N_A',NA)
X=np.array([[int(r[k]) for k in ['Q','W','E','R','T','y']] for r in rows]); X.sort(1)
G=np.diff(np.hstack([np.zeros((len(X),1)),X,np.full((len(X),1),NA+1)]),axis=1)-1
print('sum g',set(G.sum(1)))
D=np.diff(G,axis=0)
def mcos(D):
    a,b=D[:-1],D[1:]; return np.mean((a*b).sum(1)/np.linalg.norm(a,axis=1)/np.linalg.norm(b,axis=1))
print('observed mean cos consecutive steps',round(mcos(D),4))
rng=np.random.default_rng(0)
sh=[mcos(np.diff(G[rng.permutation(len(G))],axis=0)) for _ in range(200)]
print('null (random order of same 1749 states) mean %.4f sd %.4f min %.4f max %.4f'%(np.mean(sh),np.std(sh),min(sh),max(sh)))
L1=np.abs(D).sum(1); print('min L1 step',L1.min(),'count L1<=4',(L1<=4).sum())
Ls=[np.abs(np.diff(G[rng.permutation(len(G))],axis=0)).sum(1).min() for _ in range(200)]
print('null min L1 over 200 shuffles: min',min(Ls),'median',np.median(Ls))
# hull of steps in 6D (sum=0 subspace)
B=np.linalg.qr(np.vstack([np.eye(7)[:6]-1/7]).T)[0][:, :6]
P=D@B; h=ConvexHull(P); print('step hull vertices',len(h.vertices),'of',len(P))
dl=Delaunay(P); print('origin inside hull:',dl.find_simplex(np.zeros(6))>=0)
eq=h.equations; dist=-(P@eq[:,:-1].T+eq[:,-1]).max(1) if False else (P@eq[:,:-1].T+eq[:,-1]).max(1)
print('points strictly interior (max facet eq < -1e-9):',(dist<-1e-9).sum())
rng=np.random.default_rng(1); N=2000
m=[np.abs(np.diff(G[rng.permutation(len(G))],axis=0)).sum(1).min() for _ in range(N)]
print('P(min L1>=6 | random order) =',np.mean(np.array(m)>=6),'N',N)
