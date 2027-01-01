"""m3.py REGIMES|all -- M3: nonexpansive selector f_h : m_n -> m_{n+1} in F_h(m_n).
State vector s_n: type I  -> m_n (8 gaps of y = sort(x u {C})), s in Delta^7(N_A-7);
                  type II -> (m^x_n, C_n) (7 gaps of x, then C), s in Delta^6(N_A-6) x [K].
F_h(m_n) = Omega (the whole state space of the regime): no proven law ties the next state to h or to m_n
(BRIEF rules: C not in x for type I is built into Omega; the j bounds of type II are not laws, see REPORT section M2/T1).
|Omega| = C(N_A,7) (type I, states m) ; C(N_A,6)*K (type II).
Exhaustive: every pair n<n' in the same group (groups: all / h / (h,cls_n) / (h,phi_n)), metrics L1, Linf, L2:
violation  <=>  d(s_{n+1}, s_{n'+1}) > d(s_n, s_{n'})  (includes inconsistency: d_in = 0 < d_out).
Data Lipschitz constant L = max d_out/d_in over pairs with d_in > 0 (exact; for L2 reported as the exact square L^2)."""
import sys, os
from fractions import Fraction
from math import comb
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from states import states

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'm3'); os.makedirs(od, exist_ok=True)
METRICS = ('L1', 'Linf', 'L2sq')


def dist(A, B, metric):
    D = A[:, None, :] - B[None, :, :]
    if metric == 'L1':
        return np.abs(D).sum(2)
    if metric == 'Linf':
        return np.abs(D).max(2)
    return (D * D).sum(2)


summary = {}
for s in regs:
    g = regime(d, s); st = states(g); n = len(g)
    ids = g['id'].to_numpy(); phi = g['phi'].to_numpy(); h = g['h'].to_numpy(); cls = g['cls'].to_numpy()
    S = st['m'] if st['type'] == 'I' else np.c_[st['mx'], st['C']]
    omega = comb(st['NA'], 7) if st['type'] == 'I' else comb(st['NA'], 6) * st['K']
    r = {'regime': s, 'type': st['type'], 'state': 'm (8 gaps of y)' if st['type'] == 'I' else '(m^x, C)', '|F_h|=|Omega|': omega, 'transitions': n - 1}
    T = n - 1
    IN, OUTv = S[:-1], S[1:]
    splits = {'all': [0] * T, 'h': h[:-1].tolist(), '(h,cls_n)': list(zip(h[:-1].tolist(), cls[:-1].tolist())),
              '(h,phi_n)': list(zip(h[:-1].tolist(), phi[:-1].tolist()))}
    res = {}
    for sp, lab in splits.items():
        groups = {}
        for i, k in enumerate(lab):
            groups.setdefault(k, []).append(i)
        for metric in METRICS:
            tot_pairs = viol = incons = 0
            best = None; Lmax = Fraction(0); Larg = None
            per_group = {}
            for k, idx in groups.items():
                idx = np.array(idx)
                if len(idx) < 2:
                    per_group[str(k)] = {'transitions': int(len(idx)), 'pairs': 0}
                    continue
                din = dist(IN[idx], IN[idx], metric); dout = dist(OUTv[idx], OUTv[idx], metric)
                iu = np.triu_indices(len(idx), 1)
                a, b = din[iu], dout[iu]
                v = b > a
                pg = {'transitions': int(len(idx)), 'pairs': int(len(a)), 'violations': int(v.sum()), 'inconsistent(d_in=0<d_out)': int(((a == 0) & (b > 0)).sum())}
                per_group[str(k)] = pg
                tot_pairs += len(a); viol += int(v.sum()); incons += pg['inconsistent(d_in=0<d_out)']
                if v.any():
                    diff = np.where(v, b - a, -1)
                    q = int(np.argmax(diff))
                    if best is None or diff[q] > best[0]:
                        i1, i2 = int(idx[iu[0][q]]), int(idx[iu[1][q]])
                        best = (int(diff[q]), {'group': str(k), 'n': [int(ids[i1]), int(ids[i1 + 1])], "n'": [int(ids[i2]), int(ids[i2 + 1])],
                                               's_n': S[i1].tolist(), "s_n'": S[i2].tolist(), 's_n+1': S[i1 + 1].tolist(), "s_n'+1": S[i2 + 1].tolist(),
                                               'd_in': int(a[q]), 'd_out': int(b[q]), 'excess': int(diff[q])})
                pos = a > 0
                if pos.any():
                    # exact maximum of b/a: compare by cross multiplication over candidates with the float maximum
                    ratio = np.where(pos, b / np.where(pos, a, 1), -1)
                    mx = ratio.max()
                    cand = np.flatnonzero(ratio >= mx - 1e-9)
                    for q in cand:
                        fr = Fraction(int(b[q]), int(a[q]))
                        if fr > Lmax:
                            Lmax = fr
                            i1, i2 = int(idx[iu[0][q]]), int(idx[iu[1][q]])
                            Larg = {'group': str(k), 'n': [int(ids[i1]), int(ids[i1 + 1])], "n'": [int(ids[i2]), int(ids[i2 + 1])], 'd_in': int(a[q]), 'd_out': int(b[q])}
            e = {'pairs': tot_pairs, 'violations': viol, 'inconsistent': incons,
                 'largest_violation': best[1] if best else None,
                 'L_data': str(Lmax) if metric != 'L2sq' else 'L^2 = %s' % Lmax, 'L_float': float(Lmax) if metric != 'L2sq' else float(Lmax) ** 0.5,
                 'L_attained_by': Larg,
                 'verdict': ('refuted' if viol else ('holds on all %d pairs' % tot_pairs if tot_pairs else 'undecidable: no pair in any group')),
                 'groups': per_group}
            res['%s|%s' % (sp, metric)] = e
    r['tests'] = res
    summary[s] = r
    p = os.path.join(od, 'm3_%s.json' % s); dump(r, p); print('OUT: ' + p)
    print(s, {k: (v['violations'], v['pairs'], round(v['L_float'], 3)) for k, v in res.items() if k.endswith('L1')})
if regs == REGIMES:
    p = os.path.join(od, 'm3_summary.json')
    dump({s: {k: [v['verdict'], v['violations'], v['pairs'], v['L_data'], v['largest_violation']] for k, v in summary[s]['tests'].items()} for s in regs}, p)
    print('OUT: ' + p)
