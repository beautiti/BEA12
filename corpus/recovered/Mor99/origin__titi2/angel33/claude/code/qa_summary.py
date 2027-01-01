import sys,json,os,collections as c; sys.path.insert(0,'.')
from lib import *
allres={}
for s in SEGS:
    p=os.path.join(OUT,f'qa_{s}.json')
    if not os.path.exists(p): print('MISSING',s); sys.exit(1)
    allres[s]=json.load(open(p))
summ={}; beat=c.defaultdict(list); nontriv=[]
for s,res in allres.items():
    nb=[r for r in res if r['real']<r['shift_min']]
    nf=[r for r in res if r['real']==0 and r['shift_min']>0]
    summ[s]=dict(tests=len(res),beats_all_shifts=len(nb),nontrivial_functions=len(nf),
                 max_margin=max([r['shift_min']-r['real'] for r in nb],default=0))
    for r in nb: beat[(r['lag'],r['pred'],r['targ'])].append((s,r['real'],r['shift_min']))
    nontriv+= [(s,r['lag'],r['pred'],r['targ']) for r in nf]
testable=c.Counter()
for s,res in allres.items():
    for r in res: testable[(r['lag'],r['pred'],r['targ'])]+=1
rep=sorted(((len(v),k,v) for k,v in beat.items()),reverse=True)
out=dict(per_regime=summ,nontrivial_functions=nontriv,
         replicated=[dict(lag=k[0],pred=k[1],targ=k[2],regimes_beating=len(v),regimes_testable=testable[k],detail=v) for n,k,v in rep if n>=2],
         all_regimes_law=[dict(lag=k[0],pred=k[1],targ=k[2]) for n,k,v in rep if n==testable[k]])
for s in SEGS: print(s,summ[s])
print('nontrivial functions:',nontriv)
print('pairs beating in >=2 regimes:',len(out['replicated']), 'max regimes:',rep[0][0] if rep else 0)
for x in out['replicated'][:15]: print(' ',x['lag'],x['pred'],'->',x['targ'],x['regimes_beating'],'/',x['regimes_testable'],x['detail'])
print('laws in every testable regime:',out['all_regimes_law'])
print(dump('qa_summary.json',out))
