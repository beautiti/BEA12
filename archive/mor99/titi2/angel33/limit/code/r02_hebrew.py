"""r02_hebrew.py REGIMES|all -- Hebrew calendar (pyluach, Israel rules), versions A (Hebrew day of the date) and B (Hebrew day of date+1,
i.e. the evening at 23:00 after sunset belongs to the next Hebrew day).
Yom Tov (Torah festivals, Israel): 1-2 Tishrei, 10 Tishrei, 15 Tishrei, 22 Tishrei, 15 Nisan, 21 Nisan, 6 Sivan.
Version A forbids a record on a day that is Yom Tov; version B forbids a record on a day whose evening (date+1) is Yom Tov.
For every regime: every record day and every slot day in the regime's span, its A/B status, held/missed;
counterexamples of A and of B (record ids); and the test 'calendar configuration -> held/missed' as a function (contradictions)."""
import sys, os, collections, datetime as dt
from common import load, regime, dump, OUT, REGIMES, hebrew, YT

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'hebrew'); os.makedirs(od, exist_ok=True)


def info(u):
    h = hebrew(u)
    yt = (h.month, h.day) in YT
    return h, yt, (h.festival(israel=True, include_working_days=True) or '')


summary = {}
allcfg = collections.defaultdict(list)
for s in regs:
    g = regime(d, s)
    S = {2} if g['nslot'][0] == 1 else {2, 6}
    T = dict(zip(g['t'], zip(g['id'], g['cls'])))
    days = []
    for u in range(int(g['t'].min()), int(g['t'].max()) + 1):
        isrec = u in T; slot = u % 7 in S
        if not (isrec or slot):
            continue
        hA, ytA, nA = info(u); hB, ytB, nB = info(u + 1)
        days.append({'date': str(dt.date.fromordinal(u)), 'phi': u % 7, 'slot': slot, 'record': isrec,
                     'id': int(T[u][0]) if isrec else None, 'cls': T[u][1] if isrec else None,
                     'heb_A': '%d-%02d-%02d' % (hA.year, hA.month, hA.day), 'ytA': ytA, 'fest_A': nA,
                     'heb_B': '%d-%02d-%02d' % (hB.year, hB.month, hB.day), 'ytB': ytB, 'fest_B': nB})
    recs = [x for x in days if x['record']]
    r = {'regime': s, 'records': len(recs),
         'records_ytA': [(x['id'], x['date'], x['fest_A']) for x in recs if x['ytA']],
         'records_ytB': [(x['id'], x['date'], x['fest_B']) for x in recs if x['ytB']],
         'slot_days_missing': [(x['date'], 'A:' + x['fest_A'] if x['ytA'] else '', 'B:' + x['fest_B'] if x['ytB'] else '',
                                'fest_A=' + x['fest_A'], 'fest_B=' + x['fest_B']) for x in days if x['slot'] and not x['record']],
         'slot_days_ytA_or_ytB': [(x['date'], x['phi'], 'held id %d' % x['id'] if x['record'] else 'MISSED', 'A:' + x['fest_A'] if x['ytA'] else '-', 'B:' + x['fest_B'] if x['ytB'] else '-', x['heb_A'])
                                  for x in days if x['slot'] and (x['ytA'] or x['ytB'])],
         'offslot_records': [(x['id'], x['date'], x['phi'], x['cls'], 'A:' + x['fest_A'] if x['ytA'] else '-', 'B:' + x['fest_B'] if x['ytB'] else '-', 'fest_A=' + x['fest_A'])
                             for x in recs if not x['slot']]}
    r['version_A_fits'] = len(r['records_ytA']) == 0
    r['version_B_fits'] = len(r['records_ytB']) == 0
    # configuration -> outcome (held/missed) on slot days touched by Yom Tov
    cfg = collections.defaultdict(set)
    for x in days:
        if x['slot'] and (x['ytA'] or x['ytB']):
            key = (x['phi'], x['fest_A'] if x['ytA'] else '', x['fest_B'] if x['ytB'] else '')
            cfg[key].add('held' if x['record'] else 'missed')
            allcfg[key].append((s, x['date'], 'held' if x['record'] else 'missed'))
    r['config_to_outcome_contradictions'] = [{'config': list(k), 'outcomes': sorted(v)} for k, v in cfg.items() if len(v) > 1]
    r['config_classes'] = len(cfg)
    summary[s] = r
    p = os.path.join(od, 'hebrew_%s.json' % s); dump({'summary': r, 'days': days}, p); print('OUT: ' + p)
    print(s, 'A fits' if r['version_A_fits'] else 'A fails(%d)' % len(r['records_ytA']), 'B fits' if r['version_B_fits'] else 'B fails(%d)' % len(r['records_ytB']),
          'contradictions', len(r['config_to_outcome_contradictions']))

if regs == REGIMES:
    early = ['S1', 'S2', 'S3', 'S4', 'S5']
    cross = {}
    for k, v in allcfg.items():
        e = [w for w in v if w[0] in early]
        if len({w[2] for w in e}) > 1:
            cross[' | '.join(map(str, k))] = e
    # chronological first/last held and missed slot days touched by Yom Tov
    chrono = sorted([(w[1], w[0], w[2], ' | '.join(map(str, k))) for k, v in allcfg.items() for w in v])
    out = {'per_regime': {s: {'A_fits': summary[s]['version_A_fits'], 'B_fits': summary[s]['version_B_fits'],
                              'n_records_ytA': len(summary[s]['records_ytA']), 'n_records_ytB': len(summary[s]['records_ytB']),
                              'n_slot_missing': len(summary[s]['slot_days_missing']),
                              'n_slot_missing_ytA_or_B': sum(1 for x in summary[s]['slot_days_missing'] if x[1] or x[2])} for s in regs},
           'S1_S5_config_contradictions': cross,
           'chronology_slot_days_touched_by_YT': chrono,
           'last_record_on_ytB': max([(x[1], s, x[0]) for s in regs for x in summary[s]['records_ytB']], default=None),
           'first_missed_slot_day_by_YT': min([(x[0], s) for s in regs for x in summary[s]['slot_days_missing'] if x[1] or x[2]], default=None)}
    p = os.path.join(od, 'hebrew_summary.json'); dump(out, p); print('OUT: ' + p)
