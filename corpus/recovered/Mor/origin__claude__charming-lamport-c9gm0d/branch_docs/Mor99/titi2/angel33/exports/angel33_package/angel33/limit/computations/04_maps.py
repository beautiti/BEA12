# בדיקת משפחות העתקה על כל המערכת S1-S11: אחיד / לפי משטר / לפי בלוק (איפוס בפער) / לפי הקשר (h, יום, C_n)
# שפה: אלגברה מדויקת (gcd, דרגה מעל Q ו-GF(p), זיווג דו-צדדי, Berlekamp-Massey). אין הסתברות.
from common import *
from math import gcd
from fractions import Fraction
from collections import defaultdict, Counter
from itertools import product
d=load(); B=blocks(d); d['blk']=B
X=d[['x1','x2','x3','x4','x5','x6']].values.astype(int); C=d.C.values.astype(int)
NA=d.N_A.values; K=d.K.values; seg=d.segment.values; rk=d.rk if 'rk' in d else None
d['rk']=[colex_rank(r) for r in X]; d['z']=d.K*d.rk+d.C-1
# transitions n->n+1
T=[(i,i+1) for i in range(len(d)-1)]
inblk=[(i,j) for i,j in T if B[i]==B[j]]
inseg=[(i,j) for i,j in T if seg[i]==seg[j]]
dowc=lambda j: {1:'Tue',5:'Sat',3:'Thu'}.get(d.dow.iloc[j],'oth')
hh=d.h.fillna(0).astype(int).values
print('transitions: all',len(T),' within segment',len(inseg),' within block',len(inblk))
def say(*a): print(*a,flush=True)

# ---------------- A. determinism collisions (functional test) ----------------
say('\n== A. functional collisions: same state, different successor ==')
def collisions(keyf, pairs, outf):
    m=defaultdict(set); ex=defaultdict(list)
    for i,j in pairs:
        k=keyf(i,j); m[k].add(outf(j)); ex[k].append((str(d.date.iloc[i].date()),str(d.date.iloc[j].date())))
    bad=[(k,ex[k]) for k,v in m.items() if len(v)>1]
    return len(m),bad
for nm,kf in [('X_n',lambda i,j:(seg[i],tuple(X[i]))),('(X_n,C_n)',lambda i,j:(seg[i],tuple(X[i]),C[i])),
              ('(X_n,C_n,day_{n+1},h_{n+1})',lambda i,j:(seg[i],tuple(X[i]),C[i],dowc(j),hh[j]))]:
    for pn,pairs in [('in-segment',inseg),('in-block',inblk)]:
        nk,bad=collisions(kf,pairs,lambda j:(tuple(X[j]),C[j]))
        say(f'  state {nm:32s} {pn:10s}: distinct keys {nk}, contradictions {len(bad)}',[b[1] for b in bad])
# C alone with memory k: minimal k with no contradiction, per segment, with and without calendar input
say('\n  C alone: C_{n+1}=f(C_{n-k+1..n} [, day_{n+1}, h_{n+1}]) per segment, within blocks (reset at gaps)')
for s in SEGS:
    idx=np.where(seg==s)[0]
    if len(idx)<5: say('   ',s,'too short',len(idx)); continue
    res=[]
    for ctx in (False,True):
        for k in range(1,40):
            m=defaultdict(set); cnt=Counter()
            for j in idx:
                if j-k<0 or B[j-k]!=B[j]: continue
                key=tuple(C[j-k:j])+((dowc(j),hh[j]) if ctx else ())
                m[key].add(C[j]); cnt[key]+=1
            contra=sum(1 for v in m.values() if len(v)>1)
            if contra==0:
                rep=sum(1 for v in cnt.values() if v>1)
                res.append(f"{'with calendar' if ctx else 'C only'}: k*={k}, contexts={len(m)}, repeated contexts={rep}")
                break
    say('   ',s,'|'.join(res))

