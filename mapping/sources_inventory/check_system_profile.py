"""Raw checks of SYSTEM_PROFILE_S1_S11.md (angel33/system_profile, blob 12ced4d64b) tables. Input: S-partition raw input.
Definitions as written in that document / SMF §2: nominal = (Tue→Tue, h=7) in S1–S7; (Tue→Sat, h=4) or (Sat→Tue, h=3) in S8–S11;
transitions inside regimes only. 2E test as written at its l.141: σ preserves |a∩b|, so two transitions with the same key
contradict iff |x_a ∩ x_b| ≠ |x_a' ∩ x_b'|. Pair scope (within regime, both transitions inside it) is MY reading."""
import csv, datetime as dt, collections as co, itertools as it
R = list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R: r['d'] = dt.date.fromisoformat(r['date']); r['x'] = frozenset(int(r[c]) for c in 'Q W E R T y'.split()); r['C'] = int(r['Abc']); r['n'] = int(r['segment'][1:])
T = [(a, b) for a, b in zip(R, R[1:]) if a['segment'] == b['segment']]
print('transitions inside regimes:', len(T))
def nominal(a, b):
    h = (b['d'] - a['d']).days; wa, wb = a['d'].weekday(), b['d'].weekday()
    return (wa == 1 and wb == 1 and h == 7) if a['n'] <= 7 else ((wa == 1 and wb == 5 and h == 4) or (wa == 5 and wb == 1 and h == 3))
tab = co.defaultdict(lambda: [0, 0, 0, 0])
for a, b in T:
    nm = nominal(a, b); k = a['segment']; tab[k][0 if nm else 1] += 1
    if a['C'] == b['C']: tab[k][2 if nm else 3] += 1
print('regime nominal shifted dC0_nom dC0_shift'); tot = [0] * 4
for k in sorted(tab, key=lambda s: int(s[1:])): print(k, *tab[k]); tot = [p + q for p, q in zip(tot, tab[k])]
print('total', *tot)
seg = co.defaultdict(list)
for r in R: seg[r['segment']].append(r)
for k in sorted(seg, key=lambda s: int(s[1:])):
    v = seg[k]; J = co.Counter(sum(xi < r['C'] for xi in r['x']) for r in v)
    print(k, 'n', len(v), 'distinct x', len({r['x'] for r in v}), 'C in x', sum(r['C'] in r['x'] for r in v), 'j', dict(sorted(J.items())))
# 2E-type tests
def contra(keyf, scope):
    tot = bad = 0
    for k in scope:
        g = co.defaultdict(list)
        for a, b in T:
            if a['segment'] == k: g[keyf(a, b)].append((a['x'], b['x']))
        for lst in g.values():
            for (p, p2), (q, q2) in it.combinations(lst, 2):
                tot += 1; bad += len(p & q) != len(p2 & q2)
    return bad, tot
regs = sorted(seg, key=lambda s: int(s[1:]))
print('F^h (key h) within regime: contradictory/total =', contra(lambda a, b: (b['d'] - a['d']).days, regs))
print('T_{C_n} (key C_n) within regime =', contra(lambda a, b: a['C'], regs))
# C_{n+1} = f(C_n, h_n, slot) in S11
g = co.defaultdict(set)
for a, b in T:
    if a['segment'] == 'S11': g[(a['C'], (b['d'] - a['d']).days, a['d'].weekday(), b['d'].weekday())].add(b['C'])
print('S11 keys (C_n,h,slot pair):', len(g), 'contradictory:', sum(len(s) > 1 for s in g.values()))
print('F^h (key h) whole system (pairs across regimes allowed) =', contra(lambda a, b: (b['d'] - a['d']).days, ['ALL']) if False else None)
g = co.defaultdict(list)
for a, b in T: g[(b['d'] - a['d']).days].append((a['x'], b['x']))
tot = bad = 0
for lst in g.values():
    for (p, p2), (q, q2) in it.combinations(lst, 2): tot += 1; bad += len(p & q) != len(p2 & q2)
print('F^h whole system:', bad, tot)
g = co.defaultdict(list)
for a, b in T: g[a['C']].append((a['x'], b['x']))
tot = bad = 0
for lst in g.values():
    for (p, p2), (q, q2) in it.combinations(lst, 2): tot += 1; bad += len(p & q) != len(p2 & q2)
print('T_C whole system:', bad, tot)
