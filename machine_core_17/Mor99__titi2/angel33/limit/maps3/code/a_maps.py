"""a_maps.py REGIMES|all -- maps A1-A6 as FORWARD questions (BRIEF_maps3).
For every map: (i) candidate-set size for record n+1 before / after the map, (ii) is the true n+1 always inside (else first
counterexample with ids and values), (iii) the same with the target decoupled by every valid cyclic shift (control).
State s_n: type I m_n (8 gaps of y); type II (m^x_n, C_n).  Omega = all states of the regime: |Omega| = C(N_A,7) (I), C(N_A,6)*K (II).
"Online" = built only from records before n (a genuine forward test); "in-sample" = built from all records (retrospective, labelled so)."""
import sys, os, itertools, json
from math import comb, gcd
from fractions import Fraction
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, zero_shifts, valid_shifts
from states import states
from fwd import count_ball, count_ball_II, n_simplex, n_steps

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'A'); os.makedirs(od, exist_ok=True)


def st_vec(st):
    return st['m'] if st['type'] == 'I' else np.c_[st['mx'], st['C']]


def ball(st, p, r):
    if st['type'] == 'I':
        return count_ball(st['NA'] - 7, [int(v) for v in p], int(r))
    return count_ball_II(st['NA'] - 6, [int(v) for v in p], int(r), st['K'])


def omega(st):
    return comb(st['NA'], 7) if st['type'] == 'I' else comb(st['NA'], 6) * st['K']


# ---------------- A1 semidirect product ----------------
def A1(g, st):
    K = st['K']; C0 = st['C'] - 1; n = len(C0); phi = g['phi'].to_numpy(); h = g['h'].to_numpy(); j = st['j']
    units = [u for u in range(1, K) if gcd(u, K) == 1] if K > 1 else [0]
    # composition law of Aff(Z_K) = Z_K x| Z_K^*: (a,u)*(b,v) = (a+u b, u v); action (a,u).c = u c + a
    cc = np.arange(K)
    ok = True
    for u in units:
        for v in units:
            A, B, Cc = np.meshgrid(np.arange(K), np.arange(K), cc, indexing='ij')
            lhs = (u * ((v * Cc + B) % K) + A) % K
            rhs = (((u * v) % K) * Cc + (A + u * B) % K) % K
            ok &= bool((lhs == rhs).all())
    res = {'group': 'Aff(Z_K) = Z_K x| Z_K^*, |G| = %d' % (K * len(units)), 'composition_law_verified_exhaustively': ok,
           'time_part': 'Z_7 acting on phi by phi -> phi + h (mod 7)'}
    # time: phi_{n+1} = phi_n + h_n mod 7
    tl = int(((phi[:-1] + h[:-1]) % 7 == phi[1:]).sum())
    res['time_law_phi_n+1=phi_n+h_n_mod7'] = '%d/%d' % (tl, n - 1)
    # orbits of C under the full group: transitive -> candidate set = Z_K
    res['C_orbit_under_full_group'] = K
    # cyclic subgroups <g>: candidate C_{n+1} in <g>.C_n ; exhaustive over all g; control over all valid shifts
    T = n - 1
    vs = valid_shifts(T)
    P = np.zeros((len(vs) + 1, K * K))
    src = C0[:-1]; tgt = C0[1:]
    for r_, s in enumerate([0] + list(vs)):
        P[r_] = np.bincount(src * K + np.roll(tgt, -int(s)), minlength=K * K)
    elems = [(a, u) for u in units for a in range(K)]
    M = np.zeros((K * K, len(elems)))
    sizes = []
    for e, (a, u) in enumerate(elems):
        orb_mean = 0
        for c in range(K):
            orb = set(); x = c
            while x not in orb:
                orb.add(x); x = (u * x + a) % K
            for y in orb:
                M[c * K + y, e] = 1
            orb_mean += len(orb)
        sizes.append(Fraction(orb_mean, K))
    cov = P @ M  # rows: observed + shifts, cols: elements
    obs = cov[0]; ctl = cov[1:] if len(vs) else np.zeros((1, len(elems)))
    beyond = [e for e in range(len(elems)) if len(vs) and obs[e] > ctl[:, e].max() and sizes[e] < K]
    # family-level control: treat each row (observed or a shift) as 'observed' and count elements beating every other row
    small = np.array([sz < K for sz in sizes])
    fam = []
    if len(vs):
        for r_ in range(cov.shape[0]):
            others = np.delete(cov, r_, axis=0).max(0)
            fam.append(int(((cov[r_] > others) & small).sum()))
    best = max(range(len(elems)), key=lambda e: (obs[e] - (ctl[:, e].max() if len(vs) else 0), -sizes[e]))
    res['cyclic_subgroups'] = {'elements_tested': len(elems), 'transitions': T, 'valid_shifts': len(vs),
                               'elements_whose_coverage_exceeds_every_shift_with_orbits_smaller_than_K': len(beyond),
                               'family_control(same count when a shift plays the observed role): min,max over shifts': [min(fam[1:]), max(fam[1:])] if len(fam) > 1 else None,
                               'family_verdict': ('beyond family control' if len(fam) > 1 and fam[0] > max(fam[1:]) else 'family split: shifted targets produce as many such elements'),
                               'example': ({'g=(a,u)': elems[best], 'mean_orbit_size': str(sizes[best]), 'coverage': int(obs[best]),
                                            'ctrl_max': int(ctl[:, best].max()) if len(vs) else None} if T else None),
                               'all_elements_full_coverage': [elems[e] for e in range(len(elems)) if obs[e] == T][:5],
                               'full_coverage_needs_mean_orbit': min([sizes[e] for e in range(len(elems)) if obs[e] == T], default=None).__str__()}
    res['forward'] = {'before': {'C': K, 'j': 7, 'phi': 7, 'joint': K * 49},
                      'after_full_group_orbit': {'C': K, 'j': 7, 'phi': 1, 'joint': K * 7},
                      'true_n+1_inside': '%d/%d (phi via h exactly; C, j: orbit = whole set)' % (tl, T),
                      'reduction': 'phi only (7 -> 1, given h_n); C and j: none'}
    return res


