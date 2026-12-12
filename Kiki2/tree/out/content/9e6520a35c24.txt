"""AP1 version of the titi2 run2/06 clique lower bound (incompatible positions), S11, for free-start machines.
Positions = in-block steps. Two positions are incompatible if, reading the same inputs from both (without leaving
either block), the outputs differ at some step. Pairwise-incompatible positions need distinct states in ANY machine,
whatever the start state of each block -> the clique size is a lower bound on k for the free-start (Def 9.1) model.
args: 06_records_full.csv titi2_records.csv"""
import csv,sys,os,numpy as np
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
canon=[r['cls'] for r in csv.DictReader(open(sys.argv[2])) if r['seg']=='S11']
L=1748; gap=[int(R[t+1]['h'])>=7 for t in range(L)]
blk=[];b=0
for t in range(L):
    blk.append(b if not gap[t] else -1)
    if gap[t]: b+=1
steps=[t for t in range(L) if not gap[t]]
def run(sym,name):
    a=np.array([hash(sym(t)) for t in steps]); o=np.array([int(R[t+1]['C']) for t in steps]); B=np.array([blk[t] for t in steps])
    M=len(steps); end=np.zeros(M,int)  # end[i]=last index in same block
    for i in range(M-1,-1,-1): end[i]=i if i==M-1 or B[i+1]!=B[i] else end[i+1]
    inc=np.zeros((M,M),bool); idx=np.arange(M)
    for d in range(1,M):
        i=idx[:M-d]; j=i+d
        eq=a[i]==a[j]; ne=o[i]!=o[j]
        # walk forward from (i,j): need same-block continuation; process per offset with suffix scan
        L2=M-d; big=L2+1
        cont=np.r_[(i[:-1]<end[i[:-1]])&(j[:-1]<end[j[:-1]]),False]  # both can step forward within block
        # first index >= p where (eq & ne) and reachable: reachable means eq on all earlier and cont on all earlier
        res=np.zeros(L2,bool); nxt_hit=False
        for p in range(L2-1,-1,-1):
            if not eq[p]: nxt_hit=False; res[p]=False; continue
            if ne[p]: nxt_hit=True
            elif not cont[p]: nxt_hit=False
            res[p]=nxt_hit
        inc[i[res],j[res]]=True; inc[j[res],i[res]]=True
    deg=inc.sum(1); rng=np.random.RandomState(0); best=[]
    for order in [np.argsort(-deg,kind='stable')]+[rng.permutation(M) for _ in range(200)]:
        cl=[];cand=np.ones(M,bool)
        for v in order:
            if cand[v]: cl.append(v); cand&=inc[v]
        if len(cl)>len(best): best=cl
    ok=inc[np.ix_(best,best)].sum()==len(best)*(len(best)-1)
    import json; json.dump([int(steps[v]) for v in best],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out',f'clique_{name.split()[0]}_{len(best)}.json'),'w'))
    print(f'{name}: positions {M}, incompatible pairs {int(inc.sum()//2)}, clique lower bound on k = {len(best)} (verified={ok})',flush=True)
run(lambda t:(R[t]['phi'],R[t+1]['h']),'v0 (phi_n,h_{n+1})')
run(lambda t:(R[t]['weekday'],R[t+1]['weekday'],R[t+1]['h'],canon[t+1]),'v2 canonical cls')
run(lambda t:(R[t]['weekday'],R[t+1]['weekday'],R[t+1]['h'],R[t+1]['cls']),'v2 comp1 cls')
# ---- controls ----
if len(sys.argv)>3 and sys.argv[3]=='control':
    import random
    syms=sorted(set((R[t]['phi'],R[t+1]['h']) for t in steps)); SI={s:i for i,s in enumerate(syms)}
    for start in ('q0','free'):
        q=0; random.seed(1)
        for k,t in enumerate(steps):
            if k==0 or blk[t]!=blk[steps[k-1]]: q=0 if start=='q0' else random.randrange(3)
            b=SI[(R[t]['phi'],R[t+1]['h'])]; R[t+1]['C']=str(1+(2*q+b)%7); q=(q+b)%3
        run(lambda t:(R[t]['phi'],R[t+1]['h']),f'CONTROL planted 3-state, start={start}')
    # independent brute check of incompatibility on the real data for random pairs
