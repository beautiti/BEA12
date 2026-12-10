"""r03_T123.py  (T3 control: all cyclic shifts of C_{n+1} except s=N-1,N-2,N-3 -- see engine.valid_shifts)
 REGIMES|all -- T1 (x vs C bounds), T2 (phi vs C coverage), T3 (id mod q, C_n, phi_{n+1}) -> C_{n+1}.
Split control everywhere: all cyclic shifts s=1..N-1 of the decoupled sequence (C against x for T1; target C_{n+1} for T3)."""
import sys, os, collections
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, shift_defects, class_sizes, ctrl_defects

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'T123'); os.makedirs(od, exist_ok=True)
summary = {}
for s in regs:
    g = regime(d, s); n = len(g); K = int(g['K'][0]); NA = int(g['NA'][0]); typ = g['type'][0]
    X = g[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].to_numpy(); C = g['C'].to_numpy(); ids = g['id'].to_numpy(); phi = g['phi'].to_numpy()
    r = {'regime': s, 'n': n, 'type': typ, 'N_A': NA, 'K': K}
    # ---- T1
    t1 = {}
    inx = np.array([c in row for c, row in zip(C, X)])
    t1['records_C_in_x'] = int(inx.sum()); t1['ids_C_in_x_first20'] = [int(v) for v in ids[inx][:20]]
    sh_in = [int(sum(C[(i + k) % n] in X[i] for i in range(n))) for k in range(1, n)]
    t1['ctrl_C_in_x_under_shifts'] = {'shifts': n - 1, 'min': min(sh_in, default=None), 'max': max(sh_in, default=None), 'shifts_with_0': sum(v == 0 for v in sh_in)}
    j = (X < C[:, None]).sum(1)
    t1['j_counts'] = {int(k): int(v) for k, v in sorted(collections.Counter(j).items())}
    t1['j_max'] = int(j.max())
    bounds = {}
    for i in range(6):
        viol = int((C > X[:, i]).sum()); viol_strict = int((C >= X[:, i]).sum())
        risk = int((X[:, i] < K).sum())  # records where some C in [K] would exceed x_i
        shv = [int((np.roll(C, -k) > X[:, i]).sum()) for k in range(1, n)]
        bounds['C<=x%d' % (i + 1)] = {'violations': viol, 'violations_of_C<x%d' % (i + 1): viol_strict, 'records_where_bound_can_bind(x%d<K)' % (i + 1): risk,
                                      'ctrl_violations_under_shifts': {'min': min(shv, default=None), 'max': max(shv, default=None), 'shifts_with_0': sum(v == 0 for v in shv)},
                                      'violating_ids_first20': [int(v) for v in ids[C > X[:, i]][:20]]}
    t1['bounds'] = bounds
    tight = [b for b in bounds if bounds[b]['violations'] == 0]
    t1['tightest_bound_C<=x_i'] = tight[0] if tight else None
    t1['C_min_max'] = [int(C.min()), int(C.max())]
    r['T1'] = t1
    # ---- T2
    t2 = {}
    for p in sorted(set(phi.tolist())):
        cs = C[phi == p]
        seen = sorted(set(cs.tolist())); miss = sorted(set(range(1, K + 1)) - set(seen))
        t2[int(p)] = {'records': int(len(cs)), 'C_values_seen': len(seen), 'K': K, 'missing': miss,
                      'status': ('all K values seen: phi does not constrain C [exhaustive]' if not miss else
                                 ('records < K: cannot decide (counting bound)' if len(cs) < K else 'values missing with records >= K: not a proven constraint [not verified]'))}
    r['T2'] = t2
    # ---- T3
    t3 = {}
    if n >= 2:
        Cn = C[:-1]; C1 = C[1:]; p1 = phi[1:]; idn = ids[:-1]
        b = codes(C1.tolist())[0]
        base = codes(list(zip(Cn.tolist(), p1.tolist())))[0]
        D0, nc0 = defect(base, b); _, sd0 = ctrl_defects(base, b)
        t3['(C_n,phi_n+1)'] = {'classes': int(base.max() + 1), 'max_class': int(class_sizes(base).max()), 'D': D0, 'contra_classes': nc0,
                               'ctrl_minD': int(sd0.min()) if len(sd0) else None, 'ctrl_shifts_D0': int((sd0 == 0).sum())}
        for q in (2, 3, 7, 14, 49):
            a = codes(list(zip((idn % q).tolist(), Cn.tolist(), p1.tolist())))[0]
            D, nc = defect(a, b); _, sd = ctrl_defects(a, b)
            cs = class_sizes(a)
            t3['q=%d' % q] = {'classes': int(a.max() + 1), 'max_class': int(cs.max()), 'classes_of_size_1': int((cs == 1).sum()),
                              'possible_keys': q * K * len(set(phi.tolist())), 'transitions': n - 1, 'D': D, 'contra_classes': nc,
                              'ctrl_shifts': len(sd), 'ctrl_minD': int(sd.min()) if len(sd) else None, 'ctrl_shifts_D0': int((sd == 0).sum()),
                              'verdict': ('determines, beyond control' if D == 0 and len(sd) and sd.min() > 0 else
                                          ('D=0 but split closure (control also 0)' if D == 0 else 'does not determine (D>0)'))}
    r['T3'] = t3
    summary[s] = r
    pth = os.path.join(od, 'T123_%s.json' % s); dump(r, pth); print('OUT: ' + pth)
    print(s, 'C in x:', t1['records_C_in_x'], 'jmax', t1['j_max'], 'tight', t1['tight' if False else 'tightest_bound_C<=x_i'],
          'T3', {k: (v['D'], v.get('ctrl_minD')) for k, v in t3.items()})
if regs == REGIMES:
    pth = os.path.join(od, 'T123_summary.json')
    dump({s: {'type': summary[s]['type'], 'C_in_x': summary[s]['T1']['records_C_in_x'], 'ctrl_C_in_x_min': summary[s]['T1']['ctrl_C_in_x_under_shifts']['min'],
              'j_max': summary[s]['T1']['j_max'], 'tightest': summary[s]['T1']['tightest_bound_C<=x_i'],
              'T2': {p: v['status'] for p, v in summary[s]['T2'].items()},
              'T3': {k: [v['D'], v.get('ctrl_minD'), v.get('verdict')] for k, v in summary[s]['T3'].items()}} for s in regs}, pth)
    print('OUT: ' + pth)