# ---------------- A2 Babai / unimodular rounding ----------------
def round_An(x, S):
    """closest point of {m in Z^k, sum m = S} to real x (Conway-Sloane for A_n cosets): round, then correct the sum
    along the largest/smallest fractional parts."""
    f = np.floor(x + 0.5); dd = int(round(S - f.sum()))
    if dd != 0:
        frac = x - f
        order = np.argsort(-frac) if dd > 0 else np.argsort(frac)
        for i in order[:abs(dd)]:
            f[i] += 1 if dd > 0 else -1
    return f.astype(int)


def babai_np(x, S):
    """Babai nearest plane in the root basis b_i = e_i - e_{i+1} of A_{k-1}, coset sum = S (start at S e_1)."""
    k = len(x)
    B = np.array([[1 if c == i else (-1 if c == i + 1 else 0) for c in range(k)] for i in range(k - 1)], float)
    Q = B.copy()
    for i in range(k - 1):
        for jj in range(i):
            Q[i] -= (B[i] @ Q[jj]) / (Q[jj] @ Q[jj]) * Q[jj]
    base = np.zeros(k); base[0] = S
    t = x - base; coef = np.zeros(k - 1)
    for i in range(k - 2, -1, -1):
        c = round((t @ Q[i]) / (Q[i] @ Q[i])); coef[i] = c; t = t - c * B[i]
    return (base + coef @ B).astype(int)


