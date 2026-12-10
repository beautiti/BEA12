"""Step 8: external checker. Validates out/truth.json against spec/schema.json, independent of any narrative.
Rejects automatically: a label outside the closed dictionary, a missing / extra formula or token id, a missing law id,
a law without a source (computed without {script, output_file, locator}, formal without {tag, source_location}),
a classified item without an explicit population, a merge of non-identical keys, a number whose claim line is missing.
Formal laws ([נקבע]/[הגדרה]) are NOT rejected for having no script.
Usage: python3 08_check.py <short1>            -> out/08_check_report.json, exit 1 on any failure
       python3 08_check.py <short1> --selftest -> corrupts copies in memory and shows each is rejected (out/08_selftest.json)"""
import copy, json, os, sys
from common import ROOT, OUT, SPEC, read_tsv, dump


def check(truth, schema):
    errs = []
    E = errs.append
    closed = set(schema['closed_label_dictionary'])
    unc = schema['unclassified_value']
    pops = set(schema['allowed_populations'])
    # inputs
    man = read_tsv(os.path.join(ROOT, truth['inputs_manifest']))
    if len(man) != 30 or any(r['status'] != 'OK' for r in man):
        E('inputs: manifest is not 30/30 OK')
    rf = schema['record_required_fields']
    # formulas
    ids = [f['id'] for f in truth['formulas']]
    if sorted(ids) != sorted(schema['required_formula_ids']):
        E(f'formulas: ids {sorted(set(ids) ^ set(schema["required_formula_ids"]))} missing or extra')
    for f in truth['formulas']:
        for k in rf['formula']:
            if k not in f:
                E(f'formula {f.get("id")}: missing field {k}')
        if f.get('sha256') != schema['required_formula_ids'].get(f.get('id')):
            E(f'formula {f.get("id")}: sha256 differs from schema')
        if f.get('label') not in closed:
            E(f'formula {f.get("id")}: label {f.get("label")!r} not in closed dictionary')
        if f.get('label') != unc and f.get('population') not in pops:
            E(f'formula {f.get("id")}: classified without explicit population')
        if not f.get('exact_found') and not f.get('requested_not_found'):
            E(f'formula {f.get("id")}: not found but no explicit "requested / not found" text')
        for m in f.get('merged_with', []):
            if schema['required_formula_ids'].get(m) != f.get('sha256'):
                E(f'formula {f["id"]}: merged with {m} although keys are not bit-identical')
    # tokens
    tids = [t['token_id'] for t in truth['tokens']]
    req = schema['required_token_ids']
    if len(tids) != len(set(tids)):
        E('tokens: duplicate token ids')
    for x in sorted(set(req) - set(tids)):
        E(f'token {x}: required token missing')
    for x in sorted(set(tids) - set(req)):
        E(f'token {x}: token not in schema (new token)')
    for t in truth['tokens']:
        for k in rf['token']:
            if k not in t:
                E(f'token {t.get("token_id")}: missing field {k}')
        if t.get('token_id') in req and t.get('token') != req[t['token_id']]:
            E(f'token {t["token_id"]}: token text changed ({t.get("token")!r} vs {req[t["token_id"]]!r})')
        if t.get('label') not in closed:
            E(f'token {t.get("token_id")}: label {t.get("label")!r} not in closed dictionary')
        if t.get('label') != unc and t.get('population') not in pops:
            E(f'token {t.get("token_id")}: classified without explicit population')
        if not t.get('included') and not t.get('reason'):
            E(f'token {t.get("token_id")}: not included without a reason')
    # laws
    lids = {l['law_id'] for l in truth['laws']}
    for x in schema['required_law_ids']:
        if x not in lids:
            E(f'law {x}: required law missing')
    for l in truth['laws']:
        for k in rf['law']:
            if k not in l:
                E(f'law {l.get("law_id")}: missing field {k}')
        if l.get('law_id') not in closed:
            E(f'law {l.get("law_id")}: id not in closed dictionary')
        if not l.get('included'):
            if not l.get('reason'):
                E(f'law {l.get("law_id")}: not included without a reason')
            continue
        if l.get('population') not in pops:
            E(f'law {l["law_id"]}: included without explicit population ({l.get("population")!r})')
        kind = schema['law_status'].get(l.get('status'))
        if kind is None or kind != l.get('source_kind'):
            E(f'law {l["law_id"]}: status {l.get("status")!r} does not match source_kind {l.get("source_kind")!r}')
            continue
        src = l.get('computational_source' if kind == 'computed' else 'formal_source') or {}
        for k in schema['law_source_required_fields'][kind]:
            if not src.get(k):
                E(f'law {l["law_id"]} ({l["population"]}): {kind} law without {k}')
        if kind == 'computed' and src:
            if not os.path.exists(os.path.join(ROOT, src.get('script', ''))) or not os.path.exists(os.path.join(ROOT, src.get('output_file', ''))):
                E(f'law {l["law_id"]}: script or output file does not exist')
            else:
                out = json.load(open(os.path.join(ROOT, src['output_file']), encoding='utf-8'))
                want = src['locator'].split('=', 1)[1].split(',')
                got = {n['num_id']: n for n in out['numbers']}
                for w in want:
                    if w not in got or got[w]['match'] is not True or got[w]['meaning_id'] != l['law_id']:
                        E(f'law {l["law_id"]}: locator {w} not found / not matching in {src["output_file"]}')
        if kind == 'formal' and src.get('tag') not in ('[נקבע]', '[הגדרה]', '[נקבע]/[הגדרה]'):
            E(f'law {l["law_id"]}: formal tag {src.get("tag")!r} not allowed')
    for x in schema['user_declared_formal_laws']:
        ls = [l for l in truth['laws'] if l['law_id'] == x]
        if not any(l.get('source_kind') == 'formal' for l in ls):
            E(f'law {x}: user-declared formal law has no formal record')
    # numbers
    nids = [n['num_id'] for n in truth['numbers']]
    if sorted(nids) != sorted(schema['required_number_ids']):
        E('numbers: ids missing or extra')
    for n in truth['numbers']:
        for k in rf['number']:
            if k not in n:
                E(f'number {n.get("num_id")}: missing field {k}')
        if n.get('population') not in pops:
            E(f'number {n.get("num_id")}: population {n.get("population")!r} not explicit/allowed')
        if n.get('meaning_id') not in closed:
            E(f'number {n.get("num_id")}: meaning_id {n.get("meaning_id")!r} not in closed dictionary')
        if n.get('match') is True:
            if str(n['computed_value']) != str(n['claimed_value']):
                E(f'number {n["num_id"]}: match=True but values differ')
            loc = n.get('claim_location', '')
            path, _, ln = loc.rpartition(':')
            p = os.path.join(ROOT, 'inputs', path)
            if not loc or not os.path.exists(p):
                E(f'number {n["num_id"]}: claim location missing')
            else:
                import gzip
                lines = open(p, encoding='utf-8', errors='replace').read().split('\n')
                if not ln.isdigit() or int(ln) > len(lines) or n['meaning_id'] not in lines[int(ln) - 1]:
                    E(f'number {n["num_id"]}: claim line does not carry {n["meaning_id"]}')
    # inventory in = out
    io_ids = [r['item_id'] for r in truth['inventory_io']]
    inv = read_tsv(os.path.join(OUT, '01_inventory.tsv'))
    for r in inv:
        if r['item_id'] not in io_ids:
            E(f'inventory: item {r["item_id"]} has no output row')
    for r in truth['inventory_io']:
        for k in rf['inventory_io']:
            if k not in r:
                E(f'inventory row {r.get("item_id")}: missing field {k}')
        if not r.get('reason'):
            E(f'inventory row {r.get("item_id")}: no reason')
    return errs


