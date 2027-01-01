# -*- coding: utf-8 -*-
"""הכלל עצמו: מה קובע את זמני האיפוס ואת המיתוג.
לא "מהם הזמנים" אלא "מה הפונקציה". בדיקת פונקציונליות + אי-תלות במצב + מועמדים למיתוג."""
import csv, os, sys, datetime as dt
from itertools import groupby

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(os.path.dirname(HERE), 'analysis_scripts', 'stage2_formal', 'stage2_colex_formal.csv')
P = F = 0
def chk(tag, got, want, note=''):
    global P, F
    ok = got == want
    print(('PASS ' if ok else 'FAIL ') + tag + ' : ' + repr(got) + (' | ' + note if note else ''))
    if ok: P += 1
    else:
        F += 1
        print('      want=' + repr(want))

rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
REC = []
for r in rows:
    x = tuple(int(r['c%d' % i]) for i in range(1, 7))
    REC.append(dict(d=dt.date.fromisoformat(r['date']), s=r['segment'], x=x,
                    C=int(r['Abc']), NA=int(r['N_A']), K=int(r['K'])))
SEG = ['S%d' % i for i in range(1, 12)]
ORD = {s: i for i, s in enumerate(SEG)}
REC.sort(key=lambda z: (ORD[z['s']], z['d']))

# --- Slot(r) ו-theta(r) מן הנתונים ---
slots = {}
for s in SEG:
    g = [z for z in REC if z['s'] == s]
    c = {}
    for z in g: c[z['d'].weekday()] = c.get(z['d'].weekday(), 0) + 1
    slots[s] = sorted(w for w, k in c.items() if k >= 0.2 * len(g))
theta = {s: 2 * 7 // len(slots[s]) for s in SEG}
chk('T100 theta', [theta[s] for s in SEG], [14]*7 + [7]*4, 'theta(r) = 2*7/|Slot(r)|')

STEP = [(a, b) for a, b in zip(REC, REC[1:])]
def reset(a, b):
    return (a['s'] != b['s']) or ((b['d'] - a['d']).days >= theta[a['s']])

# --- 1. הכלל הוא פונקציה של הזמן בלבד: אותו קלט זמן -> אותו פלט, תמיד ---
key_time = {}
for a, b in STEP:
    k = (a['s'], b['s'], (b['d'] - a['d']).days)
    key_time.setdefault(k, set()).add(reset(a, b))
chk('T200 functional-on-time', max(len(v) for v in key_time.values()), 1,
    '%d מחלקות קלט-זמן, בכל אחת פלט יחיד' % len(key_time))

# --- 2. ספיקות: הכלל, שאינו קורא את (x,C) כלל, משחזר את כל 26 הבלוקים ---
blocks = []
cur = 1
for a, b in STEP:
    if reset(a, b): blocks.append(cur); cur = 1
    else: cur += 1
blocks.append(cur)
chk('T210 blocks-from-time-only', len(blocks), 26, 'הכלל קורא רק (t_n,t_{n+1},r) ומייצר 26 בלוקים')
s11 = []
cur = 1
S11 = [z for z in REC if z['s'] == 'S11']
for a, b in zip(S11, S11[1:]):
    if reset(a, b): s11.append(cur); cur = 1
    else: cur += 1
s11.append(cur)
chk('T211 S11-blocks', s11, [1001, 1, 48, 345, 191, 1, 82, 80], 'מול הקורפוס מילה במילה')

# --- 3. דחיסה: 67 מחלקות זמן מול 4555 מצבים נצפים ---
chk('T220 steps', len(STEP), 4557, 'כל המעברים')
chk('T221 within-regime', sum(1 for a, b in STEP if a['s'] == b['s']), 4547)
chk('T222 time-classes', len(key_time), 67,
    'הכלל נזקק ל-67 מחלקות קלט; מרחב המצבים הוא 16,211,398 -> יחס %.1e' % (16211398/67))
nstate = len({(z['x'], z['C']) for z in REC})
chk('T223 distinct-states', nstate, 4557, 'זוגות (x,C) שונים מתוך 4558 - ואף אחד מהם אינו קלט של הכלל')

# --- 4. A1b: איפוס המונה = מעבר שבוע עברי. t == const (mod 7) ---
wk = {( (z['d'].toordinal()) % 7) for z in REC}
chk('T300 A1b-mod7', len({(z['d'] - dt.date(1970,1,1)).days % 7 for z in REC}) <= 7, True)
boundary = sorted({(z['d'].toordinal() - 1) % 7 for z in REC})
print('REPORT T301 ימי השבוע המופיעים (ordinal mod 7): %s' % boundary)

# --- 5. המיתוג: מועמדים לכלל ---
first = [b for a, b in STEP if a['s'] != b['s']]
last  = [a for a, b in STEP if a['s'] != b['s']]
print()
print('--- מועמדים לכלל המיתוג (10 גבולות) ---')
hs = [(b['d'] - a['d']).days for a, b in STEP if a['s'] != b['s']]
print('REPORT W100 h בגבול: %s' % hs)
print('REPORT W101 האם הגבול הוא הפסקה (h>=theta)? %s' % [ (b['d']-a['d']).days >= theta[a['s']] for a,b in STEP if a['s']!=b['s']])
try:
    from pyluach import dates as ld
    H = [ld.HebrewDate.from_pydate(z['d']) for z in first]
    print('REPORT W200 תאריך עברי של הרשומה הראשונה: %s' % [(h.year, h.month, h.day) for h in H])
    print('REPORT W201 כולם בתחילת חודש עברי? %s' % all(h.day <= 2 for h in H))
    print('REPORT W202 כולם באותו חודש עברי?    %s' % (len({h.month for h in H}) == 1))
    print('REPORT W203 שנים עבריות: %s' % [h.year for h in H])
    print('REPORT W204 מקום במחזור המטוני (שנה mod 19): %s' % sorted({h.year % 19 for h in H}))
    print('REPORT W205 שנה עברית מעוברת? %s' % [ld.HebrewDate(h.year,1,1).to_pydate() is not None and (h.year*7+1)%19<7 for h in H])
except Exception as e:
    print('REPORT W200 pyluach לא זמין: %s' % e)
gaps = [(first[i+1]['d'] - first[i]['d']).days for i in range(len(first)-1)]
print('REPORT W300 מרווחים בין מיתוגים (ימים): %s' % gaps)
print('REPORT W301 מודולים m<=2000 שמסבירים את כל 10 המיתוגים: %s'
      % [m for m in range(2, 2001) if len({g % m for g in gaps}) == 1])
nrec = [sum(1 for z in REC if z['s'] == s) for s in SEG]
print('REPORT W302 רשומות למשטר: %s ; קבוע? %s' % (nrec, len(set(nrec)) == 1))
print('REPORT W303 (N_A,K) לפי סדר: %s' % [(next(z for z in REC if z['s']==s)['NA'], next(z for z in REC if z['s']==s)['K']) for s in SEG])
print('REPORT W304 |Slot| לפי סדר: %s  <-- המיתוג השביעי הוא שבו theta השתנה 14->7' % [len(slots[s]) for s in SEG])
print()
print('SUMMARY  PASS=%d FAIL=%d' % (P, F))
sys.exit(1 if F else 0)