# ---------------- B. congruential generators ----------------
say('\n== B. affine congruential maps  v_{n+1} = a v_n + c (mod M) ==')
def g_consecutive(vals):  # gcd of t_{n+2}t_n - t_{n+1}^2 over consecutive run
    t=np.diff(np.array(vals,dtype=object)); G=0
    for a in range(len(t)-2): G=gcd(G,int(t[a+2]*t[a]-t[a+1]*t[a+1]))
    return G
def g_pairs(pairs):       # gcd of 2x2 determinants for arbitrary pairs (u->v), affine with same (a,c)
    if len(pairs)<3: return None
    u0,v0=pairs[0]; D=[(u-u0,v-v0) for u,v in pairs[1:]]; G=0
    for x in range(len(D)):
        for y in range(x+1,len(D)):
            G=gcd(G,int(D[x][1]*D[y][0]-D[y][1]*D[x][0]))
            if G==1: return 1
    return G
for var in ['z','rk']:
    v=d[var].values.astype(object)
    say(f'  [{var}] single generator for the whole system (consecutive, all 4557 transitions): G=',g_consecutive(list(v)),' max value',max(v))
    out=[]
    for s in SEGS:
        idx=np.where(seg==s)[0]; G=g_consecutive(list(v[idx])) if len(idx)>3 else None
        bl=[]
        for b in sorted(set(B[idx])):
            ib=np.where(B==b)[0]
            if len(ib)>3: bl.append(g_consecutive(list(v[ib])))
        out.append(f'{s}: seg G={G}, blocks G={bl}')
    say('   per segment / per block (reset):',' ; '.join(out))
    # context classes (F^h family and any context-dependent affine map): per (segment,h), per (segment, day)
    for cname,cf in [('h',lambda j:hh[j]),('day',lambda j:dowc(j)),('C_n',lambda j:C[j-1])]:
        res=[]
        for s in SEGS:
            cl=defaultdict(list)
            for i,j in inblk:
                if seg[i]==s: cl[cf(j)].append((v[i],v[j]))
            Gs={k:g_pairs(p) for k,p in cl.items() if len(p)>=3}
            res.append(f"{s}:"+','.join(f'{k}->{g}' for k,g in sorted(Gs.items(),key=lambda t:str(t[0]))))
        say(f'   [{var}] affine per (segment,{cname}) class within blocks, G per class:',' ; '.join(res))
# C alone mod K: exhaustive a,b in Z_K
say('\n  [C] C_{n+1} = a*C_n + b (mod K) exhaustive over a,b in Z_K (values C-1):')
for s in SEGS:
    idx=[(i,j) for i,j in inblk if seg[i]==s]; Kk=int(K[np.where(seg==s)[0][0]])
    best=0
    for a in range(Kk):
        for b in range(Kk):
            ok=sum(1 for i,j in idx if (a*(C[i]-1)+b)%Kk==C[j]-1)
            best=max(best,ok)
    # per-h version: best total if (a,b) may depend on h
    byh=defaultdict(list)
    for i,j in idx: byh[hh[j]].append((i,j))
    tot=0;allok=True
    for hv,pp in byh.items():
        bb=max(sum(1 for i,j in pp if (a*(C[i]-1)+b)%Kk==C[j]-1) for a in range(Kk) for b in range(Kk))
        tot+=bb; allok&=(bb==len(pp))
    say(f'   {s} K={Kk}: transitions {len(idx)}; max satisfied by one (a,b): {best}; with (a,b) per h: {tot}  -> exact solution exists: {best==len(idx)} / per-h: {allok}')

