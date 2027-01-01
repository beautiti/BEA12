"""make_items.py -- one JSON per item (A1..A6, B7..B21) in out/items/, built only from out/A, out/B, out/Q and maps2 outputs.
Each item: per-regime row {before, after, true_n+1_inside, control, status, evidence}."""
import os, json, hashlib
from common import OUT, REGIMES, dump
R = REGIMES
J = lambda *p: json.load(open(os.path.join(OUT, *p)))
A = {s: J('A', 'A_%s.json' % s) for s in R}; B = {s: J('B', 'B_%s.json' % s) for s in R}
PR, RF, UN = '[מוכח]', '[מופרך]', '[לא ניתן להכרעה]'
items = {}


def put(name, title, rows, note=''):
    items[name] = {'item': name, 'title': title, 'rows': rows, 'note': note}


rows = {}
for s in R:
    a = A[s]['A1']; cs = a['cyclic_subgroups']; T = A[s]['transitions']
    fam = cs.get('family_control(same count when a shift plays the observed role): min,max over shifts')
    rows[s] = {'before': 'C:%d, j:7, φ:7' % a['forward']['before']['C'], 'after': 'φ:1 (בהינתן h_n); C:%d; j:7 (מסלול החבורה = הכול)' % a['forward']['after_full_group_orbit']['C'],
               'true_n+1_inside': 'φ %s; C,j %d/%d' % (a['time_law_phi_n+1=phi_n+h_n_mod7'], T, T),
               'control': 'תת-חבורות ציקליות ⟨g⟩ (%d איברים): עוברים כל הזזה בפועל %d; כשהזזה משחקת "נצפה": %s' % (cs['elements_tested'], cs['elements_whose_coverage_exceeds_every_shift_with_orbits_smaller_than_K'], fam),
               'status': ('φ %s; C,j: אין צמצום %s (הפעולה טרנזיטיבית); ⟨g⟩: %s' % (PR, PR, RF + ' כמידע (פיצול משפחתי)' if fam else UN + ' (אין הזזה תקפה)')),
               'evidence': 'חוק הצירוף של Aff(Z_K) אומת בכל השלשות: %s; דוגמת ⟨g⟩: %s' % (a['composition_law_verified_exhaustively'], cs['example'])}
put('A1', 'מכפלה חצי-ישירה Aff(Z_K)=Z_K⋊Z_K^* ו-Z_7 של φ', rows)
rows = {}
for s in R:
    a = A[s]['A2']; f = a['forward']; b = a['best_by_max_residual']; c = f['balls']['centroid']; p = f['balls']['previous_state']
    rows[s] = {'before': f['before'], 'after': 'עיגול מדויק: נקודה 1; כדור סביב המרכז (רדיוס מקוון): %s–%s' % (c['online']['candidate_size_min'], c['online']['candidate_size_max']),
               'true_n+1_inside': 'פגיעות מדויקות (מכל 125 הצירופים, הטוב ביותר): %d; כדור מקוון: %d/%d' % (a['any_exact_hit'], c['online']['true_inside'], c['online']['tested']),
               'control': 'רדיוס בדיעבד %s; רדיוס בהזזות %s' % (c['in_sample_radius_R'], c['ctrl_shift_radius_min_max']),
               'status': RF if (b and b['residual_L1_min'] > 0) or a['any_exact_hit'] <= 2 else UN,
               'evidence': 'הצירוף הטוב ביותר %s: שארית L1 בין %s ל-%s; ב-S3 שתי הפגיעות הן הרשומה הכפולה 8151=8152' % (b['alpha,beta,gamma,delta(centroid)'] if b else None, b['residual_L1_min'] if b else None, b['residual_L1_max'] if b else None)}
put('A2', 'עיגול אונימודולרי / Babai (בסיס קנוני ובסיס השורשים המצומצם)', rows)
rows = {}
for s in R:
    a = A[s]['A3']; o = a['online']
    rows[s] = {'before': a['before_states'], 'after': 'מקוון: %s–%s מצבים' % (o['candidate_states_min'], o['candidate_states_max']),
               'true_n+1_inside': '%d/%d' % (o['true_face_in_candidate_faces'], o['tested(Z_n seen before)']),
               'control': 'בהזזות: %s' % a['ctrl_online_inside_min_max'],
               'status': RF if a['D(Z_n -> Z_n+1)'] > 0 else UN,
               'evidence': 'D(Z_n→Z_{n+1}) = %d; זוג סותר: %s' % (a['D(Z_n -> Z_n+1)'], a['counterexample'])}
