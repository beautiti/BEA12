#!/usr/bin/env python3
"""formula_truth_14 / check.py — independent validator. Reads ../SCHEMA.json and ../out, ../TRUTH_14.md.
Rejects: a label outside the closed dictionary, a missing formula id or inventory id, a law without a source,
a separate population leaking into the main document, a merge_key with two values, a row not reproduced from raw.
Usage: python3 -I scripts/check.py [--selftest]      exit code 0 = PASS, 1 = FAIL."""
import copy, csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'out')
csv.field_size_limit(10 ** 9)


def rt(name):
    return list(csv.DictReader(open(os.path.join(OUT, name), encoding='utf-8'), delimiter='\t'))


def load():
    return dict(schema=json.load(open(os.path.join(ROOT, 'SCHEMA.json'), encoding='utf-8')),
                truth=rt('05_TRUTH_ROWS.tsv'), partial=rt('05b_PARTIAL_ROWS.tsv'), sep=rt('separate/SEPARATE_ROWS_Z1966_GRP.tsv'),
                formal=rt('06_FORMAL_ROWS.tsv'), found=rt('03_FOUND_STAGE1.tsv'), ledger=rt('08_LEDGER_IN_OUT.tsv'),
                rec=rt('04_TESTS_RECOMPUTED.tsv'), md=open(os.path.join(ROOT, 'TRUTH_14.md'), encoding='utf-8').read(),
                bypop={fn: rt('by_population/' + fn) for fn in os.listdir(os.path.join(OUT, 'by_population'))})


def check(d):
    S, E = d['schema'], []
    labels = set(S['label_enum'])
    # 1 closed label dictionary
    for nm in ('truth', 'partial', 'sep', 'formal'):
        for r in d[nm]:
            if r['label'] not in labels:
                E.append(f'{nm}: label not in closed dictionary: {r["id"]} {r["label"]!r}')
    for r in d['found']:
        for k in ('label_corpus', 'label_resolved'):
            for lab in r[k].split(' | '):
                if lab.strip() not in labels:
                    E.append(f'found: {k} not in closed dictionary: {r["id"]} {r[k]!r}')
    # 2 every formula id and every inventory id in the ledger exactly once
    ids = [r['id'] for r in d['ledger']]
    for i in S['required_formula_ids'] + S['required_inventory_ids']:
        c = ids.count(i) if i.startswith('F') and len(i) == 3 else None
        if c is None:
            continue
        if c != 1:
            E.append(f'ledger: formula id {i} appears {c} times')
    seen = {}
    for r in d['ledger']:
        seen[r['id']] = seen.get(r['id'], 0) + 1
        if r['included'] not in S['included_enum'] or not r['reason'].strip():
            E.append(f'ledger: bad included/reason for {r["id"]}')
    for i in S['required_inventory_ids']:
        if seen.get(i, 0) != 1:
            E.append(f'ledger: inventory id {i} appears {seen.get(i, 0)} times')
    for i in S['required_formula_ids']:
        if f'### {i}' not in d['md'] and f'| {i} |' not in d['md']:
            E.append(f'TRUTH_14.md: formula {i} missing')
    # 3 truth rows: required fields, main population, full, reproduced, computational source resolvable
    recix = {(r['test'], r['population']): r for r in d['rec']}
    for r in d['truth']:
        for k in S['truth_row_required_fields']:
            if str(r.get(k, '')).strip() == '':
                E.append(f'truth: empty field {k} in {r["formula_id"]}/{r["id"]}/{r.get("population")}')
        if r['population'] not in S['population_main']:
            E.append(f'truth: population not main: {r["population"]}')
        if int(r['population_n']) != S['population_n'].get(r['population']):
            E.append(f'truth: population_n mismatch {r["population"]} {r["population_n"]}')
        if r['full'] != 'כן' or r['equal_to_truth_v2'] != 'כן' or r['hold'] != r['n']:
            E.append(f'truth: row not fully verified {r["formula_id"]}/{r["id"]}/{r["population"]}')
        if r['law_basis'] not in S['law_basis_enum']:
            E.append(f'truth: law_basis not in enum {r["law_basis"]!r}')
        if r['law_basis'] == S['law_basis_computed']:
            try:
                cs = json.loads(r['computational_source'])
            except Exception:
                cs = {}
            if not all(cs.get(k) for k in ('script', 'output_file', 'locator')):
                E.append(f'truth: computed law without computational_source {r["id"]}/{r["population"]}')
            else:
                if not os.path.exists(os.path.join(ROOT, cs['script'])) or not os.path.exists(os.path.join(ROOT, cs['output_file'])):
                    E.append(f'truth: computational_source file missing {cs}')
                m = re.match(r'test=(\S+), population=(\S+)$', cs['locator'])
                rr = recix.get((m.group(1), m.group(2))) if m else None
                if not rr or (rr['hold_recomputed'], rr['n_recomputed']) != (r['hold'], r['n']):
                    E.append(f'truth: locator does not resolve to the same numbers {cs["locator"]}')
        for t in json.loads(r['diff_tags']):
            if t not in S['diff_tag_enum']:
                E.append(f'truth: diff tag not in enum {t}')
    # 4 formal rows: source required; included only when quote found bit-for-bit
    led = {r['id']: r for r in d['ledger']}
    for r in d['formal']:
        if r['law_basis'] in S['law_basis_formal']:
            fs = json.loads(r['formal_source'])
            if not all(str(fs.get(k, '')).strip() for k in ('repo', 'ref', 'path', 'line', 'tag', 'quote')):
                E.append(f'formal: incomplete formal_source {r["id"]}')
            elif fs['tag'] != r['law_basis'] or fs['tag'] not in fs['quote']:
                E.append(f'formal: tag mismatch {r["id"]}')
        if led.get(r['id'], {}).get('included') == 'נכלל' and r['quote_found_locally'] != 'כן' and \
                not any(t['id'] == r['id'] for t in d['truth']):
            E.append(f'formal: {r["id"]} included without a bit-for-bit re-read source')
    for i, r in led.items():
        if r['included'] == 'נכלל' and r['section'] != 'FORMULA':
            if not any(t['id'] == i for t in d['truth']) and not any(f['id'] == i and f['quote_found_locally'] == 'כן' for f in d['formal']):
                E.append(f'ledger: {i} marked נכלל without a truth row or a re-read formal source')
    # 5 separate populations never in the main document
    for nm in ('truth', 'partial'):
        for r in d[nm]:
            if r['population'] in S['population_separate']:
                E.append(f'{nm}: separate population leaked: {r["population"]}')
    for fn, rows in d['bypop'].items():
        for r in rows:
            if r['population'] in S['population_separate']:
                E.append(f'by_population/{fn}: separate population leaked')
    for p in S['population_separate']:
        if f'`{p}`' in d['md'].split('## 8.')[0]:
            E.append(f'TRUTH_14.md: separate population {p} appears in the main body')
    for r in d['sep']:
        if r['population'] not in S['population_separate']:
            E.append(f'separate file holds a main population {r["population"]}')
    # 6 merge: same key ⇒ same value
    mk = {}
    for r in d['truth'] + d['partial'] + d['sep']:
        mk.setdefault(r['merge_key'], set()).add((r['hold'], r['n']))
    for k, v in mk.items():
        if len(v) > 1:
            E.append(f'merge_key {k} has {len(v)} different values (real contradiction)')
    # 7 every recomputed test equal to truth_v2
    for r in d['rec']:
        if r['equal'] != 'כן':
            E.append(f'recomputed differs from truth_v2: {r["test"]}/{r["population"]}')
    return E


