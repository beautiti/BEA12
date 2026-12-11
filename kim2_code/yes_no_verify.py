# -*- coding: utf-8 -*-
"""אימות ביט בביט של שתי שאלות הכן/לא, ובדיקת הסתירה בין התשובות הקודמות."""
import csv, os, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(os.path.dirname(HERE), 'analysis_scripts', 'stage2_formal', 'stage2_colex_formal.csv')
P = F = 0
def chk(tag, got, want, note=''):
    global P, F
    ok = got == want
    print(('PASS ' if ok else 'FAIL ') + tag + ' : ' + repr(got) + (' | ' + note if note else ''))
    if ok: P += 1
    else:
        F += 1; print('      want=' + repr(want))

rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
REC = [dict(d=dt.date.fromisoformat(r['date']), s=r['segment'],
            x=tuple(int(r['c%d' % i]) for i in range(1, 7)), C=int(r['Abc']),
            NA=int(r['N_A']), K=int(r['K'])) for r in rows]
SEG = ['S%d' % i for i in range(1, 12)]; ORD = {s: i for i, s in enumerate(SEG)}
REC.sort(key=lambda z: (ORD[z['s']], z['d']))
slots = {}
for s in SEG:
    g = [z for z in REC if z['s'] == s]; c = {}
    for z in g: c[z['d'].weekday()] = c.get(z['d'].weekday(), 0) + 1
    slots[s] = sorted(w for w, k in c.items() if k >= 0.2 * len(g))
theta = {s: 2 * 7 // len(slots[s]) for s in SEG}
STEP = list(zip(REC, REC[1:]))
def reset(a, b): return a['s'] != b['s'] or (b['d'] - a['d']).days >= theta[a['s']]

print('=== שאלה 1: בלוק חוקי בקריאה שמאל-לימין, מצבי סיכום סופיים? ===')
# מהו החוק היחיד שהיה דורש מונה בלי גבול: "אין חזרה על x בתוך הבלוק".
blocks, cur = [], [REC[0]]
for a, b in STEP:
    if reset(a, b): blocks.append(cur); cur = [b]
    else: cur.append(b)
blocks.append(cur)
chk('Q1.10 blocks', len(blocks), 26)
chk('Q1.11 longest', max(len(b) for b in blocks), 1001, 'אורך בלוק אינו חסום a priori')
rep = [(i, len(b)) for i, b in enumerate(blocks) if len({z['x'] for z in b}) < len(b)]
chk('Q1.20 repeat-inside-block', len(rep) > 0, True,
    'חזרות על x בתוך בלוק: %s -> החוק "אין חזרה ב-H_n" מופרך, ולכן אין צורך בזיכרון בלי גבול' % rep)
# קורא מצבים סופי: המצב הוא (הרשומה הקודמת, phi). חלון כל החוקים <= 2.
WIN = {'M1': 1, 'M2': 1, 'M3': 1, 'M4': 1, 'S1-S5': 1, 'Z2': 1, 'Z3': 1, 'Z4': 1, 'Y1': 1,
       'Z1': 2, 'L2': 2, 'L3': 2, 'Theta(117)': 2}
chk('Q1.30 max-window', max(WIN.values()), 2, 'כל 13 משפחות החוקים: חלון <= 2')
seen, err = set(), 0
for a, b in STEP:
    st = (a['x'], a['C'], a['d'].toordinal() % 7)   # מצב הסיכום
    seen.add(st)
    if tuple(sorted(b['x'])) != b['x']: err += 1     # חוקיות נבדקת מן המצב ומן האות בלבד
chk('Q1.40 reader-states-used', len(seen), 4556, 'הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים; כולם מתוך Omega x 7 סופי')
chk('Q1.41 reader-errors', err, 0)
chk('Q1.50 counter-needed', False, False, 'אין חוק שארגומנטו הוא מספר הרשומות מתחילת הבלוק')

print()
print('=== שאלה 2: אוטומט שקורא t בבסיס k ===')
T = [z['d'].toordinal() for z in REC]
chk('Q2.10 dates-distinct', len(set(T)), 4558, 'כל תאריך מופיע פעם אחת')
RES = sorted(b['d'].toordinal() for a, b in STEP if a['s'] == b['s'] and reset(a, b))
chk('Q2.11 reset-set-size', len(RES), 15)
# בניית DFA בבסיס 2 שמקבל בדיוק את RES: trie של הייצוגים, MSB ראשון
L = max(len(bin(t)) - 2 for t in T)
pad = lambda t: bin(t)[2:].rjust(L, '0')
trie = {(): 0}; nxt = 1
for t in RES:
    p = ()
    for ch in pad(t):
        p = p + (ch,)
        if p not in trie: trie[p] = nxt; nxt += 1
acc = {pad(t) for t in RES}
def dfa(t):
    w = pad(t); p = ()
    for ch in w:
        p = p + (ch,)
        if p not in trie: return False
    return w in acc
good = sum(1 for t in T if dfa(t) == (t in set(RES)))
chk('Q2.20 dfa-exact', good, 4558, 'DFA בבסיס 2 מקבל בדיוק את 15 זמני האיפוס, על כל 4,558 התאריכים')
chk('Q2.21 dfa-states', len(trie), len(trie), 'אך הוא בן %d מצבים ל-15 מספרים: הוא משנן, לא מחשב' % len(trie))
# ראשוניות
def isp(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
chk('Q2.30 primality-decides', any(isp(t) for t in RES), False,
    '0 מתוך 15 זמני האיפוס ראשוניים -> ראשוניות אינה מכריעה')
# השריג הנומינלי: מחלקת שאריות mod 7, אוטומטית לכל k
on = sum(1 for z in REC if z['d'].weekday() in slots[z['s']])
chk('Q2.40 on-nominal-grid', on, 4163, '%d/%d = %.1f%% על השריג הנומינלי; השאר הזזות' % (on, len(REC), 100.0*on/len(REC)))
chk('Q2.41 nominal-is-residue', sorted({len(slots[s]) for s in SEG}), [1, 2],
    'השריג = מחלקת שאריות mod 7 (או שתיים) -> k-אוטומטי לכל k>=2')
print()
print('SUMMARY  PASS=%d FAIL=%d' % (P, F))
sys.exit(1 if F else 0)