put('A3', 'סריג הפאות: הפאה המינימלית Z(m_n) → Z(m_{n+1}), והרמה', rows)
rows = {}
for s in R:
    a = A[s]['A4']; fac = a['facets']; bd = a['boundary']
    fr = sum(v['transitions_from_facet'] for v in fac.values()); stv = sum(v['stay_on_facet'] for v in fac.values())
    lv = next((v['first_leaving(id_n,id_n+1,m_n,m_n+1)'] for v in fac.values() if v['first_leaving(id_n,id_n+1,m_n,m_n+1)']), None)
    rows[s] = {'before': bd['size_Delta'], 'after': 'facet: %s; שפה: %s' % (next(iter(fac.values()))['size_facet'], bd['size_boundary']),
               'true_n+1_inside': 'נשאר על אותה facet: %d/%d; שפה→שפה: %d/%d' % (stv, fr, bd['transitions_boundary_to_boundary'], bd['from_boundary']),
               'control': 'שפה→שפה בהזזות: %s' % bd['ctrl_min_max'],
               'status': RF if stv < fr else UN, 'evidence': 'יציאה ראשונה מ-facet: %s; מהשפה: %s' % (lv, bd['first_leaving(id_n,id_n+1)'])}
put('A4', 'צמצום לפאות (facets) ולשפה', rows)
rows = {}
for s in R:
    a = A[s]['A5']; o = a['online_L1_ball']
    rows[s] = {'before': o['before'], 'after': 'B מינימלי = %d צעדים מתוך |S−S| = %s; כדור מקוון: %s–%s' % (a['distinct_steps(minimal B covering all = the observed set)'], a['S-S_size(all possible steps)'], o['candidate_size_min'], o['candidate_size_max']),
               'true_n+1_inside': 'צעד שכבר נראה: %d/%d; כדור: %d/%d' % (a['online_exact_step_reuse']['steps_already_seen'], a['transitions'], o['true_inside'], o['tested']),
               'control': 'רדיוס L1 מקסימלי בפועל %s; בהזזות %s' % (a['in_sample_max_L1_step'], a['ctrl_shift_max_L1_min_max']),
               'status': RF if a['online_exact_step_reuse']['steps_already_seen'] == 0 and a['transitions'] > 1 else UN,
               'evidence': 'צעד חדש ראשון: %s; לפי h: %s' % (a['online_exact_step_reuse']['first_new_step'], a['by_h'])}
put('A5', 'הרמה שלמה / חתך מינקובסקי m_{n+1} ∈ m_n + B', rows)
rows = {}
for s in R:
    a = A[s]['A6']
    rows[s] = {'before': A[s]['Omega'], 'after': A[s]['Omega'], 'true_n+1_inside': 'הכול (אין צמצום)',
               'control': 'קונוס הצעדים מכסה את כל המרחב אחרי %s מעברים' % a['cone_of_steps']['first_prefix_length_whose_cone_is_the_whole_space'],
               'status': PR + ' (סגירת G–C = P, אין צמצום)', 'evidence': a['GC_closure']}
put('A6', 'קונוס ∩ תת-סריג / סגירת Gomory–Chvátal', rows)
# ---------- B ----------
def brow(s, before, after, inside, control, status, ev):
    return {'before': before, 'after': after, 'true_n+1_inside': inside, 'control': control, 'status': status, 'evidence': ev}
