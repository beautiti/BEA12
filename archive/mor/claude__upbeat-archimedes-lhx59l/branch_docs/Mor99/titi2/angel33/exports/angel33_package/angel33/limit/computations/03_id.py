# id על כל S1-S11: שני עידנים (YY*100+k ומונה מוחלט), איפוס שנתי, משוואת id-זמן, פאזה, הזרקות
from common import *
from collections import Counter
d=load()
SATSTART=pd.Timestamp('2000-07-08')
def nominal(day): return day.weekday()==1 if day<SATSTART else day.weekday() in (1,5)
sw=d.index[(d.id.diff()<-1000)][0]
print('era switch at row',sw,d.date[sw].date(),'id',d.id[sw-1],'->',d.id[sw],'segment',d.segment[sw])
A=d.iloc[:sw].copy(); B=d.iloc[sw:].copy()
# Era A: id = 100*(year mod 100) + k
A['yy']=A.id//100; A['k']=A.id%100
print('Era A: yy == year mod 100 for all rows:',(A.yy==A.date.dt.year%100).all())
A['rank_in_year']=A.groupby(A.date.dt.year).cumcount()+1
dif=A[A.k!=A.rank_in_year]
print('Era A rows where k != rank of record within calendar year:',len(dif))
print(dif[['date','id','k','rank_in_year','segment']].head(30).to_string())
# for year 1968 (starts in Sep) offset
for y,g in A.groupby(A.date.dt.year):
    off=set(g.k-g.rank_in_year)
    if off!={0}: print('  year',y,'offset k-rank:',sorted(off))
# does k count Tuesdays since Jan 1 (slot clock) ?
A['tue_index']=[sum(1 for i in range(1,(x-pd.Timestamp(x.year,1,1)).days+2) if (pd.Timestamp(x.year,1,1)+pd.Timedelta(days=i-1)).weekday()==1) for x in A.date]
print('Era A rows where k != (# Tuesdays from Jan 1 to date):',(A.k!=A.tue_index).sum())
print('records per calendar year (era A), and max k:',{int(y):(len(g),int(g.k.max())) for y,g in A.groupby(A.date.dt.year)})
# Era B: id = n - 575 ?
print('Era B: id increments exactly +1:',(B.id.diff().dropna()==1).all(),' id - row index constant:',set(B.id-B.n))
# id injective over whole system?
print('id values injective over all 4558 rows:',d.id.is_unique)
# Era B id-time equation: id_n - id_m = (#nominal slots in (t_m,t_n]) - (#empty nominal slots in (t_m,t_n]) + (#off-slot additions in (t_m,t_n])
R=pd.read_csv('time_offslot_pairing.csv',parse_dates=['date','emptied_slot'])
adds=set(R[R.kind=='ADD'].date)
dates=set(d.date)
t0=B.date.iloc[0]; i0=B.id.iloc[0]
allslots=[t0+pd.Timedelta(days=i) for i in range((d.date.max()-t0).days+1)]
S=np.cumsum([1 if nominal(x) else 0 for x in allslots]); idx={x:i for i,x in enumerate(allslots)}
SH=set(R[R.kind=='SHIFT'].emptied_slot); SR=set(R[R.kind=='SHIFT'].date)
E=np.cumsum([1 if (nominal(x) and x not in dates and x not in SH) else 0 for x in allslots])
Ad=np.cumsum([1 if x in adds else 0 for x in allslots])
SHs=np.cumsum([1 if x in SH else 0 for x in allslots]); SHr=np.cumsum([1 if x in SR else 0 for x in allslots])
ok=0;bad=[]
for r in B.itertuples():
    k=idx[r.date]; pred=i0+(S[k]-S[0])-(E[k]-E[0])+(Ad[k]-Ad[0])-(SHs[k]-SHs[0])+(SHr[k]-SHr[0])
    if pred==r.id: ok+=1
    else: bad.append((r.date.date(),r.id,pred))
print('Era B id-time equation id = id0 + #slots - #empty + #additions - #shifted-away slots + #shift records holds:',ok,'of',len(B),' first failures',bad[:5])
# phase invariant in Tue/Sat era: phi = (id + [Sat]) mod 2 ; changes counted
T=d[d.date>=SATSTART].copy(); T=T[T.dow.isin([1,5])]
T['phi']=(T.id+(T.dow==5).astype(int))%2
ch=(T.phi.diff().fillna(0)!=0).sum()
print('Tue/Sat era: records on Tue/Sat',len(T),' phase changes',ch,' phase per segment:',{s:dict(Counter(T[T.segment==s].phi)) for s in ['S8','S9','S10','S11']})
# era-switch location relative to regime boundaries
print('regime boundaries:',[(s,d[d.segment==s].date.min().date(),int(d[d.segment==s].id.iloc[0])) for s in SEGS])

# phase change law: between consecutive Tue/Sat records, phi changes iff (#additions + #empty slots in between) is odd
ok=0;tot=0;badp=[]
Tl=T.reset_index(drop=True)
for i in range(1,len(Tl)):
    a,b=Tl.date[i-1],Tl.date[i]
    if Tl.segment[i]!=Tl.segment[i-1] and False: pass
    nadd=sum(1 for x in d.date if a<x<b)  # all records strictly between (additions or shift records)
    nslot=sum(1 for j in range(1,(b-a).days) if nominal(a+pd.Timedelta(days=j)))
    pred=(nadd-nslot)%2
    act=int(Tl.phi[i]!=Tl.phi[i-1]); tot+=1
    if pred==act: ok+=1
    else: badp.append((a.date(),b.date()))
print('phase law (phi flips iff #records-between minus #nominal-slots-between is odd):',ok,'of',tot,badp[:5])
