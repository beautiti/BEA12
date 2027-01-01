# Computation 5: multi-step windows (k = 2..50) on S11 and normalised moving averages (k = 10, 30, 50, 100) on the whole system,
# searched for HARD bounds on the next record, accepted only through walk-forward on the last third of S11.
# Rule form: feature f(n) computed from records <= n ; "f >= θ  =>  target(n+1) <= U"  or  "f <= θ  =>  target(n+1) >= L".
# Learning on S11 steps of the first two thirds; θ in the training deciles; U (or L) = extreme of the target on the training steps
# that satisfy the condition (support >= 20). A rule is a candidate only if it is tighter than the UNCONDITIONAL training bound
# of the same target (control). Acceptance (user's rule): on the test third, zero violations on the triggered steps (100% containment)
# AND at least one triggered step AND the bound removes states from F0 (|F| really decreases).
import csv,sys,itertools as it,collections as co
import numpy as np
DATA=sys.argv[1]; LAG=int(sys.argv[2]) if len(sys.argv)>2 else 0   # control: features taken from record i-LAG (misaligned)
R=list(csv.DictReader(open(DATA))); NN=len(R)
def m_of(x,c,na):
    y=sorted(list(x)+[c]); return [y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[na-y[6]]
XA=[sorted(int(r[k]) for k in ('Q','W','E','R','T','y')) for r in R]; CA=[int(r['Abc']) for r in R]; NAa=[int(r['N_A']) for r in R]
MA=np.array([m_of(XA[n],CA[n],NAa[n]) for n in range(NN)],dtype=float); UA=MA/(np.array(NAa)[:,None]-1)
S=[n for n in range(NN) if R[n]['segment']=='S11']; N=len(S); s0=S[0]
m=MA[S].astype(int); C=np.array([CA[n] for n in S]); X=np.array([XA[n] for n in S]); J=(X<C[:,None]).sum(1); E=np.array([C[i] in X[i] for i in range(N)])
cut=int(round(N*2/3)); train=[i for i in range(50,cut-1)]; test=[i for i in range(cut-1,N-1)]
print(f'S11 records {N}; training steps i in [50,{cut-2}] ({len(train)}), walk-forward test steps i in [{cut-1},{N-2}] ({len(test)})')
# targets on record i+1
T={f'm{c}':m[:,c] for c in range(8)}; T['C']=C; T['j']=J
# F0 for the |F| effect (same definition as computation 2)
comb=np.array(list(it.combinations(range(1,38),6)),dtype=np.int16); XX=np.repeat(comb,7,axis=0); CC=np.tile(np.arange(1,8,dtype=np.int16),len(comb))
F0=(XX[:,3]>=CC)&(XX[:,0]<=24)&(XX[:,5]>=11)&~np.isin(XX[:,1],[29,30,31,33])&~np.isin(XX[:,4],[5,6,8])
y=np.sort(np.concatenate([XX[F0],CC[F0][:,None]],axis=1),axis=1)
MF=np.empty((len(y),8),dtype=np.int16); MF[:,0]=y[:,0]-1; MF[:,1:7]=np.diff(y,axis=1); MF[:,7]=37-y[:,6]
TF={f'm{c}':MF[:,c] for c in range(8)}; TF['C']=CC[F0]; TF['j']=(XX[F0]<CC[F0][:,None]).sum(1)
print('|F0| =',len(MF))
# features
feats={}
cs=np.vstack([np.zeros((1,8)),np.cumsum(m,0)]); cj=np.vstack([np.zeros((1,4)),np.cumsum(np.eye(4)[J],0)]); ce=np.concatenate([[0],np.cumsum(E)])
for k in range(2,51):
    for c in range(8): feats[f'W{k}_m{c}']=np.array([cs[i+1,c]-cs[max(0,i+1-k),c] for i in range(N)])
    for q in range(4): feats[f'W{k}_j{q}']=np.array([cj[i+1,q]-cj[max(0,i+1-k),q] for i in range(N)])
    feats[f'W{k}_edge']=np.array([ce[i+1]-ce[max(0,i+1-k)] for i in range(N)])
cu=np.vstack([np.zeros((1,8)),np.cumsum(UA,0)])
for k in (10,30,50,100):
    ub=np.array([(cu[n+1]-cu[max(0,n+1-k)])/min(k,n+1) for n in range(NN)])
    for c in range(8): feats[f'U{k}_u{c}']=ub[S,c]
if LAG:
    for k_ in list(feats): feats[k_]=np.roll(feats[k_],LAG)
    print(f'CONTROL RUN: every feature is taken from record i-{LAG} (circular shift inside S11), so it carries no information about record i+1 beyond chance')
print('features:',len(feats),' targets:',len(T))
tr=np.array(train); te=np.array(test)
cand=acc=0; accepted=[]; uncond={}; LOG=open(sys.argv[3],'w'); LOG.write('feature,cond,theta,target,side,bound,gap_to_uncond,train_support,test_triggered,test_violations,removed_from_F0,accepted\n')
for tn,tv in T.items():
    nxt=tv[1:]                        # target of record i+1 indexed by i
    uncond[tn]=(nxt[tr].min(),nxt[tr].max())
for fn,fv in feats.items():
    ftr=fv[tr]; qs=np.unique(np.quantile(ftr,np.linspace(0.1,0.9,9)))
    for tn,tv in T.items():
        nxt=tv[1:]; Lu,Uu=uncond[tn]
        for th in qs:
            for direction in ('ge','le'):
                sel=ftr>=th if direction=='ge' else ftr<=th
                if sel.sum()<20: continue
                vals=nxt[tr][sel]
                for side in ('upper','lower'):
                    bnd=vals.max() if side=='upper' else vals.min()
                    tighter=(bnd<Uu) if side=='upper' else (bnd>Lu)
                    if not tighter: continue
                    cand+=1
                    tsel=(fv[te]>=th) if direction=='ge' else (fv[te]<=th)
                    if tsel.sum()==0: continue
                    tv_=nxt[te][tsel]; viol=int((tv_>bnd).sum()) if side=='upper' else int((tv_<bnd).sum())
                    removed=int((TF[tn]>bnd).sum()) if side=='upper' else int((TF[tn]<bnd).sum())
                    gap=int(Uu-bnd) if side=='upper' else int(bnd-Lu)
                    LOG.write(f"{fn},{direction},{th},{tn},{side},{int(bnd)},{gap},{int(sel.sum())},{int(tsel.sum())},{viol},{removed},{int(viol==0 and removed>0)}\n")
                    if viol==0 and removed>0:
                        acc+=1; accepted.append((removed,fn,direction,float(th),tn,side,int(bnd),int(sel.sum()),int(tsel.sum())))
LOG.close()
print(f'candidate rules tighter than the unconditional training bound: {cand}')
print(f'accepted by walk-forward (0 violations on the test third, >=1 triggered test step, removes states from F0): {acc}')
print('unconditional training bounds (control) and their walk-forward violations on the test third:')
for tn,(lo,hi) in uncond.items():
    nxt=T[tn][1:]; v=int(((nxt[te]>hi)|(nxt[te]<lo)).sum()); print(f'  {tn}: [{lo},{hi}] violations on test = {v}')
accepted.sort(reverse=True)
print('top accepted rules by number of F0 states removed (removed, feature, cond, θ, target, side, bound, train support, test triggered):')
for a in accepted[:40]: print('  ',a)
if accepted:
    trig=co.Counter(a[4] for a in accepted); print('accepted rules per target:',dict(trig))
print('DONE')
