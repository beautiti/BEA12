# Verification of candidate DYNAMIC laws (relations between record n and record n+1) over the whole system S1-S11.
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
D=[dt.date.fromisoformat(r['date']) for r in R]; T=[d.toordinal() for d in D]; PH=[d.weekday() for d in D]
I=[int(r['id']) for r in R]; S=[r['segment'] for r in R]
X=[set(int(r[k]) for k in ('Q','W','E','R','T','y')) for r in R]
SW=dt.date(1999,8,31)
P=print
# D1 time recurrence
P('D1 t_{n+1}=t_n+h_n and phi_{n+1} = (phi_n + h_n) mod 7 :',sum((PH[n]+T[n+1]-T[n])%7==PH[n+1] for n in range(N-1)),'of',N-1)
# D2 dates strictly increasing
P('D2 h_n >= 1 (strict time order):',sum(T[n+1]>T[n] for n in range(N-1)),'of',N-1,'| min h',min(T[n+1]-T[n] for n in range(N-1)),'max h',max(T[n+1]-T[n] for n in range(N-1)))
# D3 id recurrence, yearly era
ok=bad=0; ex=[]
for n in range(N-1):
    if D[n+1]>=SW: continue
    exp = I[n]+1 if D[n+1].year==D[n].year else 100*(D[n+1].year%100)+1
    if I[n+1]==exp: ok+=1
    else: bad+=1; ex.append((str(D[n]),I[n],str(D[n+1]),I[n+1],exp))
P('D3 yearly era: id_{n+1} = id_n+1 (same year) or 100*(YY_{n+1})+1 (new year):',ok,'hold,',bad,'exceptions',ex)
# D4 id recurrence, counter era (including the switch step)
c=[n for n in range(N-1) if D[n]>=SW]
P('D4 counter era: id_{n+1} = id_n + 1:',sum(I[n+1]==I[n]+1 for n in c),'of',len(c))
sw=[n for n in range(N-1) if D[n]<SW<=D[n+1]][0]; P('D4b switch step:',str(D[sw]),I[sw],'->',str(D[sw+1]),I[sw+1])
# D5 overlap of consecutive 6-sets within regime
ov=co.Counter(len(X[n]&X[n+1]) for n in range(N-1) if S[n]==S[n+1]); P('D5 |x_n ∩ x_{n+1}| counts (within regime):',dict(sorted(ov.items())))
# D6 nominal h by phi within regime
tw={'S1','S2','S3','S4','S5','S6','S7'}
hs=co.defaultdict(co.Counter)
for n in range(N-1):
    if S[n]==S[n+1]: hs[('weekly' if S[n] in tw else 'two-slot',PH[n],PH[n+1])][T[n+1]-T[n]]+=1
P('D6 h_n by (regime kind, phi_n, phi_{n+1}) -> h counts:')
for k in sorted(hs): P('   ',k,dict(sorted(hs[k].items())))
P('DONE')
