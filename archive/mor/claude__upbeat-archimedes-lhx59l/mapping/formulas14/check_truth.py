#!/usr/bin/env python3
"""External validator. Checks TRUTH.json, INVENTORY_14.tsv, ACCOUNTING.tsv, TRUTH.md and the separate report against
SCHEMA.json, re-reading the evidence itself (raw/verification.tsv lines, the 29 blobs at commit 27199f9).
It does not import any build script. Exit code 0 = accepted, 1 = rejected.

  python3 check_truth.py             validate the product
  python3 check_truth.py --selftest  also inject 7 known defects into copies and require each to be rejected
"""
import copy, csv, gzip, json, os, re, subprocess, sys

csv.field_size_limit(10 ** 9)
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('MOR_REPO', '/home/user/Mor')
BUNDLE_29 = os.path.join(HERE, 'inputs', 'duplicates_27199f9')   # used when the git commit is not available


def load():
    return dict(S=json.load(open(os.path.join(HERE, 'SCHEMA.json'))), T=json.load(open(os.path.join(HERE, 'TRUTH.json'))),
                P=json.load(open(os.path.join(HERE, 'POPULATIONS.json'))),
                INV=list(csv.DictReader(open(os.path.join(HERE, 'INVENTORY_14.tsv'), newline=''), delimiter='\t')),
                ACC=list(csv.DictReader(open(os.path.join(HERE, 'ACCOUNTING.tsv'), newline=''), delimiter='\t')),
                MD=open(os.path.join(HERE, 'TRUTH.md')).read(), REP=open(os.path.join(HERE, 'REPORT_Z1966_S9_S7_S2.md')).read())


VLINES = open(os.path.join(HERE, 'raw', 'verification.tsv'), newline='').read().split('\n')
_BLOBS = {}


