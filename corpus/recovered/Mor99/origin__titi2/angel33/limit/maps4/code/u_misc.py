"""u_misc.py REGIMES|all -- U1, U9, U10/U11, U15, U17 + M3 (system state; split by the system's transition class (phi_n, phi_{n+1}, w)),
and (when 'all') U12/T1: coordinate maps between the regimes' simplices in the system coordinates.
U1: every v_n is an integer vector with sum 0 (V_0 cap Z^8 = A_7); the finite step set S - S, counted in Lambda - Lambda (closed form).
U9: the inequality matrix of P restricted to V_0: rank, and the sign pattern A v for the basis e_i - e_7 of V_0.
U10/U11: lattice rounding of an integer vector of V_0 cap Z^8 is the identity (proof); the data contain no continuous pre-image.
U15: cyclic permutation of the 8 coordinate indices: count n with m_{n+1} = sigma^k(m_n) for each k; candidate set {sigma^k m_n} (8 points).
U17/M3: pairs n<n' in the same group: ||m_{n+1}-m_{n'+1}||_1 <= ||m_n-m_{n'}||_1 ? groups: all, h, class (phi_n,phi_{n+1},w)."""
import sys, os, collections
from fractions import Fraction
from math import comb
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import valid_shifts
from sysstate import sysstate, label
from fwd import n_steps

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'misc'); os.makedirs(od, exist_ok=True)


def nonexp(Mx, groups, ids):
    viol = pairs = 0; worst = None; L = Fraction(0); Larg = None
    for idx in groups:
        idx = np.array(idx)
        if len(idx) < 2: continue
        A = Mx[idx]; B = Mx[idx + 1]
        a_ = np.abs(A[:, None] - A[None]).sum(2); b_ = np.abs(B[:, None] - B[None]).sum(2)
        iu = np.triu_indices(len(idx), 1); a_, b_ = a_[iu], b_[iu]
        pairs += len(a_); v = b_ > a_; viol += int(v.sum())
        if v.any():
            q = int(np.argmax(np.where(v, b_ - a_, -1)))
            if worst is None or b_[q] - a_[q] > worst['excess']:
                i1, i2 = int(idx[iu[0][q]]), int(idx[iu[1][q]])
                worst = {'n': [int(ids[i1]), int(ids[i1 + 1])], "n'": [int(ids[i2]), int(ids[i2 + 1])], 'm_n': Mx[i1].tolist(), "m_n'": Mx[i2].tolist(),
                         'm_n+1': Mx[i1 + 1].tolist(), "m_n'+1": Mx[i2 + 1].tolist(), 'd_in': int(a_[q]), 'd_out': int(b_[q]), 'excess': int(b_[q] - a_[q])}
        pos = a_ > 0
        if pos.any():
            q = int(np.argmax(np.where(pos, b_ / np.where(pos, a_, 1), -1))); fr = Fraction(int(b_[q]), int(a_[q]))
            if fr > L: L = fr
    return {'pairs': pairs, 'violations': viol, 'L_data': str(L), 'largest_violation': worst}


