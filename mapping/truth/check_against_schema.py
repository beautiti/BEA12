#!/usr/bin/env python3
"""Independent checker: validates the outputs in mapping/truth/ against SCHEMA.json.

It reads only SCHEMA.json, LABELS.json, INVENTORY.tsv, REGISTRY.tsv and (when it
exists) TRUTH.json. It does not import the builder. Any new label, missing required
id, unknown id, or law without a computational source is rejected.

Usage:
  python3 check_against_schema.py [--dir mapping/truth] [--selftest]
Exit code 0 = every present artifact passes; 1 = at least one rejection.
"""
import argparse, copy, csv, json, os, sys

csv.field_size_limit(1 << 30)
ap = argparse.ArgumentParser()
ap.add_argument('--dir', default=os.path.dirname(os.path.abspath(__file__)))
ap.add_argument('--selftest', action='store_true')
a = ap.parse_args()
D = a.dir


def load_tsv(p):
    with open(p, newline='') as fh:
        rd = csv.DictReader(fh, delimiter='\t')
        return rd.fieldnames, list(rd)


def check_labels(schema, labels):
    errs = []
    defined = [l['label'] for l in labels['labels']]
    if defined + [labels['fallback']['label']] != schema['label_enum']:
        errs.append(f"LABELS.json labels {defined} + fallback != schema label_enum {schema['label_enum']}")
    for l in labels['labels']:
        dv = l.get('definition_verbatim')
        if dv != 'לא נמצא' and not (dv and l.get('source')):
            errs.append(f"label {l['label']}: definition is neither 'לא נמצא' nor verbatim-with-source")
    return errs


def check_inventory(schema, cols, rows):
    errs = []
    if cols != schema['inventory_required_columns']:
        errs.append(f"columns {cols} != {schema['inventory_required_columns']}")
    req = schema['required_item_ids']
    got = [r['id'] for r in rows]
    seen = set()
    for i in got:
        if i in seen:
            errs.append(f"duplicate id {i}")
        seen.add(i)
    missing = sorted(set(req) - seen)
    extra = sorted(seen - set(req))
    for m in missing:
        errs.append(f"missing required id {m}")
    for x in extra:
        errs.append(f"id not in schema (new item) {x}")
    for k, r in enumerate(rows, 1):
        if str(k) != r['n']:
            errs.append(f"row {k}: n={r['n']} (numbering broken)")
        if r['label'] not in schema['label_enum']:
            errs.append(f"{r['id']}: label '{r['label']}' not in closed dictionary")
        for g in r['group'].split(';'):
            if g not in schema['group_enum']:
                errs.append(f"{r['id']}: group '{g}' not in group_enum")
        if r['included'] not in schema['included_enum']:
            errs.append(f"{r['id']}: included '{r['included']}' invalid")
        if r['registry_status'] not in schema['registry_status_enum']:
            errs.append(f"{r['id']}: registry_status '{r['registry_status']}' invalid")
        if r['found_in_29'] not in ('כן', 'לא'):
            errs.append(f"{r['id']}: found_in_29 '{r['found_in_29']}' invalid")
        if r['found_in_29'] == 'לא' and r['included'] == 'נכלל':
            errs.append(f"{r['id']}: included although not found")
        if r['found_in_29'] == 'לא' and 'לא נמצא' not in r['reason']:
            errs.append(f"{r['id']}: not found but reason does not say 'לא נמצא'")
        if not r['reason'].strip():
            errs.append(f"{r['id']}: empty reason")
    laws_inv = sorted(r['id'] for r in rows if r['label'] == 'חוק')
    if laws_inv != sorted(schema['required_law_ids']):
        errs.append(f"law ids in inventory ({len(laws_inv)}) != schema required_law_ids ({len(schema['required_law_ids'])})")
    return errs, len(req), len(seen & set(req))


def check_registry(schema, inv_rows, reg_rows):
    errs = []
    reg = {r['reg_id']: r for r in reg_rows}
    for r in inv_rows:
        g = reg.get(r['id'])
        if not g:
            errs.append(f"registry lacks {r['id']}")
            continue
        for f in ('label', 'group', 'included', 'registry_status'):
            if g[f] != r[f]:
                errs.append(f"registry {r['id']} {f}: '{g[f]}' != inventory '{r[f]}'")
        if g['label'] not in schema['label_enum']:
            errs.append(f"registry {r['id']}: label '{g['label']}' not in closed dictionary")
    return errs


def check_truth(schema, truth, base):
    errs = []
    req = set(schema['required_item_ids'])
    ents = truth.get('entries', [])
    seen = {}
    for e in ents:
        for f in schema['truth_entry_required_fields']:
            if f not in e or e[f] in (None, ''):
                errs.append(f"{e.get('id')}: missing field {f}")
        i = e.get('id')
        seen[i] = seen.get(i, 0) + 1
        if i not in req:
            errs.append(f"{i}: id not in schema")
        if e.get('label') not in schema['label_enum']:
            errs.append(f"{i}: label '{e.get('label')}' not in closed dictionary")
        basis = e.get('law_basis')
        if e.get('label') == 'חוק' and e.get('included') == 'נכלל' and basis not in schema['law_basis_enum']:
            errs.append(f"{i}: included law without law_basis in {schema['law_basis_enum']}")
        needs_comp = basis == '[מחושב]' or (str(i).startswith('NUM-') and e.get('included') == 'נכלל')
        if needs_comp:
            cs = e.get('computational_source') or {}
            if not all(cs.get(k) for k in ('script', 'output_file', 'locator')):
                errs.append(f"{i}: computed law/number without computational_source")
            elif not os.path.exists(os.path.join(base, cs['output_file'])):
                errs.append(f"{i}: computational_source output_file missing: {cs['output_file']}")
        if basis in ('[נקבע]', '[הגדרה]'):
            fs = e.get('formal_source') or {}
            if not all(fs.get(k) for k in ('repo', 'ref', 'path', 'line', 'tag', 'quote')):
                errs.append(f"{i}: formal law without complete formal_source")
            elif fs['tag'] != basis or basis not in fs['quote']:
                errs.append(f"{i}: formal_source tag/quote does not carry {basis}")
        for t in e.get('difference_tags', []):
            if t not in schema['sm_tags_for_differences']:
                errs.append(f"{i}: difference tag '{t}' not one of the five SM tags")
    for i in req:
        if seen.get(i, 0) != 1:
            errs.append(f"{i}: appears {seen.get(i, 0)} times in TRUTH (must be exactly 1)")
    n_in, n_out = len(req), sum(1 for i in seen if i in req)
    return errs, n_in, n_out


