# tomi1 computation C5: colex rank is ambient-independent; check on all 4,558 rows
import csv,sys
from math import comb
rows=list(csv.DictReader(open(sys.argv[1])))
ok_formula=ok_bound=ok_z=0
for r in rows:
    x=sorted(int(r[c]) for c in 'QWERTy'); N=int(r['N_A']); K=int(r['K']); C=int(r['Abc'])
    rk=sum(comb(x[k]-1,k+1) for k in range(6))
    ok_formula+= rk==int(r['rank'])
    ok_bound+= (rk<comb(N,6)) == (x[-1]<=N)
    ok_z+= int(r['z=K*rank+d'])==K*rk+C-1
print("rows",len(rows),"rank formula ok",ok_formula,"rank<C(N_A,6) iff max<=N_A",ok_bound,"z=K*rank+C-1 ok",ok_z)
# exhaustive small check of the prefix property: colex ranks of C([N],k) are exactly 0..C(N,k)-1
from itertools import combinations
for N in range(6,16):
    rs=sorted(sum(comb(x[k]-1,k+1) for k in range(6)) for x in combinations(range(1,N+1),6))
    assert rs==list(range(comb(N,6))),N
print("prefix property verified exhaustively for N=6..15")
