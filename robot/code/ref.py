"""Reference infrastructure per titi2 (SYSTEM_MAP_FORMAL.md §2,§3,§8,§9). Input: records.csv from titi2 angel33/claude/out."""
import csv,datetime as dt,collections,json,sys
R=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'records.csv')))
for r in R:
    r['i']=int(r['i']);r['t']=int(r['t']);r['phi_col']=int(r['phi']); r['phi']=(int(r['t'])-1)%7   # Def 2.1 (Mon=0); the csv column 'phi' is t mod 7;r['C']=int(r['C']);r['j']=int(r['j'])
    r['x']=tuple(map(int,r['x'].split()));r['d']=dt.date.fromisoformat(r['date'])
    r['week']=r['t']-((r['phi']+2)%7)           # Def 2.5
W1={'S1','S2','S3','S4','S5','S6','S7'}
def events(n):  # AP1 events between record n and n+1
    a,b=R[n],R[n+1]; h=b['t']-a['t']; e=[]
    if a['seg']!=b['seg']: e.append('regime')
    if b['d']<=dt.date(1999,8,24) and b['d'].year!=a['d'].year: e.append('jan1')
    if b['week']!=a['week']: e.append('week')
    if (b['seg'] in W1 and h>=14) or (b['seg'] not in W1 and h>=7): 
        if a['seg']==b['seg']: e.append('break')
    return e
N=len(R); E=[events(n) for n in range(N-1)]
cnt=collections.Counter(k for e in E for k in e)
# check ZT1
zt1=sum((R[n]['phi']+R[n+1]['t']-R[n]['t'])%7==R[n+1]['phi'] for n in range(N-1))
# memory blocks (regime+break) vs counter blocks (+week,+jan1)
mem=[('regime' in e or 'break' in e) for e in E]
blocks=collections.Counter(); b=0; beg=[0]*N
for n in range(N):
    if n>0 and mem[n-1]: b+=1
    beg[n]=b
nb=collections.Counter((R[n]['seg'],beg[n]) for n in range(N))
perseg=collections.Counter(s for s,_ in nb)
s11=[n for n in range(N) if R[n]['seg']=='S11']
s11T=[n for n in s11[:-1]]
cross=[n for n in s11T if mem[n]]
wk=[n for n in s11T if 'week' in E[n]]
sizes=sorted(c for (s,_),c in nb.items() if s=='S11')
out=dict(records=N,transitions=N-1,ZT1=zt1,events=cnt,mem_blocks_total=len(nb),mem_blocks_per_regime=perseg,
 S11_records=len(s11),S11_transitions=len(s11T),S11_cross_block=len(cross),S11_in_block=len(s11T)-len(cross),S11_block_sizes=sizes,
 S11_week_events=len(wk),S11_counter_blocks=len(wk)+1,
 pooled_cross_regime=sum('regime' in e for e in E),
 hset_S11=sorted(collections.Counter(R[n+1]['t']-R[n]['t'] for n in s11T).items()))
print(json.dumps(out,default=str,indent=1))
json.dump(dict(beg=beg,mem=mem,events=E),open('ref_blocks.json','w'))
