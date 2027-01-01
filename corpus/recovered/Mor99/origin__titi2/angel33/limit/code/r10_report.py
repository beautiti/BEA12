"""r10_report.py -- build REPORT.md from code/report_template.txt, replacing {{T:name}} by tables computed from out/*.json.
Every number in the tables is read from the output files (nothing typed by hand)."""
import os, json, re, collections
from common import OUT, REGIMES, dump

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda *p: json.load(open(os.path.join(OUT, *p)))
R = REGIMES


def md(header, rows):
    e = lambda c: str(c).replace('|', '∣')
    s = '\n| ' + ' | '.join(e(h) for h in header) + ' |\n|' + '---|' * len(header) + '\n'
    for r in rows:
        s += '| ' + ' | '.join(e(c) for c in r) + ' |\n'
    return s + '\n'


T = {}
rules = {s: J('rules', 'rules_%s.json' % s) for s in R}
rs = J('rules', 'rules_summary.json')
T['rules_regimes'] = md(['משטר', 'n', 'סוג', 'N_A', 'K', 'תאריכים', 'id', 'נומינלי', 'מוזז', 'regular', 'added', 'replaced', 'z mod K = C−1', 'C∈x', 'j מקס׳', 'R≥C בכל הרשומות', 'x5≥C בכל הרשומות'],
                        [[s, r['n'], r['type'], r['N_A'], r['K'], '%s – %s' % (r['date_first'], r['date_last']), '%d–%d' % (r['id_first'], r['id_last']),
                          r['tr_counts']['N'], r['tr_counts']['S'], r['cls_counts'].get('R', 0), r['cls_counts'].get('A', 0), r['cls_counts'].get('P', 0),
                          '%d/%d' % (r['z_mod_K_equals_C_minus_1'], r['n']), r['C_in_x'], max(map(int, r['j_counts'])),
                          'כן' if r['records_R_ge_C'] == r['n'] else 'לא (%d)' % (r['n'] - r['records_R_ge_C']),
                          'כן' if r['records_x5_ge_C'] == r['n'] else 'לא (%d)' % (r['n'] - r['records_x5_ge_C'])] for s, r in rules.items()]
                        + [['**סה״כ**', rs['totals']['records'], '', '', '', '', '', rs['totals']['N'], rs['totals']['S'], rs['totals']['cls_R'], rs['totals']['cls_A'], rs['totals']['cls_P'],
                            '%d/%d' % (rs['totals']['z_mod_K_ok'], rs['totals']['records']), '', '', '', '']])
tot = rs['totals']
T['shift_defs'] = md(['הגדרה של מעבר מוזז', 'סה״כ מוזזים', 'S1', 'S2', 'S3'],
                     [[k, v, rules['S1']['shifted_by_definition'][k], rules['S2']['shifted_by_definition'][k], rules['S3']['shifted_by_definition'][k]]
                      for k, v in [(k[len('shiftdef '):], v) for k, v in tot.items() if k.startswith('shiftdef ')]])
T['class_defs'] = md(['הגדרה של added', 'added', 'replaced = 395 − added'],
                     [[k[len('adddef '):], v, 395 - v] for k, v in tot.items() if k.startswith('adddef ')])
T['skips'] = md(['משטר', 'id', 'תאריך', 'id הבא', 'תאריך הבא', 'h'],
                [[s, e['id'], e['date'], e['id_next'], e['date_next'], e['h']] for s in R for e in rules[s]['skips_between_onslot_records']])
T['id_jumps'] = md(['id', 'תאריך', 'id הבא', 'תאריך הבא', 'הפרש', 'סוג'],
                   [[e['id'], e['date'], e['id_next'], e['date_next'], e['diff'], e['kind']] for e in rs['id_jumps_not_year_boundary']])
# hebrew
hs = J('hebrew', 'hebrew_summary.json')
T['hebrew_regimes'] = md(['משטר', 'רשומות ביום טוב (גרסה A)', 'רשומות שערבן יום טוב (גרסה B)', 'A מתאימה', 'B מתאימה', 'משבצות חסרות', 'מהן נוגעות ביו״ט'],
                         [[s, v['n_records_ytA'], v['n_records_ytB'], 'כן' if v['A_fits'] else 'לא', 'כן' if v['B_fits'] else 'לא', v['n_slot_missing'], v['n_slot_missing_ytA_or_B']]
                          for s, v in hs['per_regime'].items()])