def run(schema, labels, inv_cols, inv_rows, reg_rows, truth, base):
    out = {}
    out['LABELS.json'] = check_labels(schema, labels)
    e, nin, nout = check_inventory(schema, inv_cols, inv_rows)
    out['INVENTORY.tsv'] = e
    out['_inventory_counts'] = (nin, nout)
    out['REGISTRY.tsv'] = check_registry(schema, inv_rows, reg_rows) if reg_rows is not None else ['REGISTRY.tsv missing']
    if truth is None:
        out['TRUTH.json'] = None
    else:
        e, tin, tout = check_truth(schema, truth, base)
        out['TRUTH.json'] = e
        out['_truth_counts'] = (tin, tout)
    return out


schema = json.load(open(os.path.join(D, 'SCHEMA.json')))
labels = json.load(open(os.path.join(D, 'LABELS.json')))
inv_cols, inv_rows = load_tsv(os.path.join(D, 'INVENTORY.tsv'))
reg_rows = load_tsv(os.path.join(D, 'REGISTRY.tsv'))[1] if os.path.exists(os.path.join(D, 'REGISTRY.tsv')) else None
tp = os.path.join(D, 'TRUTH.json')
truth = json.load(open(tp)) if os.path.exists(tp) else None

res = run(schema, labels, inv_cols, inv_rows, reg_rows, truth, D)
lines = []
fail = False
for k in ('LABELS.json', 'INVENTORY.tsv', 'REGISTRY.tsv', 'TRUTH.json'):
    v = res[k]
    if v is None:
        lines.append(f"{k}: PENDING — not built (phase 2 waits for the owner's approval of the inventory)")
    elif v:
        fail = True
        lines.append(f"{k}: REJECTED ({len(v)} errors)")
        lines += ['  - ' + x for x in v[:200]]
    else:
        lines.append(f"{k}: PASS")
nin, nout = res['_inventory_counts']
lines.append(f"INVENTORY: {nin} required ids in schema, {nout} present → {'N in = N out' if nin == nout else 'GAP: output invalid'}")
if '_truth_counts' in res:
    tin, tout = res['_truth_counts']
    lines.append(f"TRUTH: {tin} in, {tout} out → {'N in = N out' if tin == tout else 'GAP: output invalid'}")

if a.selftest:
    lines.append('--- selftest: each mutation must be rejected ---')
    muts = []
    r1 = copy.deepcopy(inv_rows); r1[0]['label'] = 'משפט'; muts.append(('new label "משפט"', r1))
    r2 = copy.deepcopy(inv_rows)[1:]
    for k, r in enumerate(r2, 1): r['n'] = str(k)
    muts.append(('one required id dropped', r2))
    r3 = copy.deepcopy(inv_rows); r3.append(dict(r3[-1], id='XXX-00000000', n=str(len(r3) + 1))); muts.append(('unknown id added', r3))
    for name, rows in muts:
        e, _, _ = check_inventory(schema, inv_cols, rows)
        lines.append(f"{name}: {'REJECTED (ok)' if e else 'ACCEPTED (selftest FAILED)'}")
        fail |= not e
    law = schema['required_law_ids'][0] if schema['required_law_ids'] else None
    if law:
        t = {'entries': [dict(id=i, item='x', group='G5', label='חוק' if i == law else 'לא מסווג', included='נכלל',
                              reason='x', registry_status='שוחזר') for i in schema['required_item_ids']]}
        e, _, _ = check_truth(schema, t, D)
        hit = any(law in x and 'law_basis' in x for x in e)
        lines.append(f"included law without law_basis: {'REJECTED (ok)' if hit else 'ACCEPTED (selftest FAILED)'}")
        fail |= not hit
        for ent in t['entries']:
            if ent['id'] == law:
                ent['law_basis'] = '[מחושב]'
        e, _, _ = check_truth(schema, t, D)
        hit = any(law in x and 'computational_source' in x for x in e)
        lines.append(f"[מחושב] law without computational_source: {'REJECTED (ok)' if hit else 'ACCEPTED (selftest FAILED)'}")
        fail |= not hit
        for ent in t['entries']:
            if ent['id'] == law:
                ent['law_basis'] = '[נקבע]'
        e, _, _ = check_truth(schema, t, D)
        hit = any(law in x and 'formal_source' in x for x in e)
        lines.append(f"[נקבע] law without formal_source: {'REJECTED (ok)' if hit else 'ACCEPTED (selftest FAILED)'}")
        fail |= not hit

txt = '\n'.join(lines)
print(txt)
os.makedirs(os.path.join(D, 'raw'), exist_ok=True)
open(os.path.join(D, 'raw', 'check_output.txt'), 'w').write(txt + '\n')
sys.exit(1 if fail else 0)
