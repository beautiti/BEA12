"""Concrete tests of the requested map families on all regimes S1-S11.
A) automaton homomorphism / quotient: every partition pi of C-values (Bell(K)) as state set Q,
   input Sigma=(phi_{n+1}, cls_{n+1}); delta: Q x Sigma -> Q deterministic? contradictions vs all cyclic shifts.
B) contraction: f(m_n)=m_{n+1} contraction in L1 => ||v_{n+1}|| <= c||v_n||, c<1, for all n.
C) monotone lattice endomorphism: m_n <= m_{n+1} (componentwise) or the reverse, along the orbit.
D) idempotent reset at regime boundaries: first record of S_{i+1} equal to a fixed 'base' or function of last of S_i."""
import sys,io,contextlib; sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()):
    from derive import *
import numpy as np
def partitions(n):
    if n==0: yield []; return
    for p in partitions(n-1):
        for i in range(len(p)): yield p[:i]+[p[i]+[n-1]]+p[i+1:]
        yield p+[[n-1]]
def contra(P,Y): return len(np.unique(P*1000+Y))-len(np.unique(P))
out={}
for s in SEGS:
    v=S[s]; n=len(v); K=v[0]['K']; r={}
    if n<10: out[s]='too small (n=%d)'%n; continue
    # A
    if K<=10:
        C=np.array([x['C']-1 for x in v]); inp=np.array([x['phi']*10+{'regular':0,'added':1,'replaced':2}[x['cls']] for x in v])
        best=None; nfun=0; nbeat=0; tot=0
        for p in partitions(K):
            if len(p) in (1,K): continue  # trivial quotients
            lab=np.empty(K,dtype=np.int64)
            for i,b in enumerate(p): lab[b]=i
            q=lab[C]; P=q[:-1]*100+inp[1:]; Y=q[1:]
            real=contra(P,Y); tot+=1
            if real==0: nfun+=1
            sh=min(contra(P,np.roll(Y,L)) for L in range(1,len(Y))) if K<=8 else None
            if sh is not None and real<sh: nbeat+=1
            if best is None or real<best[0]: best=(real,len(p),p,sh)
        r['A_quotient_automata']=dict(partitions_tested=tot,deterministic=nfun,
                                     better_than_all_shifts=(nbeat if K<=8 else 'shift control skipped: K>8'),best=str(best))
    # B
    m=np.array([x['m'] for x in v]); st=np.abs(np.diff(m,axis=0)).sum(1)
    inc=int((st[1:]>st[:-1]).sum())
    r['B_contraction']=dict(steps=len(st),increases=inc,contraction_possible=inc==0)
    # C
    d=np.diff(m,axis=0); up=int((d>=0).all(1).sum()); down=int((d<=0).all(1).sum())
    r['C_monotone']=dict(steps=len(d),componentwise_up=up,componentwise_down=down,incomparable=len(d)-up-down)
    out[s]=r; print(s,r)
# D: regime boundaries
b=[]
for i in range(10):
    a=S[SEGS[i]][-1]; c=S[SEGS[i+1]][0]
    b.append((SEGS[i],SEGS[i+1],a['x'],a['C'],c['x'],c['C'],len(set(a['x'])&set(c['x']))))
out['D_boundaries']=b
for x in b: print('D',x)
print(dump('algebraic_maps.json',out))
