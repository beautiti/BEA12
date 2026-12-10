# Tomi2 C6: Tomi1's x-alone tests on S4 repeated with the single unsorted raw row (1983-04-19: ...,34,33) sorted.
import sys; sys.path.insert(0,sys.argv[2]); from c6_lib import load,affine_consistent,perm_exists,coordperm_exists
rows=[r for r in load(sys.argv[1]) if r['seg']=='S4']
raw=[r for r in rows if list(r['x'])!=sorted(r['x'])]; print("unsorted raw rows in S4:",[(r['date'],r['x']) for r in raw])
for r in rows:
    r['x']=tuple(sorted(r['x'])); N=r['N']; x=r['x']
    r['g']=tuple([x[0]-1]+[x[i]-x[i-1] for i in range(1,6)]+[N-x[5]])
X=[r['x'] for r in rows]; G=[r['g'] for r in rows]; N=rows[0]['N']
print("min gap after sorting:",min(min(g) for g in G))
print("permutation of [40] with s(x_n)=x_{n+1}:",perm_exists(list(zip(X,X[1:])),list(range(1,N+1))))
print("affine x over Q consistent coords /6:",affine_consistent(X[:-1],X[1:])[0],"GF(37):",affine_consistent(X[:-1],X[1:],37)[0])
print("affine g over Q consistent coords /7:",affine_consistent(G[:-1],G[1:])[0])
print("coordinate permutation of g:",coordperm_exists(list(zip(G,G[1:])),7))
