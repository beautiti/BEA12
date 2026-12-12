"""Open queries sh-2 and sh-3 of 14_DECISIONS_AUTOMATA.md.
sh-2: counters added_sofar / replaced_sofar reset at every AP1 block start (canonical cls); do (counters [+C_n, class, cls]) determine targets?
sh-3: AP1 clique lower bound when the v2 symbol is refined by one Hebrew-calendar parameter of date n+1 (the CAL inputs).
args: 06_records_full.csv 06_transitions_full.csv titi2_records.csv hebrew_timeline_S11.csv"""
import csv,sys,collections,importlib.util,numpy as np
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))); T=list(csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')))
canon=[r['cls'] for r in csv.DictReader(open(sys.argv[3])) if r['seg']=='S11']; H=list(csv.DictReader(open(sys.argv[4],encoding='utf-8-sig')))
assert all(h['civil_date']==r['date'] for h,r in zip(H,R))
gap=[int(R[t+1]['h'])>=7 for t in range(1748)]
print('== sh-2: counters reset at AP1 block starts (canonical cls), in-block steps only')
cnt=[];a=r_=0
for n in range(1749):
    if n==0 or gap[n-1]: a=r_=0
    a+=canon[n]=='added'; r_+=canon[n]=='replaced'; cnt.append((a,r_))
tg={'C_{n+1}':lambda t:T[t]['C_n1'],'dC':lambda t:T[t]['dC'],'j_{n+1}':lambda t:T[t]['j_n1']}
ks={'counters':lambda t:cnt[t],'counters+C_n':lambda t:(cnt[t],T[t]['C_n']),'counters+C_n+class+cls':lambda t:(cnt[t],T[t]['C_n'],T[t]['class'],canon[t+1])}
for kn,kf in ks.items():
    for tn,tf in tg.items():
        d=collections.defaultdict(set);c=collections.Counter()
        for t in range(1748):
            if gap[t]: continue
            k=kf(t); d[k].add(tf(t)); c[k]+=1
        print(f'  {kn:24s} -> {tn:8s}: contexts {len(d)}, repeated {sum(1 for k in d if c[k]>1)}, contradictory {sum(1 for k in d if len(d[k])>1)}')
print('== sh-3: AP1 clique with v2 (canonical cls) refined by one Hebrew parameter of date n+1')
import os; A4=os.path.join(os.path.dirname(os.path.abspath(__file__)),'a4_clique.py'); spec=importlib.util.spec_from_file_location('a4',A4)
src=open(spec.origin).read().split('# ---- controls ----')[0]
import types; m=types.ModuleType('a4'); sys_argv=sys.argv; sys.argv=[sys.argv[0],sys_argv[1],sys_argv[3]]
src=src.replace("run(lambda t:(R[t]['phi'],R[t+1]['h']),'v0 (phi_n,h_{n+1})')",'').replace("run(lambda t:(R[t]['weekday'],R[t+1]['weekday'],R[t+1]['h'],canon[t+1]),'v2 canonical cls')",'').replace("run(lambda t:(R[t]['weekday'],R[t+1]['weekday'],R[t+1]['h'],R[t+1]['cls']),'v2 comp1 cls')",'')
# (clique files are written by run(), one per parameter)
m.__dict__['__file__']=A4; exec(src,m.__dict__); sys.argv=sys_argv
for col in ['B_leap','B_year_kind','B_rosh_hashana_weekday','B_year_length','B_heb_month_no(Nisan=1)','B_metonic_year','B_heb_day']:
    m.run(lambda t,col=col:(R[t]['weekday'],R[t+1]['weekday'],R[t+1]['h'],canon[t+1],H[t+1][col]),'v2+'+col)
