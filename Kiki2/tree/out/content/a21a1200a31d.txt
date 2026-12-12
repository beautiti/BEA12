"""Audit of the inputs used by the automata files (Tomi1 c8, Tomi2 t2_c1*, T4/t4_*) against titi2.
args: records.csv (titi2, canonical) 06_records_full.csv (unified_units, used by Tomi2/T4) control_records.csv
Prints: class-rule agreement, phi convention, week anchor, AP1 block starts, and the reset-to-q0 conflict
under both conventions for the first record of a block."""
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1])))
U=list(csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')))
CR=list(csv.DictReader(open(sys.argv[3],encoding='utf-8-sig')))
S=[r for r in R if r['seg']=='S11']; assert len(S)==1749==len(U)
D=lambda s:dt.date.fromisoformat(s)
# 1. identical records?
same=sum(S[i]['date']==U[i]['date'] and S[i]['x']==U[i]['x'] and S[i]['C']==U[i]['C'] for i in range(1749))
print('1. records identical (date,x,C) titi2 vs 06_records_full:',same,'/1749')
# 2. class: unified cls vs records.csv cls (canonical) vs date-order rule (comp1 / Def 2.6 text)
nd={1,5}; A={}
weeks=co.OrderedDict()
for i,r in enumerate(S): weeks.setdefault(D(r['date'])-dt.timedelta(days=(D(r['date']).weekday()+2)%7),[]).append(i)
for w,ms in weeks.items():
    present={D(S[i]['date']).weekday() for i in ms if D(S[i]['date']).weekday() in nd}; miss=len(nd-present)
    off=[i for i in ms if D(S[i]['date']).weekday() not in nd]
    for i in ms:
        if D(S[i]['date']).weekday() in nd: A[i]='regular'
    for k,i in enumerate(off): A[i]='replaced' if k<miss else 'added'
canon=[r['cls'] for r in S]; uni=[r['cls'] for r in U]
print('2. class counts: canonical records.csv',dict(co.Counter(canon)),'| unified 06_records_full',dict(co.Counter(uni)),'| date-order (comp1)',dict(co.Counter(A.values())))
print('   unified vs canonical differ:',sum(canon[i]!=uni[i] for i in range(1749)),'| unified vs date-order differ:',sum(A[i]!=uni[i] for i in range(1749)))
dif=[(U[i]['date'],U[i]['weekday'],canon[i],uni[i]) for i in range(1749) if canon[i]!=uni[i]]
print('   differing records (date, weekday, canonical, unified):',dif)
# 3. phi convention and week anchor in unified
ph=co.Counter((U[i]['weekday'],U[i]['phi']) for i in range(1749)); print('3. unified phi convention (weekday->phi):',sorted(ph.items()),'| titi2 Def 2.1: Mon=0 -> Tue=1, Sat=5')
wk=sum(D(U[i]['week_start_Sat'])==D(U[i]['date'])-dt.timedelta(days=(D(U[i]['date']).weekday()+2)%7) for i in range(1749)); print('   week_start_Sat equals Saturday-anchored week (Def 2.5):',wk,'/1749')
# 4. AP1 blocks (h>=7) and the user's 5-gap variant (h>7)
h=[None]+[(D(S[i]['date'])-D(S[i-1]['date'])).days for i in range(1,1749)]
st7=[0]+[i for i in range(1,1749) if h[i]>=7]; st5=[0]+[i for i in range(1,1749) if h[i]>7]
print('4. AP1 block starts (h>=7):',st7,'| h:',[h[i] for i in st7[1:]]); print('   variant h>7 (GAPS=5):',st5,'-> merges across the two h=7 breaks:',[S[i]['date'] for i in st7 if i not in st5])
# 5. reset-to-q0 conflict. Convention A (Tomi1/Tomi2): first record of a block is given; first step = first in-block transition.
inp=lambda i:(U[i]['weekday'],int(U[i+1]['h']))   # v0 = (weekday_n, h_{n+1})
fa=[(S[s]['date'],inp(s),int(S[s+1]['C'])) for s in st7 if s+1<1749 and (s+1 not in st7)]
conf=[(a,b) for k,a in enumerate(fa) for b in fa[k+1:] if a[1]==b[1] and a[2]!=b[2]]
print('5A. reset q0, first record given: block-first steps',fa); print('    conflicting pairs (same first input, different first output):',len(conf),conf)
# Convention B (titi2 run2/06): q0 emits the first record of the block from the cross-block input (phi_{beg}, h_gap)
fb=[(S[s]['date'],(D(S[s]['date']).weekday(),h[s]),int(S[s]['C'])) for s in st7[1:]]
confb=[(a,b) for k,a in enumerate(fb) for b in fb[k+1:] if a[1]==b[1] and a[2]!=b[2]]
print('5B. reset q0 emits block-first record (input phi_beg,h_gap):',fb,'| conflicts within S11:',len(confb))
# 6. control_records.csv
dC=sum(CR[i]['C']!=U[i]['C'] for i in range(1749)); dx=sum(CR[i]['x']!=U[i]['x'] for i in range(1749)); dd=sum(CR[i]['date']!=U[i]['date'] for i in range(1749))
print('6. control_records.csv vs real: C differs',dC,'x differs',dx,'date differs',dd)
