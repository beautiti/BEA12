# Hebrew-date convention per regime: version A (Hebrew date = civil date) vs version B (civil date + 1). Yom Tov (Israel) and Shabbat counts.
import csv,sys,datetime as dt,collections as co
from pyluach import dates as hd
R=list(csv.DictReader(open(sys.argv[1])))
seg=co.OrderedDict()
for r in R: seg.setdefault(r['segment'],[]).append(dt.date.fromisoformat(r['date']))
for s,ds in seg.items():
    out=[]
    for name,off in (('A',0),('B',1)):
        yt=[d for d in ds if hd.GregorianDate.from_pydate(d+dt.timedelta(days=off)).to_heb().festival(israel=True,include_working_days=False)]
        sb=[d for d in ds if (d+dt.timedelta(days=off)).weekday()==5]
        out.append(f"{name}: yomtov={len(yt)} shabbat={len(sb)}")
    print(f"{s}| "+' | '.join(out))
print('DONE')
