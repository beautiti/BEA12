"""03_CO catalog (CO-M1/M3/C1): reproduce P_128 = conv(S) from my own construction, then the S11 and S claims that depend on it.
Mine: S = A ∪ B_1..B_6 (the internal description of S already checked both ways in check_pg02.py):
  A   = {m0≥0, m1..m6≥1, m7≥0, Σm=36, m0≤6}
  B_t = {m_t=0, other m1..m6≥1, m0,m7≥0, Σm=36, m0+..+m_{t-1}≤6}
Vertices of each piece by basis enumeration (exact Fractions), facets by qhull on the union, then exact primitive integer normals."""
import itertools as it, numpy as np, csv, collections as co
from fractions import Fraction as F
from math import gcd
from functools import reduce
from scipy.spatial import ConvexHull
def pieces():
    # variables m0..m6 (m7 = 36 - sum); constraints a·m <= b
    def base(zero=None):
        A=[];B=[]
        A.append([-1,0,0,0,0,0,0]);B.append(0)                      # m0>=0
        for i in range(1,7):
            r=[0]*7; r[i]=-1
            if i==zero: A.append(r);B.append(0); r2=[0]*7; r2[i]=1; A.append(r2);B.append(0)
            else: A.append(r);B.append(-1)
        A.append([1]*7);B.append(36)                                # m7>=0
        return A,B
    A,B=base(); A.append([1,0,0,0,0,0,0]);B.append(6); yield 'A',A,B
    for t in range(1,7):
        A,B=base(t); A.append([1]*t+[0]*(7-t));B.append(6); yield f'B{t}',A,B
def solve(M,v):
    n=len(M); M=[[F(x) for x in r]+[F(y)] for r,y in zip(M,v)]
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return None
        M[c],M[p]=M[p],M[c]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]/M[c][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return [M[i][n]/M[i][i] for i in range(n)]
V=set()
for name,A,B in pieces():
    vs=set()
    for idx in it.combinations(range(len(A)),7):
        x=solve([A[i] for i in idx],[B[i] for i in idx])
        if x is None: continue
        if all(sum(a*xi for a,xi in zip(A[k],x))<=B[k] for k in range(len(A))): vs.add(tuple(x))
    assert all(all(c.denominator==1 for c in p) for p in vs)
    print(name,'vertices',len(vs)); V|=vs
V=sorted(tuple(int(c) for c in p) for p in V); P=np.array(V,float)
h=ConvexHull(P)
facets=set()
for eq in h.equations:
    a=eq[:-1]; s=np.abs(a)[np.abs(a)>1e-9].min(); a=a/s
    # exact: integer normal via the vertices tight on it
    tight=[V[i] for i in range(len(V)) if abs(np.dot(eq[:-1],P[i])+eq[-1])<1e-7]
    # null space of [tight | -1] with integer arithmetic
    M=np.array([list(t)+[1] for t in tight],float)
    _,_,vt=np.linalg.svd(M); n=vt[-1]; n=n/np.abs(n[np.abs(n)>1e-9]).min()
    k=1
    while not np.allclose(n*k,np.round(n*k),atol=1e-6): k+=1
    n=np.round(n*k).astype(int); g=reduce(gcd,map(abs,n)); n=n//g
    a,b=n[:7],-n[7]
    if all(np.dot(a,v)<=b for v in V)==False: a,b=-a,-b
    assert all(np.dot(a,v)<=b for v in V)
    facets.add((tuple(int(x) for x in a),int(b)))
facets=sorted(facets)
real=[f for f in facets if sum(1 for v in V if np.dot(f[0],v)==f[1])>=7]
print('candidate vertices (union of piece vertices):',len(V))
verts=[v for v in V if np.linalg.matrix_rank(np.array([f[0] for f in real if np.dot(f[0],v)==f[1]],float))==7] if real else []
print('facets of conv(S):',len(real),'| vertices of conv(S):',len(verts))
FA=np.array([f[0] for f in real]); FB=np.array([f[1] for f in real])
# edges: pairs of vertices whose common tight facets have rank 6
VT={v:frozenset(i for i in range(len(real)) if np.dot(real[i][0],v)==real[i][1]) for v in verts}
E=0
for u,w in it.combinations(verts,2):
    c=VT[u]&VT[w]
    if len(c)>=6 and np.linalg.matrix_rank(FA[list(c)].astype(float))==6:
        # no third vertex in the same face
        if not any(VT[z]>=c for z in verts if z not in (u,w)): E+=1
print('edges:',E)
open('/tmp/claude-0/s/773924516103/scratchpad/p128/facets.tsv','w').write('\n'.join(' '.join(map(str,a))+'\t'+str(b) for a,b in real))
# S11 states
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
R.sort(key=lambda r:(r['date'],int(r['id'])))
def mvec(r):
    x=sorted(int(r[c]) for c in 'Q W E R T y'.split()); y=sorted(x+[int(r['Abc'])])
    return [y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]
Fc=co.Counter(); Dc=co.Counter(); used=set(); cells=set()
for r in R:
    m=np.array(mvec(r)); t=[i for i in range(len(real)) if FA[i]@m==FB[i]]
    Fc[len(t)]+=1; used|=set(t); cells.add(tuple(t))
    Dc[7-(np.linalg.matrix_rank(FA[t].astype(float)) if t else 0)]+=1
print('S11 |F(m_n)|',dict(sorted(Fc.items())))
print('S11 min face dim',dict(sorted(Dc.items())),'| distinct tight-sets',len(cells),'| facets tight at >=1 obs',len(used))
# zero slacks of the 6-set g' (7 components, sum 31)
z1=z2=0
for r in R:
    x=sorted(int(r[c]) for c in 'Q W E R T y'.split()); g=[x[0]-1]+[x[i]-x[i-1]-1 for i in range(1,6)]+[37-x[5]]
    z=sum(1 for v in g if v==0); z1+=z>0; z2+=z
print("S11 rows with >=1 zero in g':",z1,'/',len(R),'| zero cells',z2,'/',7*len(R))
# det of first 7 chronological S11 rows x [Q..y,Abc] as written in raw columns and sorted
def det(rows,srt):
    M=[]
    for r in rows:
        x=[int(r[c]) for c in 'Q W E R T y'.split()]
        M.append((sorted(x) if srt else x)+[int(r['Abc'])])
    return round(np.linalg.det(np.array(M,float)))
print('det first7 S11 (raw column order / sorted):',det(R[:7],0),det(R[:7],1))
from math import comb
print('lattice pts 36Δ7 = C(43,7) =',comb(43,7),'| interior C(35,7) =',comb(35,7),'| 36^7 =',36**7)
