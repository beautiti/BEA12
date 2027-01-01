# hidden_15.py = source_hidden.py with ONLY these changes (mine): input paths -> this repo copy; R[:15], T[:14]; range(1748)->range(14)
import csv,collections
R=list(csv.DictReader(open('/home/user/Mor/branch_docs/Mor/serene-meitner-ufbwlj/unified_units/06_records_full.csv',encoding='utf-8-sig')))[:15]
T=list(csv.DictReader(open('/home/user/Mor/branch_docs/Mor/serene-meitner-ufbwlj/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))[:14]
a=r_=0;cnt=[]
for r in R:
    a+=r['cls']=='added'; r_+=r['cls']=='replaced'; cnt.append((a,r_))
print('counter states',len(set(cnt)))
targets={'C_{n+1}':lambda t:t['C_n1'],'ΔC':lambda t:t['dC'],'Δz mod 7':lambda t:t['dz_mod7'],'j_{n+1}':lambda t:t['j_n1'],'Q_{n+1}':lambda t:t['x_n1'].split()[0],'Y_{n+1}':lambda t:t['x_n1'].split()[5]}
keys={'מונים (a,r)':lambda n:cnt[n],'מונים + מחלקת מעבר + cls':lambda n:(cnt[n],T[n]['class'],T[n]['cls_n1']),'מונים + C_n':lambda n:(cnt[n],T[n]['C_n']),'מונים + C_n + מחלקה + cls':lambda n:(cnt[n],T[n]['C_n'],T[n]['class'],T[n]['cls_n1'])}
print('| מפתח | מטרה | הקשרים | הקשרים שחוזרים | מהם סותרים |'); print('|---|---|---|---|---|')
for kn,kf in keys.items():
    for tn,tf in targets.items():
        d=collections.defaultdict(set);c=collections.Counter()
        for n in range(14): k=kf(n); d[k].add(tf(T[n])); c[k]+=1
        rep=sum(1 for k in d if c[k]>1); bad=sum(1 for k in d if len(d[k])>1)
        print(f'| {kn} | {tn} | {len(d)} | {rep} | {bad} |')
# spacing between the 232 freezes and the 232 events
A=[int(t['n']) for t in T if t['in_dC0']=='1']; Bset=[int(t['n']) for t in T if t['in_abnormal_n1']=='1']
import bisect
Bs=sorted(Bset)
dist=collections.Counter()
for n in A:
    i=bisect.bisect_left(Bs,n); d=min(abs(n-Bs[j]) for j in (i-1,i) if 0<=j<len(Bs)); dist[min(d,10)]+=1
print('distance freeze->nearest event (10 = >=10):',sorted(dist.items()))
# freeze by transition class / nominal
print('freezes by nominal:',collections.Counter(T[n]['nominal'] for n in A),'by cls_n1:',collections.Counter(T[n]['cls_n1'] for n in A))
print('freezes by class:',collections.Counter(T[n]['class'] for n in A).most_common())
