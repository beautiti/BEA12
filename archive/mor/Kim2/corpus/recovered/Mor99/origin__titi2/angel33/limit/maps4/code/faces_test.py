"""faces_test.py REGIMES|all -- U3, U5, U13, A3, A4, M1 with the system's polytope P (out/P) and T(m_n) (tight inequalities).
U3: d(m_n) = 7 - rank(A_T) < 7 iff T(m_n) != {} (proof: rank(A_empty) = 0).  U5/U13: when T(m_n) != {}, is v_n tangent to the face
sigma = {m in P : A_T m = b_T}, i.e. does m_{n+1} stay on sigma?  Candidate set if the restriction held: S cap sigma (exact count).
A3/M1(b): face of m_n -> face of m_{n+1} (exact tight sets T): determination D, contradiction pair, online candidate faces, control.
A4: every inequality (facet) of P: transitions from the facet, staying on it, control, first leaving.  M1(a): m^x_n -> m^x_{n+1}."""
import sys, os, collections
from math import comb
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, zero_shifts, valid_shifts
from sysstate import sysstate, S_iter

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'faces'); os.makedirs(od, exist_ok=True)


def face_counts(st):
    """exact number of points of S whose tight set is exactly Z, for every Z (dict frozenset -> count)"""
    A8, b = st['A8'], st['b']; nf = len(b)
    if st['type'] == 'I':
        NA = st['NA']; out = {}
        # facets: 0: m0>=0, 1..6: m_k>=1, 7: m7>=0 ; exact tight set Z: coordinates in Z at their bound, others strictly above
        import itertools
        for r in range(0, 8):
            for Z in itertools.combinations(range(8), r):
                f = 8 - r
                out[frozenset(Z)] = comb(NA - 8, f - 1) if f >= 1 and NA - 8 >= f - 1 else 0
        return out
    cnt = collections.Counter()
    for Sb in S_iter(st['NA'], st['K'], st['type']):
        for s0 in range(0, len(Sb), 1_000_000):
            blk = Sb[s0:s0 + 1_000_000]
            tight = (blk @ A8.T) == b
            keys = np.packbits(tight, axis=1)
            u, c = np.unique(keys, axis=0, return_counts=True)
            for kk, cc in zip(u, c):
                bits = np.unpackbits(kk)[:nf]
                cnt[frozenset(np.flatnonzero(bits).tolist())] += int(cc)
    return dict(cnt)


def on_face_count(fc, T):
    """# points of S on the face {A_T m = b_T}: tight set contains T"""
    return sum(c for Z, c in fc.items() if T <= Z)


