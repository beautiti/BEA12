# Time as the information carrier: is any state component a function of a time clock (alone, or with the previous state)?
# Whole system S1-S11. A clock key determines Y iff no two rows share the key with different Y.
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1])))
D=[dt.date.fromisoformat(r['date']) for r in R]; T=[d.toordinal() for d in D]
X=[tuple(int(r[k]) for k in ('Q','W','E','R','T','y')) for r in R]
C=[int(r['Abc']) for r in R]; I=[int(r['id']) for r in R]; NA=[int(r['N_A']) for r in R]
Y={'C':C,'x1':[x[0] for x in X],'x6':[x[5] for x in X],'x':X}
def clash(keyf,yv,rows):
    m=co.defaultdict(set)
    for n in rows: m[keyf(n)].add(yv[n])
    return sum(1 for v in m.values() if len(v)>1),len(m)
rows=range(len(R))
best=co.defaultdict(list)
for name,yv in Y.items():
    for clk,f in (('day',lambda n,m:T[n]%m),('id',lambda n,m:I[n]%m)):
        ok=[m for m in range(2,2001) if clash(lambda n:(f(n,m),NA[n]),yv,rows)[0]==0]
        print(f"{name:3s} = F(N_A, {clk} mod m) with zero conflicts for m in 2..2000: {ok if ok else 'none'}")
# time + previous state, with the time step h: does (C_n, h_n, weekday) fix C_{n+1}?  (x_n,C_n,t) keys are all unique -> no test possible
uniq=len({(X[n],C[n],T[n+1]-T[n]) for n in range(len(R)-1)})
print('distinct (x_n, C_n, h_n) keys:',uniq,'of',len(R)-1,'transitions')
print('DONE')
