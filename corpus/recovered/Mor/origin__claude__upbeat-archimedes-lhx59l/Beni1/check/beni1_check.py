#!/usr/bin/env python3
"""Beni1 external checker. It does NOT import any Beni1 build script; it reads only files.

Checks (any failure -> REJECTED, exit code 1):
 C1  every label in TRUTH.json, out/statements.tsv and by_population/*.tsv is in SCHEMA.closed_labels (no new label)
 C2  INVENTORY_14.tsv has exactly one row for each of items 1..14, each with a status and a reason;
     its key equals SCHEMA.item_keys; items with identical keys are exactly the items with identical text
 C3  (tabs inside a whole-line statement are stored as spaces; the checker compares the line with tabs -> spaces)
     every truth record has the required fields; kind-specific sources:
       computed / verified_statement -> computational_source {script, output_file, locator}; the script and output
         file exist; the locator row exists in the output file and its value equals the record value
       formal_law -> formal_source {file_in_29, line, tag_verbatim}; no computational_source; the tag appears verbatim
         in that line of that file among the 29 inputs
       verified_statement -> found_in_29 {file, line}: the statement text appears in that line
 C4  population separation: each record's population belongs to the document it is assigned to (SCHEMA.documents);
     TRUTH.md mentions no record id of another document; population_n equals SCHEMA.populations[p].n
 C5  merge only on identical keys: one value per record_id (no contradiction)
 C6  accounting: ACCOUNTING.tsv has one row per hit of out/hits.tsv, same hit ids, none missing, none twice
 C7  the 29 input files: count 29, git blob ids recomputed from bytes equal out/files29.tsv
 C8  independent recomputation from inputs/records.tsv (own code): n per regime, T01, T10, X02 for POP-ALL, POP-S11, POP-Z1966
--selftest injects 9 faults one by one into copies in memory and requires each to be rejected.
"""
import os, sys, json, csv, gzip, hashlib, copy, datetime as dt
from math import comb
csv.field_size_limit(10**9)
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(B, *p)

