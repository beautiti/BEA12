# Computations 1-4 of the user's request (2026-12-02), S11 only (N_A=37, K=7), exact counts.
# Inputs: ../data/stage2_colex_formal.csv (sha256 fd6e00da…), ../system_profile/computations/p1_record_class.csv (week class, version B),
#         P128_facets.csv (sha256 4b8c30a7…, 128 inequalities a·(m0..m6) <= b, from Mor branch claude/fix-dynamic-system-state-1749-lbkkhg).
# Definitions (DEFINITIONS_AND_FORMULAS.md + repo): y = sort(x ∪ {C}) as a 7-multiset; m = (y1-1, y2-y1, ..., y7-y6, 37-y7), Σm = 36;
#   j = #{x_k < C}; nT(m) = number of P128 facets tight at m.
import csv,sys,datetime as dt,collections as co,itertools as it
import numpy as np
from math import gcd
DATA,CLS,FAC=sys.argv[1],sys.argv[2],sys.argv[3]
R=list(csv.DictReader(open(DATA)))
P=print
# ---------------- Computation 1 ----------------
P('================ COMPUTATION 1: input integrity and S11 extraction ================')
bad=[]
for n,r in enumerate(R):
    raw=[int(r[k]) for k in ('Q','W','E','R','T','y')]; na=int(r['N_A'])
    if not (all(raw[i]<raw[i+1] for i in range(5)) and all(i+1<=raw[i]<=na-6+i+1 for i in range(6))):
        bad.append((n,r['date'],r['id'],r['segment'],raw))
P('rows failing "ascending chain & law range" on the RAW columns:',bad)
for n,d,i,s,raw in bad: P(f'  row index n={n} date={d} id={i} regime={s} -> inside S11: {s=="S11"} ; sorted={sorted(raw)} ; sorted passes law: {all(k+1<=v<=int(R[n]["N_A"])-6+k+1 for k,v in enumerate(sorted(raw)))}')
S=[n for n,r in enumerate(R) if r['segment']=='S11']
cls=dict(l.split(',') for l in open(CLS).read().split('\n') if l)
D=[dt.date.fromisoformat(R[n]['date']) for n in S]; X=np.array([sorted(int(R[n][k]) for k in ('Q','W','E','R','T','y')) for n in S],dtype=np.int16)
C=np.array([int(R[n]['Abc']) for n in S],dtype=np.int16); N=len(S)
P(f'S11 rows: {N} first {D[0]} last {D[-1]} N_A={set(R[n]["N_A"] for n in S)} K={set(R[n]["K"] for n in S)}')
H=[(D[i+1]-D[i]).days for i in range(N-1)]; PH=[d.weekday() for d in D]
def kind(i):
    if (PH[i]==1 and PH[i+1]==5 and H[i]==4) or (PH[i]==5 and PH[i+1]==1 and H[i]==3): return 'nominal'
    return 'shifted'
TK=[kind(i) for i in range(N-1)]; TCL=[cls[R[S[i+1]]['id']] for i in range(N-1)]
SUB=[('nominal' if TK[i]=='nominal' else 'shifted:'+TCL[i]) for i in range(N-1)]
STOP=[i for i in range(N-1) if H[i]>=7]
P('transition kinds:',dict(co.Counter(TK)),'| shifted split by class of record n+1:',dict(co.Counter(s for s in SUB if s.startswith('shifted'))))
P('record classes in S11 (version B week):',dict(co.Counter(cls[R[n]['id']] for n in S)))
P('external stops (h>=7):',[(str(D[i]),str(D[i+1]),H[i],SUB[i]) for i in STOP])
# ---------------- state space D of S11 and the hard constraints ----------------
P('\n================ COMPUTATION 2: |F(m_n)| on every S11 step ================')
comb=np.array(list(it.combinations(range(1,38),6)),dtype=np.int16)          # 2,324,784
XX=np.repeat(comb,7,axis=0); CC=np.tile(np.arange(1,8,dtype=np.int16),len(comb))
P('|D| =',len(XX))
def mvec(x,c):
    y=np.sort(np.concatenate([x,c[:,None]],axis=1),axis=1)
    m=np.empty((len(x),8),dtype=np.int16); m[:,0]=y[:,0]-1; m[:,1:7]=np.diff(y,axis=1); m[:,7]=37-y[:,6]; return m
A=np.loadtxt(FAC,delimiter=',',skiprows=1,dtype=np.int64); Af=A[:,:7]; bf=A[:,7]
def tight_count(m7):    # m7: (n,7)
    out=np.zeros(len(m7),dtype=np.int16); viol=0
    for s in range(0,len(m7),500000):
        v=m7[s:s+500000].astype(np.int64)@Af.T
        viol+=int((v>bf).sum()); out[s:s+500000]=(v==bf).sum(1)
    return out,viol
