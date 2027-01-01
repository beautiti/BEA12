import sys; sys.path.insert(0,'.')
from lib import *
import csv as _csv
R=load(); S=bysegs(R)
TUE,SAT=1,5
def slots(seg): return (TUE,) if int(seg[1:])<=7 else (TUE,SAT)
def nxt_slot(t,seg):
    k=t+1
    while dt.date.fromordinal(k).weekday() not in slots(seg): k+=1
    return k
def prev_or_eq_slot(t,seg):
    k=t
    while dt.date.fromordinal(k).weekday() not in slots(seg): k-=1
    return k
tset={r['t'] for r in R}
for s in SEGS:
    v=S[s]
    for a,b in zip(v,v[1:]):
        a['h']=b['t']-a['t']
        a['tr']='nominal' if (a['wd'] in slots(s) and b['t']==nxt_slot(a['t'],s)) else 'shifted'
    v[-1]['h']=-1; v[-1]['tr']='end'
    for r in v:
        if r['wd'] in slots(s): r['cls']='regular'
        else:
            p=prev_or_eq_slot(r['t'],s); n=nxt_slot(r['t'],s); dp,dn=r['t']-p,n-r['t']
            near=p if dp<dn else n   # tie->next (gives 197/198, see LOG)
            r['cls']='replaced' if near not in tset else 'added'
    for r in v:
        y=sorted(list(r['x'])+[r['C']]); r['y']=tuple(y)
        r['m']=tuple([y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[r['N']-y[6]])
        r['phi']=r['t']%7
cols=['i','id','date','seg','N','K','typ','x','C','j','z','rank','t','phi','wd','h','tr','cls','y','m']
if __name__=='__main__':
    w=_csv.writer(open(os.path.join(OUT,'records.csv'),'w')); w.writerow(cols)
    for r in R: w.writerow([' '.join(map(str,r[k])) if isinstance(r[k],tuple) else r[k] for k in cols])
    import collections as c
    print(c.Counter(r['cls'] for r in R), c.Counter(r['tr'] for r in R))
