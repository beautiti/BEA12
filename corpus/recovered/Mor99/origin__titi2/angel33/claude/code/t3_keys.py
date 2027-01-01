import sys; sys.path.insert(0,'.')
from derive import *
import collections as c
def ckeys(pairs):
    d=c.defaultdict(set)
    for k,y in pairs: d[k].add(y)
    return len(d), sum(len(v)>1 for v in d.values())
out={}
for s in SEGS:
    v=S[s]; A=v[:-1]; B=v[1:]; row={}
    row['base']=ckeys([((a['C'],b['phi']),b['C']) for a,b in zip(A,B)])
    for q in (2,3,7,14,49):
        row[q]=dict(id_n=ckeys([((a['C'],b['phi'],a['id']%q),b['C']) for a,b in zip(A,B)]),
                    control_id_next=ckeys([((a['C'],b['phi'],b['id']%q),b['C']) for a,b in zip(A,B)]))
    out[s]=row; print(s,'base keys/contradicting',row['base'],' q=49:',row[49])
print(dump('t3_keys.json',{s:{str(k):v for k,v in r.items()} for s,r in out.items()}))
