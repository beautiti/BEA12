# Tomi2 C3b: the 9-record block of S6 (1990-11-13..1991-01-08): exact check of LCG mod 2 and QCG mod 4
import sys; sys.path.insert(0,sys.argv[2]); from c6_lib import load,qcg_solvable_mod
rows=[r for r in load(sys.argv[1]) if r['seg']=='S6' and '1990-11-13'<=r['date']<='1991-01-08']
z=[r['z'] for r in rows]; print("records",len(z),"z mod 2:",[v%2 for v in z],"z mod 4:",[v%4 for v in z])
for M in (2,):
    sols=[(a,c) for a in range(M) for c in range(M) if all((a*u+c)%M==v%M for u,v in zip(z,z[1:]))]
    print("LCG mod",M,"solutions (a,c):",sols)
print("QCG mod 4 solution:",qcg_solvable_mod(z,4))
