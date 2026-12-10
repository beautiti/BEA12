"""The researcher's 4-step plan of 2026-11-30 (second version): base_slot, calendar states, day gaps, selection inside M_t.
usage: python3 -I id_component/id_steps2.py <step 1..4> <xlsx> <cert.json> <hebrew_timeline_S11.csv> <hebrew_holidays_verified.csv>
Exact counts and deterministic consistency only."""
import sys, io, contextlib, runpy, datetime
from collections import Counter, defaultdict
STEP = sys.argv[1]; ARGS = sys.argv[2:6]
sys.argv = ['id_days.py'] + ARGS
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('id_component/id_days.py')
G0 = g['g']
ID, D, X, C, M, T, DIM, wd, cls, hol, tl, nominal = (g[k] for k in ('ID', 'D', 'X', 'C', 'M', 'T', 'DIM', 'wd', 'cls', 'hol', 'tl', 'nominal'))
rank, jj = G0['rank'], G0['jj']
N = len(ID); dn = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
FEAT = {'C (ABC)': C, 'Q': [x[0] for x in X], 'Y': [x[5] for x in X], 'rank mod 7': [rank(x) % 7 for x in X],
        'j': [jj(x, c) for x, c in zip(X, C)], 'C in x': [c in x for x, c in zip(X, C)],
        'boundary': [len(t) > 0 for t in T], 'dim F': [int(v) for v in DIM]}
DD = [None] + [(D[k] - D[k - 1]).days for k in range(1, N)]           # Delta d_n (= h of the earlier outputs)
def sec(s): print('\n==== ' + s)
def consistency(keys, vals, idx):
    grp = defaultdict(list)
    for k in idx:
        if keys.get(k) is not None and vals.get(k) is not None: grp[keys[k]].append(vals[k])
    multi = [v for v in grp.values() if len(v) >= 2]
    bad = sum(1 for v in multi if len(set(v)) > 1)
    return len(grp), len(multi), len(multi) - bad, bad
def line(label, keys, vals, idx):
    nk, nm, cons, bad = consistency(keys, vals, idx)
    v = 'FUNCTION' if bad == 0 and nm > 0 else ('vacuous' if nm == 0 else 'not a function')
    print(f'   {label:58s} keys {nk:4d} | repeated {nm:4d} | consistent {cons:4d} | contradictory {bad:4d} -> {v}')

# base_slot: the researcher's definition (n minus added records so far) and the calendar slot index
added_sofar = []; a = 0
for k in range(N):
    if cls[k] == 'added': a += 1
    added_sofar.append(a)
BASE = [k - added_sofar[k] for k in range(N)]
d0 = D[0]
def slot_index(day):  # number of Tue/Sat days in (d0, day]
    return sum(1 for t in range(1, (day - d0).days + 1) if (d0 + datetime.timedelta(t)).weekday() in (1, 5))
CAL = []
for k in range(N):
    if wd[k] in (1, 5): CAL.append(slot_index(D[k]))
    elif cls[k] == 'replaced':
        a_ = max(i for i in nominal if i < k); nominal_wd = 5 if wd[a_] == 1 else 1
        CAL.append(slot_index(D[a_] + datetime.timedelta(days=(nominal_wd - wd[a_]) % 7)))
    else: CAL.append(CAL[-1])                      # added: same slot as the record before it

if STEP == '1':
    sec('1a base_slot = n - (added records so far)  [researcher\'s definition]; CAL = index of the Tue/Sat calendar slot of the record')
    TSR = [k for k in range(N) if cls[k] in ('Tue', 'Sat', 'replaced')]
    slot_day = {k: ('Sat' if (wd[k] == 5 or (cls[k] == 'replaced' and wd[max(i for i in nominal if i < k)] == 1)) else 'Tue') for k in TSR}
    for lab, B in (('base_slot', BASE), ('CAL', CAL)):
        agree = Counter((B[k] - B[0]) % 2 == (0 if slot_day[k] == slot_day[0] else 1) for k in TSR)
        print(f'   {lab}: parity agrees with the Tue/Sat slot of the record in {agree[True]} of {len(TSR)} (Tue, Sat, replaced records)')
    breaks = [k for k in range(1, N) if BASE[k] - CAL[k] != BASE[k - 1] - CAL[k - 1]]
    print('   base_slot - CAL changes at', len(breaks), 'records; dates:', [D[k].isoformat() for k in breaks][:40])
    sec('1b F3 / F5 consistency re-run on base_slot mod 2, base_slot mod 7, CAL mod 2, CAL mod 7')
    idx = list(range(N)); idxn = list(range(N - 1))
    for fname, f in FEAT.items():
        fv = {k: f[k] for k in idx}; nx = {k: f[k + 1] for k in idxn}
        print(f'-- {fname}')
        for lab, B in (('base_slot', BASE), ('CAL', CAL)):
            for q in (2, 7):
                line(f'F3: {lab} mod {q}', {k: B[k] % q for k in idx}, fv, idx)
                line(f'F3: ({lab} mod {q}, weekday, Delta d)', {k: (B[k] % q, wd[k], DD[k]) for k in idx if DD[k]}, fv, idx)
                line(f'F5: next from ({lab} mod {q}, current)', {k: (B[k] % q, f[k]) for k in idxn}, nx, idxn)
                line(f'F5: next from ({lab} mod {q}, current, previous)', {k: (B[k] % q, f[k], f[k - 1]) for k in idxn if k}, nx, idxn)

