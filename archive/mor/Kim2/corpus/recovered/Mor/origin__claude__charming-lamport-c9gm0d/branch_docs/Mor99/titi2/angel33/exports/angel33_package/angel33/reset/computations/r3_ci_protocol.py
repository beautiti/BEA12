# FINAL PROTOCOL (user specification): conditional-independence test, permutation-controlled, for
# "time resets the state (x,C)". Whole system S1-S11.
#  H0 (reset of kind K): S_{n+1}=(x_{n+1},C_{n+1},m_{n+1}) is independent of S_n=(x_n,C_n,m_n) given (Omega_{n+1}, phi_{n+1}, h_n).
#  Null distribution: within each conditioning stratum, the "after" records are permuted among the transitions (P permutations, fixed seed).
#  Measures (before vs after): M1 shared values, M2 C kept, M3 j kept, M4 cell (j,edge) kept, M5 positions kept,
#   M6 distance ||u_{n+1}-u_n|| (u = m/(N_A-1)), M7 cos(Δu_{n-1}, Δu_n), M8 distance correlation dCor(u_n, u_{n+1}) (non-linear),
#   M9 mutual information I(C_n;C_{n+1}), M10 mutual information I(j_n;j_{n+1}).
#  p-value: two-sided, p = (1 + #{|null-mean| >= |obs-mean|}) / (1+P). Holm correction over the 10 measures within each class.
#  Power: z_expected = (per-transition effect observed in class 'none') * n_eff / sd_null(class). Adequate if >= 2.8 (≈80% at 5%).
import csv,sys,datetime as dt,collections as co,math,random
import numpy as np
from pyluach import dates as hd
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R); P=int(sys.argv[2]) if len(sys.argv)>2 else 999
D=[dt.date.fromisoformat(r['date']) for r in R]; T=[d.toordinal() for d in D]; PH=[d.weekday() for d in D]
X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]; XS=[set(x) for x in X]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; S=[r['segment'] for r in R]
J=[sum(v<C[n] for v in X[n]) for n in range(N)]; E=[C[n] in XS[n] for n in range(N)]
def uvec(n):
    y=sorted(list(X[n])+[C[n]]); v=[y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[NA[n]-y[6]]; return np.array(v,float)/(NA[n]-1)
U=np.array([uvec(n) for n in range(N)])
WEEKLY={'S1','S2','S3','S4','S5','S6','S7'}
HEBY=[hd.GregorianDate.from_pydate(d+dt.timedelta(days=1)).to_heb().year for d in D]
def make_kind(gw=14,g2=7,year='civil',week='hebrewB'):
    def wk(d):
        off={'hebrewB':(d.weekday()+2)%7,'sun':(d.weekday()+1)%7,'mon':d.weekday()}[week]; return d-dt.timedelta(days=off)
    def kind(n):
        h=T[n+1]-T[n]
        if S[n]!=S[n+1]: return 'B'
        if (S[n] in WEEKLY and h>=gw) or (S[n] not in WEEKLY and h>=g2): return 'G'
        if year=='civil' and D[n+1].year!=D[n].year and D[n+1]<dt.date(1999,8,31): return 'Y'
        if year=='hebrew' and HEBY[n+1]!=HEBY[n]: return 'Y'
        if wk(D[n+1])!=wk(D[n]): return 'W'
        return 'none'
    return kind
def stratum(n,kd):
    if kd in ('none','W'): return (S[n+1],PH[n+1],T[n+1]-T[n])
    if kd in ('G','Y'): return (S[n+1],)
    return ('B',)
def mi(a,b):
    n=len(a); ca=co.Counter(a); cb=co.Counter(b); cab=co.Counter(zip(a,b))
    return sum(c/n*math.log((c*n)/(ca[x]*cb[y])) for (x,y),c in cab.items())
def dcenter(M):
    return M-M.mean(0)-M.mean(1)[:,None]+M.mean()
def measures(tr,aft,Abef=None,Bfull=None):
    # tr: list of n ; aft: list of after-indices (same length)
    m=[0.0]*10
    m[0]=sum(len(XS[n]&XS[a]) for n,a in zip(tr,aft))
    m[1]=sum(C[n]==C[a] for n,a in zip(tr,aft))
    m[2]=sum(J[n]==J[a] for n,a in zip(tr,aft))
    m[3]=sum((J[n],E[n])==(J[a],E[a]) for n,a in zip(tr,aft))
    m[4]=sum(sum(X[n][k]==X[a][k] for k in range(6)) for n,a in zip(tr,aft))
    du=U[aft]-U[tr]; m[5]=float(np.linalg.norm(du,axis=1).sum())
    cs=0.0
    for i,(n,a) in enumerate(zip(tr,aft)):
        if n-1>=0 and S[n-1]==S[n]:
            p=U[n]-U[n-1]; q=U[a]-U[n]; npn=np.linalg.norm(p)*np.linalg.norm(q)
            if npn>0: cs+=float(p@q/npn)
    m[6]=cs
    if Abef is not None:
        idx=np.array([pos[a] for a in aft]); Bm=Bfull[np.ix_(idx,idx)]
        dcov=(Abef*Bm).mean(); m[7]=dcov/math.sqrt(VA*(Bm*Bm).mean()) if VA>0 else 0.0
    m[8]=mi([C[n] for n in tr],[C[a] for a in aft]); m[9]=mi([J[n] for n in tr],[J[a] for a in aft])
    return m
NAMES=['M1 shared values','M2 C kept','M3 j kept','M4 cell(j,edge) kept','M5 positions kept','M6 distance |Δu|','M7 cos(Δu_{n-1},Δu_n)','M8 dCor(u_n,u_{n+1})','M9 MI(C_n;C_{n+1})','M10 MI(j_n;j_{n+1})']
def run(kd,tr,rng,P,label):
    global pos,VA
    # conditioning strata and effective n
    st=co.defaultdict(list)
    for n in tr: st[stratum(n,kd)].append(n)
    eff=[n for v in st.values() if len(v)>=2 for n in v]
    if len(eff)<2: return None
    tr=eff; aft=[n+1 for n in tr]
    # dCor matrices: A from before-states, B from after-states (distance matrices, double centred)
    Ub=U[tr]; Ua=U[aft]
    A=dcenter(np.linalg.norm(Ub[:,None,:]-Ub[None,:,:],axis=2)); VA=(A*A).mean()
    Bfull=dcenter(np.linalg.norm(Ua[:,None,:]-Ua[None,:,:],axis=2)); pos={a:i for i,a in enumerate(aft)}
    obs=measures(tr,aft,A,Bfull)
    groups=co.defaultdict(list)
    for i,n in enumerate(tr): groups[stratum(n,kd)].append(i)
    null=np.zeros((P,10))
    for p in range(P):
        perm=list(aft)
        for g in groups.values():
            vals=[aft[i] for i in g]; rng.shuffle(vals)
            for i,v in zip(g,vals): perm[i]=v
        null[p]=measures(tr,perm,A,Bfull)
    mu=null.mean(0); sd=null.std(0,ddof=1)
    pv=[(1+int((np.abs(null[:,k]-mu[k])>=abs(obs[k]-mu[k])-1e-12).sum()))/(1+P) for k in range(10)]
    # Holm
    order=sorted(range(10),key=lambda k:pv[k]); holm=[None]*10; run_max=0
    for r,k in enumerate(order): run_max=max(run_max,min(1,(10-r)*pv[k])); holm[k]=run_max
    return dict(kd=kd,label=label,n_all=None,n_eff=len(tr),strata=len(groups),obs=obs,mu=mu,sd=sd,p=pv,holm=holm)
def report(res,ref=None):
    if res is None: print('   (no stratum with >=2 transitions: no permutation possible -> UNTESTABLE)'); return
    print(f"   n_eff={res['n_eff']} strata={res['strata']} permutations={P}")
    for k in range(10):
        z=(res['obs'][k]-res['mu'][k])/res['sd'][k] if res['sd'][k]>0 else float('nan')
        pw=''
        if ref is not None and res['sd'][k]>0:
            eff_none=(ref['obs'][k]-ref['mu'][k])/ref['n_eff']; zexp=abs(eff_none*res['n_eff']/res['sd'][k]); pw=f" | power z_expected(if same dependence as 'none')={zexp:.2f} {'ADEQUATE' if zexp>=2.8 else 'LOW'}"
        print(f"   {NAMES[k]:28s} obs={res['obs'][k]:12.4f} null_mean={res['mu'][k]:12.4f} z={z:+6.2f} p={res['p'][k]:.4f} holm={res['holm'][k]:.4f}{pw}")
rng=random.Random(12345)
print('========== MAIN RUN (default thresholds: G weekly h>=14 / two-slot h>=7 ; Y civil 1-Jan before 1999-08-31 ; W Hebrew week B) ==========')
kind=make_kind(); KD=[kind(n) for n in range(N-1)]
cls={k:[n for n in range(N-1) if KD[n]==k] for k in ('none','W','Y','G','B')}
print('class sizes:',{k:len(v) for k,v in cls.items()})
res={}
for k in ('none','W','Y','G','B'):
    print(f"\n-- class {k} (conditioning: {'(regime, φ_{n+1}, h_n)' if k in ('none','W') else '(regime)' if k in ('G','Y') else 'none possible: every B joins a different pair of regimes'})")
    res[k]=run(k,cls[k],rng,P,'main'); report(res[k],res['none'] if k!='none' else None)
print('\n========== SENSITIVITY TO THRESHOLDS (P=%d) =========='%P)
for lab,kw,kd in [('G weekly h>=8 / two-slot h>=5',dict(gw=8,g2=5),'G'),('G weekly h>=9 / two-slot h>=6',dict(gw=9,g2=6),'G'),
                  ('G weekly h>=21 / two-slot h>=9',dict(gw=21,g2=9),'G'),('Y = Hebrew new year (version B)',dict(year='hebrew'),'Y'),
                  ('W = civil week starting Sunday',dict(week='sun'),'W'),('W = civil week starting Monday',dict(week='mon'),'W')]:
    kf=make_kind(**kw); tr=[n for n in range(N-1) if kf(n)==kd]
    print(f"\n-- {lab}: class {kd} size={len(tr)}"); r=run(kd,tr,rng,P,lab); report(r,res['none'])
print('DONE')
