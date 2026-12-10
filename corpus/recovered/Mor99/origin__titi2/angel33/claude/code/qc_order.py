import sys; sys.path.insert(0,'.')
from derive import *
from engine import *
out={}
for s in SEGS:
    v=S[s]; n=len(v); K=v[0]['K']; res={}
    if n<5: out[s]='too small: n=%d'%n; print(s,out[s]); continue
    for var in ('C','j'):
        seq=[r[var] for r in v]
        for k in range(1,9):
            if n-k<3: break
            P=codes([tuple(seq[i-k:i]) for i in range(k,n)]); Y=codes(seq[k:])
            st=shift_test(P,Y); res[f'{var}_order{k}']=st
    # lag 0: time/calendar -> content in same record
    for a in ('phi','h','tr','cls'):
        for b in ('C','j','x','m','x1','x6'):
            P=codes([r[a] for r in v]); Y=codes([(r['x'][0] if b=='x1' else r['x'][5] if b=='x6' else r[b]) for r in v]); res[f'{a}->{b}(lag0)']=shift_test(P,Y)
    out[s]=res
    print(s,' '.join(f"{k}:{x['real']}/{x['shift_min']}{'*' if x['real']<x['shift_min'] else ''}{'F' if x['real']==0 else ''}" for k,x in res.items()))
print(dump('qc_order.json',out))
