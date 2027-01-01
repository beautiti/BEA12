"""Independent check of the CAL cliques (sh-3) and of the in-block counters (sh-2). Plain Python, no numpy.
args: 06_records_full.csv 06_transitions_full.csv titi2_records.csv hebrew_timeline_S11.csv out_dir
Clique check: for every pair of transition indices in the clique, walk forward inside both AP1 blocks with identical
input symbols (weekday_n, weekday_{n+1}, h, canonical cls_{n+1}, Hebrew parameter of n+1) until C_{n+1} differs.
Any pair where the inputs diverge or a block ends first = FAIL."""
import csv,sys,json,os,collections,datetime as dt
F06,FT,FR,FH,OUT=sys.argv[1:6]
R=list(csv.DictReader(open(F06,encoding='utf-8-sig'))); T=list(csv.DictReader(open(FT,encoding='utf-8-sig')))
canon=[r['cls'] for r in csv.DictReader(open(FR)) if r['seg']=='S11']; H=list(csv.DictReader(open(FH,encoding='utf-8-sig')))
D=[dt.date.fromisoformat(r['date']) for r in R]; h=[None]+[(D[i]-D[i-1]).days for i in range(1,1749)]
inblock=lambda t: t+1<1749 and h[t+1]<7
print('== sh-3: CAL cliques')
for col,k in [('B_leap',258),('B_year_kind',211),('B_rosh_hashana_weekday',190),('B_year_length',145),('B_heb_month_no(Nisan=1)',45),('B_metonic_year',48),('B_heb_day',31)]:
    Q=json.load(open(os.path.join(OUT,f'clique_v2+{col}_{k}.json')))
    inp=lambda t:(D[t].weekday(),D[t+1].weekday(),h[t+1],canon[t+1],H[t+1][col])
    bad=0
    for a in range(len(Q)):
        for b in range(a+1,len(Q)):
            s,u=Q[a],Q[b]; d=0
            while True:
                if not(inblock(s+d) and inblock(u+d)) or inp(s+d)!=inp(u+d): bad+=1; break
                if R[s+d+1]['C']!=R[u+d+1]['C']: break
                d+=1
    print(f'  {col:26s} clique {len(Q):3d} (distinct {len(set(Q))})  pairs {len(Q)*(len(Q)-1)//2:6d}  failed {bad}')
print('== sh-2: counters reset at AP1 starts, recomputed')
a=r=0; cnt=[]
for n in range(1749):
    if n==0 or h[n]>=7: a=r=0
    a+=canon[n]=='added'; r+=canon[n]=='replaced'; cnt.append((a,r))
d=collections.defaultdict(set); c=collections.Counter()
for t in range(1748):
    if h[t+1]>=7: continue
    key=(cnt[t],R[t]['C'],R[t]['weekday']+'→'+R[t+1]['weekday'],canon[t+1]); d[key].add(R[t+1]['C']); c[key]+=1
rep=[k for k in d if c[k]>1]; con=[k for k in rep if len(d[k])>1]
print(f'  key (counters, C_n, class, cls) -> C_(n+1): contexts {len(d)}, repeated {len(rep)}, contradictory {len(con)}')
ex=con[0]; print('  example contradictory context:',ex,'-> C_(n+1) values',sorted(d[ex]),'at transitions',[t for t in range(1748) if h[t+1]<7 and (cnt[t],R[t]['C'],R[t]['weekday']+'→'+R[t+1]['weekday'],canon[t+1])==ex][:6])
