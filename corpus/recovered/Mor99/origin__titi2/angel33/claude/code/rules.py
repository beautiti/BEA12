import sys; sys.path.insert(0,'.')
from lib import *
import collections as c
R=load(); S=bysegs(R)
TUE,SAT=1,5
def slots(seg): return (TUE,) if int(seg[1:])<=7 else (TUE,SAT)
def nxt_slot(t,seg):
    # first slot date strictly after ordinal t
    k=t+1
    while dt.date.fromordinal(k).weekday() not in slots(seg): k+=1
    return k
def prev_or_eq_slot(t,seg):
    k=t
    while dt.date.fromordinal(k).weekday() not in slots(seg): k-=1
    return k
res={}
# transitions (within segment)
for s in SEGS:
    v=S[s]; nom=sh=0
    for a,b in zip(v,v[1:]):
        a['h']=b['t']-a['t']
        if a['wd'] in slots(s) and b['t']==nxt_slot(a['t'],s): nom+=1; a['tr']='nominal'
        else: sh+=1; a['tr']='shifted'
    v[-1]['h']=None; v[-1]['tr']=None
    res[s]=dict(n=len(v),nominal=nom,shifted=sh)
tot=lambda k:sum(res[s][k] for s in SEGS)
print('transitions',tot('nominal'),tot('shifted'))
for s in SEGS: print(s,res[s])
for s in ['S3']:
    for a in S[s]:
        if a['tr']=='shifted': print(s,a['id'],a['date'],a['h'])
off={s:sum(r['wd'] not in slots(s) for r in S[s]) for s in SEGS}; print('off-slot records',off, sum(off.values()))
tset={r['t'] for r in R}
def variants(r,s):
    p=prev_or_eq_slot(r['t'],s); n=nxt_slot(r['t'],s)
    # nearest slot (ties->prev)
    near = p if r['t']-p<=n-r['t'] else n
    return dict(prev_missing=p not in tset, next_missing=n not in tset, near_missing=near not in tset,
                either_missing=(p not in tset) or (n not in tset))
for key in ['prev_missing','next_missing','near_missing','either_missing']:
    cnt=c.Counter()
    for s in SEGS:
        for r in S[s]:
            if r['wd'] not in slots(s): cnt[variants(r,s)[key]]+=1
    print(key,'replaced',cnt[True],'added',cnt[False])
def classify(tie):
    out={}
    for s in SEGS:
        for r in S[s]:
            if r['wd'] in slots(s): out[r['i']]='regular'; continue
            p=prev_or_eq_slot(r['t'],s); n=nxt_slot(r['t'],s)
            dp,dn=r['t']-p,n-r['t']
            near = p if (dp<dn or (dp==dn and tie=='prev')) else n
            out[r['i']]='replaced' if near not in tset else 'added'
    return out
for tie in ['prev','next']:
    cl=classify(tie); print(tie,c.Counter(cl.values()))
a=classify('prev');b=classify('next')
for i in a:
    if a[i]!=b[i]: r=R[i]; print('tie record',r['seg'],r['id'],r['date'],r['date'].strftime('%a'),a[i],b[i])