def file29(rel):
    if rel not in _BLOBS:
        try:
            b = subprocess.run(['git', '-C', REPO, 'show', f'27199f9:mapping/duplicates/{rel}'], check=True,
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
        except Exception:
            b = open(os.path.join(BUNDLE_29, rel), 'rb').read()
        if rel.endswith('.gz'):
            b = gzip.decompress(b)
        _BLOBS[rel] = b.decode('utf-8', errors='replace').split('\n')
    return _BLOBS[rel]


def validate(D):
    S, T, P, INV, ACC, MD, REP = D['S'], D['T'], D['P'], D['INV'], D['ACC'], D['MD'], D['REP']
    err = []
    # items: one row per required id
    ids = [int(r['n']) for r in INV]
    for n in S['required_item_ids']:
        if ids.count(n) != 1:
            err.append(f'item {n}: {ids.count(n)} inventory rows (need exactly 1)')
    for r in INV:
        if r['status'] not in ('נכלל', 'לא נכלל', 'לא נכלל במסמך הראשי') or not r['why'].strip():
            err.append(f"item {r['n']}: status/why missing")
        if S['item_keys'].get(r['n'], '')[:12] != r['key']:
            err.append(f"item {r['n']}: key differs from SCHEMA")
    # populations
    for p, n in S['population_n'].items():
        if P['populations'][p]['n'] != n:
            err.append(f'population {p}: n differs from POPULATIONS.json')
    keys = {}
    for e in T['entries']:
        eid = e.get('entry_id', '?')
        for f in S['entry_required_fields']:
            if f not in e or e[f] in (None, ''):
                if not (f == 'computed_value' and e.get('basis') == 'formal'):
                    err.append(f'{eid}: missing field {f}')
        if e.get('label') not in S['label_enum']:
            err.append(f"{eid}: label {e.get('label')!r} not in the closed dictionary")
        if e.get('population') not in S['population_enum']:
            err.append(f"{eid}: population {e.get('population')!r} not in population_enum")
        elif e.get('population_n') != S['population_n'][e['population']]:
            err.append(f'{eid}: population_n differs')
        if e.get('bucket') not in S['bucket_enum']:
            err.append(f"{eid}: bucket {e.get('bucket')!r}")
        if e.get('bucket') == 'MAIN' and e['population'] not in S['main_document_populations']:
            err.append(f"{eid}: MAIN entry in population {e['population']}")
        if e.get('bucket') == 'SEPARATE' and e['population'] not in S['separate_report_populations']:
            err.append(f"{eid}: SEPARATE entry in population {e['population']}")
        for n in e.get('items', []):
            if n not in S['required_item_ids']:
                err.append(f'{eid}: unknown item {n}')
        if e.get('basis') not in S['basis_enum']:
            err.append(f"{eid}: basis {e.get('basis')!r}")
        if e.get('basis') == 'computed':
            cs = e.get('computational_source') or {}
            if not all(cs.get(k) for k in ('script', 'output_file', 'locator')):
                err.append(f'{eid}: computed entry without computational_source {{script, output_file, locator}}')
            else:
                m = re.match(r'line (\d+)$', cs['locator'])
                line = VLINES[int(m.group(1)) - 1].split('\t') if m and int(m.group(1)) <= len(VLINES) else []
                if not os.path.exists(os.path.join(HERE, cs['script'])):
                    err.append(f"{eid}: script {cs['script']} missing")
                if len(line) < 8 or (line[0], line[1], line[2], line[6], line[7]) != (e['check'], e['variant'], e['population'], e['computed_value'], e['verdict']):
                    err.append(f'{eid}: locator line does not hold this check/variant/population/value/verdict')
            if e.get('claim_type') == 'corpus claim' and e.get('reproduced') != 'yes' and e.get('bucket') != 'CHECKED_NOT_REPRODUCED':
                err.append(f'{eid}: not reproduced but not in CHECKED_NOT_REPRODUCED')
        if e.get('basis') == 'formal':
            fs = e.get('formal_source') or {}
            if not all(fs.get(k) for k in ('file_in_29', 'line', 'tag_verbatim')):
                err.append(f'{eid}: formal entry without formal_source')
            elif fs['tag_verbatim'] not in S['formal_tags_accepted'] or fs['tag_verbatim'] not in e.get('claim_quote_verbatim', ''):
                err.append(f'{eid}: formal tag not accepted or not in the quote')
        if e.get('claim_type') == 'corpus claim':
            rel, ln = e['quote_where_in_29'].rsplit(':', 1)
            try:
                if e['claim_quote_verbatim'] not in file29(rel)[int(ln) - 1]:
                    err.append(f'{eid}: quote is not byte-identical to {rel}:{ln} at 27199f9')
            except Exception as x:
                err.append(f'{eid}: cannot open {rel}:{ln} ({x})')
        k = e.get('merge_key')
        if k in keys and (keys[k]['computed_value'], keys[k]['verdict']) != (e.get('computed_value'), e.get('verdict')):
            err.append(f'{eid}: same merge_key as {keys[k]["entry_id"]} with a different value (contradiction)')
        elif k in keys:
            err.append(f'{eid}: duplicate merge_key')
        keys.setdefault(k, e)
    if T.get('real_contradictions'):
        err.append(f"real contradictions listed: {T['real_contradictions']}")
    # accounting
    if not (T['accounting']['n_in'] == T['accounting']['n_out'] == len(ACC)):
        err.append(f"accounting: n_in {T['accounting']['n_in']} n_out {T['accounting']['n_out']} rows {len(ACC)}")
    if len({(r['layer'], r['id']) for r in ACC}) != len(ACC):
        err.append('accounting: an id appears in more than one bucket')
    for r in ACC:
        if not r['bucket']:
            err.append(f"accounting: {r['id']} without bucket")
    # separation of documents
    for e in T['entries']:
        if e['population'] in S['separate_report_populations'] and e['entry_id'] in MD:
            err.append(f"{e['entry_id']} ({e['population']}) appears in TRUTH.md")
        if e['population'] in S['main_document_populations'] and e['population'] != 'POP-ALL' and e['entry_id'] in REP:
            err.append(f"{e['entry_id']} ({e['population']}) appears in the separate report")
    return err


def main():
    D = load()
    err = validate(D)
    print('ENTRIES', len(D['T']['entries']), '; ITEMS', len(D['INV']), '; ACCOUNTING rows', len(D['ACC']))
    print('RESULT:', 'ACCEPTED' if not err else f'REJECTED ({len(err)} errors)')
    for x in err[:50]:
        print('  -', x)
    ok = not err
    if '--selftest' in sys.argv:
        tests = []

        def t(name, mutate):
            d = copy.deepcopy(D)
            mutate(d)
            e2 = validate(d)
            tests.append((name, bool(e2), e2[:1]))
        comp = next(i for i, e in enumerate(D['T']['entries']) if e['basis'] == 'computed')
        form = next((i for i, e in enumerate(D['T']['entries']) if e['basis'] == 'formal'), None)
        sep = next(i for i, e in enumerate(D['T']['entries']) if e['bucket'] == 'SEPARATE')
        t('new label is rejected', lambda d: d['T']['entries'][0].__setitem__('label', 'תווית חדשה'))
        t('missing item row is rejected', lambda d: d.__setitem__('INV', [r for r in d['INV'] if r['n'] != '7']))
        t('computed law without computational_source is rejected', lambda d: d['T']['entries'][comp].__setitem__('computational_source', None))
        if form is not None:
            t('formal law whose tag is not in the quote is rejected', lambda d: d['T']['entries'][form].__setitem__('claim_quote_verbatim', 'x'))
        t('S9/S7/S2/Z1966 entry moved into MAIN is rejected', lambda d: d['T']['entries'][sep].__setitem__('bucket', 'MAIN'))
        t('same merge_key with a different value is rejected',
          lambda d: d['T']['entries'].append(dict(d['T']['entries'][comp], computed_value='999/999', entry_id='TR-fake')))
        t('silently dropped accounting row is rejected', lambda d: d.__setitem__('ACC', d['ACC'][:-1]))
        t('changed computed value is rejected', lambda d: d['T']['entries'][comp].__setitem__('computed_value', '1/1'))
        print('SELFTEST:')
        for name, rejected, first in tests:
            print(f"  {'PASS' if rejected else 'FAIL'}  {name}" + (f'  [{first[0]}]' if first else ''))
        ok = ok and all(r for _, r, _ in tests)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
