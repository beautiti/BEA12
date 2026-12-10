# Inspect the weekly date structure
# timestamp: 2026-11-14T05:30:57.484Z
cd /home/user/Mor/investigation3 && python3 -c "
import json,datetime,collections as C
s=json.load(open('results/s11.json'));D=[datetime.date.fromisoformat(d) for d in s['date']];A=s['Abc'];n=len(D)
wd=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
print(C.Counter(wd[d.weekday()] for d in D))
y=C.defaultdict(C.Counter)
for d in D: y[d.year][wd[d.weekday()]]+=1
for k in sorted(y): print(k,dict(y[k]))
g=C.Counter((wd[D[i].weekday()],wd[D[i+1].weekday()],(D[i+1]-D[i]).days) for i in range(n-1));print(g.most_common(12))
# weeks: how many records per (iso year, week)
w=C.Counter(d.isocalendar()[:2] for d in D);print('records per week',C.Counter(w.values()))
t=C.defaultdict(C.Counter)
for d,a in zip(D,A): t[wd[d.weekday()]][a]+=1
print({k:dict(sorted(v.items())) for k,v in t.items()})
"