summ = {}
for s in regs:
    g = regime(d, s); st = sysstate(g); n = len(g); Nt = n - 1; m = st['m']; ids = st['ids']; V = np.diff(m, axis=0)
    r = {'regime': s, 'type': st['type'], 'transitions': Nt}
    r['U1'] = {'all_steps_integer_sum0': bool((V.sum(1) == 0).all()), 'distinct_steps': len({tuple(v) for v in V.tolist()}),
               'Lambda-Lambda_size(contains S-S)': n_steps(8, st['NA'] - 1), 'S_size': st['S_size'],
               'forward': 'the set of steps admissible from m_n is S - m_n (|S| = %d); V_0 as a finite set gives no further reduction' % st['S_size']}
    A7 = st['A7']
    basis = np.array([[1 if c == i else (-1 if c == 7 else 0) for c in range(8)] for i in range(7)])
    AV = st['A8'] @ basis.T
    r['U9'] = {'facets': int(len(st['b'])), 'rank_of_A_on_V0': int(np.linalg.matrix_rank(A7.astype(float))),
               'sign_pattern_of_A(e_i-e_7)': {'positive': int((AV > 0).sum()), 'zero': int((AV == 0).sum()), 'negative': int((AV < 0).sum())}}
    r['U10_U11'] = {'proof': 'v_n = m_{n+1} - m_n is integral with sum 0, so v_n in A_7; the nearest point of A_7 (or of the coset sum = N_A-1) to an '
                              'integer point is the point itself; rounding acts as the identity on every state and step of the data and cannot be many-to-one on them',
                    'steps_already_integral': '%d/%d' % (int((V.sum(1) == 0).sum()), Nt)}
    perm = collections.Counter()
    for i in range(Nt):
        for k in range(8):
            if (np.roll(m[i], k) == m[i + 1]).all():
                perm[k] += 1
    vs = valid_shifts(Nt)
    r['U15'] = {'transitions_with_m_n+1=sigma^k(m_n)': {int(k): int(v) for k, v in perm.items()}, 'any_k': int(sum(perm.values())),
                'candidate_set_size_if_it_held': 8, 'before': st['S_size'],
                'note': 'sigma^k is an L1 isometry of Z^8 (permutation of coordinates); the data map would be nonexpansive only if the pairs satisfy U17 below'}
    h = st['h'][:-1]
    groups = {'all': [list(range(Nt))], 'h': list(collections.defaultdict(list, {}).values())}
    gh = collections.defaultdict(list); gc = collections.defaultdict(list)
    for i in range(Nt):
        gh[int(h[i])].append(i); gc[st['cls'][i]].append(i)
    r['U17_M3'] = {'L1_all': nonexp(m, [list(range(Nt))], ids), 'L1_by_h': nonexp(m, list(gh.values()), ids),
                   'L1_by_class(phi_n,phi_n+1,w)': nonexp(m, list(gc.values()), ids)}
    summ[s] = st
    p = os.path.join(od, 'misc_%s.json' % s); dump(r, p); print('OUT: ' + p, flush=True)
    print(s, r['U15']['any_k'], r['U17_M3']['L1_by_class(phi_n,phi_n+1,w)']['violations'], r['U17_M3']['L1_by_class(phi_n,phi_n+1,w)']['pairs'], r['U17_M3']['L1_by_class(phi_n,phi_n+1,w)']['L_data'], flush=True)

if regs == REGIMES:
    def maps(src, dst, injective):
        k, k2 = len(src), len(dst); sols = []
        def rec(i, load_, used, a):
            if i == k:
                sols.append(tuple(a)); return
            for jj in range(k2):
                if injective and jj in used: continue
                if load_[jj] + src[i] <= dst[jj]:
                    load_[jj] += src[i]; a.append(jj); used.add(jj)
                    rec(i + 1, load_, used, a)
                    load_[jj] -= src[i]; a.pop()
                    if jj not in a: used.discard(jj)
        rec(0, [0] * k2, set(), [])
        return sols
    bd = {}
    for s1, s2 in zip(REGIMES[:-1], REGIMES[1:]):
        a1, a2 = summ[s1], summ[s2]
        src, dst = a1['m'][-1].tolist(), a2['m'][0].tolist()
        e = {'last_id': int(a1['ids'][-1]), 'first_id': int(a2['ids'][0]), 'source': src, 'target': dst, 'S_source': sum(src), 'S_target': sum(dst)}
        if sum(dst) < sum(src):
            e.update(maps=0, injective_maps=0, verdict='refuted (proof: sum(Am+c) >= sum(m) > target sum)')
        else:
            sol = maps(src, dst, False); soli = maps(src, dst, True)
            ok = sum(1 for row in a2['m'].tolist() if maps(src, row, False)); oki = sum(1 for row in a2['m'].tolist() if maps(src, row, True))
            e.update(maps=len(sol), injective_maps=len(soli), ctrl_records_of_next_regime_reachable=[ok, oki, len(a2['m'])],
                     verdict=('exists: %d maps (%d injective); %d/%d records of %s reachable the same way -> no information' % (len(sol), len(soli), ok, len(a2['m']), s2))
                     if sol else 'refuted (exhaustive)')
        bd['%s->%s' % (s1, s2)] = e
        print(s1, s2, e.get('maps'), e.get('injective_maps'))
    p = os.path.join(od, 'boundaries.json'); dump(bd, p); print('OUT: ' + p)