MD=mvec(XX,CC); nTD,violD=tight_count(MD[:,:7])
P('P128: states of D violating any of the 128 inequalities:',violD,' -> the constraint m ∈ P128 ∩ Λ excludes',violD,'states of D (it is the convex hull of Φ(D))')
j=(XX<CC[:,None]).sum(1)
c_chain=(XX[:,3]>=CC)                                   # C <= x4  <=> j <= 3
env_full=(XX[:,0]<=24)&(XX[:,5]>=11)&~np.isin(XX[:,1],[29,30,31,33])&~np.isin(XX[:,4],[5,6,8])
P('constraint C<=x4 (j<=3): keeps',int(c_chain.sum()))
P('envelope x1<=24, x6>=11, x2∉{29,30,31,33}, x5∉{5,6,8} (S11 unseen values, from C2): keeps',int(env_full.sum()))
F0=c_chain&env_full; P('|F0| = |D ∩ chain ∩ envelope| =',int(F0.sum()))
# observed states
mo=mvec(X,C); jo=(X<C[:,None]).sum(1); nTo,vo=tight_count(mo[:,:7])
P('observed states violating P128:',vo,'| j distribution:',dict(co.Counter(jo.tolist())))
# per-step F: F0 ; if j_n = 3 remove j=3 states (repo observation: arc 3->3 absent) ; cones: repo v6 final decision = no cone enters (04_cones.json entering_decision = [])
j3=F0&(j==3); n_j3=int(j3.sum()); Fsize=[int(F0.sum())-(n_j3 if jo[i]==3 else 0) for i in range(N-1)]
P('cones: investigation8_v6/out/04_cones.json -> entering_decision = [] (main classes Sat->Tue, Tue->Sat, Tue->Thu, Thu->Sat: cone = whole V0; q>=1: 7 vectors < threshold 8). No cone constraint is applied.')
P(f'j-rule (j_n=3 => j_(n+1)≠3) applies on {sum(1 for i in range(N-1) if jo[i]==3)} steps and removes {n_j3} states there')
fs=np.array(Fsize); P(f'|F(m_n)| over 1,748 steps: min={fs.min()} median={int(np.median(fs))} max={fs.max()} | distinct values: {sorted(set(Fsize))}')
inF=[bool(F0[(np.where((XX==X[i+1]).all(1)&(CC==C[i+1]))[0][0])]) and not (jo[i]==3 and jo[i+1]==3) for i in range(N-1)]
P('true state (x_{n+1},C_{n+1}) inside F(m_n):',sum(inF),'of',N-1,' NOTE: the envelope and the j-rule were read from these same 1,749 records (in-sample), so this containment is guaranteed by construction')
# walk-forward check of the envelope: learn envelope on the first 2/3, test containment on the last 1/3
cut=int(round(N*2/3)); tr=X[:cut]
lo=tr.min(0); hi=tr.max(0); seen=[set(tr[:,k].tolist()) for k in range(6)]
viol=[i for i in range(cut,N) if any(X[i,k] not in seen[k] for k in range(6))]
P(f'walk-forward envelope (values seen in first {cut} records, applied to last {N-cut}): records outside = {len(viol)} {[str(D[i]) for i in viol][:10]}')
# ---------------- Computation 3 ----------------
P('\n================ COMPUTATION 3: true m_{n+1} against the uniform reference on F(m_n) ================')
MF=MD[F0]; jF=j[F0]; nTF=nTD[F0]; isj3=(jF==3)
cen=MF.mean(0); dcF=np.abs(MF-cen).sum(1)
def prank(vals,v,mask=None):
    if mask is not None: vals=vals[mask]
    return (float((vals<v).sum())+0.5*float((vals==v).sum()))/len(vals)
dec=co.Counter(); dec_by=co.defaultdict(co.Counter); cdec=co.Counter(); ntdec=co.Counter(); leave=[0,0,0.0]
for i in range(N-1):
    mask=None if jo[i]!=3 else ~isj3
    dF=np.abs(MF-mo[i]).sum(1); d_obs=int(np.abs(mo[i+1]-mo[i]).sum())
    p=prank(dF,d_obs,mask); b=min(int(p*10),9); dec[b]+=1; dec_by['nT_n>0' if nTo[i]>0 else 'nT_n=0'][b]+=1; dec_by[SUB[i]][b]+=1
    pc=prank(dcF,float(np.abs(mo[i+1]-cen).sum()),mask); cdec[min(int(pc*10),9)]+=1
    pn=prank(nTF,int(nTo[i+1]),mask); ntdec[min(int(pn*10),9)]+=1
    if nTo[i]>0:
        tf=np.where((mo[i,:7].astype(np.int64)@Af.T)==bf)[0]
        obs_leave=bool(((mo[i+1,:7].astype(np.int64)@Af[tf].T)<bf[tf]).all())
        Fm=MF if mask is None else MF[mask]
        ref=float(((Fm[:,:7].astype(np.int64)@Af[tf].T)<bf[tf]).all(1).mean())
        leave[0]+=1; leave[1]+=obs_leave; leave[2]+=ref