def load():
    S = json.load(open(J('SCHEMA.json')))
    T = json.load(open(J('TRUTH.json')))
    INV = list(csv.DictReader(open(J('INVENTORY_14.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))
    ACC = [l.rstrip('\n').split('\t') for l in open(J('ACCOUNTING.tsv'))][1:]
    HITS = [l.split('\t', 1)[0] for l in open(J('out', 'hits.tsv'))][1:]
    ST = list(csv.DictReader(open(J('out', 'statements.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))
    VER = {r['locator']: r for r in csv.DictReader(open(J('out', 'verification.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE)}
    TMD = open(J('TRUTH.md')).read()
    return dict(S=S, T=T, INV=INV, ACC=ACC, HITS=HITS, ST=ST, VER=VER, TMD=TMD)

_cache = {}
def line_of(rel, n):
    if rel not in _cache:
        p = J('inputs', 'duplicates_27199f9', rel)
        op = gzip.open if rel.endswith('.gz') else open
        with op(p, 'rt', encoding='utf-8', errors='backslashreplace', newline='') as fh:
            _cache[rel] = fh.read().split('\n')
    L = _cache[rel]
    return L[n - 1] if 0 < n <= len(L) else None

def check(D):
    S, T = D['S'], D['T']; err = []
    closed = set(S['closed_labels'])
    # C1
    for r in T['records']:
        if r['label'] not in closed: err.append(f'C1 new label in record {r["record_id"]}: {r["label"]}')
    for s in D['ST']:
        if s['label'] not in closed: err.append(f'C1 new label in statement {s["statement_key"][:12]}: {s["label"]}')
    for fn in os.listdir(J('by_population')):
        if fn.endswith('_codes_tokens.tsv'): continue
        for row in csv.DictReader(open(J('by_population', fn)), delimiter='\t', quoting=csv.QUOTE_NONE):
            if row['label'] not in closed: err.append(f'C1 new label in by_population/{fn}: {row["label"]}')
    # C2
    ids = [int(r['item']) for r in D['INV']]
    if sorted(ids) != S['required_items']: err.append(f'C2 inventory items {sorted(ids)} != 1..14')
    for r in D['INV']:
        if not r['status'] or not r['why']: err.append(f'C2 item {r["item"]} without status/reason')
        if r['key'] != S['item_keys'].get(r['item']): err.append(f'C2 item {r["item"]} key differs from schema')
        txt = r['text_verbatim']
        same_text = sorted(int(o['item']) for o in D['INV'] if o['text_verbatim'] == txt)
        if r['identical_ids'].split('|') != [str(i) for i in same_text]: err.append(f'C2 item {r["item"]} identical ids wrong')
        if hashlib.sha256(txt.encode()).hexdigest() != r['key']: err.append(f'C2 item {r["item"]} key != sha256(text)')
    # C3
    for r in T['records']:
        for f in S['record_required']:
            if f not in r: err.append(f'C3 record {r.get("record_id")} missing field {f}')
        k = r.get('kind')
        if k in ('computed', 'verified_statement'):
            cs = r.get('computational_source')
            if not cs or not all(cs.get(x) for x in ('script', 'output_file', 'locator')):
                err.append(f'C3 {k} {r["record_id"]} without computational_source'); continue
            if r.get('basis') != '[מחושב]': err.append(f'C3 {k} {r["record_id"]} basis {r.get("basis")}')
            if not os.path.exists(J(cs['script'])) or not os.path.exists(J(cs['output_file'])):
                err.append(f'C3 {r["record_id"]} script/output missing'); continue
            v = D['VER'].get(cs['locator'])
            if v is None: err.append(f'C3 {r["record_id"]} locator {cs["locator"]} not in output'); continue
            if str(v['value']) != str(r['value']): err.append(f'C3 {r["record_id"]} value {r["value"]} != output {v["value"]}')
            if v['population'] != r['population']: err.append(f'C3 {r["record_id"]} bound to another population')
            if k == 'verified_statement':
                fi = r.get('found_in_29') or {}
                ln = line_of(fi.get('file', ''), int(fi.get('line', 0))) if fi.get('file') else None
                if ln is None or r['statement'] not in ln.replace('\t', ' '): err.append(f'C3 {r["record_id"]} statement not found at {fi}')
        elif k == 'formal_law':
            fs = r.get('formal_source')
            if r.get('computational_source'): err.append(f'C3 formal {r["record_id"]} carries a script')
            if not fs or not all(fs.get(x) for x in ('file_in_29', 'line', 'tag_verbatim')):
                err.append(f'C3 formal {r["record_id"]} without formal_source'); continue
            if r.get('basis') not in ('[נקבע]', '[הגדרה]') or r.get('label') != 'חוק': err.append(f'C3 formal {r["record_id"]} basis/label')
            ln = line_of(fs['file_in_29'], int(fs['line']))
            if ln is None or fs['tag_verbatim'] not in ln: err.append(f'C3 formal {r["record_id"]} tag not in {fs["file_in_29"]}:{fs["line"]}')
        elif k == 'not_computable':
            pass
        else:
            err.append(f'C3 record {r.get("record_id")} unknown kind {k}')
    # C4
    docmap = {p: d for d, ps in S['documents'].items() for p in ps}
    for r in T['records']:
        if docmap.get(r['population']) != r['doc']: err.append(f'C4 record {r["record_id"]} ({r["population"]}) in {r["doc"]}')
        if S['populations'].get(r['population'], {}).get('n') != r['population_n']: err.append(f'C4 record {r["record_id"]} n mismatch')
        if r['doc'] != 'TRUTH.md' and r['record_id'] in D['TMD']: err.append(f'C4 record {r["record_id"]} of {r["population"]} appears in TRUTH.md')
    # C5
    seen = {}
    for r in T['records']:
        v = json.dumps([r['value'], r['statement']], ensure_ascii=False)
        if r['record_id'] in seen and seen[r['record_id']] != v: err.append(f'C5 contradiction on {r["record_id"]}')
        seen[r['record_id']] = v
    # C6
    acc_ids = [a[0] for a in D['ACC']]
    if len(acc_ids) != len(D['HITS']) or sorted(acc_ids) != sorted(D['HITS']) or len(set(acc_ids)) != len(acc_ids):
        err.append(f'C6 accounting: in {len(D["HITS"])} out {len(acc_ids)} distinct {len(set(acc_ids))}')
    # C7
    rows = list(csv.DictReader(open(J('out', 'files29.tsv')), delimiter='\t'))
    if len(rows) != 29: err.append(f'C7 files29 has {len(rows)} rows')
    for r in rows:
        data = open(J('inputs', 'duplicates_27199f9', r['path']), 'rb').read()
        if hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest() != r['git_blob_sha1']: err.append(f'C7 blob mismatch {r["path"]}')
    # C8 independent recomputation
    R = list(csv.DictReader(open(J('inputs', 'records.tsv')), delimiter='\t'))
    def colex(x): return sum(comb(v - 1, i + 1) for i, v in enumerate(sorted(x)))
    for r in R:
        r['x'] = [int(r['x%d' % i]) for i in range(1, 7)]; r['C'] = int(r['C']); r['K'] = int(r['K'])
        r['t'] = dt.date.fromisoformat(r['date']).toordinal()
        r['z'] = colex(r['x']) * r['K'] + r['C'] - 1
    pops = {'POP-ALL': lambda r: True, 'POP-S11': lambda r: r['segment'] == 'S11', 'POP-Z1966': lambda r: r['z'] % 7 == r['C'] - 1}
    for p, f in pops.items():
        idx = [i for i, r in enumerate(R) if f(r)]; s = set(idx)
        pr = [(R[i], R[i + 1]) for i in idx if i + 1 in s]
        mine = {'T00_N': str(len(idx)),
                'T01_PHI_REC': f"{sum(1 for a, b in pr if b['t'] % 7 == (a['t'] + b['t'] - a['t']) % 7)}/{len(pr)}",
                'T10_Z_MOD7': f"{sum(1 for i in idx if R[i]['z'] % 7 == R[i]['C'] - 1)}/{len(idx)}",
                'X02_M4_C_LE_X4': f"{sum(1 for i in idx if R[i]['C'] <= R[i]['x'][3])}/{len(idx)}"}
        for t, v in mine.items():
            got = D['VER'].get(f'{t}@{p}', {}).get('value')
            if got != v: err.append(f'C8 recomputed {t}@{p} = {v}, output says {got}')
        if S['populations'][p]['n'] != len(idx): err.append(f'C8 n({p}) recomputed {len(idx)} != schema')
    for k in range(1, 12):
        n = sum(1 for r in R if r['segment'] == 'S%d' % k)
        if S['populations']['POP-S%d' % k]['n'] != n: err.append(f'C8 n(S{k})')
    return err

def selftest(D):
    faults = []
    def f1(d): d['T']['records'][0]['label'] = 'חוק־חדש'
    def f2(d): d['INV'].pop(4)
    def f3(d):
        r = next(r for r in d['T']['records'] if r['kind'] == 'computed'); r['computational_source'] = None
    def f4(d):   # a formal law (real line of D1.time_law in the 29 files) whose tag is not in that line
        d['T']['records'].append(formal(d, tag='[נקבע]'))
    def f5(d):
        r = next(r for r in d['T']['records'] if r['population'] == 'POP-S9'); r['doc'] = 'TRUTH.md'
    def f6(d):
        r = copy.deepcopy(next(r for r in d['T']['records'] if r['kind'] == 'not_computable')); r['value'] = 'x'; d['T']['records'].append(r)
    def f7(d): d['ACC'].pop(10)
    def f8(d):
        r = next(r for r in d['T']['records'] if r['kind'] == 'computed' and r['population'] == 'POP-S11'); r['value'] = '0/1'
    def f9(d):
        r = formal(d, tag='[הגדרה]'); r['computational_source'] = dict(script='scripts/02_verify.py', output_file='out/verification.tsv', locator='T00_N@POP-ALL')
        d['T']['records'].append(r)
    for name, f in [('new label', f1), ('missing item 5', f2), ('computed law without source', f3),
                    ('formal law with a tag that is not in its line', f4), ('S9 record moved into TRUTH.md', f5),
                    ('same id, another value', f6), ('accounting row deleted', f7), ('computed value changed', f8),
                    ('formal law carrying a script', f9)]:
        d = copy.deepcopy(D); f(d); e = check(d)
        faults.append((name, bool(e), e[:1]))
    # positive control: a correct formal law (no script) must be ACCEPTED
    d = copy.deepcopy(D); d['T']['records'].append(formal(d, tag='[הגדרה]')); e = check(d)
    return faults, (len(e) == 0, e[:2])

def formal(D, tag):
    """A formal_law record built from a REAL line of curated_quotes.tsv: meaning D1.time_law, tag [הגדרה]."""
    rel = 'raw/curated_quotes.tsv'
    p = J('inputs', 'duplicates_27199f9', rel)
    for n, l in enumerate(open(p, encoding='utf-8'), 1):
        c = l.split('\t')
        if len(c) > 4 and c[2] == 'D1.time_law' and '[הגדרה]' in c[4]:
            return dict(record_id='B1-selftest' + str(n), merge_key=hashlib.sha256(c[4].encode()).hexdigest(), population='POP-ALL',
                        population_n=D['S']['populations']['POP-ALL']['n'], doc='TRUTH.md', kind='formal_law', label='חוק', basis=tag,
                        items='', statement=c[4], value='', note='selftest', computational_source=None,
                        formal_source=dict(file_in_29=rel, line=n, tag_verbatim=tag), found_in_29=dict(file=rel, line=n))
    raise SystemExit('selftest: D1.time_law line with [הגדרה] not found')

if __name__ == '__main__':
    D = load()
    e = check(D)
    out = ['ACCEPTED' if not e else 'REJECTED'] + e[:50]
    if '--selftest' in sys.argv:
        faults, pos = selftest(D)
        for name, rej, ex in faults: out.append(f'selftest fault "{name}": {"rejected" if rej else "NOT REJECTED"} {ex}')
        out.append(f'selftest positive control (formal law [הגדרה] of D1.time_law, real line, no script): {"accepted" if pos[0] else "NOT ACCEPTED"} {pos[1]}')
        if not all(r for _, r, _ in faults) or not pos[0]: out[0] = 'REJECTED (selftest failed)'; e = e or ['selftest']
    print('\n'.join(out))
    open(J('out', 'check_output.txt'), 'w').write('\n'.join(out) + '\n')
    sys.exit(1 if e else 0)