def selftest(d0):
    cases = []

    def mut(name, fn):
        d = copy.deepcopy(d0)
        fn(d)
        cases.append((name, len(check(d)) > 0))

    mut('new label', lambda d: d['truth'][0].__setitem__('label', 'תווית חדשה'))
    mut('missing formula in ledger', lambda d: d.__setitem__('ledger', [r for r in d['ledger'] if r['id'] != 'F02']))
    mut('missing inventory id', lambda d: d.__setitem__('ledger', d['ledger'][1:]))
    mut('computed law without source', lambda d: d['truth'][0].__setitem__('computational_source', '{}'))
    mut('locator to other numbers', lambda d: d['truth'][0].__setitem__('hold', '1'))
    mut('formal source missing tag', lambda d: d['formal'][0].__setitem__('law_basis', '[נקבע]') or d['formal'][0].__setitem__('formal_source', json.dumps({'repo': 'x', 'ref': 'y', 'path': 'z', 'line': 1, 'tag': '[הגדרה]', 'quote': 'q'})))
    mut('separate population leak', lambda d: d['truth'].append(dict(d['truth'][0], population='POP-Z1966', population_n='1966')))
    mut('contradiction', lambda d: d['partial'].append(dict(d['truth'][0], hold='0')))
    mut('formal included without re-read', lambda d: [r.__setitem__('included', 'נכלל') for r in d['ledger'] if r['id'] == d['formal'][0]['id']])
    return cases


if __name__ == '__main__':
    d = load()
    E = check(d)
    print('CHECK', 'PASS' if not E else 'FAIL', '| errors:', len(E))
    for e in E[:50]:
        print('  ', e)
    print('rows: truth', len(d['truth']), 'partial', len(d['partial']), 'separate', len(d['sep']), 'formal', len(d['formal']),
          'ledger', len(d['ledger']), 'recomputed tests', len(d['rec']))
    ok = not E
    if '--selftest' in sys.argv:
        for name, rejected in selftest(d):
            print('SELFTEST', name, '->', 'rejected' if rejected else 'NOT REJECTED')
            ok = ok and rejected
    sys.exit(0 if ok else 1)
