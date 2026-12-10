# id clock over the WHOLE system S1-S11: yearly id (100*YY + ordinal) vs global counter.
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1])))
D=[dt.date.fromisoformat(r['date']) for r in R]; I=[int(r['id']) for r in R]
for k in range(1,len(R)):
    if I[k]-I[k-1]!=1: print('id jump',R[k-1]['segment'],D[k-1],I[k-1],'->',R[k]['segment'],D[k],I[k],'step',I[k]-I[k-1])
sw=[k for k in range(len(R)) if D[k]>=dt.date(1999,8,31)][0]
print('switch row',sw,D[sw],I[sw])
print('rows before switch violating id//100 == year%100:',sum(1 for k in range(sw) if I[k]//100!=D[k].year%100))
by=co.defaultdict(list)
for k in range(sw): by[D[k].year].append(I[k]%100)
for y,nn in sorted(by.items()):
    miss=sorted(set(range(1,nn[-1]+1))-set(nn)); print(y,'ordinals',nn[0],'..',nn[-1],'n',len(nn),'missing',miss)
print('global part offsets (id-row):',co.Counter(I[k]-k for k in range(sw,len(R))))
print('DONE')