if STEP == '2':
    sec('2a every record classified: regular (Tue/Sat) / replaced (holiday tag on the Hebrew day of the skipped evening, shift in days) / added')
    rows = []
    for a_, b_ in zip(nominal, nominal[1:]):
        for k in range(a_ + 1, b_):
            if cls[k] == 'replaced':
                nominal_wd = 5 if wd[a_] == 1 else 1
                skipped = D[a_] + datetime.timedelta(days=(nominal_wd - wd[a_]) % 7)
                tag = hol.get(skipped + datetime.timedelta(days=1), []) or ['(no calendar entry)']
                rows.append((ID[k], D[k].isoformat(), dn[wd[k]], dn[skipped.weekday()], (D[k] - skipped).days, ' / '.join(tag)))
    print('   replaced records: id, date, weekday, skipped slot, shift (days), calendar entry on the Hebrew day of the skipped evening')
    for r in rows: print('    ', r)
    print('   shift distribution:', dict(sorted(Counter(r[4] for r in rows).items())))
    sec('2b transition laws n -> n+1 separately by the class of record n+1 (regular / replaced / added)')
    for c in ('regular', 'replaced', 'added'):
        idxn = [k for k in range(N - 1) if (cls[k + 1] in ('Tue', 'Sat')) == (c == 'regular') and (c == 'regular' or cls[k + 1] == c)]
        print(f'-- class of n+1 = {c}: {len(idxn)} transitions')
        for fname, f in FEAT.items():
            nx = {k: f[k + 1] for k in idxn}
            line(f'{fname}: next from current', {k: f[k] for k in idxn}, nx, idxn)
            line(f'{fname}: next from (current, CAL mod 2)', {k: (f[k], CAL[k] % 2) for k in idxn}, nx, idxn)

if STEP == '3':
    sec('3a the day-gap vector (Delta d_(n-1), Delta d_n) along id, against the Hebrew calendar (variant B)')
    pairs = Counter((DD[k - 1], DD[k]) for k in range(2, N)); print('   distinct pairs', len(pairs), ':', dict(pairs.most_common()))
    hk = Counter()
    for k in range(2, N):
        onhol = bool(hol.get(D[k] + datetime.timedelta(days=1)))
        hk[((DD[k - 1], DD[k]) in ((3, 4), (4, 3)), onhol)] += 1
    print('   (pair is the nominal (3,4)/(4,3), record on a Hebrew holiday day):', dict(sorted(hk.items())))
    sec('3b C unchanged (C_(n+1) = C_n) against the off-schedule records')
    eq = [k for k in range(N - 1) if C[k + 1] == C[k]]
    off = {k for k in range(N) if cls[k] in ('replaced', 'added')}
    touch = sum(1 for k in eq if k in off or k + 1 in off)
    print('   steps with C unchanged:', len(eq), '; of them touching an off-schedule record (n or n+1):', touch,
          '; steps touching an off-schedule record overall:', sum(1 for k in range(N - 1) if k in off or k + 1 in off))
    print('   C unchanged by step gap (Delta d_(n+1)):', dict(sorted(Counter(DD[k + 1] for k in eq).items())),
          ' vs all steps:', dict(sorted(Counter(DD[k + 1] for k in range(N - 1)).items())))
    for lab, keys in (('(Delta d_(n-1), Delta d_n)', {k: (DD[k - 1], DD[k]) for k in range(2, N - 1)}),
                      ('(Delta d_(n-1), Delta d_n, holiday on n)', {k: (DD[k - 1], DD[k], bool(hol.get(D[k] + datetime.timedelta(days=1)))) for k in range(2, N - 1)})):
        line(f'C unchanged at n->n+1 from {lab}', keys, {k: C[k + 1] == C[k] for k in range(2, N - 1)}, list(range(2, N - 1)))
        line(f'C_n from {lab}', keys, {k: C[k] for k in range(2, N - 1)}, list(range(2, N - 1)))

if STEP == '4':
    sec('4a pigeonhole bound: a rule key -> chosen candidate, with M_t = S for every t (the repository: L1-L4 do not reduce S)')
    nxt = len(set(map(tuple, M[1:])))
    for lab, keys in (('(CAL mod 2, class, Delta d)', [(CAL[k] % 2, cls[k], DD[k]) for k in range(1, N)]),
                      ('(base_slot mod 2, class, Delta d)', [(BASE[k] % 2, cls[k], DD[k]) for k in range(1, N)])):
        print(f'   key {lab}: {len(set(keys))} distinct values ; distinct next states: {nxt} -> a rule from the key alone can give at most {len(set(keys))} distinct states')
    sec('4b with the current state in M_t (selection depends on m_n): is the step size d_M = 1/2 |m_(n+1) - m_n|_1, or its sign pattern, a function of the key?')
    dm = {k: sum(abs(a - b) for a, b in zip(M[k + 1], M[k])) // 2 for k in range(N - 1)}
    sign = {k: tuple((a > b) - (a < b) for a, b in zip(M[k + 1], M[k])) for k in range(N - 1)}
    idxn = list(range(N - 1))
    for lab, keys in (('(CAL mod 2, class of n+1, Delta d_(n+1))', {k: (CAL[k + 1] % 2, cls[k + 1], DD[k + 1]) for k in idxn}),
                      ('(base_slot mod 2, class of n+1, Delta d_(n+1))', {k: (BASE[k + 1] % 2, cls[k + 1], DD[k + 1]) for k in idxn}),
                      ('(CAL mod 7, class of n+1, Delta d_(n+1))', {k: (CAL[k + 1] % 7, cls[k + 1], DD[k + 1]) for k in idxn})):
        line(f'step size d_M from {lab}', keys, dm, idxn)
        line(f'sign pattern of m_(n+1)-m_n from {lab}', keys, sign, idxn)
        line(f'j_(n+1) from {lab}', keys, {k: FEAT["j"][k + 1] for k in idxn}, idxn)
