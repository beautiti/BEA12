# ניסוח דטרמיניסטי של חוק ההזזה: ערב D אסור אם D+1 הוא יום מועד (הערב הוא תחילת המועד). בדיקה לכל משטר
from common import *
from collections import Counter
import datetime as dt
d=load(); H=holiday_table(1967,2027)
MAJOR={'RoshHashana1','RoshHashana2','YomKippur','Sukkot','SheminiAtzeret','Pesach1','Pesach7','Shavuot','YomHaAtzmaut','TishaBav'}
def forbidden(D):
    q=D+dt.timedelta(days=1)
    return q in H and H[q] in MAJOR
SATSTART=pd.Timestamp('2000-07-08')
def nominal(day): return day.weekday()==1 if day<SATSTART else day.weekday() in (1,5)
R=pd.read_csv('time_offslot_pairing.csv',parse_dates=['date','emptied_slot'])
shifted=set(R[R.kind=='SHIFT'].emptied_slot.dt.date)
dates=set(d.date.dt.date)
print('seg | nominal slots that are forbidden evenings | of them: record kept on slot | shifted | left empty || records on forbidden evenings (any weekday)')
for s in SEGS:
    g=d[d.segment==s]; a,b=g.date.min(),g.date.max()
    if s!='S1': a=d.date[d.segment==SEGS[SEGS.index(s)-1]].max()+pd.Timedelta(days=1)
    days=[(a+pd.Timedelta(days=i)).date() for i in range((b-a).days+1)]
    fs=[D for D in days if nominal(pd.Timestamp(D)) and forbidden(D)]
    kept=[D for D in fs if D in dates]; sh=[D for D in fs if D in shifted]; em=[D for D in fs if D not in dates and D not in shifted]
    rf=[(D,H[D+dt.timedelta(days=1)]) for D in g.date.dt.date if forbidden(D)]
    print(s,len(fs),'|',len(kept),'|',len(sh),'|',len(em),'||',len(rf), rf[:8])
