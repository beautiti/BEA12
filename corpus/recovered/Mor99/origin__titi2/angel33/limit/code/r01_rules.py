"""r01_rules.py REGIMES|all -- re-verify the given system rules per regime (and totals when 'all')."""
import sys, os, collections
import numpy as np
from common import load, regime, dump, OUT, REGIMES, comb

args = sys.argv[1:] or ['all']
regs = REGIMES if args == ['all'] else args
d = load()
od = os.path.join(OUT, 'rules'); os.makedirs(od, exist_ok=True)


def nxt_slot(t, S):
    u = t + 1
    while u % 7 not in S:
        u += 1
    return u


summary = {}
for s in regs:
    g = regime(d, s)
    n = len(g); S = {2} if g['nslot'][0] == 1 else {2, 6}
    t = g['t'].to_numpy(); phi = g['phi'].to_numpy()
    r = {'regime': s, 'n': n, 'type': g['type'][0], 'N_A': int(g['NA'][0]), 'K': int(g['K'][0]),
         'date_first': g['date'][0], 'date_last': g['date'][n - 1], 'id_first': int(g['id'][0]), 'id_last': int(g['id'][n - 1]),
         'slot_weekdays_tmod7': sorted(S)}
    r['phi_counts'] = {int(k): int(v) for k, v in sorted(collections.Counter(phi).items())}
    r['h_counts'] = {int(k): int(v) for k, v in sorted(collections.Counter(g['h'][:-1]).items())}
    r['onslot_records'] = int(g['onslot'].sum()); r['offslot_records'] = int(n - g['onslot'].sum())
    # transitions: the reproducing definition + alternatives tried
    alt = collections.Counter()
    for i in range(n - 1):
        on_i, on_j = phi[i] in S, phi[i + 1] in S
        first = t[i + 1] == nxt_slot(t[i], S)
        alt['D_main(phi_n in slots and t_n+1 = next slot day)'] += not (on_i and first)
        alt['D1(phi_n+1 not in slots)'] += not on_j
        alt['D2(t_n+1 != next slot day after t_n)'] += not first
        alt['D3(either endpoint off-slot)'] += not (on_i and on_j)
        alt['D4(phi_n in slots and h = nominal gap of phi_n), same as D_main'] += not (on_i and t[i + 1] - t[i] == (7 if len(S) == 1 else (4 if phi[i] == 2 else 3)))
    r['transitions'] = n - 1
    r['tr_counts'] = {'N': int((g['tr'] == 'N').sum()), 'S': int((g['tr'] == 'S').sum())}
    r['shifted_by_definition'] = dict(alt)
    r['shifted_list'] = [{'id': int(g['id'][i]), 'date': g['date'][i], 'id_next': int(g['id'][i + 1]), 'date_next': g['date'][i + 1],
                          'h': int(g['h'][i]), 'phi': int(phi[i]), 'phi_next': int(phi[i + 1])} for i in range(n - 1) if g['tr'][i] == 'S']
    r['skips_between_onslot_records'] = [e for e in r['shifted_list'] if e['phi'] in S and e['phi_next'] in S]
    # classes
    r['cls_counts'] = {k: int(v) for k, v in collections.Counter(g['cls']).items()}
    amb = [a for a in d.attrs['class_ambiguous_weeks'] if a[0] == s]
    r['class_ambiguous_weeks'] = amb
    # alternative class definitions tried (for documentation)
    T = set(t.tolist()); altc = collections.Counter()
    for start in range(7):
        wk = collections.defaultdict(list)
        for u in t:
            wk[(u - start) // 7].append(u)
        for L in wk.values():
            o = sum(1 for u in L if u % 7 not in S); a = min(o, max(0, len(L) - len(S)))
            altc['week starting t%%7==%d: added' % start] += a
    for tie in 'pq':
        for u in t:
            if u % 7 in S:
                continue
            p = u - 1
            while p % 7 not in S: p -= 1
            q = u + 1
            while q % 7 not in S: q += 1
            v = p if (u - p < q - u or (u - p == q - u and tie == 'p')) else q
            altc['nearest slot day (tie->%s) missing => replaced; added' % tie] += (v in T)
    r['added_by_definition'] = dict(altc)
    # missing slot days
    slotdays = [u for u in range(t[0], t[-1] + 1) if u % 7 in S]
    r['slot_days_in_span'] = len(slotdays); r['slot_days_without_record'] = sum(1 for u in slotdays if u not in T)
    # C identities
    K = int(g['K'][0]); NA = int(g['NA'][0])
    X = g[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].to_numpy(); C = g['C'].to_numpy()
    colex = np.array([sum(comb(int(v) - 1, i + 1) for i, v in enumerate(row)) for row in X])
    r['x_sorted_strict'] = int(np.all(np.diff(X, axis=1) > 0)); r['x_in_1_NA'] = int(X.min() >= 1 and X.max() <= NA)
    r['rank_equals_colex'] = int((colex == g['rank'].to_numpy()).sum())
    r['z_equals_K_rank_plus_C_minus_1'] = int((g['z'].to_numpy() == K * g['rank'].to_numpy() + C - 1).sum())
    r['z_mod_K_equals_C_minus_1'] = int(((g['z'].to_numpy() % K) == C - 1).sum())
    r['C_in_1_K'] = int(((C >= 1) & (C <= K)).sum())
    r['C_in_x'] = int(sum(int(c in row) for c, row in zip(C, X)))
    r['j_counts'] = {int(k): int(v) for k, v in sorted(collections.Counter(g['j']).items())}
    r['records_R_ge_C'] = int((X[:, 3] >= C).sum())
    r['records_x5_ge_C'] = int((X[:, 4] >= C).sum())
    r['records_j4'] = [int(v) for v in g['id'][g['j'] == 4]]
    # id
    ids = g['id'].to_numpy(); yr = g['date'].str[:4].astype(int).to_numpy()
    jumps = []
    for i in range(n - 1):
        if ids[i + 1] - ids[i] != 1:
            kind = 'year boundary' if yr[i + 1] != yr[i] else 'within year'
            if ids[i] == 9934: kind = 'period switch YYNN -> running counter'
            jumps.append({'id': int(ids[i]), 'date': g['date'][i], 'id_next': int(ids[i + 1]), 'date_next': g['date'][i + 1], 'diff': int(ids[i + 1] - ids[i]), 'kind': kind})
    r['id_jumps'] = jumps
    gaps_within_year = [(int(ids[i]), int(ids[i + 1])) for i in range(n - 1) if yr[i + 1] == yr[i] and t[i + 1] - t[i] > (7 if len(S) == 1 else 4)]
    r['gaps_within_year_and_id_diff'] = [(a, b, b - a) for a, b in gaps_within_year]
    r['rows_stored_unsorted_in_file'] = [i for i in d.attrs['unsorted_rows'] if i in set(ids.tolist())]
    r['hour_23'] = 'no time column in the file: not verifiable from the data'
    summary[s] = r
    print('OUT: ' + os.path.join(od, 'rules_%s.json' % s))
    dump(r, os.path.join(od, 'rules_%s.json' % s))
    print(s, n, r['tr_counts'], r['cls_counts'], 'z-id', r['z_mod_K_equals_C_minus_1'], 'Cinx', r['C_in_x'], 'j', r['j_counts'])

if regs == REGIMES:
    tot = collections.Counter()
    for s in regs:
        r = summary[s]
        tot['records'] += r['n']; tot['transitions'] += r['transitions']
        tot['N'] += r['tr_counts']['N']; tot['S'] += r['tr_counts']['S']
        for k, v in r['cls_counts'].items(): tot['cls_' + k] += v
        tot['z_mod_K_ok'] += r['z_mod_K_equals_C_minus_1']; tot['rank_ok'] += r['rank_equals_colex']; tot['z_ok'] += r['z_equals_K_rank_plus_C_minus_1']
        for k, v in r['shifted_by_definition'].items(): tot['shiftdef ' + k] += v
        for k, v in r['added_by_definition'].items(): tot['adddef ' + k] += v
    allj = [j for s in regs for j in summary[s]['id_jumps']]
    out = {'totals': dict(tot),
           'given': {'nominal': 3775, 'shifted': 772, 'regular': 4163, 'added': 198, 'replaced': 197, 'records': 4558},
           'id_jumps_not_year_boundary': [j for j in allj if j['kind'] != 'year boundary'],
           'id_year_boundary_count': sum(1 for j in allj if j['kind'] == 'year boundary'),
           'ambiguous_class_weeks': d.attrs['class_ambiguous_weeks'],
           'regimes_with_R_ge_C_all': [s for s in regs if summary[s]['records_R_ge_C'] == summary[s]['n']],
           'regimes_with_x5_ge_C_all': [s for s in regs if summary[s]['records_x5_ge_C'] == summary[s]['n']],
           'regimes_with_shift': {s: summary[s]['tr_counts']['S'] for s in regs},
           'regimes_with_offslot_records': {s: summary[s]['offslot_records'] for s in regs}}
    p = os.path.join(od, 'rules_summary.json'); dump(out, p); print('OUT: ' + p)
    print(out['totals'])
