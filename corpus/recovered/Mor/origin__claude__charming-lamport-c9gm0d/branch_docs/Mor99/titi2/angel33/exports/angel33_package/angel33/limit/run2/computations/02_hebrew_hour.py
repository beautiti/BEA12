# 02: השעה והלוח העברי על כל S1–S11: גרסה A (התאריך) מול גרסה B (התאריך + יום), יום טוב, שבת
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from collections import Counter
from pyluach import dates

R = load()


def fest(d, israel, working=False):
    return dates.HebrewDate.from_pydate(d).festival(israel=israel, include_working_days=working)


one = datetime.timedelta(days=1)
print('variant | israel | per-segment yom-tov counts | total')
for var in ['A', 'B']:
    for israel in [True, False]:
        per = Counter()
        lst = []
        for r in R:
            d = r['date'] + (one if var == 'B' else datetime.timedelta(0))
            f = fest(d, israel)
            if f:
                per[r['seg']] += 1
                lst.append((r['seg'], str(r['date']), f))
        print(var, israel, {s: per[s] for s in SEGS}, sum(per.values()))
        if var == 'B' and israel:
            LB = lst
        if var == 'A' and israel:
            LA = lst
print('\nS1–S5 vs S6–S11 sizes:', sum(1 for r in R if r['seg'] in ('S1','S2','S3','S4','S5')),
      sum(1 for r in R if r['seg'] not in ('S1','S2','S3','S4','S5')))
print('\nVariant B (israel) yom-tov records:')
for x in LB: print('  ', x)
print('\nVariant A (israel) yom-tov records:')
for x in LA: print('  ', x)
# שבת עברית
for var in ['A', 'B']:
    c = Counter()
    for r in R:
        d = r['date'] + (one if var == 'B' else datetime.timedelta(0))
        if d.weekday() == 5: c[r['seg']] += 1
    print('hebrew-shabbat records variant', var, {s: c[s] for s in SEGS})
# בדיקה מבנית: לכל רשומה ביום טוב בגרסה B -- איזה יום בשבוע, ואם היא נומינלית
cls = classify(R)
print('\nB-yomtov records: phi, class')
for seg, ds, f in LB:
    r = [q for q in R if str(q['date']) == ds][0]
    print('  ', seg, ds, f, 'phi=', r['phi'], cls[r['n']])
# הזזות: כמה מהרשומות שאינן regular סמוכות (±3 ימים) ליום טוב שבו לא נערכה רשומה
print('\nnon-regular records and nearest yom-tov (variant B, israel) within the same hebrew week:')
for s in SEGS:
    rs = [r for r in R if r['seg'] == s and cls[r['n']] != 'regular']
    if not rs: continue
    near = 0
    for r in rs:
        wk = week_key(r['date'])
        days = [wk + datetime.timedelta(days=i) for i in range(7)]
        if any(fest(d + one, True) for d in days): near += 1
    print(f'  {s}: non-regular={len(rs)}, with a yom-tov (B) in same hebrew week={near}')
done()
