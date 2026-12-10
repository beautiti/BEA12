"""Steps requested on 2026-11-30 (researcher's 4-step plan for id), parts that the data allows:
  W  : the window law 23:00-23:40 and its exact consequences (no minute values exist in the data)
  2a : two counters - Tue/Sat skeleton (1,517) and the other records (232) - consistency mod q per track
  2b : every step id -> id+1 classified by its real gap type; consistency inside each type
  3  : turning points along id (added / replaced counters) and rules per period (calendar year)
usage: python3 -I id_component/id_steps.py <step> <xlsx> <cert.json> <hebrew_timeline_S11.csv> <hebrew_holidays_verified.csv>"""
import sys, io, contextlib, runpy, datetime
from collections import Counter, defaultdict
STEP = sys.argv[1]; ARGS = sys.argv[2:6]
sys.argv = ['id_days.py'] + ARGS
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('id_component/id_days.py')
G0 = g['g']
ID, D, X, C, T, DIM, wd, phase, cls, hol, tl = (g[k] for k in ('ID', 'D', 'X', 'C', 'T', 'DIM', 'wd', 'phase', 'cls', 'hol', 'tl'))
rank, jj, QS = G0['rank'], G0['jj'], G0['QS']
N = len(ID); dn = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
FEAT = {'C (ABC)': C, 'Q': [x[0] for x in X], 'Y': [x[5] for x in X], 'rank mod 7': [rank(x) % 7 for x in X],
        'j': [jj(x, c) for x, c in zip(X, C)], 'C in x': [c in x for x, c in zip(X, C)],
        'boundary': [len(t) > 0 for t in T], 'dim F': [int(v) for v in DIM]}
def sec(s): print('\n==== ' + s)
def consistency(keys, vals, idx):
    grp = defaultdict(list)
    for k in idx:
        if keys[k] is not None: grp[keys[k]].append(vals[k])
    multi = [v for v in grp.values() if len(v) >= 2]
    bad = sum(1 for v in multi if len(set(v)) > 1)
    return len(grp), len(multi), len(multi) - bad, bad

if STEP == 'W':
    sec('W1 the window law: every record at a local time t in [23:00, 23:40] (given by the researcher; the data hold dates only)')
    H = [None] + [(D[k] - D[k - 1]).days for k in range(1, N)]
    print('   real elapsed time between consecutive records: Delta_t in [24*h - 40 min, 24*h + 40 min], h = gap in days')
    print('   gap classes in days:', dict(sorted(Counter(H[1:]).items())))
    print('   smallest separation between two classes: 24 h - 80 min > 0 -> no two classes overlap; the day classes are exact under the window law')
    print('   the window ends before midnight -> the civil date of every record is unchanged by the window')
    sec('W2 Hebrew date under the window law: 23:00 is after sunset all year in Israel -> the Hebrew day of a record on civil date d is the Hebrew day that begins on the evening of d (variant B)')
    agree = sum(1 for k in range(N) if tl[k]['B_heb_day'] and tl[k]['civil_date'] == D[k].isoformat())
    print('   records with a variant-B Hebrew date in hebrew_timeline_S11.csv:', agree, 'of', N)
    cat = Counter(); names = Counter()
    for k in range(N):
        for c in filter(None, tl[k]['B_categories'].split('|')): cat[c.strip()] += 1
        for h_ in filter(None, tl[k]['B_holidays'].split('|')): names[h_.strip()] += 1
    print('   records whose variant-B Hebrew day is a holiday, by category:', dict(cat.most_common()))
    print('   records on Shabbat under variant B:', sum(tl[k]['B_is_shabbat'] == '1' for k in range(N)))
    sec('W3 replaced records re-crossed under the window law: the skipped nominal evening d -> Hebrew day of d+1 (holiday calendar is by civil daytime)')
    res = Counter(); names = Counter(); offs = Counter()
    nominal = g['nominal']
    for a, b in zip(nominal, nominal[1:]):
        if b - a == 2 and cls[a + 1] == 'replaced':
            nominal_wd = 5 if wd[a] == 1 else 1
            skipped = D[a] + datetime.timedelta(days=(nominal_wd - wd[a]) % 7)
            h_ = hol.get(skipped + datetime.timedelta(days=1), [])
            res['holiday on the Hebrew day of the skipped evening' if h_ else 'no calendar entry'] += 1
            for x in h_: names[x] += 1
            # Hebrew day of the replacing record itself
            k = a + 1; offs[bool(hol.get(D[k] + datetime.timedelta(days=1)))] += 1
    print('  ', dict(res)); print('   entries:', dict(names.most_common()))
    print('   replacing record itself on a Hebrew holiday day (variant B): ', dict(offs))
    sec('W4 added records under the window law (Hebrew day of d+1)')
    r2 = Counter(); n2 = Counter()
    for k in range(N):
        if cls[k] == 'added':
            h_ = hol.get(D[k] + datetime.timedelta(days=1), [])
            r2['on a holiday-calendar day' if h_ else 'no calendar entry'] += 1
            for x in h_: n2[x] += 1
    print('  ', dict(r2)); print('   entries:', dict(n2.most_common()))

