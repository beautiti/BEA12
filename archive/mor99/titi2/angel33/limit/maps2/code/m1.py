"""m1.py REGIMES|all -- M1: simplicial face projection / boundary restriction.
(a) m^x_n -> m^x_{n+1}: is the boundary restriction Delta^7 -> Delta^6 compatible with the dynamics (a function on the data)?
(b) every coordinate set G (pi_G keeps the coordinates in G and zeroes the complement F; all non-empty G, exhaustive):
    pi_G(m_n) -> pi_G(m_{n+1}) for m (8 coords) and for m^x (7 coords); also with (phi_n, h_n, cls_n) added to the key.
(c) the 10 regime boundaries: coordinate maps A m + c (A: 0/1 matrix, one 1 per column; c >= 0 integer) from the simplex of
    S_i to the simplex of S_{i+1} sending the last record of S_i to the first record of S_{i+1}; exhaustive enumeration of A.
Verdict per test: D>0 -> refuted with an explicit contradiction pair; D=0 with injective key -> undecidable (every valid shift
also gives 0); D=0 non-injective -> law candidate iff no valid shift gives 0 and tested records >= target values."""
import sys, os, itertools, json
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, zero_shifts, valid_shifts
from states import states

regs = REGIMES if sys.argv[1:] == ['all'] else [a for a in sys.argv[1:] if a.startswith('S')]
d = load()
od = os.path.join(OUT, 'm1'); os.makedirs(od, exist_ok=True)


def contradiction(keys, tg, ids, ids1, kval, tval):
    """first pair of transitions with equal key and different target (hand-checkable)"""
    seen = {}
    for i, (k, t) in enumerate(zip(keys, tg)):
        if k in seen and tg[seen[k]] != t:
            a = seen[k]
            return {'n': [int(ids[a]), int(ids1[a])], "n'": [int(ids[i]), int(ids1[i])],
                    'key_value': kval(a), 'target_n+1': tval(a), "target_n'+1": tval(i)}
        seen.setdefault(k, i)
    return None


def test(keys, tg, ids, ids1, kval, tval):
    a, na = codes(keys); b, nb = codes(tg)
    N = len(a)
    D, nc = defect(a, b)
    e = {'transitions': N, 'classes': na, 'target_values': nb, 'D': D, 'contra_classes': nc}
    if D > 0:
        e['verdict'] = 'refuted'
        e['counterexample'] = contradiction(keys, tg, ids, ids1, kval, tval)
    elif na == N:
        e['verdict'] = 'undecidable'
        e['reason'] = 'all %d keys distinct: every function fits; all %d valid shifts also give D=0' % (N, len(valid_shifts(N)))
    else:
        zs, nv = zero_shifts(a, b)
        tested = N - na
        e.update({'ctrl_zero_shifts': zs, 'ctrl_valid_shifts': nv, 'tested_records': tested})
        if nv == 0:
            e['verdict'] = 'undecidable'; e['reason'] = 'no valid shift (N=%d)' % N
        elif zs > 0:
            e['verdict'] = 'undecidable'; e['reason'] = 'split closure: %d of %d valid shifts also give D=0' % (zs, nv)
        elif tested < nb:
            e['verdict'] = 'undecidable'; e['reason'] = 'counting bound: %d tested records < %d target values' % (tested, nb)
        else:
            e['verdict'] = 'proven_on_data'
    return e


summary = {}
for s in regs:
    g = regime(d, s); st = states(g); n = len(g)
    ids = g['id'].to_numpy(); ids0, ids1 = ids[:-1], ids[1:]
    phi = g['phi'].to_numpy(); h = g['h'].to_numpy(); cls = g['cls'].to_numpy()
    tim = list(zip(phi[:-1].tolist(), h[:-1].tolist(), cls[:-1].tolist()))
    r = {'regime': s, 'type': st['type'], 'N_A': st['NA'], 'K': st['K'], 'transitions': n - 1}
    M, MX = st['m'], st['mx']
    # (a)
    ka = [tuple(v) for v in MX[:-1].tolist()]; ta = [tuple(v) for v in MX[1:].tolist()]
    r['a'] = {'mx_n -> mx_n+1': test(ka, ta, ids0, ids1, lambda i: list(MX[i]), lambda i: list(MX[i + 1])),
              '(mx_n,phi_n,h_n,cls_n) -> mx_n+1': test([k + (t,) for k, t in zip(ka, tim)], ta, ids0, ids1,
                                                         lambda i: [list(MX[i]), list(tim[i])], lambda i: list(MX[i + 1]))}
    # (b)
    for name, V in (('m', M), ('mx', MX)):
        k = V.shape[1]
        res = {}
        for size in range(1, k + 1):
            for G in itertools.combinations(range(k), size):
                G = list(G)
                kk = [tuple(v) for v in V[:-1, G].tolist()]; tt = [tuple(v) for v in V[1:, G].tolist()]
                gname = ','.join(str(c + 1) for c in G)
                res[gname] = test(kk, tt, ids0, ids1, lambda i, G=G: V[i, G].tolist(), lambda i, G=G: V[i + 1, G].tolist())
                res[gname + ' +(phi,h,cls)'] = test([a + (t,) for a, t in zip(kk, tim)], tt, ids0, ids1,
                                                    lambda i, G=G: [V[i, G].tolist(), list(tim[i])], lambda i, G=G: V[i + 1, G].tolist())
        cnt = {}
        for key, e in res.items():
            cnt[e['verdict']] = cnt.get(e['verdict'], 0) + 1
        r['b_' + name] = {'counts': cnt, 'proven_on_data': [key for key, e in res.items() if e['verdict'] == 'proven_on_data'],
                          'undecidable': {key: e['reason'] for key, e in res.items() if e['verdict'] == 'undecidable'},
                          'tests': res}
    summary[s] = r
    p = os.path.join(od, 'm1_%s.json' % s); dump(r, p); print('OUT: ' + p)
    print(s, r['a']['mx_n -> mx_n+1']['verdict'], r['b_m']['counts'], r['b_mx']['counts'], r['b_m']['proven_on_data'][:5], r['b_mx']['proven_on_data'][:5])

