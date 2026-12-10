"""p_build.py REGIMES|all -- the system's polytope P = conv(S), S = Phi(D), per regime, by the system's own construction
(investigation8_v4/code/03_P128.py): Phi(x, C) = (y1-1, y2-y1, ..., y7-y6, N_A-y7), y = sorted(x + [C]); D = 6-sets x of [N_A]
times C in [K] (type II); type I (K = N_A, C not in x): S = all 7-subsets, P = {m_0 >= 0, m_1..m_6 >= 1, m_7 >= 0, sum = N_A-1}
(lattice simplex; proof in REPORT_maps4.md).  Type II: midpoint pruning along e_a - e_b, Qhull proposes, every facet re-derived exactly
(Fractions) from its incident vertices, no point of S may violate.  S11: also compared facet-by-facet with the certificate
geometric_study/1_hull_certificate.json (the system's P_128)."""
import sys, os, itertools, json
from fractions import Fraction
from math import comb
import numpy as np
from common import dump, OUT, REGIMES, load, regime

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'P'); os.makedirs(od, exist_ok=True)
CERT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'geometric_study', '1_hull_certificate.json')


def nullvec(rows):
    A = [[Fraction(int(x)) for x in r] for r in rows]; n = len(A[0]); piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0: A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1:
        return None
    v = [Fraction(0)] * n; v[free[0]] = Fraction(1)
    for i, c in enumerate(piv): v[c] = -A[i][free[0]]
    den = int(np.lcm.reduce([x.denominator for x in v])); w = [int(x * den) for x in v]
    g = int(np.gcd.reduce([abs(x) for x in w if x])); return [x // g for x in w]


def build_II(NA, K):
    from scipy.spatial import ConvexHull
    combs = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
    ms = []
    for c in range(1, K + 1):
        Y = np.sort(np.c_[combs, np.full(len(combs), c)], axis=1)
        ms.append(np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), NA - Y[:, 6]].astype(np.int16))
    S = np.unique(np.concatenate(ms), axis=0).astype(np.int64); del ms
    B = 64
    key = lambda A: (A[:, :7] * (B ** np.arange(7))).sum(1)
    ks = np.sort(key(S))
    def inS(A):
        ok = (A >= 0).all(1); kk = key(A); i = np.minimum(np.searchsorted(ks, kk), len(ks) - 1)
        return ok & (ks[i] == kk)
    cand = np.ones(len(S), bool)
    for a, b in itertools.combinations(range(8), 2):
        e = np.zeros(8, np.int64); e[a] = 1; e[b] = -1
        cand &= ~(inS(S + e) & inS(S - e))
    V = S[cand]
    P7 = V[:, :7].astype(float); hull = ConvexHull(P7)
    facets = {}
    for eq in hull.equations:
        on = tuple(np.where(np.abs(P7 @ eq[:7] + eq[7]) < 1e-7)[0])
        if on in facets.values(): continue
        Vf = V[list(on), :7]; a = nullvec([Vf[i] - Vf[0] for i in range(1, len(Vf))]); b = int(np.dot(a, Vf[0]))
        vals = V[:, :7] @ np.array(a)
        if vals.max() > b: a = [-x for x in a]; b = -b; vals = -vals
        assert vals.max() == b and tuple(np.where(vals == b)[0]) == on
        facets[tuple(a) + (b,)] = on
    F = np.array(sorted(facets), dtype=np.int64)
    viol = max(int((S[s:s + 2_000_000, :7] @ F[:, :7].T - F[:, 7]).max()) for s in range(0, len(S), 2_000_000))
    assert viol <= 0
    vert = sorted(map(tuple, V.tolist()))
    hv = set(map(int, hull.vertices))
    return {'S_size': int(len(S)), 'vertices_after_pruning': int(len(V)), 'qhull_vertices': len(hv), 'all_pruned_points_are_vertices': len(hv) == len(V),
            'facets_7coord(a.m0..m6<=b)': F.tolist(), 'n_facets': int(len(F)), 'max_violation_over_S': viol, 'vertices': [list(v) for v in vert]}


def to8(F7, NA):
    """a.(m0..m6) <= b with m7 = (NA-1) - sum  ->  8-coordinate form with a_7 = 0"""
    return [list(r[:7]) + [0, r[7]] for r in F7]


for s in regs:
    g = regime(d, s); NA = int(g['NA'].iloc[0]); K = int(g['K'].iloc[0]); typ = g['type'].iloc[0]
    r = {'regime': s, 'type': typ, 'N_A': NA, 'K': K, 'sum_m': NA - 1}
    if typ == 'I':
        r['construction'] = 'type I: S = Phi(D) = all 7-subsets (C not in x), P = {m_0>=0, m_1..m_6>=1, m_7>=0, sum=N_A-1} (lattice simplex, proof in report)'
        ineq = [[-1, 0, 0, 0, 0, 0, 0, 0, 0]] + [[0] * k + [-1] + [0] * (7 - k) + [-1] for k in range(1, 7)] + [[0, 0, 0, 0, 0, 0, 0, -1, 0]]
        r['inequalities_8(a0..a7,b)'] = ineq; r['n_facets'] = 8; r['S_size'] = comb(NA, 7)
    else:
        b = build_II(NA, K)
        r.update({k: v for k, v in b.items() if k != 'facets_7coord(a.m0..m6<=b)'})
        F7 = b['facets_7coord(a.m0..m6<=b)']
        r['inequalities_8(a0..a7,b)'] = to8(F7, NA)
        if s == 'S11':
            cert = json.load(open(CERT))
            # certificate inequalities in 8 coordinates; normalise both to 7-coordinate form a'.m0..6 <= b' by eliminating m7
            def norm7(a, bb):
                a7 = a[7]; aa = [a[i] - a7 for i in range(7)]; b2 = bb - a7 * 36
                gg = int(np.gcd.reduce([abs(x) for x in aa + [b2] if x])) or 1
                return tuple([x // gg for x in aa] + [b2 // gg])
            C7 = {norm7(c['a'], c['b']) for c in cert['inequalities_a_dot_m_le_b']}
            M7 = {tuple(f) for f in F7}
            r['certificate_comparison'] = {'certificate_facets': len(C7), 'computed_facets': len(M7), 'identical_sets': C7 == M7,
                                           'certificate_vertices': len(cert['vertices']), 'computed_vertices': b['vertices_after_pruning']}
    p = os.path.join(od, 'P_%s.json' % s); dump(r, p); print('OUT: ' + p, flush=True)
    print(s, typ, r['n_facets'], r.get('certificate_comparison'), flush=True)
