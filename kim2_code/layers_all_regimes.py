# |X_r|, |D_r|, |D_r after M4|, |Omega_r| for ALL 11 regimes, by DP. No enumeration.
import csv, collections
from functools import lru_cache
RAW='analysis_scripts/stage2_formal/stage2_colex_formal.csv'
X6=('Q','W','E','R','T','y')
rows=list(csv.DictReader(open(RAW,encoding='utf-8')))
reg=collections.OrderedDict()
for r in rows:
    s=r['segment']
    reg.setdefault(s,{'N_A':int(r['N_A']),'K':int(r['K']),'recs':[]})
    reg[s]['recs'].append((tuple(int(r[c]) for c in X6),int(r['Abc'])))

@lru_cache(None)
def binom(n,k):
    if k<0 or k>n or n<0: return 0
    r=1
    for i in range(min(k,n-k)): r=r*(n-i)//(i+1)
    return r

def layer(A,N_A,k=6):
    """f[j][v] = # valid j-prefixes with x_j = v, given allowed sets A[j]."""
    f=[[0]*(N_A+2) for _ in range(k+1)]
    for v in range(1,N_A+1): f[1][v]= 1 if v in A[0] else 0
    for j in range(2,k+1):
        pref=0
        for v in range(1,N_A+1):
            pref+=f[j-1][v-1]
            f[j][v]= pref if v in A[j-1] else 0
    return f

def counts(A,N_A,K,m4):
    f=layer(A,N_A)
    tot=sum(f[6][v] for v in range(1,N_A+1))
    if m4=='notin':
        # need dist of |x ∩ [1,K]|; for K=N_A it is always 6
        assert K==N_A
        om=tot*(K-6)
    else:
        jj={'x2':2,'x4':4,'x5':5}[m4]
        # H[p][v] = # ways to choose x_p<...<x_6, each x_q in A[q-1], all > v
        H=[[0]*(N_A+2) for _ in range(8)]
        for v in range(N_A+1): H[7][v]=1
        for p in range(6,jj,-1):
            acc=0
            for v in range(N_A,-1,-1):
                w=v+1
                if w<=N_A and w in A[p-1]: acc+=H[p+1][w]
                H[p][v]=acc
        om=0
        for v in range(1,N_A+1):
            if f[jj][v]: om+= f[jj][v]*H[jj+1][v]*min(v,K)
    return tot,om

M4={'S1':'notin','S2':'x2','S3':'notin','S4':'notin','S5':'notin','S6':'notin',
    'S7':'notin','S8':'notin','S9':'x5','S10':'x4','S11':'x4'}
print(f'{"משטר":<5}{"n":>5} {"N_A":>4}{"K":>4} {"|X_r|=C(N_A,6)":>16} {"|D_r|=|X|*K":>16} {"|D_r after M4|":>16} {"|X| M1&M2":>12} {"|Omega_r|":>16}')
tot_rows=[]
for s,d in reg.items():
    N_A,K,recs=d['N_A'],d['K'],d['recs']
    law=[set(range(k+1,N_A-6+k+2)) for k in range(6)]     # M1: x_k in [k, N_A-6+k]
    obs=[set(x[k] for x,_ in recs) for k in range(6)]      # M2: observed values only
    emp=[set(range(min(o),max(o)+1))-(set(range(min(o),max(o)+1))-o) for o in obs]
    emp=[law[k]&emp[k] for k in range(6)]
    tX,tO=counts(law,N_A,K,M4[s])
    eX,eO=counts(emp,N_A,K,M4[s])
    print(f'{s:<5}{len(recs):>5} {N_A:>4}{K:>4} {binom(N_A,6):>16,} {binom(N_A,6)*K:>16,} {tO:>16,} {eX:>12,} {eO:>16,}')
    tot_rows.append((s,len(recs),N_A,K,binom(N_A,6),binom(N_A,6)*K,tO,eX,eO))
print()
print('בדיקות שפיות מול מספרים שהוכחו בעבר ב-S11:')
s=[r for r in tot_rows if r[0]=='S11'][0]
print('  |X|=2,324,784 ', s[4]==2324784, '| |D|=16,273,488 ',s[5]==16273488,
      '| D after M4=16,263,286 ',s[6]==16263286, '| X M1&M2=2,317,180 ',s[7]==2317180,
      '| Omega=16,211,398 ',s[8]==16211398)