def A2(g, st):
    V = st_vec(st).astype(float); n = len(V); typ = st['type']; S = st['NA'] - (7 if typ == 'I' else 6); K = st['K']
    kk = V.shape[1]
    cbar = np.full(kk, S / (kk if typ == 'I' else kk - 1)); 
    if typ == 'II':
        cbar[-1] = (K + 1) / 2
    grid = [-1, -0.5, 0, 0.5, 1]
    out = []
    for al, be, ga in itertools.product(grid, repeat=3):
        de = 1 - al - be - ga
        rows = []
        for i in range(2, n - 1):
            x = al * V[i] + be * V[i - 1] + ga * V[i - 2] + de * cbar
            if typ == 'I':
                pr = [round_An(x, S), babai_np(x, S)]
            else:
                pr = [np.r_[round_An(x[:-1], S), min(max(int(np.floor(x[-1] + 0.5)), 1), K)],
                      np.r_[babai_np(x[:-1], S), min(max(int(np.floor(x[-1] + 0.5)), 1), K)]]
            rows.append([int(np.abs(V[i + 1] - p).sum()) for p in pr])
        if not rows:
            continue
        R = np.array(rows)
        out.append({'alpha,beta,gamma,delta(centroid)': [al, be, ga, de],
                    'exact_hits_canonical': int((R[:, 0] == 0).sum()), 'exact_hits_babai_root_basis': int((R[:, 1] == 0).sum()),
                    'residual_L1_min': int(R[:, 0].min()), 'residual_L1_max': int(R[:, 0].max()), 'transitions': len(R)})
    res = {'combinations': len(out), 'any_exact_hit': max((o['exact_hits_canonical'] + o['exact_hits_babai_root_basis'] for o in out), default=0),
           'best_by_max_residual': min(out, key=lambda o: o['residual_L1_max']) if out else None,
           'lll_note': 'the root basis e_i - e_{i+1} of A_n is LLL-reduced (Gram = Cartan matrix, |mu| = 1/2, Lovasz 3/4 <= 1 - 1/4); Voronoi cell of A_n contains one lattice point, so "reduction to the Voronoi cell" = exact hit'}
    # forward ball around centroid prediction (delta=1) and around m_n (alpha=1), online radius
    fw = {}
    for name, coef in (('centroid', (0, 0, 0)), ('previous_state', (1, 0, 0))):
        al, be, ga = coef; de = 1 - al - be - ga
        preds, resid = [], []
        for i in range(0, n - 1):
            x = al * V[i] + de * cbar
            p = round_An(x, S) if typ == 'I' else np.r_[round_An(x[:-1], S), min(max(int(np.floor(x[-1] + 0.5)), 1), K)]
            preds.append(p); resid.append(int(np.abs(V[i + 1] - p).sum()))
        resid = np.array(resid)
        inside = 0; sizes = []; first_out = None
        for i in range(1, n - 1):
            r = resid[:i].max()
            if resid[i] <= r:
                inside += 1
            elif first_out is None:
                first_out = {'id_n+1': int(g['id'].iloc[i + 1]), 'residual': int(resid[i]), 'online_radius': int(r)}
            sizes.append(ball(st, preds[i], r))
        Rall = int(resid.max()) if len(resid) else 0
        shift_r = [int(np.abs(np.roll(V[1:], -int(s), axis=0) - np.array(preds)).sum(1).max()) for s in valid_shifts(n - 1)]
        fw[name] = {'online': {'tested': n - 2, 'true_inside': inside, 'first_outside': first_out,
                               'candidate_size_min': min(sizes) if sizes else None, 'candidate_size_max': max(sizes) if sizes else None},
                    'in_sample_radius_R': Rall, 'in_sample_ball_size_at_last_prediction': ball(st, preds[-1], Rall) if preds else None,
                    'ctrl_shift_radius_min_max': [min(shift_r), max(shift_r)] if shift_r else None}
    res['forward'] = {'before': omega(st), 'balls': fw}
    return res