T['hebrew_chrono'] = md(['תאריך (שלישי)', 'משטר', 'תוצאה', 'תצורה (יום, יו״ט ביום A, יו״ט בערב B)'],
                        [[c[0], c[1], {'held': 'התקיימה', 'missed': 'לא התקיימה'}[c[2]], c[3].replace('|', '·')] for c in hs['chronology_slot_days_touched_by_YT'] if c[1] in ('S1', 'S2', 'S3', 'S4', 'S5')])
hb = {s: J('hebrew', 'hebrew_%s.json' % s)['summary'] for s in R}
T['hebrew_contra'] = md(['תצורה', 'מופעים (משטר, תאריך, תוצאה)'],
                        [[k.replace('|', '·'), '; '.join('%s %s %s' % tuple(w) for w in v)] for k, v in hs['S1_S5_config_contradictions'].items()])
T['hebrew_viol'] = md(['משטר', 'הפרות A (id, תאריך, חג)', 'הפרות B (id, תאריך, חג בערב)'],
                      [[s, '; '.join('%s %s %s' % tuple(x) for x in hb[s]['records_ytA']) or '—', '; '.join('%s %s %s' % tuple(x) for x in hb[s]['records_ytB']) or '—'] for s in R])
# T1-T3
t = {s: J('T123', 'T123_%s.json' % s) for s in R}


def bnd(s, i):
    b = t[s]['T1']['bounds']['C<=x%d' % i]
    risk = [v for k, v in b.items() if k.startswith('records_where')][0]
    c = b['ctrl_violations_under_shifts']
    return '%d / %d / %s / %s' % (b['violations'], risk, c['min'], c['shifts_with_0'])


T['T1'] = md(['משטר', 'סוג', 'K', 'C∈x (בפועל)', 'C∈x בבקרה (מינ׳ על %s הזזות)' % 'כל', 'j מקס׳', 'החסם הצמוד C≤x_i', 'C≤x3', 'C≤x4', 'C≤x5'],
             [[s, t[s]['type'], t[s]['K'], t[s]['T1']['records_C_in_x'], t[s]['T1']['ctrl_C_in_x_under_shifts']['min'], t[s]['T1']['j_max'],
               t[s]['T1']['tightest_bound_C<=x_i'] or '— (סוג I: C∉x, אין חסם x_i)', bnd(s, 3), bnd(s, 4), bnd(s, 5)] for s in R])
rows = []
for s in R:
    for p, v in t[s]['T2'].items():
        rows.append([s, p, v['records'], v['K'], v['C_values_seen'], ','.join(map(str, v['missing'])) if len(v['missing']) <= 12 else '%d ערכים' % len(v['missing']), v['status']])
T['T2'] = md(['משטר', 'φ (t mod 7; 2=שלישי, 6=שבת)', 'רשומות', 'K', 'ערכי C שנראו', 'חסרים', 'מעמד'], rows)
rows = []
for s in R:
    for k, v in t[s]['T3'].items():
        rows.append([s, k, v['classes'], v['max_class'], v['D'], v['contra_classes'], v.get('ctrl_minD'), v.get('ctrl_shifts_D0'), v.get('verdict', 'בסיס')])
T['T3'] = md(['משטר', 'מפתח', 'מחלקות', 'מחלקה מקס׳', 'D', 'מחלקות סותרות', 'D מינ׳ בבקרה', 'הזזות עם D=0', 'מסקנה'], rows)
# algebra
al = J('algebra', 'algebra_summary.json')
T['algebra'] = md(['משטר', 'מעברים', 'ראשוניים עם יחס דינמי מעל F_p', 'גרעין סטטי (p: מימד)', 'מועמדי BM (2L<N)', 'מהם מעבר לבקרה', 'מחזוריות C / x / (x,C)', 'Δz≡ΔC (mod K)', 'Δrank חוזר'],
                  [[s, v['transitions'], ','.join(map(str, v['dynamic_relation_primes'])) or '—', ', '.join('%s:%s' % kv for kv in v['static_kernel_primes'].items()) or '—',
                    len(v['bm_law_candidates']), sum(1 for c in v['bm_law_candidates'] if c[4] == 'recurrence beyond control'),
                    ' / '.join('אין' if v['periodicity'][k][0] is None else str(v['periodicity'][k]) for k in ('C', 'x', 'xC')),
                    '%s/%s' % (v['dz_identity'], v['transitions']), v['drank_repeated_values']] for s, v in al.items()])