if STEP == '2a':
    sec('2a two counters: k_TS over the 1,517 Tue/Sat records, k_X over the 232 other records; consistency mod q inside each track')
    TS = [k for k in range(N) if wd[k] in (1, 5)]; XO = [k for k in range(N) if wd[k] not in (1, 5)]
    kTS = {k: i for i, k in enumerate(TS)}; kX = {k: i for i, k in enumerate(XO)}
    print('   Tue/Sat track', len(TS), '; other track', len(XO))
    for tname, idx, kk in (('Tue/Sat track', TS, kTS), ('other track', XO, kX)):
        qmax = len(idx) // 2
        qs = [q for q in QS if q <= qmax]
        print(f'-- {tname}: q in divisors of |D|,|S| up to {qmax} ({len(qs)} values)')
        for fname, f in FEAT.items():
            hits = []
            for q in qs:
                keys = {k: kk[k] % q for k in idx}
                nk, nm, cons, bad = consistency(keys, f, idx)
                if bad == 0 and nm > 0: hits.append(q)
            k7 = consistency({k: kk[k] % 7 for k in idx}, f, idx)
            print(f'   {fname:11s}: function of counter mod q for q in {hits if hits else "none"} ; q=7: keys {k7[0]}, repeated {k7[1]}, consistent {k7[2]}, contradictory {k7[3]}')
        # Tue/Sat track: with weekday as a second key
        if tname == 'Tue/Sat track':
            for fname, f in FEAT.items():
                hits = [q for q in qs if (lambda r: r[3] == 0 and r[1] > 0)(consistency({k: (kk[k] % q, wd[k]) for k in idx}, f, idx))]
                print(f'   {fname:11s} with (counter mod q, weekday): q with a function: {hits if hits else "none"}')

if STEP == '2b':
    sec('2b steps id -> id+1 classified by the real gap: Tue->Sat(4), Sat->Tue(3), into/out of a replacing record, into/out of an added record, gap >= 7 days')
    def stype(k):
        a, b = k, k + 1; h = (D[b] - D[a]).days
        if h >= 7: return 'gap>=7'
        if cls[b] == 'added' or cls[a] == 'added': return 'added (in/out)'
        if cls[b] == 'replaced' or cls[a] == 'replaced': return 'replaced (in/out)'
        if wd[a] == 1 and wd[b] == 5: return 'Tue->Sat(4)'
        if wd[a] == 5 and wd[b] == 1: return 'Sat->Tue(3)'
        return 'other'
    ST = [stype(k) for k in range(N - 1)]
    print('   step types:', dict(Counter(ST)))
    for t in sorted(set(ST)):
        idx = [k for k in range(N - 1) if ST[k] == t]
        print(f'-- type {t}: {len(idx)} steps')
        for fname, f in FEAT.items():
            nxt = {k: f[k + 1] for k in idx}
            out = []
            for lab, keys in (('current', {k: f[k] for k in idx}),
                              ('position in type mod 7', {k: i % 7 for i, k in enumerate(idx)}),
                              ('(current, position mod 7)', {k: (f[k], i % 7) for i, k in enumerate(idx)})):
                nk, nm, cons, bad = consistency(keys, nxt, idx)
                out.append(f'{lab}: rep {nm} cons {cons} contr {bad}' + (' FUNCTION' if bad == 0 and nm > 0 else ''))
            print(f'   next {fname:11s} | ' + ' | '.join(out))

if STEP == '3':
    sec('3a counters along id: added and replaced per calendar year, first and last id of each pattern')
    yA = Counter(); yR = Counter(); yN = Counter()
    for k in range(N):
        yN[D[k].year] += 1
        if cls[k] == 'added': yA[D[k].year] += 1
        if cls[k] == 'replaced': yR[D[k].year] += 1
    for y in sorted(yN): print(f'   {y}: records {yN[y]:3d} added {yA[y]:3d} replaced {yR[y]:3d}')
    added_ids = [ID[k] for k in range(N) if cls[k] == 'added']
    runs = []; start = None
    years_with = sorted(y for y in yN if yA[y] > 0)
    print('   years with added records:', years_with)
    print('   first / last id of an added record:', added_ids[0], added_ids[-1])
    gaps = [(added_ids[i], added_ids[i + 1]) for i in range(len(added_ids) - 1) if added_ids[i + 1] - added_ids[i] > 150]
    print('   id stretches longer than 150 with no added record:', gaps)
    sec('3b rules per period: inside each calendar year, is a component a function of weekday / of (weekday, gap in days) / of the Tue-Sat phase ?')
    H = [None] + [(D[k] - D[k - 1]).days for k in range(1, N)]
    for fname, f in FEAT.items():
        found = defaultdict(list)
        for y in sorted(yN):
            idx = [k for k in range(N) if D[k].year == y]
            for lab, keys in (('weekday', {k: wd[k] for k in idx}), ('(weekday, gap)', {k: (wd[k], H[k]) for k in idx}),
                              ('phase', {k: phase.get(k) for k in idx})):
                nk, nm, cons, bad = consistency(keys, f, idx)
                if bad == 0 and nm > 0: found[lab].append(y)
        print(f'   {fname:11s}: years where a function holds -> ' + (', '.join(f'{l}: {v}' for l, v in found.items()) if found else 'none'))
