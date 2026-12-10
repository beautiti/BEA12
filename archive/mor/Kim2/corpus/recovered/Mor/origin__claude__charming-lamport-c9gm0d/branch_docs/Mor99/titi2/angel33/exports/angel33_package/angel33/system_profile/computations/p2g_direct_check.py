# Direct check of y ≡ a·t + b (mod M) for the regimes where the determinant gcd was > 1 (the gcd test is necessary, not sufficient).
import csv,sys,datetime as dt,collections as co
from math import comb
R=list(csv.DictReader(open(sys.argv[1])))
def primes(n):
    p,out=2,set()
    while p*p<=n:
        while n%p==0: out.add(p); n//=p
        p+=1
    if n>1: out.add(n)
    return sorted(out)
for s,gs in (('S1',{'day':7}),('S3',{'day':7}),('S2',None)):
    rows=[r for r in R if r['segment']==s]
    T=[dt.date.fromisoformat(r['date']).toordinal() for r in rows]; I=[int(r['id']) for r in rows]
    X=[sorted(int(r[k]) for k in ('Q','W','E','R','T','y')) for r in rows]; C=[int(r['Abc']) for r in rows]; Kk=int(rows[0]['K'])
    RK=[sum(comb(x[k]-1,k+1) for k in range(6)) for x in X]; Z=[Kk*RK[i]+C[i]-1 for i in range(len(rows))]
    tg={'z':Z,'rank':RK,'C':C,'x1':[x[0] for x in X],'x6':[x[5] for x in X]}
    if s=='S2': print(f"S2| only {len(rows)} rows: any 3 points can be fitted for many M -> not decidable from S2 alone"); continue
    for tn,tv in (('day',T),):
        for yn,yv in tg.items():
            M=7; ok=[(a,b) for a in range(M) for b in range(M) if all((yv[i]-a*tv[i]-b)%M==0 for i in range(len(rows)))]
            print(f"{s}| {yn} ≡ a·{tn}+b (mod 7): solutions={ok}  (all t ≡ {tv[0]%7} mod 7, so this needs {yn} constant mod 7; distinct {yn} mod 7 values: {len({v%7 for v in yv})})")
print('DONE')