# simplex
sm = J('simplex', 'simplex_summary.json')
T['simplex'] = md(['משטר', 'סוג', 'k (רכיבי m)', 'S=Σm', '|Δ| נקודות', 'צעדים אפשריים (כולל ΔC בסוג II)', 'מעברים', 'צעדים שונים שנצפו', 'דרגה/מימד', 'אינדקס השריג', 'id שבו מושג השריג המלא', 'זוגות v,−v', '½‖v‖₁ מינ׳–מקס׳ (חסם S)', 'צעדים על פאה משותפת (בקרה מינ׳–מקס׳)'],
                 [[s, v['type'], v['dim_parts_k'], v['sum_S'], v['lattice_points_Delta'], v['possible_steps_total'], v['transitions'], v['distinct_observed_steps'],
                   '%s/%s' % (v['lattice_rank'], v['lattice_dim']), v['lattice_index'] if v['lattice_index'] else 'דרגה חסרה', v['first_transition_id_full_lattice'],
                   v['negation_closed_pairs'], '%d–%d (%d)' % (v['step_size_half_L1']['min'], v['step_size_half_L1']['max'], v['step_size_half_L1']['bound_S']),
                   '%s (%s–%s)' % (v['steps_staying_on_a_common_face']['observed'], v['steps_staying_on_a_common_face']['ctrl_min'], v['steps_staying_on_a_common_face']['ctrl_max'])]
                  for s, v in sm.items()])
T['simplex_det'] = md(['משטר'] + list(sm['S1']['verdicts']), [[s] + list(v['verdicts'].values()) for s, v in sm.items()])
# laws
lw = J('laws', 'laws_summary.json')
rows = []
for law, per in lw['table'].items():
    rows.append([law] + ['%s%s' % ({'fails': '✗ ', 'dynamic law beyond control': '✓ ', }.get(per[s][0], '≈ ') if s in per else '',
                                   ('%d חריגים (%s)' % (per[s][1], ','.join('%d→%d' % tuple(c) for c in per[s][2])) if per[s][0] == 'fails' else
                                    ('תקף; גם ב-%s/%s הזזות' % (per[s][3], per[s][4]) if per[s][3] else ('תקף; אין בקרה' if not per[s][4] else 'תקף מעבר לבקרה')))) if s in per else 'n/a'
                                  for s in R])
T['laws'] = md(['מועמד'] + R, rows)
T['h_values'] = md(['משטר', 'ערכי h שהופיעו', 'זוגות מחלקה (n→n+1)', 'מקס׳ רשומות בשבוע שבת–שישי'],
                   [[s, ','.join(map(str, lw['h_values'][s])), ', '.join('%s:%s' % kv for kv in lw['class_pairs'][s].items()), lw['max_records_per_week'][s]] for s in R])