# ---------------- A3/A4 faces and facets ----------------
def A34(g, st):
    V = st['m'] if st['type'] == 'I' else st['mx']; n = len(V); k = V.shape[1]; S = int(V[0].sum())
    ids = g['id'].to_numpy()
    Z = [tuple(np.flatnonzero(r == 0).tolist()) for r in V]
    # A3: minimal face Z_n -> Z_{n+1}
    a, na = codes(Z[:-1]); b, nb = codes(Z[1:])
    D, nc = defect(a, b)
    rel = lambda z: comb(S - 1, k - len(z) - 1) if k - len(z) - 1 >= 0 and S >= 1 else 0  # points with exactly zero set z
    faces_possible = sum(1 for r_ in range(k) for _ in itertools.combinations(range(k), r_))
    # online forward: candidate faces = faces that followed Z_n earlier
    hist = {}; inside = 0; tested = 0; sizes = []; first = None
    for i in range(n - 1):
        cand = hist.get(Z[i])
        if cand:
            tested += 1
            sz = sum(rel(z) for z in cand); sizes.append(sz)
            if Z[i + 1] in cand:
                inside += 1
            elif first is None:
                first = {'id_n': int(ids[i]), 'Z_n': list(Z[i]), 'Z_n+1': list(Z[i + 1]), 'candidate_faces': [list(z) for z in sorted(cand)]}
        hist.setdefault(Z[i], set()).add(Z[i + 1])
    vs = valid_shifts(n - 1)
    ctl_inside = []
    for s in vs:
        hh = {}; ins = 0
        Zt = [Z[(i + 1 + int(s)) % n] if (i + 1 + int(s)) % n != 0 else Z[0] for i in range(n - 1)]
        for i in range(n - 1):
            c = hh.get(Z[i])
            if c and Zt[i] in c:
                ins += 1
            hh.setdefault(Z[i], set()).add(Zt[i])
        ctl_inside.append(ins)
    cex = None
    seen = {}
    for i in range(n - 1):
        if Z[i] in seen and Z[seen[Z[i]] + 1] != Z[i + 1]:
            a0 = seen[Z[i]]
            cex = {'pair1': [int(ids[a0]), int(ids[a0 + 1])], 'pair2': [int(ids[i]), int(ids[i + 1])], 'Z_n': list(Z[i]),
                   'Z_n+1 (pair1, pair2)': [list(Z[a0 + 1]), list(Z[i + 1])], 'm (pair1 n, n+1)': [V[a0].tolist(), V[a0 + 1].tolist()],
                   'm (pair2 n, n+1)': [V[i].tolist(), V[i + 1].tolist()]}
            break
        seen.setdefault(Z[i], i)
    A3 = {'faces_of_Delta(proper nonempty minimal faces)': faces_possible, 'D(Z_n -> Z_n+1)': D, 'classes': na, 'contra_classes': nc, 'counterexample': cex,
          'online': {'tested(Z_n seen before)': tested, 'true_face_in_candidate_faces': inside, 'first_outside': first,
                     'candidate_states_min': min(sizes) if sizes else None, 'candidate_states_max': max(sizes) if sizes else None},
          'before_states': n_simplex(k, S),
          'ctrl_online_inside_min_max': [min(ctl_inside), max(ctl_inside)] if ctl_inside else None,
          'lifting': 'lifting a face transition Z_n -> Z_n+1 back to Delta leaves every point of the relative interior of face Z_n+1 possible: %s states for |Z|=0' % rel(())}
    # A4: facets F_i = {m_i = 0} and boundary
    fac = {}
    for i in range(k):
        on = V[:-1, i] == 0; stay = on & (V[1:, i] == 0)
        ctl = [int((on & (np.roll(V[1:, i], -int(s)) == 0)).sum()) for s in vs]
        sub = np.flatnonzero(on)
        aa, naa = codes([tuple(V[t]) for t in sub]); bb, _ = codes([tuple(V[t + 1]) for t in sub])
        Df = defect(aa, bb)[0] if len(sub) else 0
        lv = np.flatnonzero(on & (V[1:, i] != 0))
        fac['facet m_%d=0' % (i + 1)] = {'first_leaving(id_n,id_n+1,m_n,m_n+1)': [int(ids[lv[0]]), int(ids[lv[0] + 1]), V[lv[0]].tolist(), V[lv[0] + 1].tolist()] if len(lv) else None,'size_facet': n_simplex(k - 1, S), 'size_Delta': n_simplex(k, S), 'transitions_from_facet': int(on.sum()),
                                         'stay_on_facet': int(stay.sum()), 'ctrl_stay_min_max': [min(ctl), max(ctl)] if ctl else None,
                                         'restricted_dynamics_D': Df, 'restricted_keys_distinct': naa == len(sub)}
    bnd = np.array([len(z) > 0 for z in Z])
    st_b = bnd[:-1] & bnd[1:]
    ctlb = [int((bnd[:-1] & np.roll(bnd[1:], -int(s))).sum()) for s in vs]
    lb = np.flatnonzero(bnd[:-1] & ~bnd[1:])
    A4 = {'facets': fac, 'boundary': {'first_leaving(id_n,id_n+1)': [int(ids[lb[0]]), int(ids[lb[0] + 1])] if len(lb) else None,'size_boundary': n_simplex(k, S) - comb(S - 1, k - 1), 'size_Delta': n_simplex(k, S),
                                      'records_on_boundary': int(bnd.sum()), 'transitions_boundary_to_boundary': int(st_b.sum()),
                                      'from_boundary': int(bnd[:-1].sum()), 'ctrl_min_max': [min(ctlb), max(ctlb)] if ctlb else None}}
    return A3, A4