put('B7', 'אנדומורפיזם של מונואיד הזמן τ_h', {s: brow(s, B[s]['Omega'], B[s]['B7']['forward']['after'], 'φ: %s' % B[s]['B7']['time_coordinate']['tau_h(phi)=phi+h mod 7'],
    'שלשות שבהן חוק הצירוף נבדק על התוכן: %d' % B[s]['B7']['composition_law_testable_triples_on_content'],
    'זמן %s; תוכן: %s' % (PR, RF if B[s]['B7']['content (h_n, s_n) -> s_n+1']['verdict'] == 'refuted' else UN + ' (מפתח אינקטיבי)'),
    B[s]['B7']['content (h_n, s_n) -> s_n+1'].get('counterexample', B[s]['B7']['content (h_n, s_n) -> s_n+1']['verdict'])) for s in R})
put('B8', 'העתקות מכווצות (L1, L2, L∞)', {s: brow(s, B[s]['Omega'], '—', 'זוגות מפרים (L1, לפי h): %d/%d' % (B[s]['B8']['L1']['by_h']['pairs_with_d_out>d_in'], B[s]['B8']['L1']['by_h']['pairs']),
    'L1 %s; L∞ %s; L2 %s' % (B[s]['B8']['L1']['by_h']['L_data'], B[s]['B8']['Linf']['by_h']['L_data'], B[s]['B8']['L2sq']['by_h']['L_data']),
    RF if B[s]['B8']['L1']['by_h']['pairs_with_d_out>d_in'] else UN, B[s]['B8']['L1']['by_h']['attained(id_n,id_n\',d_in,d_out)']) for s in R})
put('B9', 'אופרטור סגירה (תיבה, קמור)', {s: brow(s, B[s]['B9']['box_closure(online)']['before'], 'תיבה מקוונת: %s–%s' % (B[s]['B9']['box_closure(online)']['after_min'], B[s]['B9']['box_closure(online)']['after_max']),
    'תיבה %d/%d; קמור %d/%d' % (B[s]['B9']['box_closure(online)']['true_inside'], B[s]['B9']['box_closure(online)']['tested'], B[s]['B9']['convex_hull_closure(online)']['true_inside'], B[s]['B9']['convex_hull_closure(online)']['tested']),
    'תיבה בהזזות: %s' % B[s]['B9']['box_closure(online)']['ctrl_inside_min_max'],
    RF + ' (לא תמיד בפנים; כיסוי כמו בבקרה)' if B[s]['B9']['box_closure(online)']['first_outside'] else UN, B[s]['B9']['box_closure(online)']['first_outside']) for s in R})
put('B10', 'מנה קנונית', {s: brow(s, B[s]['Omega'], B[s]['Omega'], '—', '—', PR + ' (המנה היא הזהות: אין צמצום)', B[s]['B10']) for s in R})
put('B11', 'הטלות ומיזוג: חלוקות של C, של j, וספי x', {s: brow(s, 'C:%d' % B[s]['K'], '—', '—', 'C: %s; j: %s; ספי x: %s' % (B[s]['B11']['C']['verdict_counts'], B[s]['B11']['j']['verdict_counts'], B[s]['B11']['x_threshold_counts']['verdict_counts']),
    PR + ' מועמד' if (B[s]['B11']['C']['proven'] or B[s]['B11']['j']['proven']) else (RF if B[s]['B11']['C']['verdict_counts'].get('refuted') else UN),
    {'family_C': B[s]['B11']['C']['family'], 'x_threshold_counterexample': B[s]['B11']['x_threshold_counts']['example_counterexample']}) for s in R})
put('B12', 'העתקות מונוטוניות (Gale, מילוני, דומיננטיות, C)', {s: brow(s, '—', '—', '; '.join('%s: %d/%d' % (m['order'][:12], m['violations'], m['comparable_pairs']) for m in B[s]['B12']), '—',
    RF if any(m['violations'] for m in B[s]['B12']) else UN, [m['counterexample(n,n+1,n\',n\'+1)'] for m in B[s]['B12']]) for s in R})
