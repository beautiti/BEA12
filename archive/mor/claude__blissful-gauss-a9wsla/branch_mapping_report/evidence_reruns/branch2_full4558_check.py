import sys,datetime,csv
import numpy as np
rows=list(csv.reader(open(sys.argv[1],encoding='utf-8-sig')))[1:]
def d(s):
    if "-" in s: return datetime.date.fromisoformat(s.strip()[:10])
    a,b,c=map(int,s.strip().split('/')); return datetime.date(c,b,a)
ids=[int(r[0]) for r in rows]; ds=[d(r[1]) for r in rows]
print("CSV rows",len(rows),"| sorted by id:",ids==sorted(ids),"| sorted by date:",ds==sorted(ds),"| date decreases:",sum(ds[i+1]<ds[i] for i in range(len(ds)-1)))
abc=np.array([float(r[4]) for r in rows])
ac=lambda x,k=1: float(np.corrcoef(x[:-k],x[k:])[0,1])
print("lag1 Abc, CSV order:",round(ac(abc),4))
o=np.argsort([x.toordinal() for x in ds],kind='stable'); a2=abc[o]; d2=[ds[i] for i in o]
print("lag1 Abc, chronological:",round(ac(a2),4))
m=np.array([x>=datetime.date(2011,3,5) for x in d2]); s=a2[m]
print("lag1 Abc, S11 only:",round(ac(s),4),"n",len(s))
dd=(np.diff(a2).astype(int))%7; print("dAbc mod 7 (chronological):",np.bincount(dd,minlength=7).tolist(),"total",len(dd))
