import sys, os, json; sys.path.insert(0,'.')
from derive import *
from engine import *
PR=[2,3,5,7,11,13]
def feats(r,K):
    x=r['x']; f={}
    f['C']=r['C']; f['j']=r['j']; f['x']=x; f['m']=r['m']; f['y']=r['y']
    for i in range(6): f[f'x{i+1}']=x[i]
    for i in range(8): f[f'm{i}']=r['m'][i]
    f['sumx']=sum(x); f['sumy']=sum(r['y']); f['sumx_modK']=sum(x)%K
    f['x_modK']=tuple(sorted(v%K for v in x)); f['x_par']=tuple(v%2 for v in x)
    for p in PR: f[f'rank_mod{p}']=r['rank']%p
    for q in (2,3,7,14,49): f[f'id_mod{q}']=r['id']%q
    f['phi']=r['phi']; f['h']=r['h']; f['tr']=r['tr']; f['cls']=r['cls']
    f['C,phi']=(r['C'],r['phi']); f['C,h']=(r['C'],r['h']); f['C,cls']=(r['C'],r['cls'])
    f['j,h']=(r['j'],r['h']); f['C,j']=(r['C'],r['j']); f['x,C']=(x,r['C'])
    return f
PRED=None
TARG=['C','j','x','m','x1','x2','x3','x4','x5','x6','m0','m1','m2','m3','m4','m5','m6','m7','sumx','sumx_modK','x_modK','x_par',
      'rank_mod2','rank_mod3','rank_mod5','rank_mod7','rank_mod11','rank_mod13','phi','h','tr','cls','C,j']
seg=sys.argv[1:] or SEGS
for s in seg:
    p=os.path.join(OUT,f'qa_{s}.json')
    if os.path.exists(p): print('skip',s); continue
    v=S[s]; K=v[0]['K']; F=[feats(r,K) for r in v]; n=len(v); res=[]
    preds=list(F[0].keys())
    for lag in (1,2,3):
        if n-lag<3: continue
        for a in preds:
            P=codes([F[k][a] for k in range(n-lag)])
            for b in TARG:
                Y=codes([F[k+lag][b] for k in range(n-lag)])
                st=shift_test(P,Y); st.update(lag=lag,pred=a,targ=b)
                st['function']=st['real']==0; st['beats_all_shifts']=st['real']<st['shift_min']
                res.append(st)
    tmp=p+'.tmp'; json.dump(res,open(tmp,'w')); os.replace(tmp,p)
    print(s,len(res),'tests; beats_all_shifts:',[(r['lag'],r['pred'],r['targ'],r['real'],r['shift_min']) for r in res if r['beats_all_shifts']][:40],flush=True)