schema = json.load(open(os.path.join(SPEC, 'schema.json'), encoding='utf-8'))
truth = json.load(open(os.path.join(OUT, 'truth.json'), encoding='utf-8'))
if '--selftest' in sys.argv:
    cases = {}
    t = copy.deepcopy(truth); t['tokens'][0]['label'] = 'NEW.label'; cases['new label'] = t
    t = copy.deepcopy(truth); t['tokens'] = t['tokens'][1:]; cases['missing token'] = t
    t = copy.deepcopy(truth); t['tokens'].append(dict(t['tokens'][0], token_id='F99.T01')); cases['new token'] = t
    t = copy.deepcopy(truth)
    for l in t['laws']:
        if l['included'] and l['source_kind'] == 'computed':
            l.pop('computational_source'); break
    cases['computed law without source'] = t
    t = copy.deepcopy(truth)
    for l in t['laws']:
        if l['included'] and l['source_kind'] == 'formal':
            l['formal_source']['tag'] = ''; break
    cases['formal law without tag'] = t
    t = copy.deepcopy(truth); t['tokens'][0]['label'] = 'x.chain'; cases['label without population'] = t
    t = copy.deepcopy(truth); t['numbers'][0]['population'] = ''; cases['number without population'] = t
    t = copy.deepcopy(truth); t['formulas'][0]['merged_with'] = ['F12']; cases['merge of non-identical keys (F01+F12)'] = t
    res = {k: check(v, schema) for k, v in cases.items()}
    dump(os.path.join(OUT, '08_selftest.json'), {k: {'rejected': bool(v), 'errors': v[:5]} for k, v in res.items()})
    for k, v in res.items():
        print(('REJECTED' if v else 'NOT REJECTED'), '|', k, '|', v[:1])
    sys.exit(0 if all(res.values()) else 1)
errs = check(truth, schema)
dump(os.path.join(OUT, '08_check_report.json'), {'result': 'PASS' if not errs else 'FAIL', 'n_errors': len(errs), 'errors': errs})
print('PASS' if not errs else 'FAIL', len(errs))
for e in errs[:30]:
    print(' ', e)
sys.exit(1 if errs else 0)
