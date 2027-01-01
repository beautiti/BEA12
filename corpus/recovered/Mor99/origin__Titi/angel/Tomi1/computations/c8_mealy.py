# tomi1 c8_mealy.py: exact SAT encoding "is there a Mealy machine with k states consistent with the data".
# Trajectories = list of blocks; every block starts in the reset state q0 = 0 (modes *_free: only the first block;
# later blocks start in an arbitrary state, i.e. the gap erases memory but does not force a common start state).
# Step i of a block reads input a_i and emits output C_{i+1}.
# Variables: T(q,a,q') transition, O(q,a,c) output, S(p,q) state at position p, U(p,q) "q used at a position <= p".
# Clauses: at-most-one T per (q,a); at-most-one O per (q,a); exactly-one S per position;
#   S(p,q) & T(q,a,q') -> S(p+1,q');  S(p,q) & S(p+1,q') -> T(q,a,q');  S(p,q) -> O(q,a,c_out);
#   reset: S(start of block, 0);
#   symmetry breaking by first appearance over the global position order (sound: rename states by first use):
#   S(p,q) -> U(p-1,q-1) for q>=1;  U(p,q) -> U(p-1,q) | S(p,q).
# UNSAT => no such machine for this k (and for every smaller k: unused states are allowed).
import sys,csv,json,time,datetime,gzip,os
from pysat.solvers import Cadical153
from itertools import combinations
def load(data,t6):
    rows=list(csv.DictReader(open(data))); rows.sort(key=lambda r:r['date'])
    D=datetime.date.fromisoformat; WD=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    R=[]
    for i,r in enumerate(rows):
        R.append(dict(date=r['date'],seg=r['segment'],C=int(r['Abc']),wd=WD[D(r['date']).weekday()],
                      h=(D(r['date'])-D(rows[i-1]['date'])).days if i else None))
    T6=list(csv.DictReader(open(t6,encoding='utf-8-sig')))
    s11=[r for r in R if r['seg']=='S11']
    for n,t in enumerate(T6):
        assert t['date_n']==s11[n]['date']; s11[n+1]['cls']=t['cls_n1']
    return R
def blocks_of(R,mode):
    if mode=='global': return [R]
    if mode=='per_segment_reset':
        out=[];cur=[R[0]]
        for a,b in zip(R,R[1:]):
            if a['seg']!=b['seg']: out.append(cur);cur=[b]
            else: cur.append(b)
        return out+[cur]
    if mode.startswith('seg:'):
        return [[r for r in R if r['seg']==mode[4:]]]
    S=[r for r in R if r['seg']=='S11']
    if mode=='S11': return [S]
    if mode=='S11_free': return blocks_of(R,'S11_reset')
    if mode=='per_segment_free': return blocks_of(R,'per_segment_reset')
    if mode.startswith('S11_reset'):
        out=[];cur=[S[0]]
        for b in S[1:]:
            if b['h']>=7: out.append(cur);cur=[b]
            else: cur.append(b)
        out.append(cur)
        if mode=='S11_reset': return out
        return [out[int(mode.split(':')[1])]]
    raise ValueError(mode)
def inp(prev,nxt,variant):
    if variant=='v0': return (prev['wd'],nxt['h'])                      # (phi_n, Delta_{n+1})
    if variant=='v2': return (prev['wd'],nxt['wd'],nxt['h'],nxt['cls'])  # Hebrew calendar B
    raise ValueError
