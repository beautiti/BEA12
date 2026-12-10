"""Investigation 8: identify the time element of the observed system, S1-S11.

Writes results/time_element.json and prints a log. Deterministic only:
exact counts, exact enumerative code lengths, exact optimisation.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import te_lib as L

OUT = os.path.join(L.HERE, 'results')
os.makedirs(OUT, exist_ok=True)
T0 = time.time()
R = {}


def log(*a):
    print(*a, flush=True)


recs = L.load()
n = len(recs)
d = [r['d'] for r in recs]

# ------------------------------------------------------------ 0. preparation
segs = {}
for r in recs:
    segs.setdefault(r['seg'], []).append(r)
seq_of_segs = []
for r in recs:
    if not seq_of_segs or seq_of_segs[-1] != r['seg']:
        seq_of_segs.append(r['seg'])
prep = dict(
    input_sha256=L.sha256(L.DATA),
    n_records=n,
    roundtrip_errors=sum(1 for r in recs if L.from_rata_die(r['d']) != r['date']),
    strict_increase_violations=sum(1 for i in range(n - 1) if not d[i] < d[i + 1]),
    duplicate_days=n - len(set(d)),
    id_inversions=[dict(pos=i, id_before=recs[i]['id'], id_after=recs[i + 1]['id'],
                        date_before=str(recs[i]['date']), date_after=str(recs[i + 1]['date']))
                   for i in range(n - 1) if recs[i + 1]['id'] <= recs[i]['id']],
    rows_resorted=sum(1 for r in recs if r['sorted_fix']),
    day_first=d[0], day_last=d[-1], day_span=d[-1] - d[0],
    segment_blocks_in_file_order=seq_of_segs,
    every_segment_one_block=(len(seq_of_segs) == len(set(seq_of_segs))),
    segments=[dict(seg=s, n=len(segs[s]), first=str(segs[s][0]['date']), last=str(segs[s][-1]['date']),
                   N_A=segs[s][0]['N_A'], K=segs[s][0]['K'],
                   params_constant=all(r['N_A'] == segs[s][0]['N_A'] and r['K'] == segs[s][0]['K'] for r in segs[s]),
                   space_size=math.comb(segs[s][0]['N_A'], 6) * segs[s][0]['K'])
              for s in L.SEG_ORDER],
)
prep['n_id_inversions'] = len(prep['id_inversions'])
R['0_preparation'] = prep
log('0. n=%d roundtrip_err=%d strict_viol=%d dup=%d id_inv=%d resorted=%d one_block=%s' % (
    n, prep['roundtrip_errors'], prep['strict_increase_violations'], prep['duplicate_days'],
    prep['n_id_inversions'], prep['rows_resorted'], prep['every_segment_one_block']))

# ------------------------------------------------------ 1. the regime map
runs = []
for r in recs:
    p = (r['N_A'], r['K'])
    if not runs or runs[-1][0] != p:
        runs.append([p, 0])
    runs[-1][1] += 1
seg_rank = {s: j for j, s in enumerate(L.SEG_ORDER)}
pi = [seg_rank[r['seg']] for r in recs]
trans = []
for a, b in zip(L.SEG_ORDER, L.SEG_ORDER[1:]):
    A_, B_ = segs[a][0], segs[b][0]
    sub = A_['N_A'] <= B_['N_A'] and A_['K'] <= B_['K']
    sup = A_['N_A'] >= B_['N_A'] and A_['K'] >= B_['K']
    trans.append(dict(frm=a, to=b, frm_params=[A_['N_A'], A_['K']], to_params=[B_['N_A'], B_['K']],
                      relation='equal' if sub and sup else 'grows' if sub else 'shrinks' if sup else 'incomparable'))
# longest run of consecutive 'grows' (a filtration interval)
best_run, cur, cur_start, best_span = 0, 0, 0, None
for j, t in enumerate(trans):
    if t['relation'] == 'grows':
        if cur == 0:
            cur_start = j
        cur += 1
        if cur > best_run:
            best_run, best_span = cur, (L.SEG_ORDER[cur_start], L.SEG_ORDER[j + 1])
    else:
        cur = 0
pairs_same_params = [[a, b] for i, a in enumerate(L.SEG_ORDER) for b in L.SEG_ORDER[i + 1:]
                     if (segs[a][0]['N_A'], segs[a][0]['K']) == (segs[b][0]['N_A'], segs[b][0]['K'])]
regime = dict(
    pi_monotone_nondecreasing=all(pi[i] <= pi[i + 1] for i in range(n - 1)),
    n_regime_cuts=sum(1 for i in range(n - 1) if pi[i] != pi[i + 1]),
    n_runs_of_constant_params=len(runs),
    runs_equal_segments=(len(runs) == 11 and [c for _, c in runs] == [len(segs[s]) for s in L.SEG_ORDER]),
    transitions=trans,
    n_grows=sum(t['relation'] == 'grows' for t in trans),
    n_shrinks=sum(t['relation'] == 'shrinks' for t in trans),
    n_incomparable=sum(t['relation'] == 'incomparable' for t in trans),
    longest_filtration_steps=best_run,
    longest_filtration_span=list(best_span) if best_span else None,
    N_A_sequence=[segs[s][0]['N_A'] for s in L.SEG_ORDER],
    K_sequence=[segs[s][0]['K'] for s in L.SEG_ORDER],
    N_A_monotone=all(segs[a][0]['N_A'] <= segs[b][0]['N_A'] for a, b in zip(L.SEG_ORDER, L.SEG_ORDER[1:])),
    pairs_of_segments_with_identical_space=pairs_same_params,
)
R['1_regime_map'] = regime
log('1. pi monotone=%s cuts=%d runs=%d grows=%d shrinks=%d incomparable=%d filtration=%s' % (
    regime['pi_monotone_nondecreasing'], regime['n_regime_cuts'], regime['n_runs_of_constant_params'],
    regime['n_grows'], regime['n_shrinks'], regime['n_incomparable'], regime['longest_filtration_span']))

# --------------------------------------- 2. invariance under monotone maps
base = d[0] - 1
H = {
    'identity': lambda v: v,
    'rank': None,
    'square': lambda v: (v - base) ** 2,
    'cube': lambda v: (v - base) ** 3,
}
ref_cuts = [i for i in range(n - 1) if pi[i] != pi[i + 1]]
inv = []
for name, h in H.items():
    hv = list(range(1, n + 1)) if name == 'rank' else [h(v) for v in d]
    order = sorted(range(n), key=lambda i: hv[i])
    pi_h = [pi[i] for i in order]
    cuts_h = [i for i in range(n - 1) if pi_h[i] != pi_h[i + 1]]
    gaps_h = [hv[order[i + 1]] - hv[order[i]] for i in range(n - 1)]
    inv.append(dict(transform=name,
                    strictly_increasing=all(hv[i] < hv[i + 1] for i in range(n - 1)),
                    order_identical=(order == list(range(n))),
                    regime_cuts_identical=(cuts_h == ref_cuts),
                    distinct_gap_values=len(set(gaps_h))))
R['2_monotone_invariance'] = dict(transforms=inv,
                                  regime_partition_invariant_under_all=all(t['regime_cuts_identical'] for t in inv),
                                  gap_word_invariant_under_all=len({t['distinct_gap_values'] for t in inv}) == 1)
log('2. ' + '; '.join('%s: order=%s cuts=%s gaps=%d' % (t['transform'], t['order_identical'],
                                                         t['regime_cuts_identical'], t['distinct_gap_values']) for t in inv))

# --------------------------------------------- 3. the time column alone
gaps = [d[i + 1] - d[i] for i in range(n - 1)]
gap_counts = {}
for g in gaps:
    gap_counts[g] = gap_counts.get(g, 0) + 1
per_seg_wd = {}
per_seg_gaps = {}
for s in L.SEG_ORDER:
    wd = {}
    for r in segs[s]:
        k = L.weekday_rd(r['d'])
        wd[k] = wd.get(k, 0) + 1
    per_seg_wd[s] = {str(k): wd[k] for k in sorted(wd)}
    gg = {}
    rs = segs[s]
    for a, b in zip(rs, rs[1:]):
        gg[b['d'] - a['d']] = gg.get(b['d'] - a['d'], 0) + 1
    per_seg_gaps[s] = {str(k): gg[k] for k in sorted(gg)}

# weekly count word, Monday-start weeks, alphabet 0..7 (from the calendar)
w0, w1 = L.week_index(d[0]), L.week_index(d[-1])
wc = [0] * (w1 - w0 + 1)
for v in d:
    wc[L.week_index(v) - w0] += 1
KMAX = 12
t = time.time()
tot_w, k_w, cuts_w, byk_w = L.optimal_segmentation_np(wc, 8, KMAX)
log('3. weekly word length %d, best k=%d cuts=%s (%.1fs)' % (len(wc), k_w, cuts_w, time.time() - t))
seg_first_week = {s: L.week_index(segs[s][0]['d']) - w0 for s in L.SEG_ORDER}
seg_boundary_weeks = {s: seg_first_week[s] for s in L.SEG_ORDER[1:]}
cut_info_w = []
for c in cuts_w:
    first_day_of_week = (c + w0) * 7 + 1
    hit = [s for s, wk in seg_boundary_weeks.items() if wk == c]
    near = min(seg_boundary_weeks.items(), key=lambda kv: abs(kv[1] - c))
    cut_info_w.append(dict(week_pos=c, monday=str(L.from_rata_die(first_day_of_week)),
                           coincides_with_segment_start=hit, nearest_segment_start=near[0],
                           distance_weeks=abs(near[1] - c)))
blocks_w = []
bounds = [0, *cuts_w, len(wc)]
for a, b in zip(bounds, bounds[1:]):
    cnt = {}
    for v in wc[a:b]:
        cnt[v] = cnt.get(v, 0) + 1
    blocks_w.append(dict(from_monday=str(L.from_rata_die((a + w0) * 7 + 1)),
                         to_sunday=str(L.from_rata_die((b - 1 + w0) * 7 + 7)),
                         weeks=b - a, counts={str(k): cnt[k] for k in sorted(cnt)}))

# record-level weekday word, alphabet 7
wdw = [L.weekday_rd(v) for v in d]
t = time.time()
tot_d, k_d, cuts_d, byk_d = L.optimal_segmentation_np(wdw, 7, KMAX)
log('3. weekday word best k=%d cuts=%s (%.1fs)' % (k_d, cuts_d, time.time() - t))
seg_start_pos = {s: segs[s][0]['i'] for s in L.SEG_ORDER[1:]}
cut_info_d = []
for c in cuts_d:
    hit = [s for s, p in seg_start_pos.items() if p == c]
    near = min(seg_start_pos.items(), key=lambda kv: abs(kv[1] - c))
    cut_info_d.append(dict(record_pos=c, date=str(recs[c]['date']), coincides_with_segment_start=hit,
                           nearest_segment_start=near[0], distance_records=abs(near[1] - c)))
blocks_d = []
bounds = [0, *cuts_d, n]
for a, b in zip(bounds, bounds[1:]):
    cnt = {}
    for v in wdw[a:b]:
        cnt[v] = cnt.get(v, 0) + 1
    weeks_with = len({L.week_index(v) for v in d[a:b]})
    canon = sorted(k for k in cnt if 2 * cnt[k] >= weeks_with)
    blocks_d.append(dict(first=str(recs[a]['date']), last=str(recs[b - 1]['date']), records=b - a,
                         weekday_counts={str(k): cnt[k] for k in sorted(cnt)},
                         weeks_with_records=weeks_with, canonical_weekdays=canon,
                         off_canonical_records=sum(cnt[k] for k in cnt if k not in canon)))
one_block_w = byk_w[1]['total']
one_block_d = byk_d[1]['total']
segment_starts_that_are_schedule_cuts = sorted({s for c in cut_info_d for s in c['coincides_with_segment_start']})
R['3_time_column'] = dict(
    gap_alphabet=sorted(gap_counts), gap_counts={str(k): gap_counts[k] for k in sorted(gap_counts)},
    weekday_counts_per_segment=per_seg_wd, gap_counts_per_segment=per_seg_gaps,
    weekly_word_length=len(wc), weekly_word_max=max(wc), kmax=KMAX,
    weekly_best_k=k_w, weekly_best_bits=tot_w, weekly_one_block_bits=one_block_w,
    weekly_saving_bits=one_block_w - tot_w, weekly_cuts=cut_info_w, weekly_blocks=blocks_w,
    weekday_best_k=k_d, weekday_best_bits=tot_d, weekday_one_block_bits=one_block_d,
    weekday_saving_bits=one_block_d - tot_d, weekday_cuts=cut_info_d, weekday_blocks=blocks_d,
    segment_starts_that_are_schedule_cuts=segment_starts_that_are_schedule_cuts,
    n_segment_starts=10,
    n_segment_starts_not_schedule_cuts=10 - len(segment_starts_that_are_schedule_cuts),
)

# --------------------------------- 4. values against clocks, inside segments


def projections(rs):
    NA, K = rs[0]['N_A'], rs[0]['K']
    P = {}
    for k in range(6):
        P['x%d' % (k + 1)] = ([r['x'][k] for r in rs], NA)
    P['abc'] = ([r['abc'] for r in rs], K)
    P['sum'] = ([sum(r['x']) for r in rs], 6 * NA - 35)
    P['odd_count'] = ([sum(v % 2 for v in r['x']) for r in rs], 7)
    P['sum_parity'] = ([sum(r['x']) % 2 for r in rs], 2)
    return P


def features(rs):
    """Clock features: name -> (clock, labels for every position). The
    special feature memory1 is handled separately."""
    F = {}
    dd = [r['d'] for r in rs]
    F['gap_prev'] = ('C1_days', ['first'] + [dd[i] - dd[i - 1] for i in range(1, len(dd))])
    for m in range(2, 15):
        F['d_mod_%d' % m] = ('C1_days', [v % m for v in dd])
    for m in range(2, 15):
        F['t_mod_%d' % m] = ('C2_events', [i % m for i in range(len(dd))])
    wk = [L.week_index(v) for v in dd]
    slot = []
    for i, w in enumerate(wk):
        slot.append(1 if i == 0 or wk[i - 1] != w else slot[-1] + 1)
    F['slot_in_week'] = ('C3_schedule', slot)
    F['week_parity'] = ('C3_schedule', [w % 2 for w in wk])
    F['month'] = ('C5_calendar', [r['date'].month for r in rs])
    F['day_of_month'] = ('C5_calendar', [r['date'].day for r in rs])
    F['year'] = ('C5_calendar', [r['date'].year for r in rs])
    return F


FEATURE_NAMES = list(features(segs['S11']).keys()) + ['memory1']
PROJ_NAMES = list(projections(segs['S11']).keys())
CLOCK_OF = {k: v[0] for k, v in features(segs['S11']).items()}
CLOCK_OF['memory1'] = 'C2_events'


def time_free_reference(seq, A):
    """The best time-free description of seq: the smaller of the uniform
    counting code n*log2(A) and the enumerative code (counts + order).
    A time rule carries information only if it beats BOTH."""
    return min(len(seq) * math.log2(A), L.code_plain(seq, A))


def gains_for(seq, A, F):
    """(reference bits, rule bits) of each feature for one projection."""
    out = {}
    L0_all = time_free_reference(seq, A)
    for name, (clk, lab) in F.items():
        out[name] = (L0_all, L.code_conditional(seq, lab, A))
    if len(seq) >= 2:
        L0m = time_free_reference(seq[1:], A)
        out['memory1'] = (L0m, L.code_conditional(seq[1:], seq[:-1], A))
    return out


def enumerative_only_gains(seq, A, F):
    """The same gains measured against the enumerative code alone (the
    first, flawed reference). Kept to document the artifact."""
    out = {}
    e = L.code_plain(seq, A)
    for name, (clk, lab) in F.items():
        out[name] = e - L.code_conditional(seq, lab, A)
    if len(seq) >= 2:
        out['memory1'] = L.code_plain(seq[1:], A) - L.code_conditional(seq[1:], seq[:-1], A)
    return out


tests = []
for s in L.SEG_ORDER:
    rs = segs[s]
    F = features(rs)
    for pname, (seq, A) in projections(rs).items():
        eo = enumerative_only_gains(seq, A, F)
        for fname, (l0, lc) in gains_for(seq, A, F).items():
            tests.append(dict(seg=s, proj=pname, feature=fname, clock=CLOCK_OF[fname],
                              n=len(seq), A=A, L0=l0, Lc=lc, raw_gain=l0 - lc,
                              uniform_bits=(len(seq) - (fname == 'memory1')) * math.log2(A),
                              enumerative_only_gain=eo[fname]))
pooled = {}
for tt in tests:
    key = (tt['proj'], tt['feature'])
    p = pooled.setdefault(key, dict(proj=tt['proj'], feature=tt['feature'], clock=tt['clock'],
                                    L0=0.0, Lc=0.0, segments=0))
    p['L0'] += tt['L0']
    p['Lc'] += tt['Lc']
    p['segments'] += 1
pooled = list(pooled.values())
for p in pooled:
    p['raw_gain'] = p['L0'] - p['Lc']
N_TRIED = len(tests) + len(pooled)
TAU = math.log2(N_TRIED)
for tt in tests + pooled:
    tt['gain_after_selection'] = tt['raw_gain'] - TAU
    tt['positive'] = tt['gain_after_selection'] > 0
by_clock = {}
for tt in tests + pooled:
    c = by_clock.setdefault(tt['clock'], dict(tests=0, positive=0, max_raw_gain=None, argmax=None))
    c['tests'] += 1
    c['positive'] += int(tt['positive'])
    if c['max_raw_gain'] is None or tt['raw_gain'] > c['max_raw_gain']:
        c['max_raw_gain'] = tt['raw_gain']
        c['argmax'] = '%s/%s/%s' % (tt.get('seg', 'pooled'), tt['proj'], tt['feature'])
per_seg = []
for s in L.SEG_ORDER:
    ts = [tt for tt in tests if tt['seg'] == s]
    m = max(ts, key=lambda q: q['raw_gain'])
    per_seg.append(dict(seg=s, n=len(segs[s]), tests=len(ts), positive=sum(q['positive'] for q in ts),
                        max_raw_gain=m['raw_gain'], argmax='%s/%s' % (m['proj'], m['feature'])))
eo_pos = [q for q in tests if q['enumerative_only_gain'] > TAU]
artifact = dict(
    description='positives when the reference is the enumerative code alone',
    n_positive_enumerative_only=len(eo_pos),
    projections=sorted({q['proj'] for q in eo_pos}),
    segments=sorted({q['seg'] for q in eo_pos}, key=lambda z: int(z[1:])),
    max_enumerative_only_gain=max((q['enumerative_only_gain'] for q in eo_pos), default=None),
    n_where_enumerative_exceeds_uniform=sum(1 for q in eo_pos if q['Lc'] + q['enumerative_only_gain'] > q['uniform_bits']),
    min_rule_minus_uniform_among_them=min((q['Lc'] - q['uniform_bits'] for q in eo_pos), default=None),
)
top = sorted(tests + pooled, key=lambda q: -q['raw_gain'])[:12]
R['4_values_vs_clocks'] = dict(
    projections=PROJ_NAMES, features=FEATURE_NAMES, clock_of_feature=CLOCK_OF,
    n_segment_tests=len(tests), n_pooled_tests=len(pooled), n_tried=N_TRIED, tau_bits=TAU,
    n_positive=sum(q['positive'] for q in tests + pooled),
    n_positive_metric_clocks=sum(q['positive'] for q in tests + pooled if q['clock'] != 'C2_events'),
    n_positive_event_clock=sum(q['positive'] for q in tests + pooled if q['clock'] == 'C2_events'),
    by_clock=by_clock, per_segment=per_seg,
    top12=[dict(seg=q.get('seg', 'pooled'), proj=q['proj'], feature=q['feature'], clock=q['clock'],
                raw_gain=q['raw_gain'], gain_after_selection=q['gain_after_selection']) for q in top],
    max_raw_gain=top[0]['raw_gain'],
    artifact_of_first_reference=artifact,
)
log('4. tests=%d pooled=%d tau=%.3f positive=%d max_raw=%.3f (%s)' % (
    len(tests), len(pooled), TAU, R['4_values_vs_clocks']['n_positive'], top[0]['raw_gain'],
    '%s/%s/%s' % (top[0].get('seg', 'pooled'), top[0]['proj'], top[0]['feature'])))
with open(os.path.join(OUT, 'all_tests.json'), 'w') as f:
    json.dump(dict(segment_tests=tests, pooled_tests=pooled), f)

# --------------------------------------- 5. validation with planted rules
FRACS = [(1, 1), (3, 4), (1, 2), (1, 4), (1, 10)]


def planted_positions(rs, num, den):
    """Deterministic, content-based choice of planted positions: record j
    is planted iff (13*sum(x_j) + x1_j) mod den < num. The choice depends on
    the record content, not on its time position, so it does not create a
    periodic pattern in any clock."""
    return [j for j, r in enumerate(rs) if (13 * sum(r['x']) + r['x'][0]) % den < num]


def plant(seq, A, labels, P):
    classes = sorted(set(labels), key=str)
    table = {c: (3 * j + 1) % A + 1 for j, c in enumerate(classes)}
    out = list(seq)
    for j in P:
        out[j] = table[labels[j]]
    return out


def plant_memory(seq, A, P):
    out = list(seq)
    P = set(P)
    for j in range(1, len(seq)):
        if j in P:
            out[j] = (out[j - 1] * 3 + 2) % A + 1
    return out


def applicable(labels):
    """A feature can carry a planted rule only if it splits the positions:
    its largest class holds less than 90% of them."""
    c = counts_values(labels)
    return len(c) >= 2 and 10 * max(c) < 9 * len(labels)


def counts_values(labels):
    m = {}
    for v in labels:
        m[v] = m.get(v, 0) + 1
    return list(m.values())


val = []
for s in ['S3', 'S11']:
    rs = segs[s]
    F = features(rs)
    Pj = projections(rs)
    for pname in ['abc', 'x1']:
        seq, A = Pj[pname]
        for fname in ['gap_prev', 'd_mod_5', 't_mod_3', 'slot_in_week', 'month', 'memory1']:
            if fname != 'memory1' and not applicable(F[fname][1]):
                val.append(dict(seg=s, proj=pname, feature=fname, applicable=False))
                continue
            row = dict(seg=s, proj=pname, feature=fname, applicable=True, by_fraction=[])
            for num, den in FRACS:
                P = planted_positions(rs, num, den)
                if fname == 'memory1':
                    sq = plant_memory(seq, A, P)
                else:
                    sq = plant(seq, A, F[fname][1], P)
                g = {k: l0 - lc for k, (l0, lc) in gains_for(sq, A, F).items()}
                gmax = max(g.values())
                best = sorted(k for k in g if g[k] >= gmax - 1e-9)
                row['by_fraction'].append(dict(fraction=num / den, planted=len(P), gain=g[fname],
                                               found=g[fname] > TAU, is_best=fname in best, best=best[:3]))
            fl = row['by_fraction']
            ok = None
            for b in fl:  # fractions are in decreasing order
                if b['found']:
                    ok = b['fraction']
                else:
                    break
            row['smallest_fraction_found_contiguously'] = ok
            val.append(row)
R['5_validation'] = dict(fractions=[a / b for a, b in FRACS], rows=val,
                         n_applicable=sum(1 for v in val if v['applicable']),
                         n_found_at_full=sum(1 for v in val if v['applicable'] and v['by_fraction'][0]['found']),
                         n_best_at_full=sum(1 for v in val if v['applicable'] and v['by_fraction'][0]['is_best']))
log('5. validation: applicable=%d found at 100%%=%d' % (R['5_validation']['n_applicable'],
                                                     R['5_validation']['n_found_at_full']))

# -------------------------------------- 6. repetition of the full state
rep = []
for s in L.SEG_ORDER:
    rs = segs[s]
    xs = [r['x'] for r in rs]
    st = [(r['x'], r['abc']) for r in rs]
    rep.append(dict(seg=s, n=len(rs), distinct_x=len(set(xs)), distinct_state=len(set(st))))
R['6_state_repetition'] = dict(per_segment=rep,
                               total_repeated_states=sum(q['n'] - q['distinct_state'] for q in rep),
                               total_repeated_x=sum(q['n'] - q['distinct_x'] for q in rep))

# ------------------------------------------------------- derived values
V = R['4_values_vs_clocks']
vr = [v for v in R['5_validation']['rows'] if v['applicable']]
sens = [v['smallest_fraction_found_contiguously'] for v in vr]
R['derived'] = dict(
    n_tests_metric_clocks=sum(V['by_clock'][k]['tests'] for k in V['by_clock'] if k != 'C2_events'),
    n_tests_event_clock=V['by_clock']['C2_events']['tests'],
    max_raw_gain_metric=max(V['by_clock'][k]['max_raw_gain'] for k in V['by_clock'] if k != 'C2_events'),
    tau_minus_max_raw_gain=V['tau_bits'] - V['max_raw_gain'],
    validation_rows=len(vr),
    validation_not_applicable=sum(1 for v in R['5_validation']['rows'] if not v['applicable']),
    validation_sensitivity_best=min(sens),
    validation_sensitivity_worst=max(sens),
    validation_sensitivity_best_pct=round(100 * min(sens)),
    validation_sensitivity_worst_pct=round(100 * max(sens)),
    n_schedule_cuts_weekly=len(R['3_time_column']['weekly_cuts']),
    n_segments=11,
    n_segment_pairs_identical_space=len(regime['pairs_of_segments_with_identical_space']),
    gap_alphabet_size=len(R['3_time_column']['gap_alphabet']),
    n_features=len(FEATURE_NAMES),
    artifact_best_saving_vs_uniform=-V['artifact_of_first_reference']['min_rule_minus_uniform_among_them'],
)

# ---------------------------------------------------------- 7. decision
c = R
dec = dict(
    D1_carrier_is_day_number=(prep['roundtrip_errors'] == 0 and prep['strict_increase_violations'] == 0
                              and prep['duplicate_days'] == 0),
    D2_id_is_not_time=(prep['n_id_inversions'] > 0),
    D3_regime_is_monotone_step_of_order=(regime['pi_monotone_nondecreasing'] and prep['every_segment_one_block']
                                         and regime['runs_equal_segments']),
    D4_regime_invariant_under_monotone_maps=R['2_monotone_invariance']['regime_partition_invariant_under_all'],
    D5_regimes_are_not_a_global_filtration=(regime['n_shrinks'] + regime['n_incomparable'] > 0),
    D6_time_column_has_interval_structure=(R['3_time_column']['weekday_best_k'] >= 2
                                           and not R['2_monotone_invariance']['gap_word_invariant_under_all']),
    D7_values_show_no_metric_time_information=(R['4_values_vs_clocks']['n_positive_metric_clocks'] == 0),
    D8_values_show_no_within_segment_order_information=(R['4_values_vs_clocks']['n_positive_event_clock'] == 0),
    D9_method_detects_planted_rules=(R['5_validation']['n_found_at_full'] == R['5_validation']['n_applicable']),
)
if dec['D3_regime_is_monotone_step_of_order'] and dec['D4_regime_invariant_under_monotone_maps'] \
        and dec['D7_values_show_no_metric_time_information'] and dec['D9_method_detects_planted_rules']:
    value_scale = 'ordinal'
else:
    value_scale = 'undecided'
column_scale = 'interval (schedule)' if dec['D6_time_column_has_interval_structure'] else 'ordinal'
dec['value_time_scale'] = value_scale
dec['time_column_scale'] = column_scale
R['7_decision'] = dec
log('7. ' + json.dumps(dec))

with open(os.path.join(OUT, 'time_element.json'), 'w') as f:
    json.dump(R, f, indent=1, ensure_ascii=False, default=str)
log('written results/time_element.json')
