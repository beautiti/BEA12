"""cone_test.py REGIMES|all -- U2/U16/A6/F_h: the system's step cones C(phi_n -> phi_{n+1} | floor(h/7)) (comparison_v6/other/4_time_layer_v6.py
sec. 4.8-4.10) per regime: (1) in-sample (the system's own construction: cone of ALL steps of the class, threshold M >= 8), whole space or
proper, inequalities, other steps outside, Theta candidate counts; (2) FORWARD (online): for each transition of a class, the cone of the
class's EARLIER steps (only when >= 8 earlier steps, the system threshold) must contain v_n; candidate count for m_{n+1} = #{m' in S :
m' - m_n in cone}; (3) control: the same online cone tested on the steps v_{n+s} of every valid cyclic shift."""
import sys, os, collections, json
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import valid_shifts
from sysstate import sysstate, label, S_iter
from cones import whole, hrep, contains

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'cones'); os.makedirs(od, exist_ok=True)
TH = 8

for s in regs:
    g = regime(d, s); st = sysstate(g); n = len(g); T = n - 1
    V = np.diff(st['m'], axis=0); V7 = V[:, :7]
    assert (V.sum(1) == 0).all()
    byc = collections.defaultdict(list)
    for i, c in enumerate(st['cls']):
        byc[c].append(i)
    S = None
    def Sblocks():
        return S_iter(st['NA'], st['K'], st['type'])
    def count_cands(i, ineq, eqs):
        """#{m' in S : m' - m_i in cone}"""
        tot = 0
        mi7 = st['m'][i, :7]
        for Sb in Sblocks():
            D7 = Sb[:, :7] - mi7
            tot += int(contains(ineq, eqs, D7).sum())
        return tot
    res = {'regime': s, 'type': st['type'], 'S_size': st['S_size'], 'transitions': T, 'classes': {}}
    # (1) in-sample
    for c, idx in sorted(byc.items(), key=lambda kv: -len(kv[1])):
        e = {'label': label(c), 'M': len(idx)}
        G = V7[idx]
        e['affdim'] = int(np.linalg.matrix_rank(G.astype(float)))
        if len(idx) >= TH:
            if whole(G):
                e['cone'] = 'whole V_0'
            else:
                ineq, eqs = hrep(G)
                outside = int((~contains(ineq, eqs, V7)).sum())
                e.update(cone='proper', inequalities=len(ineq), equations=len(eqs), steps_outside=outside, H=[ineq, eqs])
                sizes = [count_cands(i, ineq, eqs) for i in idx]
                e['Theta_in_sample_candidates_min_max'] = [min(sizes), max(sizes)]
                e['Theta_in_sample_true_inside'] = int(contains(ineq, eqs, V7[idx]).sum())
        else:
            e['cone'] = 'below threshold (M < 8)'
        res['classes'][e['label']] = e
    # (2) online forward + (3) control
    fw = {'tested': 0, 'inside': 0, 'whole_space_cases': 0, 'proper_cases': 0, 'first_outside': None, 'cand_min': None, 'cand_max': None,
          'ctrl_inside_rate_by_shift': None}
    vs = valid_shifts(T)
    ctl = np.zeros(len(vs), dtype=np.int64); ctl_tested = 0
    cache = {}
    for c, idx in byc.items():
        for pos_, i in enumerate(idx):
            if pos_ < TH:
                continue
            G = V7[idx[:pos_]]
            fw['tested'] += 1
            key = (c, pos_)
            if whole(G):
                fw['whole_space_cases'] += 1; fw['inside'] += 1
                ctl += 1; ctl_tested += 1
                sz = st['S_size']
            else:
                ineq, eqs = hrep(G)
                fw['proper_cases'] += 1
                ok = bool(contains(ineq, eqs, V7[i:i + 1])[0])
                fw['inside'] += ok
                if not ok and fw['first_outside'] is None:
                    fw['first_outside'] = {'class': label(c), 'id_n': int(st['ids'][i]), 'id_n+1': int(st['ids'][i + 1]), 'v_n': V[i].tolist(),
                                           'earlier_class_steps': pos_, 'inequalities': len(ineq), 'equations': len(eqs)}
                tg = V7[(i + vs) % T]
                ctl += contains(ineq, eqs, tg).astype(np.int64); ctl_tested += 1
                sz = count_cands(i, ineq, eqs)
            fw['cand_min'] = sz if fw['cand_min'] is None else min(fw['cand_min'], sz)
            fw['cand_max'] = sz if fw['cand_max'] is None else max(fw['cand_max'], sz)
    fw['ctrl_inside_min_max_over_shifts'] = [int(ctl.min()), int(ctl.max())] if len(vs) and ctl_tested else None
    res['forward_online'] = fw
    p = os.path.join(od, 'cones_%s.json' % s); dump(res, p); print('OUT: ' + p, flush=True)
    print(s, {k: (v['M'], v.get('cone'), v.get('inequalities'), v.get('steps_outside'), v.get('Theta_in_sample_candidates_min_max')) for k, v in res['classes'].items() if v['M'] >= TH}, fw, flush=True)
