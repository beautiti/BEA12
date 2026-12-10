import csv,collections,statistics as st
R=list(csv.DictReader(open('records.csv')))
S=[r for r in R if r['seg']=='S11']
t=[int(r['t']) for r in S]; phi=[(int(r['t'])-1)%7 for r in S]   # Def 2.1
wsat=[tt-((p+2)%7) for tt,p in zip(t,phi)]   # Def 2.5: Sat start (phi Sat=5 -> (5+2)%7=0)
wtue=[tt-((p-1)%7) for tt,p in zip(t,phi)]   # Tuesday-anchored (Mor simplx/W2, joint_check, A7)
def runs(w):
    c=collections.Counter(w); return c
cs,ct=runs(wsat),runs(wtue)
print('S11 weeks Sat-anchored',len(cs),'Tue-anchored',len(ct))
print('week-size dist Sat',sorted(collections.Counter(cs.values()).items()),'Tue',sorted(collections.Counter(ct.values()).items()))
# pairs in same week under each
same_sat=sum(wsat[i]==wsat[i+1] for i in range(len(S)-1)); same_tue=sum(wtue[i]==wtue[i+1] for i in range(len(S)-1))
diff=sum((wsat[i]==wsat[i+1])!=(wtue[i]==wtue[i+1]) for i in range(len(S)-1))
print('consecutive pairs within same week: Sat',same_sat,'Tue',same_tue,'pairs classified differently',diff)
# 4_time_layer 4 equal blocks vs AP1 breaks
h=[t[i+1]-t[i] for i in range(len(S)-1)]
brk=[i for i in range(len(h)) if h[i]>=7]
print('AP1 break transitions (index n in S11):',brk)
BS=[(0,437),(437,874),(874,1311),(1311,len(S))]
print('equal blocks boundaries',[b for _,b in BS[:-1]],'-> none coincide with AP1 breaks' if not set(b-1 for _,b in BS[:-1])&set(brk) else 'some coincide')
print('AP1 blocks crossing equal-block boundaries:', [ (a,b) for a,b in BS])
