"""r05_algebra.py REGIMES|all -- exact algebraic relations between record n and n+1.
(1) F_p linear relations (p prime <= 53): kernel of the matrix with rows [u_{n+1} | u_n | 1], u = (x1..x6, C)  (15 columns).
    Also the static kernel of [u_n | 1] (relations inside one record).  A dynamic relation exists iff
    dim ker(transition) > 2*dim ker(static) (static relations appear once for u_{n+1} and once for u_n).
    Control (only when a dynamic relation appears): the same with u_{n+1} replaced by u_{n+1+s} for every valid shift s.
(2) Berlekamp-Massey over F_p: linear complexity L of the sequences C, x1..x6, sumx (mod p).  A linear recurrence is
    a law candidate only if 2L < N (the recurrence is then checked by N-2L equations beyond those that fix it), and it is
    reported as a law only if no valid cyclic rotation of the same sequence reaches the same excess N-2L (split control);
    L >= N/2 means the generic bound: no recurrence shorter than what any sequence of length N admits.
(3) Eventual periodicity of C, x, (x,C): smallest p with a pre-period n0 such that the sequence repeats at least one full period.
(4) Delta z mod K = Delta C mod K (identity check on all transitions); Delta rank mod C(N_A,6): number of distinct values."""
import sys, os
import numpy as np
from common import load, regime, dump, OUT, REGIMES, comb
from engine import valid_shifts

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
d = load()
od = os.path.join(OUT, 'algebra'); os.makedirs(od, exist_ok=True)


def rank_mod_p(M, p):
    A = (np.array(M, dtype=np.int64) % p).copy()
    r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c] % p:
                piv = i; break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        nz = np.flatnonzero(A[:, c] % p)
        for i in nz:
            if i != r:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
        if r == rows:
            break
    return r


def bm(seq, p):
    """Berlekamp-Massey over F_p (numpy); returns the linear complexity L"""
    s = np.array([int(v) % p for v in seq], dtype=np.int64)
    N = len(s)
    C = np.zeros(N + 2, np.int64); B = np.zeros(N + 2, np.int64); C[0] = B[0] = 1
    L = 0; m = 1; b = 1
    for n in range(N):
        dd = int((C[:L + 1] * s[n - L:n + 1][::-1]).sum() % p) if L > 0 else int(s[n] % p)
        if dd == 0:
            m += 1; continue
        coef = dd * pow(b, p - 2, p) % p
        if 2 * L <= n:
            T = C.copy()
            C[m:] = (C[m:] - coef * B[:N + 2 - m]) % p
            L = n + 1 - L; B = T; b = dd; m = 1
        else:
            C[m:] = (C[m:] - coef * B[:N + 2 - m]) % p
            m += 1
    return L


def period(seq):
    N = len(seq)
    for p in range(1, N):
        # smallest n0 such that seq[i]==seq[i+p] for all i>=n0
        n0 = N - p
        while n0 > 0 and seq[n0 - 1] == seq[n0 - 1 + p]:
            n0 -= 1
        if N - n0 >= 2 * p:
            return p, n0
    return None, None


