# FINAL_SYNTHESIS §6 freezes: ΔC=0 split by nominal (Tue/Sat->Tue/Sat, h in {3,4}) vs shifted; distance to abnormal event (mine: nearest non-nominal-weekday record)
import csv, datetime as dt
A=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
d=[dt.date.fromisoformat(r['date']) for r in A]; C=[int(r['Abc']) for r in A]; n=len(A)
nom=[d[t].weekday() in (1,5) and d[t+1].weekday() in (1,5) and (d[t+1]-d[t]).days in (3,4) for t in range(n-1)]
fr=[t for t in range(n-1) if C[t]==C[t+1]]
print('freezes',len(fr),' nominal',sum(nom[t] for t in fr),'/',sum(nom),' shifted',sum(not nom[t] for t in fr),'/',len(nom)-sum(nom))
ab=[i for i in range(n) if d[i].weekday() not in (1,5)]
for k in (1,2): print(' freezes within',k,'records of a non-Tue/Sat record:',sum(1 for t in fr if any(abs(t-i)<=k or abs(t+1-i)<=k for i in ab)))
print(' freeze target records on non-Tue/Sat:',sum(1 for t in fr if (t+1) in set(ab)),' source:',sum(1 for t in fr if t in set(ab)))
abs_=set(ab)
print('REVIEWER §3: freezes with source or target non-Tue/Sat:',sum(1 for t in fr if t in abs_ or t+1 in abs_),' freezes landing on Thursday:',sum(1 for t in fr if d[t+1].weekday()==3),'of',sum(1 for x in d if x.weekday()==3))
