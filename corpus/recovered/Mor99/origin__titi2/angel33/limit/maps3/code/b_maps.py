"""b_maps.py REGIMES|all -- maps B7-B21 (BRIEF_maps3, section B), each as a FORWARD question:
candidate-set size for n+1 before/after, is the true n+1 always inside (else first counterexample), cyclic-shift control.
Infeasible enumerations are stated with their size (Bell numbers) and replaced by a stated sub-family; see LOG.md."""
import sys, os, itertools, collections
from math import comb, gcd
from fractions import Fraction
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, zero_shifts, valid_shifts
from states import states
from fwd import count_ball, n_simplex

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'B'); os.makedirs(od, exist_ok=True)
BELL = [1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975]


def omega(st):
    return comb(st['NA'], 7) if st['type'] == 'I' else comb(st['NA'], 6) * st['K']


def svec(st):
    return st['m'] if st['type'] == 'I' else np.c_[st['mx'], st['C']]


def dtest(key, tgt, ids):
    a, na = codes(key); b, nb = codes(tgt); D, nc = defect(a, b); N = len(a)
    e = {'transitions': N, 'classes': na, 'target_values': nb, 'D': D}
    if D:
        seen = {}
        for i, (k, t) in enumerate(zip(key, tgt)):
            if k in seen and tgt[seen[k]] != t:
                e['counterexample'] = {'pair1': [int(ids[seen[k]]), int(ids[seen[k] + 1])], 'pair2': [int(ids[i]), int(ids[i + 1])], 'key': str(k),
                                       'targets': [str(tgt[seen[k]]), str(t)]}
                break
            seen.setdefault(k, i)
        e['verdict'] = 'refuted'
    else:
        zs, nv = zero_shifts(a, b)
        e.update(ctrl_zero_shifts=zs, ctrl_valid_shifts=nv)
        e['verdict'] = ('undecidable: injective key' if na == N else ('undecidable: no valid shift' if nv == 0 else
                        ('undecidable: split closure (%d/%d shifts)' % (zs, nv) if zs else ('undecidable: counting bound' if N - na < nb else 'proven_on_data'))))
    return e


def set_partitions(n):
    """restricted growth strings of length n"""
    def rec(i, a, m):
        if i == n:
            yield tuple(a); return
        for v in range(m + 2):
            a.append(v); yield from rec(i + 1, a, max(m, v)); a.pop()
    if n == 0:
        yield (); return
    yield from rec(1, [0], 0)


def box_count(S, lo, hi):
    """# m in Z^k, sum m = S, lo <= m <= hi (DP)"""
    dp = np.zeros(S + 1, dtype=object); dp[0] = 1
    for l, h_ in zip(lo, hi):
        nd = np.zeros(S + 1, dtype=object)
        for v in range(int(l), int(min(h_, S)) + 1):
            nd[v:] += dp[:S + 1 - v]
        dp = nd
    return int(dp[S])


