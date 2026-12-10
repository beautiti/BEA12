"""make_report.py -- builds REPORT_maps2.md from out/*.json (all numbers read from the outputs)."""
import json, os
from common import OUT, REGIMES
H = os.path.dirname(os.path.abspath(__file__))
J = lambda *p: json.load(open(os.path.join(OUT, *p)))
R = REGIMES
def md(h, rows):
    e = lambda c: str(c).replace('|', '∣')
    return '\n| ' + ' | '.join(map(e, h)) + ' |\n|' + '---|' * len(h) + '\n' + ''.join('| ' + ' | '.join(map(e, r)) + ' |\n' for r in rows) + '\n'
ST = {'refuted': '[מופרך]', 'undecidable': '[לא ניתן להכרעה]', 'proven_on_data': '[מוכח על הנתונים]'}
m1 = {s: J('m1', 'm1_%s.json' % s) for s in R}; m2 = {s: J('m2', 'm2_%s.json' % s) for s in R}; m3 = {s: J('m3', 'm3_%s.json' % s) for s in R}
bd = J('m1', 'm1_boundaries.json')
def ce(c):
    return 'n=%s→%s, n\'=%s→%s; מפתח %s; יעד %s מול %s' % (c['n'][0], c['n'][1], c["n'"][0], c["n'"][1], c['key_value'], c['target_n+1'], c["target_n'+1"]) if c else ''
rows = []
for s in R:
    e = m1[s]['a']['mx_n -> mx_n+1']; e2 = m1[s]['a']['(mx_n,phi_n,h_n,cls_n) -> mx_n+1']
    rows.append([s, e['transitions'], e['classes'], ST[e['verdict']], ce(e.get('counterexample')) or e.get('reason'), ST[e2['verdict']]])
T_m1a = md(['משטר', 'מעברים', 'מפתחות שונים m^x_n', 'm^x_n → m^x_{n+1}', 'דוגמה נגדית / סיבה', 'עם (φ,h,מחלקה)'], rows)
rows = []
for s in R:
    for nm in ('b_m', 'b_mx'):
        b = m1[s][nm]; t = b['tests']
        ex = next(((k, v['counterexample']) for k, v in t.items() if v['verdict'] == 'refuted' and ' +' not in k), None)
        rows.append([s, 'm (8)' if nm == 'b_m' else 'm^x (7)', len(t), b['counts'].get('refuted', 0), b['counts'].get('undecidable', 0), b['counts'].get('proven_on_data', 0),
                     ('G={%s}: %s' % (ex[0], ce(ex[1]))) if ex else '—'])
T_m1b = md(['משטר', 'וקטור', 'מבחנים (כל G, עם/בלי (φ,h,מחלקה))', 'מופרכים', 'לא ניתן להכרעה', 'מוכחים', 'דוגמה נגדית ראשונה (G קואורדינטות שנשמרות)'], rows)
rows = []
for k, e in bd.items():
    for nm in ('mx', 'm'):
        if nm in e:
            f = e[nm]
            rows.append([k, nm, '%s→%s' % (e['last_id'], e['first_id']), f['S_source'], f['S_target'], f['maps'], f['injective_maps'],
                         f.get('ctrl_records_of_target_regime_reachable', '—'), f['verdict'][:60]])
T_m1c = md(['גבול', 'וקטור', 'id אחרון→ראשון', 'S מקור', 'S יעד', 'העתקות קואורדינטה', 'מהן חד-חד-ערכיות', 'בקרה: רשומות במשטר הבא שנגישות [כלשהי, ח"ח, סה"כ]', 'מסקנה'], rows)
rows = []
for s in R:
    a = m2[s]
    rows.append([s, a['transitions'], a['a']['Delta_j_counts'], a['a']['violations(|Dj|>1)'],
                 ('%s→%s: j %s→%s' % (a['a']['counterexample_first']['id_n'], a['a']['counterexample_first']['id_n+1'], a['a']['counterexample_first']['j_n'], a['a']['counterexample_first']['j_n+1'])) if a['a'].get('counterexample_first') else '—',
                 a['b']['w_kinds'], a['b']['generated_subgroup_order'], a['c']['not_preserved'],
                 a['d']['(j_n,phi_n,h_n,cls_n)']['verdict'], str(a['d']['(j_n,phi_n,h_n,cls_n)'].get('counterexample', ''))])
