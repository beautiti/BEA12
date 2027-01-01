import pandas as pd, numpy as np
from math import comb
DATA='/home/user/Mor99_titi2/angel33/data/stage2_colex_formal.csv'
SEGS=['S1','S2','S3','S4','S5','S6','S7','S8','S9','S10','S11']
def load():
    d=pd.read_csv(DATA)
    d['date']=pd.to_datetime(d['date'])
    X=np.sort(d[['Q','W','E','R','T','y']].values,axis=1)
    for i,c in enumerate(['x1','x2','x3','x4','x5','x6']): d[c]=X[:,i]
    d['C']=d['Abc']
    d['dow']=d.date.dt.dayofweek   # Mon=0 .. Sun=6
    d['h']=d.date.diff().dt.days
    d['n']=np.arange(len(d))
    return d
DOWN=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
def colex_rank(x):  # x sorted 1-based
    return sum(comb(x[k]-1,k+1) for k in range(6))

# ---------- Hebrew calendar (Dershowitz-Reingold, fixed = python ordinal) ----------
HEPOCH=-1373427
def _elapsed(y):
    me=(235*y-234)//19; parts=12084+13753*me; days=29*me+parts//25920
    if (3*(days+1))%7<3: days+=1
    return days
def _corr(y):
    a,b,c=_elapsed(y-1),_elapsed(y),_elapsed(y+1)
    if c-b==356: return 2
    if b-a==382: return 1
    return 0
def h_newyear(y): return HEPOCH+_elapsed(y)+_corr(y)
def h_leap(y): return (7*y+1)%19<7
def h_dlen(y): return h_newyear(y+1)-h_newyear(y)
def h_lastday(m,y):
    if m in (2,4,6,10,13): return 29
    if m==12 and not h_leap(y): return 29
    if m==8 and h_dlen(y)%10!=5: return 29
    if m==9 and h_dlen(y)%10==3: return 29
    return 30
def h_fixed(y,m,d):
    f=h_newyear(y)+d-1
    last=13 if h_leap(y) else 12
    if m<7:
        for mm in range(7,last+1): f+=h_lastday(mm,y)
        for mm in range(1,m): f+=h_lastday(mm,y)
    else:
        for mm in range(7,m): f+=h_lastday(mm,y)
    return f
import datetime as _dt
def holidays_for_greg_year(G):
    """returns dict date->name for Jewish/Israeli calendar days in Gregorian year G (and around)."""
    out={}
    for y in (G+3760,G+3761):
        adar=13 if h_leap(y) else 12
        L=[('RoshHashana1',7,1),('RoshHashana2',7,2),('YomKippur',7,10),('Sukkot',7,15),('SheminiAtzeret',7,22),
           ('Hanukkah1',9,25),('Purim',adar,14),('Pesach1',1,15),('Pesach7',1,21),('Shavuot',3,6),('TishaBav',5,9)]
        for nm,m,dd in L:
            f=h_fixed(y,m,dd)
            if nm=='TishaBav' and _dt.date.fromordinal(f).weekday()==5: f+=1
            out[f]=nm
        # Yom HaAtzmaut 5 Iyar with Israeli shift rules; Yom HaZikaron = day before
        f=h_fixed(y,2,5); wd=_dt.date.fromordinal(f).weekday()
        if wd==4: f-=1        # Fri -> Thu
        elif wd==5: f-=2      # Sat -> Thu
        elif wd==0 and G>=2004: f+=1   # Mon -> Tue
        out[f]='YomHaAtzmaut'; out[f-1]='YomHaZikaron'
    # eves (erev) of major holidays
    ev={}
    for f,nm in out.items():
        if nm in ('RoshHashana1','YomKippur','Sukkot','SheminiAtzeret','Pesach1','Pesach7','Shavuot'):
            ev[f-1]='Erev'+nm
    for f,nm in ev.items(): out.setdefault(f,nm)
    return {_dt.date.fromordinal(f):nm for f,nm in out.items()}
def holiday_table(y0=1967,y1=2027):
    H={}
    for G in range(y0,y1+1): H.update(holidays_for_greg_year(G))
    return H

# ---------- blocks: break at segment boundary or at an uncompensated empty nominal slot ----------
def blocks(d):
    R=pd.read_csv('/home/user/Mor99_titi2/angel33/limit/computations/time_offslot_pairing.csv',parse_dates=['date','emptied_slot'])
    SH=set(R[R.kind=='SHIFT'].emptied_slot); dates=set(d.date)
    SATSTART=pd.Timestamp('2000-07-08')
    nominal=lambda x: x.weekday()==1 if x<SATSTART else x.weekday() in (1,5)
    b=[0]
    for i in range(1,len(d)):
        a,c=d.date.iloc[i-1],d.date.iloc[i]
        brk = d.segment.iloc[i]!=d.segment.iloc[i-1]
        if not brk:
            for j in range(1,(c-a).days):
                x=a+pd.Timedelta(days=j)
                if nominal(x) and x not in dates and x not in SH: brk=True;break
        b.append(b[-1]+1 if brk else b[-1])
    return np.array(b)