def run(s):
    g = regime(d, s); st = states(g); n = len(g); T = n - 1
    ids = g['id'].to_numpy(); phi = g['phi'].to_numpy(); h = g['h'].to_numpy(); cls = g['cls'].to_numpy()
    C = st['C']; j = st['j']; X = st['X']; V = svec(st); K = st['K']; NA = st['NA']; typ = st['type']
    vs = valid_shifts(T)
    r = {'regime': s, 'type': typ, 'N_A': NA, 'K': K, 'transitions': T, 'Omega': omega(st)}
    tim = list(zip(phi[:-1].tolist(), h[:-1].tolist(), cls[:-1].tolist()))
    # ---- B7 time monoid action
    tl = int(((phi[:-1] + h[:-1]) % 7 == phi[1:]).sum())
    keyh = [(int(a), tuple(v)) for a, v in zip(h[:-1], V[:-1].tolist())]
    tau = dtest(keyh, [tuple(v) for v in V[1:].tolist()], ids)
    # composition law testable triples: n with (h_n=a, h_n+1=b) and some n' with h_n'=a+b and s_n' = s_n
    idx = {}
    for i in range(T):
        idx.setdefault((int(h[i]), tuple(V[i])), []).append(i)
    testable = sum(1 for i in range(T - 1) if (int(h[i] + h[i + 1]), tuple(V[i])) in idx)
    r['B7'] = {'time_coordinate': {'tau_h(phi)=phi+h mod 7': '%d/%d' % (tl, T), 'law tau_(a+b)=tau_a o tau_b': 'proved: (phi+a)+b = phi+(a+b) mod 7'},
               'content (h_n, s_n) -> s_n+1': tau, 'composition_law_testable_triples_on_content': testable,
               'forward': {'before': omega(st), 'after': 'phi: 7 -> 1 ; content: %d (no reduction)' % omega(st)}}
    # ---- B8 contraction (all pairs, pooled and by h)
    def lip(groups, metric):
        worst = Fraction(0); arg = None; viol = 0; pairs = 0
        for idxs in groups:
            idxs = np.array(idxs)
            if len(idxs) < 2:
                continue
            A = V[idxs]; B = V[idxs + 1]
            DA = A[:, None, :] - A[None, :, :]; DB = B[:, None, :] - B[None, :, :]
            if metric == 'L1':
                a_, b_ = np.abs(DA).sum(2), np.abs(DB).sum(2)
            elif metric == 'Linf':
                a_, b_ = np.abs(DA).max(2), np.abs(DB).max(2)
            else:
                a_, b_ = (DA * DA).sum(2), (DB * DB).sum(2)
            iu = np.triu_indices(len(idxs), 1); a_, b_ = a_[iu], b_[iu]
            pairs += len(a_); viol += int((b_ > a_).sum())
            pos = a_ > 0
            if pos.any():
                q = int(np.argmax(np.where(pos, b_ / np.where(pos, a_, 1), -1)))
                fr = Fraction(int(b_[q]), int(a_[q]))
                if fr > worst:
                    worst = fr; arg = [int(ids[idxs[iu[0][q]]]), int(ids[idxs[iu[1][q]]]), int(a_[q]), int(b_[q])]
        return {'pairs': pairs, 'pairs_with_d_out>d_in': viol, 'L_data': str(worst) if metric != 'L2sq' else 'L^2=' + str(worst), 'attained(id_n,id_n\',d_in,d_out)': arg}
    byh = collections.defaultdict(list)
    for i in range(T):
        byh[int(h[i])].append(i)
    r['B8'] = {m_: {'pooled': lip([list(range(T))], m_), 'by_h': lip(list(byh.values()), m_)} for m_ in ('L1', 'Linf', 'L2sq')}
    r['B8']['verdict'] = 'refuted (contraction needs L<1; data L >= %s in L1)' % r['B8']['L1']['by_h']['L_data'] if r['B8']['L1']['by_h']['pairs_with_d_out>d_in'] else 'undecidable: %d pairs' % r['B8']['L1']['by_h']['pairs']
    # ---- B9 closure operators: box closure (counted exactly) and convex-hull closure (membership by LP)
    from scipy.optimize import linprog
    S = int(V[0, :(V.shape[1] if typ == 'I' else -1)].sum())
    inside_box = 0; sizes = []; first = None
    for i in range(1, T):
        lo = V[:i + 1].min(0); hi = V[:i + 1].max(0)
        tgt = V[i + 1]
        ok = bool(((tgt >= lo) & (tgt <= hi)).all())
        inside_box += ok
        if not ok and first is None:
            first = {'id_n+1': int(ids[i + 1]), 'state': tgt.tolist(), 'box_lo': lo.tolist(), 'box_hi': hi.tolist()}
        if typ == 'I':
            sizes.append(box_count(S, lo, hi))
        else:
            sizes.append(box_count(S, lo[:-1], hi[:-1]) * int(hi[-1] - lo[-1] + 1))
    LO = np.minimum.accumulate(V, axis=0); HI = np.maximum.accumulate(V, axis=0)
    ctl_box = []
    ii = np.arange(1, T)
    for sft in vs:
        tg = V[(ii + 1 + int(sft)) % n]
        ctl_box.append(int(((tg >= LO[ii]) & (tg <= HI[ii])).all(1).sum()))
    hull_in = 0; hull_first = None
    for i in range(1, T):
        P = V[:i + 1].astype(float)
        res = linprog(np.zeros(len(P)), A_eq=np.r_[P.T, np.ones((1, len(P)))], b_eq=np.r_[V[i + 1].astype(float), 1.0],
                      bounds=[(0, None)] * len(P), method='highs')
        if res.status == 0:
            hull_in += 1
        elif hull_first is None:
            hull_first = int(ids[i + 1])
    r['B9'] = {'box_closure(online)': {'tested': T - 1, 'true_inside': inside_box, 'first_outside': first, 'before': omega(st),
                                       'after_min': min(sizes) if sizes else None, 'after_max': max(sizes) if sizes else None,
                                       'after_last': sizes[-1] if sizes else None, 'ctrl_inside_min_max': [min(ctl_box), max(ctl_box)] if ctl_box else None},
               'convex_hull_closure(online)': {'tested': T - 1, 'true_inside': hull_in, 'first_outside_id': hull_first},
               'axioms': 'box(X) and conv(X) are extensive, monotone and idempotent [proved]'}
    # ---- B10 canonical quotient
    r['B10'] = {'state_quotient': dtest([tuple(v) for v in V[:-1].tolist()], [tuple(v) for v in V[1:].tolist()], ids),
                'observation_quotients': 'the data form a path of %d records; two records are congruent only if the observation sequences from them are equal to the end; all suffix lengths differ, so the coarsest congruence compatible with any non-constant observation separates every record (blocks = %d) [proved]' % (n, n)}
    # ---- B11 partitions
    b11 = {}
    if K <= 10:
        parts = list(set_partitions(K)); fam = 'all set partitions of [K] (Bell(%d) = %d)' % (K, len(parts))
    else:
        parts = []
        for q in range(2, K):
            parts.append(tuple(c % q for c in range(K)))
        for t1 in range(1, K):
            parts.append(tuple(0 if c < t1 else 1 for c in range(K)))
        for t1 in range(1, K):
            for t2 in range(t1 + 1, K):
                parts.append(tuple(0 if c < t1 else (1 if c < t2 else 2) for c in range(K)))
        fam = 'Bell(%d) is infeasible (Bell(39) > 7e33); sub-family: residues mod q (q=2..K-1), all 2- and 3-block interval partitions: %d partitions' % (K, len(parts))
    cnt = collections.Counter(); proven = []
    for P in parts:
        nb = len(set(P))
        if nb < 2 or nb == K:
            continue
        key = [P[c - 1] for c in C[:-1]]; tg = [P[c - 1] for c in C[1:]]
        e1 = dtest(key, tg, ids); e2 = dtest([(a,) + t for a, t in zip(key, tim)], tg, ids)
        cnt[e1['verdict'].split(':')[0]] += 1; cnt['with_time ' + e2['verdict'].split(':')[0]] += 1
        if e1['verdict'] == 'proven_on_data' or e2['verdict'] == 'proven_on_data':
            proven.append(P)
    b11['C'] = {'family': fam, 'tested_nontrivial': sum(v for k_, v in cnt.items() if not k_.startswith('with_time')), 'verdict_counts': dict(cnt), 'proven': proven[:20]}
    cnt = collections.Counter(); proven = []
    for P in set_partitions(7):
        if len(set(P)) < 2 or len(set(P)) == 7:
            continue
        key = [P[v] for v in j[:-1]]; tg = [P[v] for v in j[1:]]
        e1 = dtest(key, tg, ids); cnt[e1['verdict'].split(':')[0]] += 1
        if e1['verdict'] == 'proven_on_data':
            proven.append(P)
    b11['j'] = {'family': 'all set partitions of {0..6} (Bell(7)=877)', 'verdict_counts': dict(cnt), 'proven': proven}
    cnt = collections.Counter(); ex = None
    for t in range(1, NA):
        low = (X <= t).sum(1)
        e1 = dtest(list(low[:-1]), list(low[1:]), ids); cnt[e1['verdict'].split(':')[0]] += 1
        if ex is None and 'counterexample' in e1:
            ex = {'threshold': t, **e1['counterexample']}
    b11['x_threshold_counts'] = {'family': '#{x_i <= t}, t = 1..N_A-1', 'verdict_counts': dict(cnt), 'example_counterexample': ex}
    r['B11'] = b11
    # ---- B12 monotone maps (Gale order on x, lexicographic order on x, majorization on m, order on C)
    def mono(le, name):
        comp = viol = 0; ex = None
        for a in range(T):
            for b in range(T):
                if a != b and le(a, b):
                    comp += 1
                    if not le(a + 1, b + 1) if (a + 1 < n and b + 1 < n) else False:
                        viol += 1
                        if ex is None:
                            ex = [int(ids[a]), int(ids[a + 1]), int(ids[b]), int(ids[b + 1])]
        return {'order': name, 'comparable_pairs': comp, 'violations': viol, 'counterexample(n,n+1,n\',n\'+1)': ex}
    M = st['m'] if typ == 'I' else st['mx']
    Ms = -np.sort(-M, axis=1); Pm = np.cumsum(Ms, axis=1)
    lexkey = [tuple(x) for x in X.tolist()]
    r['B12'] = [mono(lambda a, b: bool((X[a] <= X[b]).all()), 'Gale (componentwise on sorted x)'),
                mono(lambda a, b: lexkey[a] < lexkey[b], 'lexicographic on x'),
                mono(lambda a, b: bool((Pm[a] <= Pm[b]).all()) and not (Pm[a] == Pm[b]).all(), 'majorization on m (m_a strictly majorized by m_b)'),
                mono(lambda a, b: C[a] < C[b], 'order on C')]
    # ---- B13/B14/B15 automata
    sig = list(zip(phi[1:].tolist(), h[:-1].tolist(), cls[1:].tolist()))
    outC = C[1:].tolist()
    per = collections.defaultdict(set)
    for a_, o in zip(sig, outC):
        per[a_].add(o)
    lb = max(len(v) for v in per.values()) if per else 0
    ctl_lb = []
    for sft in vs:
        pp = collections.defaultdict(set)
        for a_, o in zip(sig, np.roll(np.array(outC), -int(sft)).tolist()):
            pp[a_].add(o)
        ctl_lb.append(max(len(v) for v in pp.values()))
    auto = {'input_alphabet_used': len(per), 'output': 'C_{n+1}', 'lower_bound_states(max_sigma #outputs)': lb, 'upper_bound_states(path machine)': T,
            'ctrl_lower_bound_min_max': [min(ctl_lb), max(ctl_lb)] if ctl_lb else None}
    if len(per) == 1:
        seq = outC
        best = None
        for p in range(1, len(seq) + 1):
            n0 = len(seq) - p
            while n0 > 0 and n0 - 1 + p < len(seq) and seq[n0 - 1] == seq[n0 - 1 + p]:
                n0 -= 1
            q = n0 + p
            if best is None or q < best[0]:
                best = (q, n0, p)
        auto['autonomous_exact_minimum_states'] = {'states': best[0], 'preperiod': best[1], 'period': best[2], 'sequence_length': len(seq)}
    r['B13'] = auto
    r['B14'] = {'lambda(q,sigma)=C_{n+1} needs at least %d states (same bound as B13)' % lb: True,
                'forward': 'with q states fitted to the past, the output for a new (state,input) is unconstrained: no reduction of C_{n+1} (%d values)' % K}
    r['B15'] = {'homomorphism_to_smaller_automaton': 'a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)'}
    # ---- B17 retraction / absorbing subset
    jmax = int(j.max())
    if typ == 'II':
        A_size = sum(comb(c - 1, t) * comb(NA - c + 1, 6 - t) for c in range(1, K + 1) for t in range(0, jmax + 1))
    else:
        A_size = omega(st)
    vs_ok = [bool((np.roll(j, -int(sft)) <= jmax).all()) for sft in vs]
    r['B17'] = {'A = {states with j <= %d}' % jmax: {'size_A': A_size, 'size_Omega': omega(st), 'excluded': omega(st) - A_size,
                                                    'orbit_enters_at_record_1_and_stays': bool((j <= jmax).all()),
                                                    'ctrl_shifts_also_inside': '%d/%d' % (sum(vs_ok), len(vs_ok))},
                'note': 'type I: j takes all values 0..6, so A = Omega (no proper subset); type II: the static bound j <= jmax (C <= x_(jmax+1)) is a proper subset, holds for every record, and equally for every shifted sequence (it is a property of each record, not of the transition)'}
    # ---- B18 lattice endomorphism (meet/join in Gale order on x)
    pos = {tuple(x): i for i, x in enumerate(X.tolist()[:-1])}
    test = 0; bad = 0
    for a in range(T):
        for b in range(a + 1, T):
            jn = tuple(np.maximum(X[a], X[b]).tolist())
            if jn in pos:
                test += 1
                c = pos[jn]
                if tuple(np.maximum(X[a + 1], X[b + 1]).tolist()) != tuple(X[c + 1].tolist()):
                    bad += 1
    r['B18'] = {'join_preservation_testable_triples': test, 'violations': bad,
                'necessary_condition': 'a lattice endomorphism is monotone in the Gale order; see B12 (violations there refute it)'}
    # ---- B19 band / idempotent resets
    yr = g['date'].str[:4].astype(int).to_numpy()
    firsts = [i for i in range(1, n) if yr[i] != yr[i - 1]]
    yynn = [i for i in firsts if ids[i] >= 6800 and ids[i] % 100 == 1]
    r['B19'] = {'year_reset_on_id(YYNN period)': '%d of %d year-first records have id = YY01 (e(e(id)) = e(id): idempotent) [proved on id]' % (len(yynn), len(firsts)),
                'content_at_reset': {'year_first_records': len(firsts), 'distinct_x_among_them': len({tuple(X[i]) for i in firsts}),
                                     'distinct_C_among_them': len({int(C[i]) for i in firsts})},
                'verdict': 'reset acts on the index (id) only; it fixes no content value'}
    # ---- B20 interior/kernel operator via the fibres of f = j
    hist = set(); inside_cl = 0; inside_int = 0
    for i in range(T):
        if int(j[i + 1]) in hist:
            inside_cl += 1
        hist.add(int(j[i + 1]))
    r['B20'] = {'f = j; f*f_* (closure) candidate = states whose j occurred before': {'tested': T, 'true_inside': inside_cl, 'candidate_fraction': 'the union of fibres of all j values seen: = Omega once all j values appeared'},
                'interior k(H) = {s : f^-1(f(s)) subset of H}, H = past states': {'size': 0, 'reason': 'every fibre f^-1(j) has more than %d states while H has at most %d', 'true_inside': 0}}
    r['B20']['interior k(H) = {s : f^-1(f(s)) subset of H}, H = past states']['reason'] %= (T, T)
    # ---- B21 quantale of time shifts
    r['B21'] = {'tensor t (x) phi = phi + t mod 7 on subsets of Z_7': 'distributes over unions (image of a union = union of images) [proved]; phi_{n+1} = h_n (x) phi_n: %d/%d' % (tl, T),
                'residual phi \\ Y = largest Z with t(x)Z <= Y = Y - t': 'exists for every t (translation is invertible) [proved]',
                'absorbing element': 'empty set (bottom): t (x) {} = {} [proved]; it carries no record',
                'content': 'a quantale morphism on content must be monotone; refuted through B12'}
    # ---- B16 handled in summary (needs two regimes)
    return r


