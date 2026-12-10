# Raw checks for AGENT2_CONTRADICTIONS_AND_INDECISION items C-013, C-015, C-021. Class rule = SMF 2.6 (Saturday-start week), as in check_freeze_calendar.py.
import csv, datetime as dt, collections as co, itertools
exec(open('check_freeze_calendar.py').read().split("print('classes'")[0])
n=len(R); nominal=lambda t: R[t]['d'].weekday() in (1,5) and R[t+1]['d'].weekday() in (1,5) and (R[t+1]['d']-R[t]['d']).days in (3,4)
print('classes',co.Counter(cls.values()))
shifted=[t for t in range(n-1) if not nominal(t)]
ret=[t for t in shifted if cls[t+1]=='regular']
print('C-013 shifted transitions',len(shifted),' landing on regular (return to schedule):',len(ret),' from',co.Counter(cls[t] for t in ret),' land on',co.Counter(R[t+1]['d'].strftime('%a') for t in ret))
print('   transitions out of regular in TUE∪SAT sense:',sum(1 for t in range(n-1) if cls[t]=='regular' and cls[t+1]=='regular'))
# C-015 Ω_S candidates
from math import comb
D=[(x,c) for x in itertools.combinations(range(1,38),6) for c in range(1,8)]
print('C-015 |C∉x ∧ j≤3|:',sum(1 for x,c in D if c not in x and sum(v<c for v in x)<=3),' |C∉x|:',sum(1 for x,c in D if c not in x),' |C≤x4|:',sum(1 for x,c in D if c<=x[3]))
A=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
print('C-021 records 2009-01-20..2009-03-07:',[(r['date'],r['segment'],r['K']) for r in A if '2009-01-27'<=r['date']<='2009-03-03'])
S9=[r for r in A if r['segment']=='S9']
last_gt8=max(r['date'] for r in S9 if int(r['Abc'])>8); print('C-021 last S9 record with Abc>8:',last_gt8,' next record:',[r['date'] for r in A if r['date']>last_gt8][0])
