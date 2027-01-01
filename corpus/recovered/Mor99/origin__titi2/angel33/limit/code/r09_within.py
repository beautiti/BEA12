"""r09_within.py REGIMES|all -- Table 1 / Table 3 (within-record channels): does component A determine component B inside the
same record?  A in {t, phi, heb(ytA,ytB), id, id mod q, x, C, j, cls}; B in {phi, cls, C, j, x1..x6, sumx, id mod 7, phi}.
D = defect, control = number of valid cyclic shifts of B (engine.zero_shifts / ctrl_defects; here a shift of B against A inside
the regime, excluding nothing but s=0 since A and B are read from the same record) that also give D=0."""
import sys, os
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, shift_defects

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'within'); os.makedirs(od, exist_ok=True)
summ = {}
for s in regs:
    g = regime(d, s); n = len(g)
    A = {'t': g['t'].tolist(), 'phi': g['phi'].tolist(), 'heb(ytA,ytB)': list(zip(g['ytA'], g['ytB'])), 'hebA_date': g['hebA'].tolist(),
         'id': g['id'].tolist(), 'id%2': (g['id'] % 2).tolist(), 'id%7': (g['id'] % 7).tolist(), 'id%49': (g['id'] % 49).tolist(),
         'x': g['xt'].tolist(), 'C': g['C'].tolist(), 'j': g['j'].tolist(), 'cls': g['cls'].tolist(), 'tr': g['tr'].tolist(),
         '(phi,cls)': list(zip(g['phi'], g['cls']))}
    B = {'phi': g['phi'].tolist(), 'cls': g['cls'].tolist(), 'C': g['C'].tolist(), 'j': g['j'].tolist(), 'sumx': g['sumx'].tolist(),
         'id%7': (g['id'] % 7).tolist(), 'rankK': g['rankK'].tolist()}
    for k in range(1, 7):
        B['x%d' % k] = g['x%d' % k].tolist()
    res = {}
    for an, av in A.items():
        a, na = codes(av)
        for bn, bv in B.items():
            if an == bn:
                continue
            b, nb = codes(bv)
            D, nc = defect(a, b)
            e = {'classes': na, 'n': n, 'injective': na == n, 'D': D, 'contra_classes': nc}
            if n > 1:
                sd = shift_defects(a, b)[1:]
                e['ctrl_minD'] = int(sd.min()); e['ctrl_zero_shifts'] = int((sd == 0).sum()); e['ctrl_shifts'] = len(sd)
            if D == 0:
                e['verdict'] = ('determines (definitional or beyond control)' if n > 1 and e['ctrl_zero_shifts'] == 0 and na < n
                                else 'split closure (injective key or control also 0)')
            else:
                e['verdict'] = 'does not determine'
            # 'constrains': B-values seen per class vs range, only for classes with >= |range| records (counting bound)
            if D:
                rng = nb
                cl = {}
                for x, y in zip(a.tolist(), b.tolist()):
                    cl.setdefault(x, []).append(y)
                big = [v for v in cl.values() if len(v) >= rng]
                e['classes_with_records>=range'] = len(big)
                e['of_them_missing_values'] = sum(1 for v in big if len(set(v)) < rng)
            res['%s -> %s' % (an, bn)] = e
    summ[s] = res
    p = os.path.join(od, 'within_%s.json' % s); dump(res, p); print('OUT: ' + p)
    print(s, [k for k, v in res.items() if v['D'] == 0 and 'determines' in v['verdict'] and not v['verdict'].startswith('split')])
if regs == REGIMES:
    keys = sorted(summ['S1'])
    p = os.path.join(od, 'within_summary.json')
    dump({k: {s: [summ[s][k]['D'], summ[s][k].get('ctrl_minD'), summ[s][k]['verdict']] for s in regs if k in summ[s]} for k in keys}, p)
    print('OUT: ' + p)