put('B13', 'אוטומט מינימלי δ (Mealy, קלט (φ_{n+1},h_n,מחלקה_{n+1}), פלט C_{n+1})', {s: brow(s, 'C:%d' % B[s]['K'], 'מצבים: חסם תחתון %d, עליון %d' % (B[s]['B13']['lower_bound_states(max_sigma #outputs)'], B[s]['B13']['upper_bound_states(path machine)']),
    '—', 'חסם תחתון בהזזות: %s' % B[s]['B13']['ctrl_lower_bound_min_max'],
    (PR + ' מינימום מדויק %d מצבים לסדרה של %d פלטים' % (B[s]['B13']['autonomous_exact_minimum_states']['states'], B[s]['B13']['autonomous_exact_minimum_states']['sequence_length'])) if 'autonomous_exact_minimum_states' in B[s]['B13'] else UN + ' (בין החסמים; אין דחיסה מעבר לבקרה)', B[s]['B13'].get('autonomous_exact_minimum_states')) for s in R})
put('B14', 'העתקת פלט λ', {s: brow(s, 'C:%d' % B[s]['K'], 'C:%d' % B[s]['K'], '—', '—', UN + ' / אין צמצום', list(B[s]['B14'])) for s in R})
put('B15', 'הומומורפיזם של אוטומטים', {s: brow(s, '—', '—', '—', '—', RF + ' (אין קונגרואנציה לא-טריוויאלית)' if B[s]['B11']['C']['verdict_counts'].get('refuted') else UN, B[s]['B15']) for s in R})
bd = J('B', 'B16_boundaries.json')
put('B16', 'אפימורפיזם בין משטרים', {k: brow(k, 'N_A %s, K %s' % (v['N_A'], v['K']), '—', 'id %s (הפרש %d), ימים %d, φ %s' % (v['id_last_first'], v['id_diff'], v['days'], v['phi_last_first']),
    'ערכי x משותפים לרשומה האחרונה והראשונה: %d' % v['common_x_values'], PR + ' קיום טריוויאלי; ' + UN + ' כמידע (זוג 1)', v) for k, v in bd['boundaries'].items()}, bd['epimorphism'])
put('B17', 'רטרקציה / תת-קבוצה סופגת', {s: brow(s, list(B[s]['B17'].values())[0]['size_Omega'], list(B[s]['B17'].values())[0]['size_A'], 'כל הרשומות: %s' % list(B[s]['B17'].values())[0]['orbit_enters_at_record_1_and_stays'],
    'בהזזות: %s' % list(B[s]['B17'].values())[0]['ctrl_shifts_also_inside'],
    (PR + ' על הנתונים (צמצום של %d מצבים, חסם סטטי)' % list(B[s]['B17'].values())[0]['excluded']) if list(B[s]['B17'].values())[0]['excluded'] else UN + ' (אין תת-קבוצה ממשית: j מקבל 0..6)', list(B[s]['B17'])[0]) for s in R})
put('B18', 'אנדומורפיזם של סריג (Gale)', {s: brow(s, '—', '—', 'שלשות נבדקות %d, הפרות %d' % (B[s]['B18']['join_preservation_testable_triples'], B[s]['B18']['violations']), '—',
    RF if B[s]['B18']['violations'] else UN, B[s]['B18']['necessary_condition']) for s in R})
put('B19', 'פעולת band / איפוסים', {s: brow(s, '—', 'id ברשומה הראשונה בשנה = YY01', B[s]['B19']['year_reset_on_id(YYNN period)'], B[s]['B19']['content_at_reset'],
    PR + ' על id; תוכן: אין', B[s]['B19']['verdict']) for s in R})
put('B20', 'אופרטור גרעין/פנים k = f*∘f_*', {s: brow(s, B[s]['Omega'], '0 (פנים)', '%s; פנים: 0' % B[s]['B20']['f = j; f*f_* (closure) candidate = states whose j occurred before']['true_inside'], '—',
    RF + ' (הפנים ריק, האמיתי אף פעם לא בפנים)', B[s]['B20']) for s in R})
put('B21', 'קוונטל: t⊗x, פילוג על ∨, שארית, איבר בולע', {s: brow(s, 'φ:7', 'φ:1', B[s]['B21']['tensor t (x) phi = phi + t mod 7 on subsets of Z_7'], '—', 'זמן ' + PR + '; תוכן ' + RF + ' (דרך B12)', B[s]['B21']) for s in R})
od = os.path.join(OUT, 'items'); os.makedirs(od, exist_ok=True)
for k, v in items.items():
    p = os.path.join(od, k + '.json'); dump(v, p); print('OUT: ' + p)