# within
wi = J('within', 'within_summary.json')
sel = ['t -> C', 'phi -> C', 'heb(ytA,ytB) -> C', 'id -> C', 'id%7 -> C', 'id%49 -> C', 'x -> C', 'C -> j', 'C -> x1', 'x -> j', 'j -> C', 'cls -> C', 'phi -> cls', 'id%49 -> id%7', 't -> phi', 'id -> phi', 'hebA_date -> C']
T['within'] = md(['A → B'] + R, [[k] + ['%s%s' % (v[s][0], '' if v[s][0] else ('/פ' if v[s][2].startswith('split') else '/✓')) if s in v else '' for s in R] for k in sel if (v := wi.get(k))])
# Q-A
qa_ok = os.path.exists(os.path.join(OUT, 'qa', 'qa_cross_regime.json'))
if qa_ok:
    qc = J('qa', 'qa_cross_regime.json')
    tg = list(qc['S1'])
    T['qa_D0'] = md(['מטרה (n+1)'] + R, [[t_] + ['%d / %d / %d / %d' % (qc[s][t_]['D0_noninj'], qc[s][t_]['laws'], qc[s][t_]['laws_surviving_family'], qc[s][t_]['laws_surviving_all']) for s in R] for t_ in tg])
    T['qa_family'] = md(['מטרה'] + R, [[t_] + [' '.join('%s:%s[%s–%s]' % (sz, *f) for sz, f in qc[s][t_]['family'].items()) for s in R] for t_ in tg])
    T['qa_single'] = md(['מטרה'] + R, [[t_] + [', '.join(qc[s][t_]['single_below_ctrl']) or '—' for s in R] for t_ in tg])
    rows = []
    for s in R:
        q = J('qa', s, 'qa_summary_%s.json' % s)
        rows.append([s, q['transitions'], q['n_keys'], ', '.join('%s:%s' % kv for kv in sorted(q['injective_keys_by_size'].items()))])
    T['qa_meta'] = md(['משטר', 'מעברים', 'מפתחות שנבדקו (גודל 1–4)', 'מפתחות אינקטיביים לפי גודל (סגירת פיצול אוטומטית)'], rows)
    rows = []
    for s in R:
        q = J('qa', s, 'qa_summary_%s.json' % s)
        for t_, v in q['targets'].items():
            for f, e in v['single_features'].items():
                if e['ctrl_minD'] not in ('', None) and not e['injective'] and e['D'] < int(e['ctrl_minD']):
                    rows.append([s, f, t_, e['D'], e['ctrl_minD'], e['n_dom'], e['classes']])
    TK = 'time_only_minimal_D0_keys(key,classes,n_dom,ctrl_zero_shifts,valid_shifts,injective)'
    rows_t, rows2 = [], []
    for s_ in R:
        q = J('qa', s_, 'qa_summary_%s.json' % s_)
        for t_ in ('phi1', 'cls1'):
            mk = sorted(q['targets'][t_][TK], key=lambda e: (len(e[0].split('|')), e[1]))
            rows_t.append([s_, t_, len(mk), '; '.join('%s (מחלקות %s/%s, הזזות עם 0: %s/%s)' % (e[0].replace('|', '+'), e[1], e[2], e[3] or '—', e[4] or '—') for e in mk[:3]) or '—'])
        for t_, v in q['targets'].items():
            if t_ in ('phi1', 'cls1'):
                continue
            mc = v['minimal_law_candidates']
            if mc:
                fam_ok = sum(1 for m in mc if m['family_level'] == 'family beyond control')
                ex = mc[0]
                rows2.append([s_, t_, len(mc), fam_ok, '%s (%d מחלקות מתוך %d מעברים; %d רשומות נבדקות מעבר לראשונה במחלקה)' % (ex['key'].replace('|', '+'), ex['classes'], ex['n_dom'], ex['records_tested_beyond_first_of_class(n_dom-classes)'])])
    T['qa_time'] = md(['משטר', 'מטרה', 'מפתחות זמן מינימליים עם D=0', 'דוגמאות (הקטנים ביותר)'], rows_t)
    T['qa_content_candidates'] = md(['משטר', 'מטרת תוכן', 'מועמדים מינימליים (בקרת מפתח)', 'מהם שורדים בקרה משפחתית', 'דוגמה'], rows2 or [['—'] * 5])
    T['qa_single_detail'] = md(['משטר', 'מאפיין', 'מטרה', 'D', 'D מינ׳ על כל ההזזות התקפות', 'מעברים', 'מחלקות'], rows)
tpl = open(os.path.join(HERE, 'report_template.txt')).read()
missing = set(re.findall(r'\{\{T:(\w+)\}\}', tpl)) - set(T)
if missing:
    raise SystemExit('missing tables %s' % missing)
rep = re.sub(r'\{\{T:(\w+)\}\}', lambda m: T[m.group(1)], tpl)
p = os.path.join(HERE, '..', 'REPORT.md')
open(p, 'w').write(rep)
print('OUT: ' + os.path.abspath(p))
