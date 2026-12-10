# Functional-consistency tests over the WHOLE system S1-S11 (4,557 transitions).
# A feature tuple F determines output Y deterministically iff no two transitions share F with different Y.
import csv,datetime as dt,collections as co,itertools as it,sys
R=list(csv.DictReader(open(sys.argv[1])))
D=[dt.date.fromisoformat(r['date']) for r in R]
X=[tuple(int(r[k]) for k in ('Q','W','E','R','T','y')) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]
I=[int(r['id']) for r in R]; S=[r['segment'] for r in R]
def g(x,na): return (x[0]-1,)+tuple(x[i]-x[i-1]-1 for i in range(1,6))+(na-x[5],)
def test(name,F,Y):
    m=co.defaultdict(set)
    for n in range(len(R)-1):
        m[F(n)].add(Y(n+1))
    keys=len(m); clash=sum(1 for v in m.values() if len(v)>1); rep=sum(1 for n in range(len(R)-1))
    print(f"{name:60s} keys={keys:5d} conflicting_keys={clash:5d} -> {'DETERMINISTIC on data' if clash==0 else 'NOT a function'}")
nxt=lambda n:n
test('x_{n+1} = f(x_n)',lambda n:X[n],lambda n:X[n])
test('x_{n+1} = f(x_n, C_n)',lambda n:(X[n],C[n]),lambda n:X[n])
test('x_{n+1} = f(x_n, C_n, N_A, K)',lambda n:(X[n],C[n],NA[n],K[n]),lambda n:X[n])
test('C_{n+1} = f(C_n)',lambda n:C[n],lambda n:C[n])
test('C_{n+1} = f(C_n, K, weekday_{n+1}, h)',lambda n:(C[n],K[n],D[n+1].weekday(),(D[n+1]-D[n]).days),lambda n:C[n])
test('C_{n+1} = f(x_n, C_n)',lambda n:(X[n],C[n]),lambda n:C[n])
test('C_{n+1} = f(id_n mod 7, C_n, K)',lambda n:(I[n]%7,C[n],K[n]),lambda n:C[n])
test('x1_{n+1} = f(x_n)',lambda n:X[n],lambda n:X[n][0])
test('x1_{n+1} = f(x1_n, x6_n, C_n, NA)',lambda n:(X[n][0],X[n][5],C[n],NA[n]),lambda n:X[n][0])
test('gaps_{n+1} = f(gaps_n)',lambda n:g(X[n],NA[n]),lambda n:g(X[n],NA[n]))
# repeated states anywhere in the whole system
cnt=co.Counter(X); rep=[(x,c) for x,c in cnt.items() if c>1]
print('distinct x over S1-S11:',len(cnt),' x occurring more than once:',len(rep))
for x,c in rep:
    occ=[(S[n],R[n]['date'],X[n+1] if n+1<len(R) else None) for n in range(len(R)) if X[n]==x]
    print(' ',x,c,occ)
print('DONE')