res_all = {}
for s in regs:
    g = regime(d, s); n = len(g); K = int(g['K'][0]); NA = int(g['NA'][0])
    U = g[['x1', 'x2', 'x3', 'x4', 'x5', 'x6', 'C']].to_numpy().astype(np.int64)
    r = {'regime': s, 'n': n, 'transitions': n - 1}
    lin = {}
    for p in PR:
        st = rank_mod_p(np.c_[U, np.ones(n, np.int64)], p); kst = 8 - st
        if n >= 2:
            M = np.c_[U[1:], U[:-1], np.ones(n - 1, np.int64)]
            rt = rank_mod_p(M, p); kt = 15 - rt
        else:
            kt = None
        e = {'static_kernel_dim': kst, 'transition_kernel_dim': kt, 'rows': n - 1,
             'dynamic_relation': (kt is not None and kt > 2 * kst)}
        if e['dynamic_relation']:
            vs = valid_shifts(n - 1)
            ctl = []
            for sh in vs:
                Mc = np.c_[np.roll(U[1:], -int(sh), axis=0), U[:-1], np.ones(n - 1, np.int64)]
                ctl.append(15 - rank_mod_p(Mc, p))
            e['ctrl_kernel_dims'] = {'valid_shifts': len(vs), 'min': min(ctl) if ctl else None, 'max': max(ctl) if ctl else None,
                                     'shifts_with_same_or_larger_kernel': sum(c >= kt for c in ctl)}
        lin[p] = e
    r['linear_Fp'] = lin
    seqs = {'C': g['C'].tolist(), 'sumx': g['sumx'].tolist()}
    for k in range(1, 7):
        seqs['x%d' % k] = g['x%d' % k].tolist()
    lc = {}
    for name, sq in seqs.items():
        lc[name] = {}
        for p in PR:
            L = bm(sq, p)
            e = {'L': L, 'N': n, 'N-2L': n - 2 * L, 'law_candidate(2L<N)': 2 * L < n}
            if 2 * L < n:
                # control: all valid cyclic rotations of the same sequence (same values, order decoupled from the start)
                ex = [n - 2 * bm(sq[int(k):] + sq[:int(k)], p) for k in valid_shifts(n)]
                e['ctrl_rotations'] = len(ex); e['ctrl_max_excess'] = max(ex) if ex else None
                e['ctrl_rotations_with_excess_ge_observed'] = sum(v >= n - 2 * L for v in ex)
                e['verdict'] = 'recurrence beyond control' if ex and max(ex) < n - 2 * L else 'split artifact (rotations reach the same excess)'
            lc[name][p] = e
    r['linear_complexity'] = lc
    r['bm_law_candidates'] = [(nm, p, v['L'], n, v.get('verdict')) for nm, dd_ in lc.items() for p, v in dd_.items() if v['law_candidate(2L<N)']]
    r['periodicity'] = {nm: period(sq) for nm, sq in [('C', seqs['C']), ('x', g['xt'].tolist()), ('xC', list(zip(g['xt'].tolist(), seqs['C'])))]}
    z = g['z'].to_numpy(); rk = g['rank'].to_numpy(); C = g['C'].to_numpy()
    if n >= 2:
        r['dz_modK_equals_dC_modK'] = int(((np.diff(z) % K) == (np.diff(C) % K)).sum())
        dr = np.diff(rk) % comb(NA, 6)
        r['drank_mod_binom_distinct'] = int(len(set(dr.tolist())))
        r['drank_repeated_values'] = int(n - 1 - len(set(dr.tolist())))
    res_all[s] = r
    pth = os.path.join(od, 'algebra_%s.json' % s); dump(r, pth); print('OUT: ' + pth)
    print(s, 'dyn rel primes:', [p for p in PR if lin[p]['dynamic_relation']], 'BM cand:', r['bm_law_candidates'][:6], 'period', r['periodicity'])
if regs == REGIMES:
    pth = os.path.join(od, 'algebra_summary.json')
    dump({s: {'dynamic_relation_primes': [p for p in PR if res_all[s]['linear_Fp'][p]['dynamic_relation']],
              'static_kernel_primes': {p: res_all[s]['linear_Fp'][p]['static_kernel_dim'] for p in PR if res_all[s]['linear_Fp'][p]['static_kernel_dim']},
              'bm_law_candidates': res_all[s]['bm_law_candidates'], 'periodicity': res_all[s]['periodicity'],
              'dz_identity': res_all[s].get('dz_modK_equals_dC_modK'), 'transitions': res_all[s]['transitions'],
              'drank_repeated_values': res_all[s].get('drank_repeated_values')} for s in regs}, pth)
    print('OUT: ' + pth)
