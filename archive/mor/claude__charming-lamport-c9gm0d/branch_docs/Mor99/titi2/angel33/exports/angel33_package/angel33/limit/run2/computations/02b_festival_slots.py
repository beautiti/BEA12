# 02b: לכל משטר ולכל חג: ימי משבצת נומינלית (בטווח המשטר) שבהם התאריך העברי בגרסה B הוא יום טוב -- האם יש בהם רשומה?
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from collections import defaultdict
from pyluach import dates

R = load()
one = datetime.timedelta(days=1)
days_with = {r['date'] for r in R}
for var, off in [('B', one), ('A', datetime.timedelta(0))]:
    print(f'=== variant {var} (israel=True) ===')
    for s in SEGS:
        rs = [r for r in R if r['seg'] == s]
        d0, d1 = rs[0]['date'], rs[-1]['date']
        nom = nominal_slots(s)
        tab = defaultdict(lambda: [0, 0])
        d = d0
        while d <= d1:
            if d.weekday() in nom:
                f = dates.HebrewDate.from_pydate(d + off).festival(israel=True, include_working_days=False)
                if f:
                    tab[f][0] += 1
                    if d in days_with: tab[f][1] += 1
            d += one
        tot = sum(v[0] for v in tab.values()); held = sum(v[1] for v in tab.values())
        print(f'  {s}: nominal-slot days on yom-tov={tot}, of them with a record={held}; per festival (slots,held):',
              {k: tuple(v) for k, v in sorted(tab.items())})
# ימי משבצת נומינלית ללא רשומה (בתוך משטר): מה הם בגרסה B
print('\n=== nominal-slot days with no record (inside each regime), classified by variant-B festival / other ===')
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    d0, d1 = rs[0]['date'], rs[-1]['date']
    nom = nominal_slots(s)
    miss = []
    d = d0
    while d <= d1:
        if d.weekday() in nom and d not in days_with:
            f = dates.HebrewDate.from_pydate(d + one).festival(israel=True, include_working_days=False)
            fa = dates.HebrewDate.from_pydate(d).festival(israel=True, include_working_days=False)
            miss.append((str(d), f or '-', fa or '-'))
        d += one
    fb = sum(1 for m in miss if m[1] != '-'); fa_ = sum(1 for m in miss if m[2] != '-')
    print(f'  {s}: missing nominal-slot days={len(miss)}, festival under B={fb}, festival under A={fa_}, neither={sum(1 for m in miss if m[1]=="-" and m[2]=="-")}')
    for m in miss: print('     ', m)
done()