# ---------------- A5 Minkowski ----------------
def A5(g, st):
    V = st_vec(st); n = len(V); h = g['h'].to_numpy(); ids = g['id'].to_numpy()
    steps = [tuple((V[i + 1] - V[i]).tolist()) for i in range(n - 1)]
    seen = set(); hits = 0; first = None
    for i, v in enumerate(steps):
        if v in seen:
            hits += 1
        elif first is None and i > 0:
            first = {'id_n': int(ids[i]), 'id_n+1': int(ids[i + 1]), 'step': list(v), 'steps_seen_before': i}
        seen.add(v)
    half = [int(np.abs(np.array(v)).sum()) for v in steps]
    S = st['NA'] - (7 if st['type'] == 'I' else 6)
    # online radius ball m_n + ball(R_online)
    inside = 0; sizes = []; fo = None
    for i in range(1, n - 1):
        r = max(half[:i])
        if half[i] <= r:
            inside += 1
        elif fo is None:
            fo = {'id_n': int(ids[i]), 'L1_step': half[i], 'online_radius': r}
        sizes.append(ball(st, V[i], r))
    vs = valid_shifts(n - 1)
    ctl = [int(np.abs(np.roll(V[1:], -int(s), axis=0) - V[:-1]).sum(1).max()) for s in vs]
    byh = {}
    for hv in sorted(set(h[:-1].tolist())):
        idx = [i for i in range(n - 1) if h[i] == hv]
        byh[str(hv)] = {'transitions': len(idx), 'distinct_steps': len({steps[i] for i in idx}), 'max_L1_step': max(half[i] for i in idx)}
    return {'transitions': n - 1, 'distinct_steps(minimal B covering all = the observed set)': len(set(steps)),
            'S-S_size(all possible steps)': (n_steps(V.shape[1], S) if st['type'] == 'I' else n_steps(V.shape[1] - 1, S) * (2 * st['K'] - 1)),
            'online_exact_step_reuse': {'steps_already_seen': hits, 'first_new_step': first},
            'online_L1_ball': {'tested': n - 2, 'true_inside': inside, 'first_outside': fo,
                               'candidate_size_min': min(sizes) if sizes else None, 'candidate_size_max': max(sizes) if sizes else None, 'before': omega(st)},
            'in_sample_max_L1_step': max(half) if half else None, 'ctrl_shift_max_L1_min_max': [min(ctl), max(ctl)] if ctl else None,
            'by_h': byh}


# ---------------- A6 Gomory-Chvatal / cone & sublattice ----------------
def A6(g, st):
    from scipy.optimize import linprog
    V = st_vec(st).astype(float); n = len(V); kk = V.shape[1]
    res = {'GC_closure': 'Delta = {m >= 0, sum m = S} has integral vertices S e_i (and Delta^6 x [1,K] for type II), so P = P_I and the '
                         'Gomory-Chvatal closure P\' satisfies P_I <= P\' <= P = P_I: P\' = P. No state and no step is removed. [proved]'}
    steps = V[1:] - V[:-1]
    if st['type'] == 'I':
        dirs = []
        for i in range(kk - 1):
            e = np.zeros(kk); e[i] = 1; e[i + 1] = -1; dirs += [e, -e]
    else:
        dirs = []
        for i in range(kk - 2):
            e = np.zeros(kk); e[i] = 1; e[i + 1] = -1; dirs += [e, -e]
        e = np.zeros(kk); e[-1] = 1; dirs += [e, -e]
    def in_cone(P, v):
        if len(P) == 0:
            return False
        r = linprog(np.zeros(len(P)), A_eq=P.T, b_eq=v, bounds=[(0, None)] * len(P), method='highs')
        return r.status == 0
    first_full = None
    for t in range(1, n):
        if all(in_cone(steps[:t], dv) for dv in dirs):
            first_full = t; break
    res['cone_of_steps'] = {'transitions': n - 1, 'first_prefix_length_whose_cone_is_the_whole_space': first_full,
                            'meaning': 'from that prefix on, every later step lies in the cone of earlier steps: the cone gives no reduction'}
    res['sublattice'] = 'see maps2/REPORT_maps2 and REPORT.md Q-B: the steps generate the full lattice (index 1) in every regime except S2; no proper sublattice'
    return res


summary = {}
for s in regs:
    g = regime(d, s); st = states(g)
    r = {'regime': s, 'type': st['type'], 'N_A': st['NA'], 'K': st['K'], 'Omega': omega(st), 'transitions': len(g) - 1}
    r['A1'] = A1(g, st)
    r['A2'] = A2(g, st)
    r['A3'], r['A4'] = A34(g, st)
    r['A5'] = A5(g, st)
    r['A6'] = A6(g, st)
    summary[s] = r
    p = os.path.join(od, 'A_%s.json' % s); dump(r, p); print('OUT: ' + p, flush=True)
    print(s, 'A1 beyond', r['A1']['cyclic_subgroups']['elements_whose_coverage_exceeds_every_shift_with_orbits_smaller_than_K'],
          'A2 hits', r['A2']['any_exact_hit'], 'A3 D', r['A3']['D(Z_n -> Z_n+1)'], 'A5 reuse', r['A5']['online_exact_step_reuse']['steps_already_seen'],
          'A6 cone', r['A6']['cone_of_steps']['first_prefix_length_whose_cone_is_the_whole_space'], flush=True)
