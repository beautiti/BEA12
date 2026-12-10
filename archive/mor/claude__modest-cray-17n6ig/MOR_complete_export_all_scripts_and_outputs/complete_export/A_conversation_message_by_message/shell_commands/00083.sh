# Inspect Abc against date residues
# timestamp: 2026-11-13T22:10:56.539Z
python3 -c "
import json,datetime,collections
s=json.load(open('results/s11.json'));D=[datetime.date.fromisoformat(d) for d in s['date']];A=s['Abc']
c=collections.Counter(A);print('Abc counts',c)
for m in (2,7,10,14):
  t=collections.defaultdict(collections.Counter)
  for d,a in zip(D,A): t[(d-D[0]).days%m][a]+=1
  print(m,{k:dict(v) for k,v in sorted(t.items())})
print(collections.Counter(d.weekday() for d in D))
g=collections.Counter((D[i+1]-D[i]).days for i in range(len(D)-1));print('date gaps',g)
"
