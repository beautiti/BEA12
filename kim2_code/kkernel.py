# -*- coding: utf-8 -*-
"""המבחן ש-examiner_review/TIME_IN_DISCRETE_SYSTEMS.md §6.3 מורה עליו ולא חושב במאגר:
k-kernel. סדרה היא k-אוטומטית אם ורק אם ה-k-kernel שלה סופי (Eilenberg).
k-kernel(a) = { n -> a(k^e n + r) : e >= 0, 0 <= r < k^e }."""
import csv, os, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(os.path.dirname(HERE), 'analysis_scripts', 'stage2_formal', 'stage2_colex_formal.csv')
rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
REC = [dict(d=dt.date.fromisoformat(r['date']), s=r['segment']) for r in rows]
SEG = ['S%d' % i for i in range(1, 12)]; ORD = {s: i for i, s in enumerate(SEG)}
REC.sort(key=lambda z: (ORD[z['s']], z['d']))
slots = {}
for s in SEG:
    g = [z for z in REC if z['s'] == s]; c = {}
    for z in g: c[z['d'].weekday()] = c.get(z['d'].weekday(), 0) + 1
    slots[s] = sorted(w for w, k in c.items() if k >= 0.2 * len(g))
theta = {s: 2 * 7 // len(slots[s]) for s in SEG}
d0 = min(z['d'] for z in REC).toordinal(); d1 = max(z['d'] for z in REC).toordinal()
N = d1 - d0 + 1
obs = bytearray(N); res = bytearray(N)
for z in REC: obs[z['d'].toordinal() - d0] = 1
for a, b in zip(REC, REC[1:]):
    if a['s'] == b['s'] and (b['d'] - a['d']).days >= theta[a['s']]:
        res[b['d'].toordinal() - d0] = 1
# שריג נומינלי: יום d שייך למשבצת של המשטר שבתוקף
nom = bytearray(N)
bnd = [(min(z['d'] for z in REC if z['s'] == s).toordinal(),
        max(z['d'] for z in REC if z['s'] == s).toordinal(), s) for s in SEG]
for i in range(N):
    d = d0 + i
    for lo, hi, s in bnd:
        if lo <= d <= hi:
            if dt.date.fromordinal(d).weekday() in slots[s]: nom[i] = 1
            break
print('ציר הימים: %s .. %s  ->  N = %d ימים' % (dt.date.fromordinal(d0), dt.date.fromordinal(d1), N))
print('צפיות=%d  איפוסים=%d  שריג נומינלי=%d' % (sum(obs), sum(res), sum(nom)))
print()
MINLEN = 16
def kernel_table(a, k):
    """רק e שבו N/k^e >= MINLEN; אחרת החיתוך פוסל את כל ההזזות והמבחן חדל להיות תקף."""
    seen = set(); rowsout = []; e = 0
    while N // (k ** e) >= MINLEN:
        ke = k ** e
        for r in range(ke):
            sub = bytes(a[r::ke])
            if len(sub) >= MINLEN: seen.add(sub)
        rowsout.append((e, ke, len(seen)))
        e += 1
    return rowsout
print('%-16s %2s %4s %7s %9s %8s %s' % ('סדרה','k','e_max','גרעין','מקסימלי','יחס','שיפוט'))
VERD = {}
for name, a in (('מחוון הצפיות', obs), ('מחוון האיפוסים', res), ('שריג נומינלי', nom)):
    for k in (2, 3, 5, 7, 10):
        t = kernel_table(a, k)
        e, ke, got = t[-1]
        mx = sum(k ** i for i in range(e + 1))
        ratio = got / mx
        # גדל מקסימלית = כל הזזה נותנת תת-סדרה שונה
        v = 'גדל מקסימלית' if got == mx else ('גדל' if ratio > 0.25 else 'דחיס')
        VERD[(name, k)] = (e, got, mx, ratio, v)
        print('%-16s %2d %4d %7d %9d %7.3f  %s' % (name, k, e, got, mx, ratio, v))
    print()
print('--- הקריאה הנכונה ---')
print('e_max הוא ה-e הגדול ביותר שבו N/k^e >= %d; מעליו החיתוך פוסל הכול והמבחן אינו תקף.' % MINLEN)
print('יחס = גרעין / מספר ההזזות. יחס 1.000 פירושו שכל הזזה שונה: הגרעין גדל כ-k^e,')
print('      ולכן אין אוטומט סופי בבסיס הזה ביחס לחלון הזה.')
print()
for name in ('מחוון הצפיות', 'מחוון האיפוסים', 'שריג נומינלי'):
    print('%-16s  k=2: יחס %.3f (%s)   k=7: יחס %.3f (%s)' % (
        name, VERD[(name,2)][3], VERD[(name,2)][4], VERD[(name,7)][3], VERD[(name,7)][4]))
print()
print('מגבלת §7.1 (Kolmogorov/Chaitin) מ-examiner_review/TIME_IN_DISCRETE_SYSTEMS.md:')
print('חלון סופי. "דחיס" הוא עדות ולא הוכחה; "גדל מקסימלית" שולל אוטומטיות')
print('בבסיס הנבדק ביחס לחלון הזה בלבד, ולא לכל בסיס.')