# (c) boundaries (only when all regimes are run)
if regs == REGIMES:
    def maps(src, dst, injective):
        """all assignments a: source coords -> target coords with load_j = sum_{a(i)=j} src_i <= dst_j (then c = dst - load >= 0)"""
        k, k2 = len(src), len(dst)
        sols = []
        def rec(i, load, used, a):
            if i == k:
                sols.append(tuple(a)); return
            for jj in range(k2):
                if injective and jj in used:
                    continue
                if load[jj] + src[i] <= dst[jj]:
                    load[jj] += src[i]; a.append(jj); used.add(jj)
                    rec(i + 1, load, used, a)
                    load[jj] -= src[i]; a.pop()
                    if jj not in a: used.discard(jj)
        rec(0, [0] * k2, set(), [])
        return sols
    bd = {}
    for s1, s2 in zip(REGIMES[:-1], REGIMES[1:]):
        g1, g2 = regime(d, s1), regime(d, s2)
        a1, a2 = states(g1), states(g2)
        e = {'from': s1, 'to': s2, 'last_id': int(g1['id'].iloc[-1]), 'first_id': int(g2['id'].iloc[0]),
             'N_A': [a1['NA'], a2['NA']], 'types': [a1['type'], a2['type']]}
        reps = [('mx', a1['mx'], a2['mx'])]
        if a1['type'] == 'I' and a2['type'] == 'I':
            reps.append(('m', a1['m'], a2['m']))
        for nm, A1, A2 in reps:
            src, dst = A1[-1].tolist(), A2[0].tolist()
            S1_, S2_ = sum(src), sum(dst)
            f = {'source(last of %s)' % s1: src, 'target(first of %s)' % s2: dst, 'S_source': S1_, 'S_target': S2_,
                 'family_size(k2^k)': len(dst) ** len(src)}
            if S2_ < S1_:
                f['maps'] = 0; f['injective_maps'] = 0
                f['verdict'] = 'refuted (proof: sum(A m + c) = S + sum c >= S > S\', no map of this family sends Delta(S) into Delta(S\'))'
            else:
                sol = maps(src, dst, False); soli = maps(src, dst, True)
                f['maps'] = len(sol); f['injective_maps'] = len(soli)
                f['example_map'] = list(sol[0]) if sol else None
                f['example_injective_map'] = list(soli[0]) if soli else None
                # control: how many records r of S_{i+1} admit a map from the same source point
                ok = sum(1 for row in A2.tolist() if maps(src, row, False))
                oki = sum(1 for row in A2.tolist() if maps(src, row, True))
                f['ctrl_records_of_target_regime_reachable'] = [ok, oki, len(A2)]
                if sol:
                    f['verdict'] = ('exists (%d maps, %d injective); undecidable as information: only 1 pair per boundary, and %d/%d records of %s '
                                    'are reachable by some map of the family (%d/%d injectively)' % (len(sol), len(soli), ok, len(A2), s2, oki, len(A2)))
                else:
                    f['verdict'] = 'refuted (exhaustive: none of the %d assignments satisfies load <= target)' % (len(dst) ** len(src))
            e[nm] = f
        bd['%s->%s' % (s1, s2)] = e
        print(s1, s2, {nm: (e[nm]['maps'], e[nm]['injective_maps']) for nm, _, _ in reps})
    p = os.path.join(od, 'm1_boundaries.json'); dump(bd, p); print('OUT: ' + p)
    p = os.path.join(od, 'm1_summary.json')
    dump({s: {'a': {k: v['verdict'] for k, v in summary[s]['a'].items()}, 'b_m': summary[s]['b_m']['counts'], 'b_mx': summary[s]['b_mx']['counts'],
              'b_proven': summary[s]['b_m']['proven_on_data'] + summary[s]['b_mx']['proven_on_data']} for s in regs}, p)
    print('OUT: ' + p)
