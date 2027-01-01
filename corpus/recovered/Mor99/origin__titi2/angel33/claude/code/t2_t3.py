import sys; sys.path.insert(0,'.')
from derive import *
from engine import *
import collections as c
out={'T2':{},'T3':{}}
for s in SEGS:
    v=S[s]; K=v[0]['K']; n=len(v)
    # T2: phi -> C, per weekday: set of C values
    per={}
    for wd in range(7):
        rs=[r for r in v if r['wd']==wd]
        if not rs: continue
        vals=sorted({r['C'] for r in rs})
        per[dt.date(2024,1,1+wd).strftime('%a')]=dict(n=len(rs),distinct=len(vals),K=K,
            missing=[cv for cv in range(1,K+1) if cv not in vals],
            status=('no restriction [exhaustive]' if len(vals)==K else ('undecidable: n<K' if len(rs)<K else 'values missing with n>=K')))
    st=shift_test(codes([r['wd'] for r in v]),codes([r['C'] for r in v])) if n>2 else None
    out['T2'][s]=dict(per_weekday=per,shift=st)
    # T3: (C_n, phi_{n+1}, id_n mod q) -> C_{n+1}; control = id of record n+1 instead of n
    t3={}
    if n>=3:
        A=v[:-1]; B=v[1:]
        base=shift_test(codes([(a['C'],b['phi']) for a,b in zip(A,B)]),codes([b['C'] for b in B]))
        t3['base(C_n,phi_n+1)']=base
        for q in (2,3,7,14,49):
            P=codes([(a['C'],b['phi'],a['id']%q) for a,b in zip(A,B)])
            Pc=codes([(a['C'],b['phi'],b['id']%q) for a,b in zip(A,B)])
            Y=codes([b['C'] for b in B])
            t3[f'q={q}']=dict(with_id_n=shift_test(P,Y),control_id_next=shift_test(Pc,Y))
    out['T3'][s]=t3
    print(s,'T2',{k:(x['distinct'],x['n'],x['status'][:12]) for k,x in per.items()},'shift',st and (st['real'],st['shift_min'],st['shifts_le_real']))
    for k,x in t3.items():
        if k.startswith('q'): print('   ',s,k,'id_n',x['with_id_n']['keys'],x['with_id_n']['real'],'| ctrl',x['control_id_next']['keys'],x['control_id_next']['real'],'| shifts<=real',x['with_id_n']['shifts_le_real'],'/',x['with_id_n']['n_shifts'])
print(dump('t2_t3.json',out))
