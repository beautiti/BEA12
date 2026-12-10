"""C__CLAUDE_RUN3B_REPORT.md numeric claims on raw (all S1-S11, within-regime transitions).
Readings (mine): phi = weekday (any fixed convention gives the same partition); class = per-regime SMF 2.6 rule from check_limit_run2.py;
key 'conflicting' = more than one distinct target value. Memory k: key (regime, C_{n-k+1..n}) using only records of the same regime."""
import csv, datetime as dt, collections as co
LR=open('check_limit_run2.py').read()
exec(LR[:LR.index("nom=sum")])
exec(LR[LR.index("cls={}"):LR.index("print('classes")])
idx={id(r):i for i,r in enumerate(R)}
def conf(pairs):
    d=co.defaultdict(set)
    for k,v in pairs: d[k].add(v)
    return '%d/%d'%(sum(len(v)>1 for v in d.values()),len(d))
ph=lambda r:r['d'].weekday()
for name,key in (('(regime,phi_n)',lambda a:(a['segment'],ph(a))),('(regime,phi_n,class_n)',lambda a:(a['segment'],ph(a),cls[idx[id(a)]])),('(regime,phi_n,class_n,C_n)',lambda a:(a['segment'],ph(a),cls[idx[id(a)]],a['C'])),('(..,x_n,C_n)',lambda a:(a['segment'],ph(a),cls[idx[id(a)]],tuple(a['x']),a['C']))):
    print('3.1',name,'phi_{n+1}:',conf((key(a),ph(b)) for a,b in T),'| h_n:',conf((key(a),(b['d']-a['d']).days) for a,b in T))
for k in range(1,9):
    pairs=[]
    for s,L in seg.items():
        for j in range(k,len(L)):
            pairs.append(((s,)+tuple(R[L[q]]['C'] for q in range(j-k,j)),R[L[j]]['C']))
    print('3.3 memory k=%d'%k,conf(pairs))
def gaps(r): x=r['x']; return sorted([x[0]-1]+[x[k+1]-x[k]-1 for k in range(5)]+[r['NA']-x[5]])
print('gap-permutation refuted in',sum(gaps(a)!=gaps(b) for a,b in T),'of',len(T))
pre=[(a,b) for a,b in T if b['d']<=dt.date(1999,8,24)]; post=[(a,b) for a,b in T if a['d']>=dt.date(1999,8,31)]
print('id+1 post-1999:',sum(b['i']-a['i']==1 for a,b in post),'/',len(post),'| pre-1999 (+1 or year reset):',sum(b['i']-a['i']==1 or (b['d'].year>a['d'].year and b['i']==100*(b['d'].year%100)+1) for a,b in pre),'/',len(pre))
