#!/usr/bin/env python3
"""External checker: validates INVENTORY.tsv and TRUTH.json against SCHEMA.json, independent of any report text.
Rejects: a new label, a missing or unknown inventory id, N_in != N_out, an included claim without an explicit population,
a population whose n disagrees with the population dictionary, a law without basis, a [מחושב] law without
computational_source (script, output_file, locator; output_file must exist), a [נקבע]/[הגדרה] law without formal_source
whose quote contains the tag, a duplicate merge_key, and any row of the separate populations inside the main entries.
--selftest injects each fault once and requires a rejection."""
import copy, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = json.load(open(os.path.join(HERE, 'SCHEMA.json'), encoding='utf-8'))
LABELS = json.load(open(os.path.join(HERE, 'LABELS.json'), encoding='utf-8'))
TRUTH = json.load(open(os.path.join(HERE, 'TRUTH.json'), encoding='utf-8'))
INV = list(csv.DictReader(open(os.path.join(HERE, 'INVENTORY.tsv'), encoding='utf-8'), delimiter='\t'))
LAB = set(SCHEMA['label_enum'])
SEPARATE_POPS = {p for p, d in TRUTH['populations'].items() if d['kind'] == 'separate'}


def check(inv, truth):
    err = []
    labs_in_dict = {l['label'] for l in LABELS['labels']} | {LABELS['fallback']['label']}
    if labs_in_dict != LAB:
        err.append(f'LABELS.json and SCHEMA label_enum differ: {labs_in_dict ^ LAB}')
    ids = [r['id'] for r in inv]
    req = SCHEMA['required_item_ids']
    if sorted(ids) != sorted(req):
        err.append(f'inventory ids != schema required ids: missing {sorted(set(req) - set(ids))[:5]}, unknown {sorted(set(ids) - set(req))[:5]}')
    for r in inv:
        if r['label'] not in LAB:
            err.append(f"new label {r['label']!r} on {r['id']}")
        for c in SCHEMA['inventory_required_columns']:
            if c not in r:
                err.append(f"missing column {c}"); break
    led = [x['id'] for x in truth['ledger']]
    if truth['n_in'] != len(inv) or truth['n_out'] != len(led) or sorted(led) != sorted(ids):
        err.append(f"N_in {truth['n_in']}/{len(inv)} != N_out {truth['n_out']}/{len(led)} or ledger ids != inventory ids")
    pops = dict(truth['populations']); pops.update({k: {'n': '—'} for k in truth['extra_populations']})
    seen = set()
    for x in truth['entries'] + truth['not_included'] + truth.get('separate_report_entries', []):
        if x['merge_key'] in seen:
            err.append(f"duplicate merge_key {x['merge_key']} ({x['id']})")
        seen.add(x['merge_key'])
    for x in truth['entries']:
        tag = x['id']
        if x['id'].split('/')[0] not in ids:
            err.append(f'{tag}: entry id not in inventory')
        if x.get('label') not in LAB:
            err.append(f"{tag}: new label {x.get('label')!r}")
        p = x.get('population')
        if p not in pops or p == 'לא נמצא':
            err.append(f'{tag}: included without explicit population ({p})'); continue
        if p in SEPARATE_POPS:
            err.append(f'{tag}: row of separate population {p} inside the main truth entries')
        if str(x.get('population_n')) != str(pops[p]['n']):
            err.append(f"{tag}: population_n {x.get('population_n')} != dictionary {pops[p]['n']}")
        if x.get('label') == 'חוק' and x['included'] == 'נכלל':
            b = x.get('law_basis')
            if b not in SCHEMA['law_basis_enum']:
                err.append(f'{tag}: law without basis'); continue
            if b == '[מחושב]':
                cs = x.get('computational_source') or {}
                if not all(cs.get(k) for k in ('script', 'output_file', 'locator')):
                    err.append(f'{tag}: [מחושב] law without computational_source')
                elif not os.path.exists(os.path.join(HERE, cs['output_file'])) and not os.path.exists(cs['output_file']):
                    err.append(f"{tag}: output_file {cs['output_file']} does not exist")
            else:
                fs = x.get('formal_source') or {}
                if not all(fs.get(k) for k in ('repo', 'ref', 'path', 'line', 'tag', 'quote')) or fs['tag'] != b or b not in fs['quote']:
                    err.append(f'{tag}: {b} law without valid formal_source')
    return err


def main():
    e = check(INV, TRUTH)
    print('INVENTORY + TRUTH:', 'PASS' if not e else 'FAIL'); [print('  ', x) for x in e[:30]]
    print(f"N_in {TRUTH['n_in']}, N_out {TRUTH['n_out']}; entries {len(TRUTH['entries'])}; not_included pairs {len(TRUTH['not_included'])}; separate {len(TRUTH.get('separate_report_entries', []))}")
    if '--selftest' in sys.argv:
        law = next(i for i, x in enumerate(TRUTH['entries']) if x.get('law_basis') == '[מחושב]')
        fl = next(i for i, x in enumerate(TRUTH['entries']) if x.get('law_basis') == '[נקבע]')
        faults = []
        t = copy.deepcopy(INV); t[0] = dict(t[0], label='חוקיות'); faults.append(('new label', t, TRUTH))
        faults.append(('missing id', INV[1:], TRUTH))
        t = copy.deepcopy(INV); t.append(dict(INV[0], id='MEA-deadbeef')); faults.append(('unknown id', t, TRUTH))
        T = copy.deepcopy(TRUTH); T['entries'][law].pop('computational_source'); faults.append(('[מחושב] without source', INV, T))
        T = copy.deepcopy(TRUTH); T['entries'][fl].pop('formal_source'); faults.append(('[נקבע] without formal source', INV, T))
        T = copy.deepcopy(TRUTH); T['entries'][law]['law_basis'] = ''; faults.append(('law without basis', INV, T))
        T = copy.deepcopy(TRUTH); T['entries'][law]['population'] = 'לא נמצא'; faults.append(('no population', INV, T))
        T = copy.deepcopy(TRUTH); T['entries'][law]['population_n'] = 4557; faults.append(('wrong population n', INV, T))
        T = copy.deepcopy(TRUTH); x = copy.deepcopy(T['entries'][law]); x['population'] = 'POP-Z1966'; x['population_n'] = 1966; x['merge_key'] = 'x'
        T['entries'].append(x); faults.append(('separate population in main', INV, T))
        T = copy.deepcopy(TRUTH); T['entries'].append(copy.deepcopy(T['entries'][law])); faults.append(('duplicate merge_key', INV, T))
        ok = True
        for name, i_, t_ in faults:
            rej = bool(check(i_, t_)); ok &= rej
            print(f"  selftest {name}: {'rejected' if rej else 'NOT REJECTED'}")
        print('SELFTEST:', 'PASS' if ok else 'FAIL')
        e = e or ([] if ok else ['selftest'])
    sys.exit(1 if e else 0)


if __name__ == '__main__':
    main()