# ---------------- C. linear / affine maps on vectors: exact rank over Q, GF(p), GF(2) ----------------
def rank_mod(M,p):
    M=[ [int(x)%p for x in row] for row in M]; r=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        piv=None
        for i in range(r,len(M)):
            if M[i][c]: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],p-2,p)
        M[r]=[(x*inv)%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    return r
def rank_Q(M):
    M=[[Fraction(int(x)) for x in row] for row in M]; r=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        piv=None
        for i in range(r,len(M)):
            if M[i][c]!=0: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        for i in range(r+1,len(M)):
            if M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
def gf2rank(rows):
    basis={}  # pivot bit -> row
    r=0
    for v in rows:
        v=int(v)
        while v:
            p=v.bit_length()-1
            if p in basis: v^=basis[p]
            else: basis[p]=v; r+=1; break
    return r
def consistent(rankf, pairs, enc_in, enc_out):
    A=[enc_in(i)+[1] for i,j in pairs]; AB=[enc_in(i)+[1]+enc_out(j) for i,j in pairs]
    ra,rab=rankf(A),rankf(AB); return ra,rab,ra==rab
gap=lambda i:[X[i][0]-1]+[X[i][k+1]-X[i][k]-1 for k in range(5)]+[NA[i]-X[i][5]]
gapC=lambda i:gap(i)+[C[i]]
xC=lambda i:list(X[i])+[C[i]]
say('\n== C. affine maps v_{n+1} = A v_n + b ; consistency = rank[V|1] == rank[V|1|V\'] ==')
for fam,enc in [('x (6)',lambda i:list(X[i])),('(x,C) (7)',xC),('gap vector g (7)',gap),('(g,C) (8)',gapC)]:
    for field,rf in [('Q',rank_Q),('GF(2)',lambda M:rank_mod(M,2)),('GF(7)',lambda M:rank_mod(M,7)),('GF(37)',lambda M:rank_mod(M,37)),('GF(49->p=53)',lambda M:rank_mod(M,53))]:
        out=[]
        for s in SEGS:
            pp=[(i,j) for i,j in inblk if seg[i]==s]
            if len(pp)<2: out.append(f'{s}:n/a'); continue
            ra,rab,ok=consistent(rf,pp,enc,enc)
            out.append(f"{s}:{'SOLV' if ok else 'NO'}({ra}/{rab})")
        say(f'  {fam:18s} over {field:12s} one map per segment, within blocks:',' '.join(out))
# per-block maps (maximal freedom under reset) over Q for (x,C)
say('  (x,C) over Q, one affine map PER BLOCK:',' '.join(f"b{b}:{'SOLV' if ok else 'NO'}" for b in range(B.max()+1) for ra,rab,ok in [consistent(rank_Q,[(i,j) for i,j in inblk if B[i]==b],xC,xC)] if len([1 for i,j in inblk if B[i]==b])>=2))
# GF(2) indicator: bits of X in [1..N] plus one-hot C in [1..K]
say('\n  GF(2) affine on indicator vector (N_A bits of X + K bits one-hot C + 1):')
def ind(i): return sum(1<<(int(x)-1) for x in X[i]) | (1<<(int(NA[i])+int(C[i])-1))
for s in SEGS:
    pp=[(i,j) for i,j in inblk if seg[i]==s]
    if len(pp)<2: continue
    Nn=int(NA[pp[0][0]]); Kk=int(K[pp[0][0]]); W=Nn+Kk
    A=[(ind(i)<<1)|1 for i,j in pp]; AB=[(((ind(i)<<1)|1)<<W)|ind(j) for i,j in pp]
    # place inputs in high bits so rank of AB vs A comparable: rank(AB) counts full rows
    ra=gf2rank(A); rab=gf2rank(AB)
    say(f'   {s}: dim_in={W+1}, transitions={len(pp)}, rank[V|1]={ra}, rank[V|1|V\']={rab} -> {"SOLVABLE" if ra==rab else "NO SOLUTION"}')

# ---------------- D. IFS: x_{n+1} = T_{C_n}(x_n), T_c affine over Q ; and per (C_n,h) ----------------
say('\n== D. symbol-driven maps (IFS) x_{n+1} = T_{c}(x_n), c = C_n ; affine T_c over Q on x ==')
for s in SEGS:
    cl=defaultdict(list)
    for i,j in inblk:
        if seg[i]==s: cl[C[i]].append((i,j))
    res=[];bad=0;vac=0
    for c,pp in sorted(cl.items()):
        if len(pp)<=7: vac+=1; continue
        ra,rab,ok=consistent(rank_Q,pp,lambda i:list(X[i]),lambda j:list(X[j]))
        if not ok: bad+=1
    say(f'   {s}: symbols {len(cl)}; classes with <=7 pairs (affinely free, vacuous) {vac}; testable {len(cl)-vac}; inconsistent {bad}')

# ---------------- E. permutation action of S_N on 6-sets: x_{n+1} = pi(x_n) ----------------
say('\n== E. permutation maps: X_{n+1} = pi(X_n), pi in S_N (Unrank -> permutation -> Rank) ==')
def perm_exists(pairs,N):
    allowed=[]
    full=set(range(1,N+1))
    for a in range(1,N+1):
        S=set(full)
        for i,j in pairs:
            S &= set(X[j]) if a in X[i] else full-set(X[j])
            if not S: return False
        allowed.append(S)
    match={}
    def aug(a,seen):
        for b in allowed[a-1]:
            if b in seen: continue
            seen.add(b)
            if b not in match or aug(match[b],seen): match[b]=a; return True
        return False
    return all(aug(a,set()) for a in range(1,N+1))
def first_fail(pairs,N):
    # smallest prefix length at which no permutation exists
    lo,hi=1,len(pairs)
    if perm_exists(pairs,N): return None
    while lo<hi:
        m=(lo+hi)//2
        if perm_exists(pairs[:m],N): lo=m+1
        else: hi=m
    return lo
for cname,cf in [('none (one pi per segment)',lambda i,j:0),('h_{n+1}',lambda i,j:hh[j]),('day_{n+1}',lambda i,j:dowc(j)),('C_n',lambda i,j:C[i]),('(C_n,h_{n+1})',lambda i,j:(C[i],hh[j])),('(C_n,day_{n+1})',lambda i,j:(C[i],dowc(j)))]:
    out=[]
    for s in SEGS:
        Nn=int(NA[np.where(seg==s)[0][0]])
        cl=defaultdict(list)
        for i,j in inblk:
            if seg[i]==s: cl[cf(i,j)].append((i,j))
        nf=0; ff=[]
        for k,pp in cl.items():
            f=first_fail(pp,Nn)
            if f is not None: nf+=1; ff.append(f)
        out.append(f'{s}:{nf}/{len(cl)}' + (f'(min prefix {min(ff)})' if ff else ''))
    say(f'  context {cname:28s} classes with NO permutation / classes:',' '.join(out))
# whole-system single permutation of [1..49]
pp=[(i,j) for i,j in T]
say('  single pi in S_49 for all 4557 transitions: exists =',perm_exists(pp,49),' first failing prefix',first_fail(pp,49))

# ---------------- F. Berlekamp-Massey linear complexity over GF(p) ----------------
say('\n== F. shortest linear recurrence (Berlekamp-Massey) over GF(p) ==')
def bm(seq,p):
    s=[int(x)%p for x in seq]; Cc=[1];Bb=[1];L=0;m=1;b=1
    for n in range(len(s)):
        dlt=s[n]
        for i in range(1,L+1): dlt=(dlt+Cc[i]*s[n-i])%p
        if dlt==0: m+=1; continue
        coef=dlt*pow(b,p-2,p)%p; Tt=Cc[:]
        Cc=Cc+[0]*(len(Bb)+m-len(Cc))
        for i in range(len(Bb)): Cc[i+m]=(Cc[i+m]-coef*Bb[i])%p
        if 2*L<=n: L=n+1-L; Bb=Tt; b=dlt; m=1
        else: m+=1
    return L
for s in SEGS:
    idx=np.where(seg==s)[0]; Kk=int(K[idx[0]]); n=len(idx)
    ps=sorted({p for p in [2,3,5,7,11,13,37,41,43,47,53] if Kk%p==0} | {7,37})
    line=[f'C mod {p}: L={bm(list(C[idx]-1),p)}' for p in ps]
    line+= [f'x{k+1} mod 53: L={bm(list(X[idx,k]),53)}' for k in range(6)]
    say(f'   {s} (n={n}, n/2={n//2}):',', '.join(line))
say('   whole system C (raw values) mod 53: L=',bm(list(C),53),' n=',len(C))
