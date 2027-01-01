"""j_test.py REGIMES|all -- U6, U8, U14, M2 on the system state.
U6: forbidden 'j != 3 -> 3' (transitions with j_n != 3 and j_{n+1} = 3); Coxeter generator s_j: when j changes, do m_n and m_{n+1}
differ only in the two coordinates adjacent to C (positions j_n, j_n+1 of m)?  |Delta j| = 1?
U8: is a change of cell j preceded by a meeting C = x_i (a zero interior gap of m adjacent to C at n)?
U14: Minkowski fibre: candidates for m_{n+1} inside cell j' = #{m' in S having a representation with j = j'} (exact, from S) when j_{n+1}
were known; forward: j_{n+1} must first be determined (see M2(d)).
M2: (a) Delta j in {-1,0,1}; (b) w_n = g_{n+1} g_n^{-1} adjacent transposition, generated subgroup; (c) order isomorphism keeps C;
(d) j_{n+1} from (j_n, phi_n, h_n, class_n) -- identical definitions to maps2/m2.py (j is the same in both conventions)."""
import sys, os, collections, itertools
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, zero_shifts, valid_shifts
from sysstate import sysstate

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'j'); os.makedirs(od, exist_ok=True)

for s in regs:
    g = regime(d, s); st = sysstate(g); n = len(g); Nt = n - 1; ids = st['ids']; j = st['j']; m = st['m']; X = st['X']; C = st['C']
    cls = g['cls'].to_numpy(); phi = st['phi']; h = st['h']
    r = {'regime': s, 'type': st['type'], 'transitions': Nt, 'j_values': {int(k): int(v) for k, v in sorted(collections.Counter(j).items())}}
    into3 = [i for i in range(Nt) if j[i] != 3 and j[i + 1] == 3]
    r['U6_forbidden_j!=3->3'] = {'count': len(into3), 'transitions_with_j_n+1=3': int((j[1:] == 3).sum()),
                                 'first': [int(ids[into3[0]]), int(ids[into3[0] + 1]), int(j[into3[0]]), 3] if into3 else None,
                                 'verdict': 'refuted' if into3 else ('holds (no transition into j=3 from j!=3)' if Nt else 'no transition')}
    ch = [i for i in range(Nt) if j[i] != j[i + 1]]
    adj_only = [i for i in ch if set(np.flatnonzero(m[i] != m[i + 1]).tolist()) <= {int(j[i]), int(j[i]) + 1}]
    r['U6_coxeter'] = {'transitions_with_j_change': len(ch), 'Delta_j=+-1': int(sum(1 for i in ch if abs(int(j[i + 1] - j[i])) == 1)),
                       'm_changes_only_in_the_two_coordinates_next_to_C': len(adj_only),
                       'first_counterexample': ({'id_n': int(ids[ch[0]]), 'id_n+1': int(ids[ch[0] + 1]), 'm_n': m[ch[0]].tolist(), 'm_n+1': m[ch[0] + 1].tolist(),
                                                 'j': [int(j[ch[0]]), int(j[ch[0] + 1])], 'coordinates_changed': np.flatnonzero(m[ch[0]] != m[ch[0] + 1]).tolist()}
                                                if ch and ch[0] not in adj_only else None)}
    tie = np.array([c in row for c, row in zip(C, X)])
    r['U8'] = {'records_with_C_equal_x_i(meeting, zero interior gap)': int(tie.sum()), 'j_changes': len(ch),
               'j_changes_preceded_by_a_meeting_at_n': int(sum(1 for i in ch if tie[i])),
               'j_changes_followed_by_a_meeting_at_n+1': int(sum(1 for i in ch if tie[i + 1]))}
    # U14 fibre sizes: #{(x', C') in D with j' = value} and #{m' in S with a representation of that j} -- D-level counts (exact)
    from math import comb
    NA, K = st['NA'], st['K']
    Cmax = K if st['type'] == 'II' else NA
    fib = {}
    for jj in range(7):
        if st['type'] == 'II':
            fib[jj] = sum(comb(c - 1, jj) * comb(NA - c + (1 if True else 0), 6 - jj) - 0 for c in range(1, K + 1))
        else:
            fib[jj] = sum(comb(c - 1, jj) * comb(NA - c, 6 - jj) for c in range(1, NA + 1))
    r['U14_fibres_in_D(x,C)_by_j'] = fib
    # M2
    dj = np.diff(j)
    r['M2'] = {'a_Delta_j_counts': {int(k): int(v) for k, v in sorted(collections.Counter(dj).items())}, 'a_violations': int((np.abs(dj) > 1).sum()),
               'c_position_of_C_not_preserved': int((dj != 0).sum())}
    key = list(zip(j[:-1].tolist(), phi[:-1].tolist(), h[:-1].tolist(), cls[:-1].tolist()))
    a, na = codes(key); b, nb = codes(j[1:].tolist()); D, nc = defect(a, b)
    ex = None; seen = {}
    for i, (k, t) in enumerate(zip(key, j[1:].tolist())):
        if k in seen and j[1:][seen[k]] != t:
            ex = {'key': [str(v) for v in k], 'pair1': [int(ids[seen[k]]), int(ids[seen[k] + 1]), int(j[seen[k] + 1])], 'pair2': [int(ids[i]), int(ids[i + 1]), t]}; break
        seen.setdefault(k, i)
    r['M2']['d'] = {'D': D, 'classes': na, 'counterexample': ex}
    p = os.path.join(od, 'j_%s.json' % s); dump(r, p); print('OUT: ' + p, flush=True)
    print(s, r['U6_forbidden_j!=3->3']['count'], r['U6_coxeter']['m_changes_only_in_the_two_coordinates_next_to_C'], len(ch), r['M2']['a_violations'], D, flush=True)
