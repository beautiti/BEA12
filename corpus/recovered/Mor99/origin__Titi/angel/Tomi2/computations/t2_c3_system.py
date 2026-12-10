# Tomi2 C3: whole-system (S1-S11) checks that Tomi1 did not run.
# Reuses Tomi1's exact-algebra library angel/Tomi1/computations/c6_lib.py (read-only import).
import sys,csv
from math import comb
from collections import defaultdict,Counter
sys.path.insert(0,sys.argv[2]); from c6_lib import load,lcg_gcd,qcg_G2,affine_consistent,gf2_affine,bm
rows=load(sys.argv[1])
print("rows",len(rows),"dates strictly increasing:",all(rows[i]['date']<rows[i+1]['date'] for i in range(len(rows)-1)))
# ---------- (1) repeated states over the whole file ----------
print("== (1) repeated states in S1..S11")
byxc=defaultdict(list); byx=defaultdict(list)
for i,r in enumerate(rows): byxc[(r['seg'],r['x'],r['C'])].append(i); byx[(r['seg'],r['x'])].append(i)
for k,v in byxc.items():
    if len(v)>1: print(" (x,C) repeated:",k,[(rows[i]['date'],rows[i]['id']) for i in v],"next states:",[(rows[i+1]['x'],rows[i+1]['C']) if i+1<len(rows) else None for i in v])
for k,v in byx.items():
    if len(v)>1:
        nx=[rows[i+1]['x'] if i+1<len(rows) and rows[i+1]['seg']==k[0] else None for i in v]
        print(" x repeated:",k,[rows[i]['date'] for i in v],"C:",[rows[i]['C'] for i in v],"next x:",nx,"-> autonomous x-map contradicted:",len(set(n for n in nx if n))>1)
gx=Counter(r['x'] for r in rows); print(" x values repeated across the whole file (any segments):",sum(1 for c in gx.values() if c>1))
# ---------- (2) uniform gap definition for all regimes ----------
# nominal slots per week from the time law: 1 slot (Tuesday) up to 2000-07-04, 2 slots (Tue+Sat) from 2000-07-08.
# h_nom = 7 (one slot) or 4 (two slots).  gap  <=>  floor(h/7) > floor(h_nom/7).
# For S11 (h_nom=4) this is h >= 7, exactly contract C003.
print("== (2) uniform gap definition: gap <=> floor(h/7) > floor(h_nom/7)")
def hnom(r): return 7 if r['date']<='2000-07-04' else 4
blocks=[]; cur=[rows[0]]
for i in range(1,len(rows)):
    r=rows[i]
    if r['seg']!=rows[i-1]['seg'] or r['h']//7 > hnom(r)//7: blocks.append(cur); cur=[r]
    else: cur.append(r)
blocks.append(cur)
gaps=[(rows[i-1]['date'],rows[i]['date'],rows[i]['h'],rows[i]['seg']) for i in range(1,len(rows)) if rows[i]['seg']==rows[i-1]['seg'] and rows[i]['h']//7>hnom(rows[i])//7]
print(" gaps inside segments:",len(gaps))
for g in gaps: print("  ",g)
print(" blocks (segment boundaries + gaps):",len(blocks))
P={7:7,8:11,10:11,39:41,40:41,42:43,45:47,49:53}
tested=0; rejected=0
for B in blocks:
    n=len(B); s=B[0]['seg']
    if n<6: print(f"  {s} {B[0]['date']}..{B[-1]['date']} records {n}: fewer than 6 records, no test"); continue
    z=[r['z'] for r in B]; rk=[r['rank'] for r in B]; K=B[0]['K']; N=B[0]['N']
    g1=lcg_gcd(z); g2=lcg_gcd(rk); q=qcg_G2(z) if n<=600 else qcg_G2(z[:600])
    bits=(comb(N,6)*K-1).bit_length()
    gfb,_=gf2_affine(z[:-1],z[1:],bits)
    A=[r['m'] for r in B[:-1]]; Bm=[r['m'] for r in B[1:]]
    aq,_=affine_consistent(A,Bm); a7,_=affine_consistent(A,Bm,7); a37,_=affine_consistent(A,Bm,37)
    L=bm([r['C']-1 for r in B],P[K])
    tested+=1
    rej = g1==1 and g2==1 and gfb==0 and aq<8 and a7<8 and a37<8 and 2*L>=n
    rejected+=rej
    print(f"  {s} {B[0]['date']}..{B[-1]['date']} records {n}: LCG gcd z {g1} rank {g2} | QCG G2 {q} | GF2 consistent bits {gfb}/{bits} | affine m Q/7/37 {aq}/{a7}/{a37} of 8 | BM GF({P[K]}) L {L} (ceil(n/2)={-(-n//2)}) | all rejected: {rej}")
print(" blocks tested",tested,"all families rejected in",rejected)
# ---------- (3) S11 under the 5-gap reading (reset only at h > 7) ----------
print("== (3) S11, reset only at the 5 transitions with h > 7 (user's list)")
S=[r for r in rows if r['seg']=='S11']
cuts=[0]+[i for i in range(1,len(S)) if S[i]['h']>7]+[len(S)]
for a,b in zip(cuts,cuts[1:]):
    B=S[a:b]; n=len(B)
    if n<6: print("  block",B[0]['date'],n,"records: no test"); continue
    z=[r['z'] for r in B]; A=[r['m'] for r in B[:-1]]; Bm=[r['m'] for r in B[1:]]
    print(f"  block {B[0]['date']}..{B[-1]['date']} records {n}: LCG gcd {lcg_gcd(z)} rank {lcg_gcd([r['rank'] for r in B])} | QCG G2 {qcg_G2(z[:600])} | GF2 {gf2_affine(z[:-1],z[1:],24)[0]}/24 | affine m Q/7/37 {affine_consistent(A,Bm)[0]}/{affine_consistent(A,Bm,7)[0]}/{affine_consistent(A,Bm,37)[0]} | BM GF7 L {bm([r['C']-1 for r in B],7)}")