def encode(blocks,k,variant,free=False):
    steps=[]; starts=[]; pos=0
    for B in blocks:
        starts.append(pos)
        for i in range(len(B)-1): steps.append((pos+i,inp(B[i],B[i+1],variant),B[i+1]['C']))
        pos+=len(B)
    npos=pos
    A=sorted(set(a for _,a,_ in steps),key=str); Ai={a:i for i,a in enumerate(A)}
    Cs=sorted(set(c for _,_,c in steps)); Ci={c:i for i,c in enumerate(Cs)}
    nA,nC=len(A),len(Cs); cnt=[0]
    def nv(): cnt[0]+=1; return cnt[0]
    T={(q,a,r):nv() for q in range(k) for a in range(nA) for r in range(k)}
    O={(q,a,c):nv() for q in range(k) for a in range(nA) for c in range(nC)}
    S={(p,q):nv() for p in range(npos) for q in range(k)}
    U={(p,q):nv() for p in range(npos) for q in range(k)}
    cls=[]
    for q in range(k):
        for a in range(nA):
            for r1,r2 in combinations(range(k),2): cls.append([-T[q,a,r1],-T[q,a,r2]])
            for c1,c2 in combinations(range(nC),2): cls.append([-O[q,a,c1],-O[q,a,c2]])
    for p in range(npos):
        cls.append([S[p,q] for q in range(k)])
        for q1,q2 in combinations(range(k),2): cls.append([-S[p,q1],-S[p,q2]])
    for s in (starts[:1] if free else starts): cls.append([S[s,0]])  # free: only the very first position is q0 (renaming); later block starts are arbitrary states
    for p,a,c in steps:
        a=Ai[a]; c=Ci[c]
        for q in range(k):
            cls.append([-S[p,q],O[q,a,c]])
            for r in range(k):
                cls.append([-S[p,q],-T[q,a,r],S[p+1,r]])
                cls.append([-S[p,q],-S[p+1,r],T[q,a,r]])
    for p in range(npos):
        for q in range(k):
            if q>=1: cls.append([-S[p,q]] + ([U[p-1,q-1]] if p>0 else []))
            cls.append([-U[p,q],S[p,q]] + ([U[p-1,q]] if p>0 else []))
    return cls,cnt[0],dict(T=T,O=O,S=S,A=A,Cs=Cs,steps=steps,starts=starts,npos=npos,nA=nA,nC=nC)
def verify_model(model,meta,k,blocks,variant,free=False):
    m=set(l for l in model if l>0)
    delta={};out={}
    for (q,a,r),v in meta['T'].items():
        if v in m: delta[q,a]=r
    for (q,a,c),v in meta['O'].items():
        if v in m: out[q,a]=meta['Cs'][c]
    Ai={a:i for i,a in enumerate(meta['A'])}; ok=0; tot=0; used=set()
    startstate={}
    for (p,q),v in meta['S'].items():
        if v in m and p in meta['starts']: startstate[p]=q
    for bi,B in enumerate(blocks):
        q=startstate[meta['starts'][bi]] if free else 0; used.add(q)
        for i in range(len(B)-1):
            a=Ai[inp(B[i],B[i+1],variant)]; tot+=1
            if out.get((q,a))==B[i+1]['C']: ok+=1
            q=delta[q,a]; used.add(q)
    return ok,tot,len(used)
if __name__=='__main__':
    data,t6,mode,variant,k,outdir=sys.argv[1:7]; k=int(k); proof=len(sys.argv)>7 and sys.argv[7]=='proof'
    R=load(data,t6); blocks=blocks_of(R,mode)
    free=mode.endswith('_free')
    cls,nvars,meta=encode(blocks,k,variant,free)
    tag=f"{mode.replace(':','_')}_{variant}_k{k}"
    t0=time.time()
    s=Cadical153(with_proof=proof,bootstrap_with=cls)
    res=s.solve(); dt=time.time()-t0
    info=dict(tag=tag,mode=mode,variant=variant,k=k,blocks=len(blocks),records=sum(len(b) for b in blocks),
              transitions=len(meta['steps']),inputs=meta['nA'],outputs=meta['nC'],vars=nvars,clauses=len(cls),
              result='SAT' if res else 'UNSAT',seconds=round(dt,1))
    if res:
        ok,tot,used=verify_model(s.get_model(),meta,k,blocks,variant,free)
        info.update(witness_check=f"{ok}/{tot} outputs reproduced", states_used=used)
    elif proof:
        os.makedirs(outdir,exist_ok=True)
        with open(f"{outdir}/{tag}.cnf","w") as f:
            f.write(f"p cnf {nvars} {len(cls)}\n")
            for c in cls: f.write(" ".join(map(str,c))+" 0\n")
        with open(f"{outdir}/{tag}.drat","w") as f:
            for line in s.get_proof(): f.write(line+"\n")
        info.update(cnf=f"{tag}.cnf",drat=f"{tag}.drat")
    print(json.dumps(info,ensure_ascii=False)); sys.stdout.flush()
