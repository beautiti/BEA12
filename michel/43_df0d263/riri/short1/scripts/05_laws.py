"""Step 5: laws. For each law id of the inventory (curated meanings whose text starts with 'חוק'/'אקסיומה'):
collect its quote lines (same union of quote tables as step 3), the status tags on those lines, and the
populations. Then decide, in this order:
  [מחושב]  : a number of step 4 tied to this law matched its claim -> computational_source {script, output_file, locator}
  [נקבע]/[הגדרה] : the tag appears on a quote line of this law -> formal_source {tag, location, line}
  user-declared formal (spec/user_declared_formal.json) without a tag on a line -> formal_source tag from the declaration
  otherwise -> not included, with the reason.
One row per (law_id, population): different populations are never merged.
Writes out/05_laws.tsv and out/05_laws.json."""
import json, os, re
from common import DUP, OUT, SPEC, load_formulas, read_tsv, write_tsv, dump, populations

rows, spec = load_formulas()
markers = spec['population_markers']
inv = json.load(open(os.path.join(OUT, '01_inventory.json'), encoding='utf-8'))
nums = json.load(open(os.path.join(OUT, '04_numbers.json'), encoding='utf-8'))['numbers']
decl = json.load(open(os.path.join(SPEC, 'user_declared_formal.json'), encoding='utf-8'))['laws']
cm = {r['meaning_id']: r for r in read_tsv(os.path.join(DUP, 'raw', 'curated_meanings.tsv'))}
CODE = re.compile(r'(?<![A-Za-z0-9_-])([ADGLMPZ]\d)(?![0-9])')
TAG = re.compile(r'\[(נקבע|הגדרה|מחושב[^\]]*|חושב[^\]]*|הוכח[^\]]*|נמסר|פתוח)\]')

quotes, seen = {}, set()
for fn, loccol in (('tokens_meanings.tsv', 'location(repo:branch|commit:path[:: zip member])'),
                   ('labels_meanings.tsv', 'location(repo:branch|commit:path[:: zip member])'),
                   ('raw/curated_quotes.tsv', 'location')):
    for i, r in enumerate(read_tsv(os.path.join(DUP, fn)), 2):
        k = (r['meaning_id'], r[loccol], r['line'])
        if k in seen:
            continue
        seen.add(k)
        quotes.setdefault(r['meaning_id'], []).append({'quote': r['quote'], 'source_location': r[loccol] + ':' + r['line'],
                                                       'table': f'mapping/duplicates/{fn}:{i}'})
out, table = [], []
for lid in inv['law_ids']:
    qs = quotes.get(lid, [])
    tags, pops = [], {}
    for q in qs:
        for t in TAG.findall(q['quote']):
            tags.append((t, q))
        others = {c for c in CODE.findall(q['quote']) if c != cm[lid]['string']}
        if others:
            q['mixed_line_other_codes'] = sorted(others)
            continue
        for p in populations(q['quote'], markers):
            pops.setdefault(p, q)
    comp = [n for n in nums if n['meaning_id'] == lid and n['match'] is True and n['kind'] == 'computed']
    checks = [n for n in nums if n['meaning_id'] == lid and n['kind'] == 'data_check_of_formal_law']
    formal = [(t, q) for t, q in tags if t in ('נקבע', 'הגדרה')]
    base = {'law_id': lid, 'meaning': cm[lid]['meaning'], 'string': cm[lid]['string'], 'n_quote_lines_in_tables': len(qs),
            'tags_on_quote_lines': sorted({t for t, _ in tags}), 'data_checks': [n['num_id'] for n in checks]}
    recs = []
    if comp:
        for p in sorted({n['population'] for n in comp}):
            ns = [n for n in comp if n['population'] == p]
            recs.append(dict(base, population=p, status='[מחושב]', source_kind='computed',
                             computational_source={'script': 'scripts/04_compute.py', 'output_file': 'out/04_numbers.json',
                                                   'locator': 'num_id=' + ','.join(n['num_id'] for n in ns)},
                             statement=ns[0]['definition'], evidence=ns[0]['claim_location']))
    if formal or lid in decl:
        if formal:
            t, q = formal[0]
            fs = {'tag': '[' + t + ']', 'source_location': q['source_location'], 'table': q['table'], 'quote': q['quote'][:300]}
        else:
            fs = {'tag': '[נקבע]/[הגדרה]', 'source_location': 'spec/user_declared_formal.json',
                  'table': 'אין תג [נקבע]/[הגדרה] באף שורת ציטוט של החוק בטבלאות; הסיווג הפורמלי נלקח מהצהרת המתודולוגיה', 'quote': ''}
        plist = sorted(pops) or ['לא מפורשת']
        for p in plist:
            recs.append(dict(base, population=p, status=fs['tag'], source_kind='formal', formal_source=fs,
                             statement=(pops[p]['quote'][:300] if p in pops else (qs[0]['quote'][:300] if qs else '')),
                             evidence=(pops[p]['source_location'] if p in pops else '')))
    if not recs:
        recs.append(dict(base, population='', status='לא נכלל', source_kind='none', statement=qs[0]['quote'][:300] if qs else '',
                         evidence='', reason='אין מספר מחושב שתואם, ואין תג [נקבע]/[הגדרה] באף שורת ציטוט שלו, והוא לא הוצהר פורמלי'))
    for r in recs:
        if r['source_kind'] != 'none' and r['population'] == 'לא מפורשת':
            r['included'] = False
            r['reason'] = 'לא מסווג: יש מקור פורמלי, אבל באף שורת ציטוט שלו אין סמן אוכלוסייה מפורש (spec/formulas_spec.json population_markers)'
        else:
            r['included'] = r['source_kind'] != 'none'
            r.setdefault('reason', '')
        out.append(r)
        src = r.get('computational_source') or r.get('formal_source') or {}
        table.append([r['law_id'], r['population'], r['status'], r['included'], r['source_kind'],
                      json.dumps(src, ensure_ascii=False)[:500], ','.join(r['data_checks']), r['reason'], r['statement'][:200]])
write_tsv(os.path.join(OUT, '05_laws.tsv'), ['law_id', 'population', 'status', 'included', 'source_kind', 'source', 'data_checks', 'reason', 'statement'], table)
dump(os.path.join(OUT, '05_laws.json'), {'laws': out})
for t in table:
    print(t[0], '|', t[1], '|', t[2], '|', t[3], '|', t[7][:60])