for s in regs:
    g = regime(d, s); st = sysstate(g); n = len(g); T_ = st['T']; ids = st['ids']; Nt = n - 1
    vs = valid_shifts(Nt)
    fc = face_counts(st)
    assert sum(fc.values()) == st['S_size'], (sum(fc.values()), st['S_size'])
    r = {'regime': s, 'type': st['type'], 'facets_of_P': int(len(st['b'])), 'S_size': st['S_size']}
    dims = collections.Counter(st['dim'].tolist())
    r['U3'] = {'face_dimension_distribution': {int(k): int(v) for k, v in sorted(dims.items())},
               'records_with_T_empty(dim 7)': int(sum(1 for t in T_ if not t)),
               'd<7_iff_T_nonempty_checked_on_all_records': all((st['dim'][i] < 7) == bool(T_[i]) for i in range(n)),
               'proof': 'd = 7 - rank(A_T); rank(A_empty) = 0 and rank(A_T) >= 1 for T non-empty (every row is non-zero): d < 7 iff T != {}'}
    # U5 / U13 tangency
    act = [i for i in range(Nt) if T_[i]]
    stay = [i for i in act if T_[i] <= T_[i + 1]]
    leave = [i for i in act if not (T_[i] <= T_[i + 1])]
    ctl = [sum(1 for i in act if T_[i] <= T_[(i + 1 + int(sh)) % n]) for sh in vs]
    sizes = {}
    for i in act:
        key = T_[i]
        if key not in sizes:
            sizes[key] = on_face_count(fc, key)
    r['U5_U13'] = {'transitions_from_a_face(T active)': len(act), 'v_tangent(m_n+1 stays on sigma)': len(stay), 'leaves_sigma': len(leave),
                   'first_leaving': ({'id_n': int(ids[leave[0]]), 'id_n+1': int(ids[leave[0] + 1]), 'm_n': st['m'][leave[0]].tolist(), 'm_n+1': st['m'][leave[0] + 1].tolist(),
                                      'T(m_n)': sorted(T_[leave[0]]), 'T(m_n+1)': sorted(T_[leave[0] + 1])} if leave else None),
                   'ctrl_stay_min_max': [min(ctl), max(ctl)] if ctl else None,
                   'candidate_if_restricted(S cap sigma)_min_max': [min(sizes[T_[i]] for i in act), max(sizes[T_[i]] for i in act)] if act else None,
                   'before': st['S_size'],
                   'non_injective_collapse': 'the map m -> face(m) is many-to-one: %d records share %d distinct faces' % (n, len(set(T_)))}
    # A3 / M1(b): face -> face
    a, na = codes([tuple(sorted(t)) for t in T_[:-1]]); b, nb = codes([tuple(sorted(t)) for t in T_[1:]])
    D, nc = defect(a, b)
    cex = None; seen = {}
    for i in range(Nt):
        if T_[i] in seen and T_[seen[T_[i]] + 1] != T_[i + 1]:
            a0 = seen[T_[i]]
            cex = {'pair1': [int(ids[a0]), int(ids[a0 + 1])], 'pair2': [int(ids[i]), int(ids[i + 1])], 'face_n': sorted(T_[i]),
                   'face_n+1': [sorted(T_[a0 + 1]), sorted(T_[i + 1])]}
            break
        seen.setdefault(T_[i], i)
    hist = {}; ins = tested = 0; csz = []; first = None
    exact = lambda Z: fc.get(Z, 0)
    for i in range(Nt):
        cand = hist.get(T_[i])
        if cand:
            tested += 1; csz.append(sum(exact(z) for z in cand))
            if T_[i + 1] in cand: ins += 1
            elif first is None: first = {'id_n': int(ids[i]), 'face_n+1': sorted(T_[i + 1]), 'candidate_faces': [sorted(z) for z in cand]}
        hist.setdefault(T_[i], set()).add(T_[i + 1])
    ctl3 = []
    for sh in vs:
        hh = {}; c_ = 0
        for i in range(Nt):
            tgt = T_[(i + 1 + int(sh)) % n]
            cc = hh.get(T_[i])
            if cc and tgt in cc: c_ += 1
            hh.setdefault(T_[i], set()).add(tgt)
        ctl3.append(c_)
    r['A3_M1b'] = {'distinct_faces_occupied': len(set(T_)), 'D(face_n -> face_n+1)': D, 'contra_classes': nc, 'counterexample': cex,
                   'online': {'tested': tested, 'true_inside': ins, 'first_outside': first, 'candidates_min_max': [min(csz), max(csz)] if csz else None},
                   'ctrl_online_inside_min_max': [min(ctl3), max(ctl3)] if ctl3 else None, 'before': st['S_size']}
    # A4 facets
    fac = {}
    for f in range(len(st['b'])):
        on = np.array([f in t for t in T_])
        fr = int(on[:-1].sum())
        if fr == 0:
            continue
        stv = int((on[:-1] & on[1:]).sum())
        lv = np.flatnonzero(on[:-1] & ~on[1:])
        c4 = [int((on[:-1] & np.roll(on[1:], -int(sh))).sum()) for sh in vs]
        fac[f] = {'inequality': st['P']['inequalities_8(a0..a7,b)'][f], 'from': fr, 'stay': stv, 'ctrl_stay_min_max': [min(c4), max(c4)] if c4 else None,
                  'first_leaving': [int(ids[lv[0]]), int(ids[lv[0] + 1])] if len(lv) else None, 'points_of_S_on_facet': on_face_count(fc, frozenset([f]))}
    r['A4'] = {'facets_touched': len(fac), 'from_total': sum(v['from'] for v in fac.values()), 'stay_total': sum(v['stay'] for v in fac.values()), 'facets': fac}
    # M1(a) boundary restriction m -> m^x (delete C)
    X = st['X']; MX = np.c_[X[:, :1] - 1, np.diff(X, axis=1), st['NA'] - X[:, -1:]]
    a, na = codes([tuple(v) for v in MX[:-1].tolist()]); b, nb = codes([tuple(v) for v in MX[1:].tolist()])
    D1, _ = defect(a, b)
    e = {'transitions': Nt, 'distinct_keys': na, 'D': D1}
    if D1:
        seen = {}
        for i in range(Nt):
            k = tuple(MX[i])
            if k in seen and tuple(MX[seen[k] + 1]) != tuple(MX[i + 1]):
                e['counterexample'] = {'pair1': [int(ids[seen[k]]), int(ids[seen[k] + 1])], 'pair2': [int(ids[i]), int(ids[i + 1])], 'm^x': list(k)}
                break
            seen.setdefault(k, i)
        e['verdict'] = 'refuted'
    else:
        e['verdict'] = 'undecidable: all keys distinct (%d of %d), every function fits' % (na, Nt) if na == Nt else 'see zero_shifts'
    r['M1a'] = e
    p = os.path.join(od, 'faces_%s.json' % s); dump(r, p); print('OUT: ' + p, flush=True)
    print(s, 'U5 stay/act', len(stay), len(act), 'ctrl', r['U5_U13']['ctrl_stay_min_max'], 'A3 D', D, 'online', ins, tested, r['A3_M1b']['ctrl_online_inside_min_max'], 'M1a', e['verdict'][:12], flush=True)
