"""r08_qa_summary.py REGIMES|all -- summarise the complete Q-A search (r04_qa chunks) per regime and across regimes.
Refuses to run on a regime whose chunks are not all complete (.done for every chunk)."""
import sys, os, json, gzip, csv, collections
from common import dump, OUT, REGIMES

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
cross = {}
# target value ranges (number of distinct values on the full domain) for the counting bound
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r04_qa.py')).read().split('def lag(f):')[0]
_ns = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r04_qa.py')}
_save = sys.argv; sys.argv = ['r04_qa.py', 'S1']; exec(_src, _ns); sys.argv = _save
from common import regime as _regime
for s in regs:
    od = os.path.join(OUT, 'qa', s)
    meta = json.load(open(os.path.join(od, 'meta.json')))
    nch = (meta['n_keys'] + meta['chunk'] - 1) // meta['chunk']
    missing = [ci for ci in range(nch) if not os.path.exists(os.path.join(od, 'chunk%03d.done' % ci))]
    if missing:
        raise SystemExit('%s incomplete: chunks %s' % (s, missing))
    _T, _tg, _ = _ns['build'](_regime(_ns['d'], s))
    trange = {t: len(set(v)) for t, v in _tg.items()}
    per_t = collections.defaultdict(lambda: {'rows': 0, 'D0': 0, 'D0_split_ctrl': 0, 'laws': [], 'identity_rows': 0})
    single = collections.defaultdict(dict)
    inj = collections.Counter(); fam = collections.defaultdict(lambda: [0] * 10)
    for ci in range(nch):
        a = json.load(open(os.path.join(od, 'chunk%03d.agg.json' % ci)))
        for k, v in a['injective_keys_by_size'].items():
            inj[int(k)] += v
        for k, v in a['family'].items():
            t, sz, L = k.split('|')
            f = fam[(t, int(sz))]
            for i, x in enumerate(v):
                f[i] += x
        with gzip.open(os.path.join(od, 'chunk%03d.csv.gz' % ci), 'rt') as fh:
            for r in csv.DictReader(fh):
                t = r['target']; P = per_t[t]
                if r['D'] == 'identity':
                    P['identity_rows'] += 1; continue
                if r['D'] == '':
                    continue
                P['rows'] += 1
                D = int(r['D'])
                if r['size'] == '1':
                    single[t][r['key']] = {'D': D, 'n_dom': int(r['n_dom']), 'classes': int(r['n_classes']), 'injective': r['injective'] == '1',
                                           'ctrl_minD': r['ctrl_minD'], 'ctrl_zero_shifts': r['ctrl_zero_shifts']}
                if r['injective'] == '1':
                    continue
                if D == 0 and all(f.split('@')[0] in ('phi', 'h', 'cls', 'tr') for f in r['key'].split('|')):
                    P.setdefault('time', []).append((r['key'], int(r['n_classes']), int(r['n_dom']), r['ctrl_zero_shifts'], r['ctrl_valid_shifts'], r['injective']))
                if D == 0:
                    P['D0'] += 1
                    P.setdefault('d0keys', set()).add(frozenset(r['key'].split('|')))
                    if r['ctrl_zero_shifts'] not in ('', '0') or r['ctrl_valid_shifts'] in ('', '0'):
                        P['D0_split_ctrl'] += 1
                    else:
                        P['laws'].append({'key': r['key'], 'size': int(r['size']), 'n_dom': int(r['n_dom']), 'classes': int(r['n_classes']), 'max_class': int(r['max_class']),
                                          'records_tested_beyond_first_of_class(n_dom-classes)': int(r['n_dom']) - int(r['n_classes']),
                                          'valid_shifts': int(r['ctrl_valid_shifts'])})
    out = {'regime': s, 'transitions': meta['transitions'], 'n_keys': meta['n_keys'], 'injective_keys_by_size': dict(inj),
           'family_shifts_by_L': meta['family_shifts_by_L'], 'targets': {}}
    for t in meta['targets']:
        P = per_t[t]
        fz = {sz: {'keys': fam[(t, sz)][0], 'D0_observed': fam[(t, sz)][1], 'D0_under_each_family_shift': fam[(t, sz)][2:]}
              for sz in (1, 2, 3, 4) if (t, sz) in fam}
        sing = single[t]
        nonzero_single = {k: v for k, v in sing.items() if not v['injective']}
        fam_beyond = {sz: (f['D0_observed'] > max(f['D0_under_each_family_shift'])) if f['D0_under_each_family_shift'] else None for sz, f in fz.items()}
        for L_ in P['laws']:
            L_['target_distinct_values'] = trange[t]
            L_['counting_bound'] = ('passes' if L_['records_tested_beyond_first_of_class(n_dom-classes)'] >= trange[t] else
                                    'fails: fewer tested records than target values -> [not verified]')
            L_['family_level'] = ('family beyond control' if fam_beyond.get(L_['size']) else
                                  'family split closure: the decoupled targets give at least as many zero-defect keys of this size')
        d0 = P.get('d0keys', set())
        minimal = []
        for L_ in P['laws']:
            ks = frozenset(L_['key'].split('|'))
            if not any((sub < ks) for sub in d0 if len(sub) < len(ks) and sub < ks):
                minimal.append(L_)
        tm = P.get('time', [])
        tmin = [e for e in tm if not any(set(o[0].split('|')) < set(e[0].split('|')) for o in tm)]
        out['targets'][t] = {'minimal_law_candidates': minimal,
                             'time_only_minimal_D0_keys(key,classes,n_dom,ctrl_zero_shifts,valid_shifts,injective)': tmin,'family_D0_beyond_all_family_shifts_by_size': fam_beyond,
                             'n_law_candidates_surviving_family_control': sum(1 for L_ in P['laws'] if L_['family_level'] == 'family beyond control'),
                             'n_law_candidates_surviving_family_and_counting_bound': sum(1 for L_ in P['laws'] if L_['family_level'] == 'family beyond control' and L_['counting_bound'] == 'passes'),
                             'target_distinct_values': trange[t],'noninjective_rows': P['rows'],
                             'D0_noninjective': P['D0'], 'D0_but_split_control': P['D0_split_ctrl'],
                             'law_candidates_beyond_control': P['laws'], 'n_law_candidates': len(P['laws']),
                             'family_control_by_size': fz,
                             'single_features': sing,
                             'single_features_D_below_all_valid_shifts': sorted([k for k, v in nonzero_single.items()
                                                                                if v['ctrl_minD'] not in ('',) and v['D'] < int(v['ctrl_minD'])])}
    p = os.path.join(od, 'qa_summary_%s.json' % s); dump(out, p); print('OUT: ' + p)
    cross[s] = {t: {'D0_noninj': v['D0_noninjective'], 'laws': v['n_law_candidates'], 'laws_surviving_family': v['n_law_candidates_surviving_family_control'],
                    'laws_surviving_all': v['n_law_candidates_surviving_family_and_counting_bound'],
                    'family_beyond': v['family_D0_beyond_all_family_shifts_by_size'],
                    'minimal_laws': [(m['key'], m['classes'], m['n_dom'], m['family_level'][:21]) for m in v['minimal_law_candidates']],
                    'family': {sz: [f['D0_observed'], min(f['D0_under_each_family_shift']) if f['D0_under_each_family_shift'] else None,
                                    max(f['D0_under_each_family_shift']) if f['D0_under_each_family_shift'] else None]
                               for sz, f in v['family_control_by_size'].items()},
                    'single_below_ctrl': v['single_features_D_below_all_valid_shifts']} for t, v in out['targets'].items()}
    print(s, {t: (v['D0_noninj'], v['laws'], v['laws_surviving_family'], v['family_beyond']) for t, v in cross[s].items()})
if regs == REGIMES:
    p = os.path.join(OUT, 'qa', 'qa_cross_regime.json'); dump(cross, p); print('OUT: ' + p)
