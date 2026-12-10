# tomi1 computation C6: Part A = do the S11 rejections hold for all of S1-S11;
# Part B = execute the recommended mappings 3a.1-3a.3, 3b.1-3b.5. Exact arithmetic only.
import sys,csv; sys.path.insert(0,sys.argv[1])
from c6_lib import *
from collections import defaultdict
from itertools import permutations
R=load(sys.argv[2])
tr=[(R[i],R[i+1]) for i in range(len(R)-1) if R[i]['seg']==R[i+1]['seg']]  # within-segment transitions
segs=defaultdict(list)
for r in R: segs[r['seg']].append(r)
order=sorted(segs,key=lambda s:int(s[1:]))
def P(*a): print(*a); sys.stdout.flush()
S11=segs['S11']
# S11 extra calendar labels from 06_transitions_full.csv
T6=list(csv.DictReader(open(sys.argv[3],encoding='utf-8-sig')))
assert len(T6)==1748 and all(T6[n]['date_n']==S11[n]['date'] for n in range(1748))
cls=[t['cls_n1'] for t in T6]
cl=lambda a,b:(a['wd'],b['wd'],b['h']//7)
small=lambda M:[q for q in range(3,65) if M%q==0]
P("############ PART A: S11 rejections tested on every segment S1..S11")
P("A2 LCG/QCG on regime-adapted z=K*rank+C-1 and on rank (per segment)")
for s in order:
    X=segs[s]; z=[r['z'] for r in X]; rk=[r['rank'] for r in X]
    if len(X)<6: P(s,"records",len(X),"too short (undecidable)"); continue
    gz=lcg_gcd(z); gr=lcg_gcd(rk); G2=qcg_G2(z); G2r=qcg_G2(rk)
    sol=[(M,qcg_solvable_mod(z,M)) for M in small(G2)]
    P(s,"LCG gcd z",gz,"rank",gr,"| QCG G2 z",G2,"rank",G2r,"| small M>2 dividing G2(z) with solution:",[(M,v) for M,v in sol if v])
P("A3 GF(2) affine map on the b-bit binary vector of z (b = bitlength(|D_s|-1)), per segment")
for s in order:
    X=segs[s]
    if len(X)<6: continue
    b=(X[0]['N']*0+ (len(bin(X[0]['K']*__import__('math').comb(X[0]['N'],6)-1))-2))
    zs=[r['z'] for r in X[:-1]]; zt=[r['z'] for r in X[1:]]
    ok,rk=gf2_affine(zs,zt,b); P(s,"bits",b,"consistent output bits",ok,"of",b,"rank[v|1]",rk)
P("A4 affine m_{n+1}=A m_n+b over Q, GF(7), GF(37) (m = 8 gaps of sort(x+{C}) in [0,N_A])")
for s in order:
    X=segs[s]
    if len(X)<12: continue
    A=[r['m'] for r in X[:-1]]; B=[r['m'] for r in X[1:]]
    P(s,"Q",affine_consistent(A,B)[0],"GF7",affine_consistent(A,B,7)[0],"GF37",affine_consistent(A,B,37)[0],"(consistent coords of 8)")
P("A4b same, S11 split by 22 weekday classes and by Hebrew cls (classes with >=20 transitions)")
grp=defaultdict(list)
for n,(a,b) in enumerate(zip(S11,S11[1:])): grp[('c',cl(a,b))].append((a['m'],b['m'])); grp[('cls',cls[n])].append((a['m'],b['m']))
for k,v in sorted(grp.items(),key=lambda kv:-len(kv[1])):
    if len(v)>=20:
        A=[p[0] for p in v];B=[p[1] for p in v]
        P(k,len(v),"Q",affine_consistent(A,B)[0],"GF7",affine_consistent(A,B,7)[0],"GF37",affine_consistent(A,B,37)[0])
P("A8 id mod q (alone / with C_n) -> C_{n+1}: functional-dependency contradictions; S11 and all within-segment transitions of S1..S11")
for q in (2,3,7,14,49):
    for name,T in (("S11",[(a,b) for a,b in tr if a['seg']=='S11']),("S1-S11",tr)):
        k1=[a['id']%q for a,b in T]; k2=[(a['id']%q,a['C']) for a,b in T]; v=[b['C'] for a,b in T]
        P("q",q,name,"alone: contradicting keys",fd_contradictions(k1,v),"with C_n:",fd_contradictions(k2,v))
P("A7 cyclic calendar keys (weekday_n, weekday_n+1, h, C_n) -> C_{n+1}, all S1..S11")
for name,T in (("S11",[(a,b) for a,b in tr if a['seg']=='S11']),("S1-S11",tr)):
    k=[(a['wd'],b['wd'],b['h'],a['C']) for a,b in T]; v=[b['C'] for a,b in T]
    P(name,"contradicting keys / keys",fd_contradictions(k,v))
P("############ PART B: recommended mappings")
h=[b['h'] for a,b in zip(S11,S11[1:])]
cuts=[0]+[i for i in range(1,len(S11)) if h[i-1]>=7]+[len(S11)]
blocks=[S11[a:b] for a,b in zip(cuts,cuts[1:])]
P("3a.1 mappings that reset at every gap (C003: 7 reset transitions, 8 E_valid blocks)")
for Bk in blocks:
    n=len(Bk)
    if n<6: P(Bk[0]['date'],"records",n,"(no test possible: fewer than 6 records)"); continue
    z=[r['z'] for r in Bk]; c=[r['C']-1 for r in Bk]
    G2=qcg_G2(z); sol=[(M,qcg_solvable_mod(z,M)) for M in small(G2)]
    g2=gf2_affine(z[:-1],z[1:],24)[0]
    A=[r['m'] for r in Bk[:-1]]; B=[r['m'] for r in Bk[1:]]
    aq=affine_consistent(A,B)[0]; a7=affine_consistent(A,B,7)[0]; a37=affine_consistent(A,B,37)[0]
    P(Bk[0]['date'],"..",Bk[-1]['date'],"records",n,"LCG gcd",lcg_gcd(z),"QCG G2",G2,"QCG sol M>2",[x for x in sol if x[1]],"GF2 bits ok",g2,"/24","m-affine Q/7/37",aq,a7,a37,"/8","BM-GF7(C) L",bm(c,7))
P("3a.2 C separately from x")
pr={'S1':41,'S3':41,'S4':41,'S5':43,'S6':47,'S7':53,'S8':47,'S9':11,'S10':11,'S11':7}
for s in order:
    if s in pr: c=[r['C']-1 for r in segs[s]]; P(s,"BM over GF(%d) on C-1: length"%pr[s],len(c),"linear complexity",bm(c,pr[s]))
for s in order:
    X=segs[s]
    if len(X)<12: continue
    pairs=[(a['x'],b['x']) for a,b in zip(X,X[1:])]
    ex,emp=perm_exists(pairs,range(1,X[0]['N']+1))
    A=[a for a,b in pairs];B=[b for a,b in pairs]
    G=[(a['g'],b['g']) for a,b in zip(X,X[1:])]
    P(s,"x alone: permutation of [N_A] with s(x_n)=x_{n+1}:",ex,"(elements with empty candidate set:",emp,")",
      "| affine x over Q",affine_consistent(A,B)[0],"/6 GF37",affine_consistent(A,B,37)[0],"/6",
      "| affine gap vector g over Q",affine_consistent([a for a,b in G],[b for a,b in G])[0],"/7",
      "| coordinate permutation of g:",coordperm_exists(G,7)[0])
P("whole system, one permutation of [49] for all within-segment transitions of S1..S11:",perm_exists([(a['x'],b['x']) for a,b in tr],range(1,50)))
P("3a.3 F^{h_n}: generator advancing by days")
best=(0,None);best1=(0,None)
for p in permutations(range(7)):
    def pw(v,k):
        for _ in range(k): v=p[v]
        return v
    cnt=sum(pw(a['C']-1,b['h'])==b['C']-1 for a,b in zip(S11,S11[1:]))
    cnt1=sum(p[a['C']-1]==b['C']-1 for a,b in zip(S11,S11[1:]))
    if cnt>best[0]: best=(cnt,p)
    if cnt1>best1[0]: best1=(cnt1,p)
P("C_{n+1}=F^{h_n}(C_n), F in S7 (all 5040): max transitions satisfied",best,"of 1748; for F^1:",best1)
bestx=(0,None)
for a_ in range(1,37):
    for b_ in range(37):
        f=lambda v:((a_*(v-1)+b_)%37)+1
        def fh(x,k):
            for _ in range(k): x=tuple(f(v) for v in x)
            return tuple(sorted(x))
        cnt=sum(fh(a['x'],b['h'])==b['x'] for a,b in zip(S11,S11[1:]))
        if cnt>bestx[0]: bestx=(cnt,(a_,b_))
P("x_{n+1}=F^{h_n}(x_n), F in AGL(1,37) (1332 maps): max transitions satisfied",bestx,"of 1748")
for hh in (3,4):
    pairs=[(a['x'],b['x']) for a,b in zip(S11,S11[1:]) if b['h']==hh]
    P("necessary condition for F in S37: exists rho=F^%d with rho(x_n)=x_{n+1} on all %d transitions with h=%d:"%(hh,len(pairs),hh),perm_exists(pairs,range(1,38)))
P("3b.1 skew product T_b per base state b (one permutation of [37] / affine map on m per b)")
def perclass(keyf,label,minn=10):
    g=defaultdict(list)
    for n,(a,b) in enumerate(zip(S11,S11[1:])): g[keyf(n,a,b)].append((a,b))
    res=[]
    for k,v in g.items():
        if len(v)<minn: continue
        ex=perm_exists([(a['x'],b['x']) for a,b in v],range(1,38))[0]
        mq=affine_consistent([a['m'] for a,b in v],[b['m'] for a,b in v])[0] if len(v)>=12 else None
        s8=coordperm_exists([(a['m'],b['m']) for a,b in v],8)[0]
        res.append((len(v),k,ex,mq,s8))
    res.sort(key=lambda t:-t[0])
    P(label,": classes with >=%d transitions:"%minn,len(res),"| S37 exists in",sum(r[2] for r in res),"| affine-m over Q exists in",sum(1 for r in res if r[3]==8),"| S8 on m exists in",sum(r[4] for r in res))
    for r in res: P("   ",r)
perclass(lambda n,a,b:cl(a,b),"base b = (weekday_n, weekday_n+1, floor(h/7))")
perclass(lambda n,a,b:cls[n],"base b = Hebrew cls_{n+1} (regular/added/replaced)")
P("3b.2 IFS x_{n+1}=T_{C_n}(x_n)")
perclass(lambda n,a,b:a['C'],"symbol C_n")
P("3b.3 calendar-dependent permutations inside the simplex (Unrank->perm->Rank)")
perclass(lambda n,a,b:(cl(a,b),cls[n],a['C']),"key (class, cls, C_n)",minn=10)
P("3b.4 two base regimes: type I (K=N_A) vs type II (K<N_A), all 4,558 rows")
for typ,ss in (("I",['S1','S3','S4','S5','S6','S7','S8']),("II",['S2','S9','S10','S11'])):
    T=[(a,b) for a,b in tr if a['seg'] in ss]
    P("type",typ,"transitions",len(T),"one permutation of [49] for x:",perm_exists([(a['x'],b['x']) for a,b in T],range(1,50)),
      "| one permutation of [49] on the 7-set x+{C}:",perm_exists([(set(a['x'])|{a['C']},set(b['x'])|{b['C']}) for a,b in T],range(1,50)) if typ=="I" else "")
P("3b.5 encoding-invariant objects")
for name,T in (("S11",[(a,b) for a,b in tr if a['seg']=='S11']),("S1-S11",tr)):
    k=[(a['j'],a['wd'],b['wd'],b['h']) for a,b in T]; v=[b['j'] for a,b in T]
    k2=[(a['j'],a['C'],a['wd'],b['wd'],b['h']) for a,b in T]
    P(name,"j_{n+1} from (j_n, calendar):",fd_contradictions(k,v),"from (j_n,C_n,calendar):",fd_contradictions(k2,v))