P('percentile of L1(m_{n+1}, m_n) inside {L1(f, m_n): f ∈ F(m_n)}, counted in deciles 0..9 (uniform reference: equal counts ≈ 174.8 each):')
P('  all steps:',[dec[b] for b in range(10)])
for k in sorted(dec_by): P(f'  {k:22s}',[dec_by[k][b] for b in range(10)])
P('percentile of L1 distance of m_{n+1} to the centroid of F:',[cdec[b] for b in range(10)])
P('percentile of nT(m_{n+1}) inside {nT(f)}:',[ntdec[b] for b in range(10)])
P(f'edge: steps with nT(m_n)>0: {leave[0]} | m_(n+1) strictly inside all facets tight at m_n: {leave[1]} | reference (sum over steps of the share of F strictly inside those facets): {leave[2]:.1f}')
P('|F(m_n)| does not depend on nT(m_n): all hard constraints except the j-rule are static (same F0 at every step).')
P('nT of observed states:',dict(sorted(co.Counter(nTo.tolist()).items())),' | nT over F0:',dict(sorted(co.Counter(nTF.tolist()).items())))
# ---------------- Computation 4 ----------------
P('\n================ COMPUTATION 4: Δm by sub-class (nominal / added / replaced / shifted-regular) ================')
def egcd(a,b):
    x0,x1,y0,y1=1,0,0,1
    while b: q,a,b=a//b,b,a%b; x0,x1=x1,x0-q*x1; y0,y1=y1,y0-q*y1
    return x0,y0
def lattice_inv(vecs):
    piv={}
    for v in vecs:
        v=[int(t) for t in v]
        for c in range(len(v)):
            if v[c]==0: continue
            if c not in piv:
                if v[c]<0: v=[-t for t in v]
                piv[c]=v; break
            b=piv[c]; a,bb=b[c],v[c]; g=gcd(a,bb); x0,y0=egcd(a,bb)
            nb=[x0*s+y0*t for s,t in zip(b,v)]; nv=[(a//g)*t-(bb//g)*s for s,t in zip(b,v)]
            if nb[c]<0: nb=[-t for t in nb]
            piv[c]=nb; v=nv
    basis=[piv[c] for c in sorted(piv)]; r=len(basis)
    if r==0: return 0,[]
    # invariant factors via determinantal divisors (small r)
    from fractions import Fraction
    def det(M):
        M=[[Fraction(x) for x in row] for row in M]; n=len(M); d=Fraction(1)
        for c in range(n):
            p=next((k for k in range(c,n) if M[k][c]!=0),None)
            if p is None: return 0
            if p!=c: M[c],M[p]=M[p],M[c]; d=-d
            d*=M[c][c]
            for k in range(c+1,n):
                f=M[k][c]/M[c][c]; M[k]=[a-f*b for a,b in zip(M[k],M[c])]
        return int(d)
    dk=[1]
    for k in range(1,r+1):
        g=0
        for rs in it.combinations(range(r),k):
            for cs in it.combinations(range(len(basis[0])),k):
                g=gcd(g,det([[basis[a][b] for b in cs] for a in rs]))
                if g==dk[-1]: break
            if g==dk[-1]: break
        dk.append(g)
    return r,[dk[k]//dk[k-1] for k in range(1,r+1)]
dm=(mo[1:]-mo[:-1]).astype(np.int64)
groups=co.OrderedDict((g,[i for i in range(N-1) if SUB[i]==g]) for g in ['nominal','shifted:regular','shifted:added','shifted:replaced'])
nomlo=dm[groups['nominal']].min(0); nomhi=dm[groups['nominal']].max(0)
for g,ix in groups.items():
    if not ix: P(f'{g}: 0 transitions'); continue
    v=dm[ix]; r,inv=lattice_inv(v.tolist())
    L1=np.abs(v).sum(1)
    out=sum(1 for row in v if ((row<nomlo)|(row>nomhi)).any())
    P(f'{g:18s} n={len(ix):5d} lattice rank={r} invariant factors={inv} | Σ Δm = 0 on all: {bool((v.sum(1)==0).all())} | L1 min/median/max = {L1.min()}/{int(np.median(L1))}/{L1.max()} | coordinate ranges min={v.min(0).tolist()} max={v.max(0).tolist()} | steps outside the nominal coordinate box: {out}')
P('DONE')
