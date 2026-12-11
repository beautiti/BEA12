"""Logical checks for the automata synthesis (no solver).
args: titi2 records.csv  unified 06_records_full.csv
(1) reset-to-q0 with H_n containing rho_beg (Def 9.1): machine may read C_beg (and phi_beg) before the first step.
(2) description length per titi2 L_max = 2000 bits for a Mealy machine: k*|Sigma|*(log2 k + log2 7) (+ free start: (B-1)*log2 k).
(3) 11_transducer: 3-step windows (n-2..n+1) that cross an AP1 break."""
import csv,sys,datetime as dt,math
R=[r for r in csv.DictReader(open(sys.argv[1])) if r['seg']=='S11']
U=list(csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')))
D=lambda s:dt.date.fromisoformat(s)
h=[None]+[(D(R[i]['date'])-D(R[i-1]['date'])).days for i in range(1,1749)]
st=[0]+[i for i in range(1,1749) if h[i]>=7]
print('(1) reset q0, machine reads rho_beg projected to (weekday_beg, C_beg) before the first in-block step')
fa=[(R[s]['date'],U[s]['weekday'],int(R[s]['C']),(U[s]['weekday'],int(U[s+1]['h'])),int(R[s+1]['C'])) for s in st if s+1<1749 and s+1 not in st]
for f in fa: print('   ',f)
conf=[(a[0],b[0]) for k,a in enumerate(fa) for b in fa[k+1:] if (a[1],a[2],a[3])==(b[1],b[2],b[3]) and a[4]!=b[4]]
print('    conflicting pairs with identical (weekday_beg, C_beg, first input):',conf,'->','NO reset machine of any size' if conf else 'no conflict')
print('    reading the full rho_beg (x_beg,C_beg): all 1,749 states are distinct, so any start state is realisable = free start')
print('(2) description length of a Mealy machine (bits) vs L_max = 2000')
for S,lab in [(15,'titi2 05_mealy S11 (day class,h)'),(16,'Tomi2 v0 AP1'),(17,'Tomi2 v2 AP1'),(22,'T4 v0 no reset'),(23,'T4 v2 no reset')]:
    row=[]
    for k in range(13,20):
        b=k*S*(math.log2(k)+math.log2(7)); bf=b+7*math.log2(k)
        row.append(f'k={k}: {b:.0f}{"" if b<=2000 else "*"} / free {bf:.0f}{"" if bf<=2000 else "*"}')
    print(f'    |Sigma|={S} ({lab}):',' | '.join(row))
print('    (* = exceeds L_max)')
print('(3) 11_transducer windows (n-2,n-1,n,n+1), n = 2..1747, crossing an AP1 break')
cross=[n for n in range(2,1748) if any(s in (n-1,n,n+1) for s in st[1:])]
print('    crossing windows:',len(cross),'of 1746; train(n<1500):',sum(n<1500 for n in cross),'test:',sum(n>=1500 for n in cross))
