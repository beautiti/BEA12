"""C__05_TABLES_duplicates_contradictions_versions_coverage.md — checks on raw / full count.
(1) |D_eff| under spec thresholds vs R1 thresholds as written in §ג/T2-3 (E3 R>=Abc and E5 y>=11 kept in both — my assumption, not stated for R1);
(2) M-B146 core K on S1–S11 ("האובייקט הוא בסיס השעון ℤ/7×H על S1–S11"), base point (weekday, day-gap into record) — my reading;
(3) T2-18 Tue→Sat 571 vs 573; (4) T2-41 first S11 record."""
import csv, datetime as dt, itertools as it, collections as co
def maxrun(x):
    best=cur=1
    for a,b in zip(x,x[1:]):
        cur=cur+1 if b==a+1 else 1; best=max(best,cur)
    return best
spec=r1=0
for x in it.combinations(range(1,38),6):
    Q,W,E,R,T,y=x; s=sum(x)
    base_spec = Q<=23 and y>=11 and (T-Q>4 and y-W>4) and 41<=s<=182
    base_r1   = Q<=24 and y>=11 and maxrun(x)<=5 and 39<=s<=187
    for a in range(1,8):
        if R>=a:
            if base_spec and a not in (R,T,y): spec+=1
            if base_r1 and a not in (T,y): r1+=1
print('|D_eff| spec',spec,'| R1',r1,'(source: 16,202,683 / 16,242,723)')
A=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in A: r['d']=dt.date.fromisoformat(r['date'])
A.sort(key=lambda r:r['d'])
S11=[r for r in A if r['segment']=='S11']
def core(R,lab):
    n=len(R); b=[None]+[(R[i]['d'].strftime('%a'),(R[i]['d']-R[i-1]['d']).days) for i in range(1,n)]
    K={('Tue',3),('Sat',4)}; fr=[i for i in range(1,n-1) if b[i] in K]
    print('M-B146',lab,'from K',len(fr),'leaving',sum(b[i+1] not in K for i in fr),'(source 1,640 / 243)')
core(A,'S1–S11 (all 4,558, chronological)')
segs=co.OrderedDict()
for r in A: segs.setdefault(r['segment'],[]).append(r)
tot=[0,0]
for s,R in segs.items():
    n=len(R); b=[None]+[(R[i]['d'].strftime('%a'),(R[i]['d']-R[i-1]['d']).days) for i in range(1,n)]
    fr=[i for i in range(1,n-1) if b[i] in {('Tue',3),('Sat',4)}]; tot[0]+=len(fr); tot[1]+=sum(b[i+1] not in {('Tue',3),('Sat',4)} for i in fr)
print('M-B146 within segments summed: from K',tot[0],'leaving',tot[1])
ts=[(b['d']-a['d']).days for a,b in zip(S11,S11[1:]) if a['d'].strftime('%a')=='Tue' and b['d'].strftime('%a')=='Sat']
print('T2-18 Tue→Sat in S11: all',len(ts),'| h=4 only',ts.count(4),'| h>=7',sum(h>=7 for h in ts))
print('T2-41 first S11 record',S11[0]['date'],S11[0]['id'],'| any record 2011-03-02..04:',[r['date'] for r in A if '2011-03-02'<=r['date']<='2011-03-04'])
# (5) verifier appendix: |S| formula; images of (x,C)->m with >1 preimage; R1 per-filter violations (on D, E2..E7)
from math import comb
print('|S| formula C(37,7)-C(30,7)+7·C(36,5) =',comb(37,7)-comb(30,7)+7*comb(36,5),'| C(43,7)-C(36,7) =',comb(43,7)-comb(36,7))
cnt=co.Counter()
v=co.Counter()
for x in it.combinations(range(1,38),6):
    Q,W,E,R,T,y=x; s=sum(x); mr=maxrun(x)
    for a in range(1,8):
        yy=sorted(x+(a,)); cnt[(yy[0]-1,)+tuple(yy[i]-yy[i-1] for i in range(1,7))]+=1
        if a in (T,y): v['E2']+=1
        if not R>=a: v['E3']+=1
        if not Q<=24: v['E4']+=1
        if not y>=11: v['E5']+=1
        if not mr<=5: v['E6']+=1
        if not 39<=s<=187: v['E7']+=1
print('|S|',len(cnt),'| images with >1 preimage',sum(c>1 for c in cnt.values()),'| R1 violations on D',dict(v),'(source 644/10,202/12,012/1,470/224/14,196)')
# (6) T6 chain 2.7 Erdős–Szekeres on z (my reading: sequence = z_t of S11), chain 3.4 coupling
import bisect
rk=lambda x: sum(comb(x[k]-1,k+1) for k in range(6))
Z=[7*rk(sorted(int(r[c]) for c in 'Q W E R T y'.split()))+int(r['Abc'])-1 for r in S11]
def lis(s):
    t=[]
    for v in s:
        i=bisect.bisect_left(t,v); t[i:i+1]=[v]
    return len(t)
print('LIS(z)',lis(Z),'LDS(z)',lis([-v for v in Z]),'(source 74·79 = 5,846)')
print('7·|Δ_eff| − |D_eff| =',7*2318040-16202683,'(source 23,597)')
