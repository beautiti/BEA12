# בדיקה צולבת: לוח עברי מחושב (common.py) מול hebrew_holidays_verified.csv מהמאגר
import pandas as pd, datetime as dt
from common import holiday_table
H=holiday_table(2009,2027)
r=pd.read_csv('/tmp/claude-0/-home-user/f0d4c273-e71d-5e59-9e5d-cefa81a3b117/scratchpad/limit/hol_repo.csv')
r['d']=pd.to_datetime(r['civil_date']).dt.date
key={'RoshHashana1':'ראש השנה','YomKippur':'יום כיפור','Sukkot':'סוכות','SheminiAtzeret':'שמיני עצרת','Pesach1':'פסח','Shavuot':'שבועות','Purim':'פורים','YomHaAtzmaut':'יום העצמאות','TishaBav':'תשעה באב','Hanukkah1':'חנוכה'}
ok=bad=0
for d0,nm in sorted(H.items()):
    if nm not in key or d0.year<2010 or d0>max(r.d): continue
    row=r[r.d==d0]
    txt=' '.join(row.fillna('').astype(str).values.ravel())
    hit=key[nm].split()[0] in txt or (nm=='SheminiAtzeret' and 'שמחת' in txt) or (nm=='YomKippur' and 'כיפור' in txt)
    if hit: ok+=1
    else:
        bad+=1; print('MISMATCH',d0,nm,'|',txt[:120])
print('matched',ok,'mismatched',bad)