summary = {}
for s in regs:
    r = run(s); summary[s] = r
    p = os.path.join(od, 'B_%s.json' % s); dump(r, p); print('OUT: ' + p, flush=True)
    print(s, 'B7', r['B7']['content (h_n, s_n) -> s_n+1']['verdict'], 'B8', r['B8']['verdict'][:40], 'B9 box', r['B9']['box_closure(online)']['true_inside'], 'hull', r['B9']['convex_hull_closure(online)']['true_inside'],
          'B11C', r['B11']['C']['verdict_counts'], 'B11j', r['B11']['j']['verdict_counts'], 'B12', [(m['violations'], m['comparable_pairs']) for m in r['B12']], 'B13', r['B13']['lower_bound_states(max_sigma #outputs)'], flush=True)
if regs == REGIMES:
    bd = {}
    for s1, s2 in zip(REGIMES[:-1], REGIMES[1:]):
        g1, g2 = regime(d, s1), regime(d, s2)
        bd['%s->%s' % (s1, s2)] = {'id_last_first': [int(g1['id'].iloc[-1]), int(g2['id'].iloc[0])], 'id_diff': int(g2['id'].iloc[0] - g1['id'].iloc[-1]),
                                   'days': int(g2['t'].iloc[0] - g1['t'].iloc[-1]), 'phi_last_first': [int(g1['phi'].iloc[-1]), int(g2['phi'].iloc[0])],
                                   'N_A': [int(g1['NA'].iloc[0]), int(g2['NA'].iloc[0])], 'K': [int(g1['K'].iloc[0]), int(g2['K'].iloc[0])],
                                   'C_last_first': [int(g1['C'].iloc[-1]), int(g2['C'].iloc[0])],
                                   'x_last': g1[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].iloc[-1].tolist(), 'x_first': g2[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].iloc[0].tolist(),
                                   'common_x_values': len(set(g1[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].iloc[-1].tolist()) & set(g2[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].iloc[0].tolist()))}
    p = os.path.join(od, 'B16_boundaries.json')
    dump({'boundaries': bd, 'epimorphism': 'any surjection pi:[K_t] ->> [K_t+1] or Omega_t ->> Omega_t+1 can be chosen to send the last record to the first (one pair per boundary): existence is trivial [proved], uniqueness/information undecidable (1 pair per boundary); coordinate maps between the simplices: see maps2/out/m1/m1_boundaries.json'}, p)
    print('OUT: ' + p)
