"""Section E (added to answer the questions of 2026-11-30): id by day class (Tue, Sat, added, replaced) and against the Hebrew calendar.
usage: python3 -I id_component/id_days.py <xlsx> <cert.json> <hebrew_timeline_S11.csv> <hebrew_holidays_verified.csv>"""
import sys, io, csv, contextlib, runpy, datetime, hashlib
from collections import Counter, defaultdict
XLSX, CERT, TL, HOL = sys.argv[1:5]
for p in (TL, HOL): print('input', p, 'sha256', hashlib.sha256(open(p,'rb').read()).hexdigest())
sys.argv = ['id_component.py', XLSX, CERT]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('id_component/id_component.py')
ID, D, X, C, M, T, DIM, wd, phase, nominal = (g[k] for k in ('ID','D','X','C','M','T','DIM','wd','phase','nominal'))
N = len(ID); jj = g['jj']; NV = g['NV']
dn = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
hol = defaultdict(list)
for r in csv.DictReader(open(HOL, encoding='utf-8-sig')):
    hol[datetime.date.fromisoformat(r['civil_date'])].append(r['hdate_type'] + ':' + r['holiday_pyluach'])
tl = list(csv.DictReader(open(TL, encoding='utf-8-sig')))
assert len(tl) == N and all(tl[k]['civil_date'] == D[k].isoformat() for k in range(N))

# class of every record
cls = {}
for k in range(N):
    if wd[k] == 1: cls[k] = 'Tue'
    elif wd[k] == 5: cls[k] = 'Sat'
for a, b in zip(nominal, nominal[1:]):
    if b - a > 1:
        kind = 'added' if phase[a] != phase[b] else 'replaced'
        for k in range(a + 1, b): cls[k] = kind
for k in range(N): cls.setdefault(k, 'other')
print('classes:', dict(Counter(cls.values())))

def sec(s): print('\n==== ' + s)
def table(name, f):
    rows = defaultdict(lambda: Counter())
    for k in range(N): rows[(cls[k], ID[k] % 2)][f(k)] += 1
    print(name)
    for c in ('Tue', 'Sat', 'added', 'replaced', 'other'):
        for p in (0, 1):
            if (c, p) in rows: print(f'   {c:8s} id {"even" if p==0 else "odd ":4s} n={sum(rows[(c,p)].values()):4d}', dict(sorted(rows[(c,p)].items())))

sec('E1 id parity and phase by class')
table('id parity counts (value = phase for Tue/Sat, 0/1)', lambda k: phase.get(k, '-'))
sec('E2 components by class and id parity')
table('C (ABC)', lambda k: C[k])
table('j (cell)', lambda k: jj(X[k], C[k]))
table('C in x', lambda k: C[k] in X[k])
table('boundary of P128', lambda k: len(T[k]) > 0)
table('dim F', lambda k: int(DIM[k]))
sec('E3 functional checks inside each class: is the component a function of id mod q ?')
QS = g['QS']
def fcheck(label, vals, idx):
    ok = []
    for q in QS:
        cl = defaultdict(set)
        for k in idx: cl[ID[k] % q].add(vals[k])
        if len(cl) * 2 <= len(idx) and all(len(s) == 1 for s in cl.values()): ok.append(q)
    print(f'   {label}: q with a function (and >=2 records per residue on average): {ok if ok else "none"}')
for c in ('Tue', 'Sat', 'added', 'replaced'):
    idx = [k for k in range(N) if cls[k] == c]
    print(c, len(idx))
    for lab, vals in (('C', C), ('j', [jj(X[k], C[k]) for k in range(N)]), ('boundary', [len(t) > 0 for t in T]),
                      ('dimF', [int(v) for v in DIM]), ('nearest vertex', [v for v, _ in NV])):
        fcheck(lab, vals, idx)
sec('E4 Hebrew calendar: replaced records -> the nominal day they replaced')
res = Counter(); offs = Counter(); names = Counter()
for a, b in zip(nominal, nominal[1:]):
    if b - a == 2 and cls[a + 1] == 'replaced':
        k = a + 1
        nominal_wd = 5 if wd[a] == 1 else 1                     # the day between two equal nominal days
        skipped = D[a] + datetime.timedelta(days=(nominal_wd - wd[a]) % 7)
        h = hol.get(skipped, [])
        res['skipped nominal day is a holiday-calendar day' if h else 'skipped nominal day: no calendar entry'] += 1
        offs[(D[k] - skipped).days] += 1
        for x in h: names[x] += 1
print(dict(res)); print('offset of the record from the skipped nominal day (days):', dict(sorted(offs.items())))
print('calendar entries on the skipped days:', dict(names.most_common()))
sec('E5 Hebrew calendar: added records (Thursday between Tue and Sat)')
r2 = Counter(); n2 = Counter(); mon = Counter()
for k in range(N):
    if cls[k] == 'added':
        h = hol.get(D[k], [])
        r2['added record on a holiday-calendar day' if h else 'added record: no calendar entry'] += 1
        for x in h: n2[x] += 1
        mon[tl[k]['B_heb_month']] += 1
print(dict(r2)); print('entries:', dict(n2.most_common())); print('Hebrew month (variant B):', dict(mon.most_common()))
sec('E6 records whose own date is a holiday-calendar day, by class')
c6 = Counter((cls[k], bool(hol.get(D[k]))) for k in range(N)); print(dict(sorted(c6.items())))
sec('E7 slot accounting: Tue/Sat slots after the first record, and how the records cover them')
d0 = D[0]
allslots = [d0 + datetime.timedelta(t) for t in range(1, (D[-1] - d0).days + 1) if (d0 + datetime.timedelta(t)).weekday() in (1, 5)]
recdays = set(D)
replaced_slot = set()
for a, b in zip(nominal, nominal[1:]):
    if any(cls[k] == 'replaced' for k in range(a + 1, b)):
        nominal_wd = 5 if wd[a] == 1 else 1
        replaced_slot.add(D[a] + datetime.timedelta(days=(nominal_wd - wd[a]) % 7))
covered = [s for s in allslots if s in recdays]
empty = [s for s in allslots if s not in recdays and s not in replaced_slot]
cnt = Counter(cls[k] for k in range(1, N))
print('slots', len(allslots), '; with a Tue/Sat record', len(covered), '; replaced slots', len(replaced_slot), '; empty slots', len(empty))
print('records after the first:', N - 1, '=', dict(cnt))
print('check: covered + replaced slots + empty =', len(covered) + len(replaced_slot) + len(empty))
print('empty slots:', [s.isoformat() for s in empty])
