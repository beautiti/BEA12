"""r07_laws.py REGIMES|all -- Q-C: candidate dynamic laws, each verified exhaustively on every relevant transition of every
regime; a candidate fails with its counterexample ids.  For 'never'-type laws on pairs (n, n+1) the split control is the same
statement on the pairs (n, n+1+s) for every valid shift s: if the statement also holds for some decoupled pairing, it is a
property of the population of records, not of the dynamics."""
import sys, os, collections
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import valid_shifts

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'laws'); os.makedirs(od, exist_ok=True)


def pairs_law(name, pred, n, ids, extra=None):
    """pred(i, k) -> True if the law holds for pair (record i, record k)"""
    fails = [(int(ids[i]), int(ids[i + 1])) for i in range(n - 1) if not pred(i, i + 1)]
    e = {'law': name, 'checked': n - 1, 'exceptions': len(fails), 'counterexamples_first10': fails[:10], 'holds': not fails}
    if not fails and n - 1 > 0:
        vs = valid_shifts(n - 1)
        hold_ctrl = 0
        for sh in vs:
            if all(pred(i, (i + 1 + int(sh)) % n) for i in range(n - 1)):
                hold_ctrl += 1
        e['ctrl_valid_shifts'] = len(vs); e['ctrl_shifts_where_it_also_holds'] = hold_ctrl
        e['status'] = ('dynamic law beyond control' if len(vs) and hold_ctrl == 0 else
                       ('holds, but also on decoupled pairs: population property (split)' if hold_ctrl else 'holds; control not available (too few transitions)'))
    else:
        e['status'] = 'fails'
    if extra:
        e.update(extra)
    return e


res = {}
for s in regs:
    g = regime(d, s); n = len(g); K = int(g['K'][0]); typ = g['type'][0]
    S = {2} if g['nslot'][0] == 1 else {2, 6}
    ids = g['id'].to_numpy(); xs = [set(v) for v in g['xt']]; C = g['C'].to_numpy(); phi = g['phi'].to_numpy()
    t = g['t'].to_numpy(); cls = g['cls'].tolist(); tr = g['tr'].tolist(); h = g['h'].to_numpy()
    L = []
    L.append(pairs_law('x_{n+1} != x_n (no repeated 6-set)', lambda i, k: xs[i] != xs[k], n, ids))
    L.append(pairs_law('(x,C)_{n+1} != (x,C)_n', lambda i, k: (xs[i] != xs[k]) or C[i] != C[k], n, ids))
    L.append(pairs_law('C_{n+1} != C_n', lambda i, k: C[i] != C[k], n, ids))
    ov = [len(xs[i] & xs[i + 1]) for i in range(n - 1)]
    if n > 1:
        mx = max(ov)
        L.append(pairs_law('|x_n & x_{n+1}| <= %d (observed maximum)' % mx, lambda i, k: len(xs[i] & xs[k]) <= mx, n, ids,
                           {'overlap_counts': {int(a): int(b) for a, b in sorted(collections.Counter(ov).items())}}))
        for b in range(mx - 1, -1, -1):
            L.append(pairs_law('|x_n & x_{n+1}| <= %d' % b, lambda i, k, b=b: len(xs[i] & xs[k]) <= b, n, ids))
            break
    if typ == 'I':
        L.append(pairs_law('C_{n+1} not in x_n', lambda i, k: C[k] not in xs[i], n, ids))
        L.append(pairs_law('C_n not in x_{n+1}', lambda i, k: C[i] not in xs[k], n, ids))
    else:
        L.append(pairs_law('C_{n+1} not in x_n', lambda i, k: C[k] not in xs[i], n, ids))
    # time laws
    L.append(pairs_law('no two consecutive shifted transitions (tr_n=S => tr_{n+1}!=S)', lambda i, k: not (tr[i] == 'S' and tr[k] == 'S'), n, ids))
    L.append(pairs_law('an off-slot record is followed by an on-slot record', lambda i, k: (phi[i] in S) or (phi[k] in S), n, ids))
    hset = sorted(set(h[:-1].tolist()))
    # id law
    yr = g['date'].str[:4].astype(int).to_numpy()
    idf = [(int(ids[i]), int(ids[i + 1])) for i in range(n - 1) if yr[i] == yr[i + 1] and ids[i + 1] - ids[i] != 1 and ids[i] != 9934]
    idl = {'law': 'id_{n+1} = id_n + 1 inside a calendar year (YYNN period) / always (running counter from id 1035, 1999-08-31)',
           'checked': n - 1, 'exceptions': idf, 'holds': not idf}
    # class pair matrix
    cp = collections.Counter((cls[i], cls[i + 1]) for i in range(n - 1))
    wk = collections.Counter(g['week'])
    res[s] = {'regime': s, 'pair_laws': L, 'id_law': idl, 'h_values': hset,
              'class_pairs': {'%s->%s' % a: b for a, b in sorted(cp.items())},
              'max_records_per_Sat_Fri_week': int(max(wk.values())), 'slots_per_week': len(S),
              'weeks_with_more_than_slots+1': [int(w) for w, c in wk.items() if c > len(S) + 1]}
    p = os.path.join(od, 'laws_%s.json' % s); dump(res[s], p); print('OUT: ' + p)
    print(s, [(e['law'][:40], e['status'][:20], e['exceptions']) for e in L])
if regs == REGIMES:
    tab = collections.defaultdict(dict)
    for s in regs:
        for e in res[s]['pair_laws']:
            nm = e['law'] if 'observed maximum' not in e['law'] else '|x_n & x_{n+1}| <= observed max'
            tab[nm][s] = (e['status'], e['exceptions'], e.get('counterexamples_first10', [])[:3], e.get('ctrl_shifts_where_it_also_holds'), e.get('ctrl_valid_shifts'))
    p = os.path.join(od, 'laws_summary.json'); dump({'table': tab, 'id_law': {s: res[s]['id_law'] for s in regs},
                                                     'h_values': {s: res[s]['h_values'] for s in regs},
                                                     'class_pairs': {s: res[s]['class_pairs'] for s in regs},
                                                     'max_records_per_week': {s: res[s]['max_records_per_Sat_Fri_week'] for s in regs}}, p)
    print('OUT: ' + p)