T_m2 = md(['משטר', 'מעברים', 'Δj (ערך:מספר)', '‎|Δj|>1', 'דוגמה נגדית (a)', 'סוגי w = g_{n+1}g_n⁻¹', 'סדר החבורה הנוצרת ב-S₇', 'מעברים שלא שומרים מיקום C (c)', '(d) (j,φ,h,מחלקה)→j_{n+1}', 'דוגמה נגדית (d)'], rows)
rows = []
for s in R:
    for sp in ('all', 'h', '(h,cls_n)', '(h,phi_n)'):
        cells = []
        for met in ('L1', 'Linf', 'L2sq'):
            e = m3[s]['tests']['%s|%s' % (sp, met)]
            cells.append('%d/%d; L=%s' % (e['violations'], e['pairs'], e['L_data']))
        lv = m3[s]['tests']['%s|L1' % sp]['largest_violation']
        rows.append([s, sp] + cells + [('%s→%s מול %s→%s: d_in=%d, d_out=%d' % (lv['n'][0], lv['n'][1], lv["n'"][0], lv["n'"][1], lv['d_in'], lv['d_out'])) if lv else '—'])
T_m3 = md(['משטר', 'פיצול', 'L₁: הפרות/זוגות; L', 'L∞', 'L₂ (L²)', 'ההפרה הגדולה ביותר ב-L₁ (id-ים)'], rows)
def status_m1(s):
    a = m1[s]['a']['mx_n -> mx_n+1']['verdict']; b = m1[s]['b_m']['counts']; bx = m1[s]['b_mx']['counts']
    return '(a) %s; (b) מוכח: 0 מתוך %d, מופרך %d, לא ניתן להכרעה %d' % (ST[a], sum(b.values()) + sum(bx.values()), b.get('refuted', 0) + bx.get('refuted', 0), b.get('undecidable', 0) + bx.get('undecidable', 0))
rows = []
for s in R:
    a = m2[s]
    st2 = '(a) %s; (b) טרנספוזיציה שכנה %s, תת-חבורה ממשית %s; (c) %s; (d) %s' % (
        '[מופרך]' if a['a']['verdict'] == 'refuted' else '[לא ניתן להכרעה: 2 מעברים]',
        '[מופרך]' if a['b']['verdict_adjacent'] == 'refuted' else '[לא ניתן להכרעה]',
        ('לא (S₇)' if a['b']['is_S7'] else 'כן, סדר %d (נובע מ-j≤%d)' % (a['b']['generated_subgroup_order'], max(map(int, a['j_values'])))),
        '[מופרך]' if a['c']['verdict'] == 'refuted' else '[לא ניתן להכרעה]',
        '[מופרך]' if a['d']['(j_n,phi_n,h_n,cls_n)']['verdict'] == 'refuted' else '[לא ניתן להכרעה: אין הזזה תקפה]')
    e = m3[s]['tests']['h|L1']
    st3 = '[מופרך] (%d הפרות מתוך %d זוגות, L=%s)' % (e['violations'], e['pairs'], e['L_data']) if e['violations'] else '[לא ניתן להכרעה: %d זוג(ות)]' % e['pairs']
    rows.append([s, status_m1(s), st2, st3])
T_sum = md(['משטר', 'M1', 'M2', 'M3 (L₁, לפי h)'], rows)
tpl = open(os.path.join(H, 'report_maps2_template.txt')).read()
for k, v in dict(T_m1a=T_m1a, T_m1b=T_m1b, T_m1c=T_m1c, T_m2=T_m2, T_m3=T_m3, T_sum=T_sum).items():
    tpl = tpl.replace('{{%s}}' % k, v)
assert '{{' not in tpl
p = os.path.join(H, '..', 'REPORT_maps2.md'); open(p, 'w').write(tpl); print('OUT: ' + os.path.abspath(p))
