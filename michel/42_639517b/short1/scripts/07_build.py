"""Step 7: assemble out/truth.json ONLY from the outputs of steps 0-5. No value is typed here by hand.
Rules applied in code: closed dictionary (anything else -> 'לא מסווג'), explicit population or 'לא מסווג',
merge only for bit-identical keys, adjacent material only under 'not_requested'."""
import collections, json, os
from common import OUT, SPEC, read_tsv, dump

inv = json.load(open(os.path.join(OUT, '01_inventory.json'), encoding='utf-8'))
search = json.load(open(os.path.join(OUT, '02_search_summary.json'), encoding='utf-8'))
tok = read_tsv(os.path.join(OUT, '03_token_status.tsv'))
nums = json.load(open(os.path.join(OUT, '04_numbers.json'), encoding='utf-8'))
laws = json.load(open(os.path.join(OUT, '05_laws.json'), encoding='utf-8'))['laws']
schema = json.load(open(os.path.join(SPEC, 'schema.json'), encoding='utf-8'))
closed = set(schema['closed_label_dictionary'])
UNC = schema['unclassified_value']

formulas = []
for fid, f in inv['formulas'].items():
    s = search['formulas'][fid]
    comps = s['component_line_counts']
    nf = '' if s['exact_found'] else (
        'ביקשת: ' + f['latex'] + ' . לא נמצא: אף שורה מתוך ' + f"{search['lines_scanned']:,}" +
        ' השורות ב-30 הקבצים אינה מכילה את הצורה הזאת. ספירת שורות לכל רכיב: ' +
        '; '.join(f'{c} = {n}' for c, n in comps.items()))
    formulas.append({'id': fid, 'latex': f['latex'], 'sha256': f['sha256'], 'components': f['components'],
                     'exact_found': s['exact_found'], 'label': UNC if not s['exact_found'] else UNC,
                     'population': None, 'merged_with': [x for x in f['bit_identical_group'] if x != fid],
                     'requested_not_found': nf})

tokens = []
for t in tok:
    tokens.append({'token_id': t['token_id'], 'formula': t['token_id'].split('.')[0], 'token': t['token'],
                   'normalized': t['normalized'], 'head_symbol': t['head_symbol'], 'token_in_scan': t['token_in_scan'] == 'yes',
                   'head_is_curated': t['head_is_curated'] == 'yes', 'label': UNC, 'population': None,
                   'included': False, 'reason': t['status_inside_formula']})

for l in laws:
    if l['law_id'] not in closed:
        l['included'] = False
        l['reason'] = 'לא מסווג: המזהה אינו במילון הסגור'

numbers = nums['numbers']
for n in numbers:
    n['included'] = (n['match'] is True) or n['kind'] == 'data_check_of_formal_law'
    n['reason'] = ('מספר שחושב מחדש ותואם לטענה בשורה המצוטטת' if n['match'] is True else
                   'בדיקת נתונים של חוק פורמלי; אין מספר נטען במקור' if n['kind'] == 'data_check_of_formal_law' else
                   'לא תואם לטענה: מוצג רק כאי-התאמה, לא כעובדה מאומתת')

adj = read_tsv(os.path.join(OUT, '02_adjacent_hits.tsv'))
nr = collections.OrderedDict()
for fid in inv['formulas']:
    byp = collections.OrderedDict()
    for r in adj:
        if r['formula'] != fid:
            continue
        d = byp.setdefault(r['pattern'], {'n_lines': 0, 'examples': [], '_seen': set()})
        d['n_lines'] += 1
        key = r['raw_line'][:160]
        if key not in d['_seen'] and len(d['examples']) < 5:
            d['_seen'].add(key)
            d['examples'].append({'file': r['file'], 'line': int(r['line']), 'populations': r['populations'] or 'אין סמן', 'text': r['raw_line'][:300]})
    for d in byp.values():
        d.pop('_seen')
    nr[fid] = byp

io = []
for r in read_tsv(os.path.join(OUT, '01_inventory.tsv')):
    iid, kind = r['item_id'], r['kind']
    if kind == 'formula':
        f = next(x for x in formulas if x['id'] == iid)
        inc, why = f['exact_found'], ('נמצאה צורה מדויקת' if f['exact_found'] else 'לא נכלל כנוסחה מאומתת: ' + f['requested_not_found'])
    elif kind == 'token':
        t = next(x for x in tokens if x['token_id'] == iid)
        inc, why = t['included'], t['reason']
    elif kind == 'merge_group':
        inc, why = True, 'איחוד מותר: בתים זהים (sha256 זהה); בדוח מוצגת שורה אחת לכל קבוצה עם כל המזהים'
    elif kind == 'law':
        ls = [l for l in laws if l['law_id'] == iid]
        inc = any(l['included'] for l in ls)
        why = ' ; '.join(f"{l['population'] or '-'}: {l['status']}" + (f" ({l['reason']})" if l['reason'] else '') for l in ls)
    else:  # user_declared_formal
        lid = iid.split(':', 1)[1]
        ls = [l for l in laws if l['law_id'] == lid]
        inc = any(l['included'] for l in ls)
        why = 'מקור פורמלי: ' + ' ; '.join(f"{l['population']}: {(l.get('formal_source') or {}).get('tag', l['status'])}" + (f" ({l['reason']})" if l['reason'] else '') for l in ls)
    io.append({'inv_no': int(r['inv_no']), 'item_id': iid, 'kind': kind, 'included': bool(inc), 'reason': why})
n0 = len(io)
for i, n in enumerate(numbers, 1):
    io.append({'inv_no': n0 + i, 'item_id': n['num_id'], 'kind': 'number', 'included': n['included'], 'reason': n['reason']})

truth = {'inputs_manifest': 'out/00_inputs_manifest.tsv', 'lines_scanned': search['lines_scanned'],
         'populations': nums['populations'], 'formulas': formulas, 'tokens': tokens, 'laws': laws, 'numbers': numbers,
         'not_requested': {'adjacent_forms': nr, 'token_regime_table': 'out/03_token_regime.tsv'}, 'inventory_io': io}
dump(os.path.join(OUT, 'truth.json'), truth)
print('formulas', len(formulas), 'tokens', len(tokens), 'laws', len(laws), 'numbers', len(numbers), 'io rows', len(io))
