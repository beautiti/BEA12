"""Two record-class rules found in titi2: (A) date-order rule of Def 2.6 (p1_time.py §1C, comp1 week_classes);
(B) nearest-slot rule of claude/code/derive.py (the source of records.csv column cls). Counts per S11 and S1-S11."""
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'records.csv')))
D=[dt.date.fromisoformat(r['date']) for r in R]; T=[int(r['t']) for r in R]; tset=set(T)
seg=co.OrderedDict()
for n,r in enumerate(R): seg.setdefault(r['seg'],[]).append(n)
nd=lambda s:{1} if int(s[1:])<=7 else {1,5}
A=[None]*len(R)
for s,ns in seg.items():
    weeks=co.OrderedDict()
    for n in ns: weeks.setdefault(D[n]-dt.timedelta(days=(D[n].weekday()+2)%7),[]).append(n)
    for w,ms in weeks.items():
        present={D[n].weekday() for n in ms if D[n].weekday() in nd(s)}; missing=len(nd(s)-present)
        off=[n for n in ms if D[n].weekday() not in nd(s)]
        for n in ms:
            if D[n].weekday() in nd(s): A[n]='regular'
        for i,n in enumerate(off): A[n]='replaced' if i<missing else 'added'
B=[r['cls'] for r in R]
for tag,idx in [('S1-S11',range(len(R))),('S11',seg['S11'])]:
    print(tag,'A date-order (Def 2.6 text, p1_time, comp1):',dict(co.Counter(A[i] for i in idx)),'| B nearest-slot (derive.py -> records.csv):',dict(co.Counter(B[i] for i in idx)),'| records differing:',sum(A[i]!=B[i] for i in idx))
