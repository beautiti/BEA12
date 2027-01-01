# Raw checks of numeric owner-defined units in coverage_ledger.tsv (fix-dynamic-system-state-1749-lbkkhg/system_model)
import csv, datetime as dt
def factorint(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def isprime(n): return n>1 and factorint(n)=={n:1}
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
d=[dt.date.fromisoformat(r['date']) for r in R]
print('S001 phi=ordinal mod 7:', dt.date(2026,11,7).toordinal()%7, dt.date(2026,11,10).toordinal()%7)
h=[(d[t+1]-d[t]).days for t in range(len(d)-1)]
gaps=[t for t in range(len(h)) if h[t]>6]
print('C003 gap t (0-based, Δ_{t+1}>6):',gaps,' 1-based:',[t+1 for t in gaps])
TS={1,5}  # Tue=1, Sat=5 in Python weekday
nom=sum(1 for t in range(len(h)) if d[t].weekday() in TS and d[t+1].weekday() in TS and h[t] in (3,4))
print('C002 transitions Tue/Sat->Tue/Sat with h in{3,4}:',nom,' others:',len(h)-nom,' total',len(h))
nom2=sum(1 for t in range(len(h)) if d[t].weekday() in TS and d[t+1].weekday() in TS)
print('  variant both endpoints Tue/Sat (any h):',nom2,len(h)-nom2)
print('C005', factorint(10898616), isprime(454109), factorint(16273488), 16*3*49*11*17*37)
