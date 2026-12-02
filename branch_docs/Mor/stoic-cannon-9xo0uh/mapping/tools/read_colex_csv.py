#!/usr/bin/env python3
"""Full read of a stage2_colex_formal.csv: every row and every column parsed.
Recomputes the derived columns from (N_A, K, x, Abc) – this is the recomputation allowed by SPEC 6.4.
Compares to the raw xlsx records. Writes mapping/reads/<path>.json"""
import csv, json, os, sys, collections, datetime
from math import comb
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
src = sys.argv[1]
rows = list(csv.DictReader(open(os.path.join(ROOT, src), encoding='utf-8')))
raw = {r['id']: r for r in json.load(open(os.path.join(ROOT, 'mapping/reads/jspreadsheet.xlsx.records.json')))['records']}
cols = list(rows[0].keys())
mism = collections.Counter(); mism_ex = {}
seg = collections.OrderedDict()
raw_mismatch = []
for r in rows:
    NA, K = int(r['N_A']), int(r['K'])
    x = [int(r[k]) for k in 'QWERTy']; abc = int(r['Abc'])
    xs = sorted(x)
    c = [v - 1 for v in xs]
    exp = {f'c{i+1}': c[i] for i in range(6)}
    for i in range(6):
        exp[f'C(c{i+1},{i+1})'] = comb(c[i], i + 1)
    rank = sum(comb(c[i], i + 1) for i in range(6))
    exp['rank'] = rank; exp['C(N_A,6)'] = comb(NA, 6); exp['d=Abc-1'] = abc - 1
    exp['z=K*rank+d'] = K * rank + abc - 1
    exp['z_mod_K'] = abc - 1; exp['Abc_back'] = abc; exp['z_div_K'] = rank
    exp['order_ok'] = int(all(x[i] < x[i + 1] for i in range(5)))
    exp['equals_sorted_input'] = 1
    for k, v in exp.items():
        if int(r[k]) != v:
            mism[k] += 1; mism_ex.setdefault(k, [r['id'], r[k], v])
    s = seg.setdefault(r['segment'], {'n': 0, 'N_A': set(), 'K': set(), 'date_min': r['date'], 'date_max': r['date'],
                                       'wd': collections.Counter(), 'x_max': 0, 'abc_max': 0})
    s['n'] += 1; s['N_A'].add(NA); s['K'].add(K)
    s['date_min'] = min(s['date_min'], r['date']); s['date_max'] = max(s['date_max'], r['date'])
    s['wd'][datetime.date.fromisoformat(r['date']).strftime('%a')] += 1
    s['x_max'] = max(s['x_max'], max(x)); s['abc_max'] = max(s['abc_max'], abc)
    w = raw.get(int(r['id'])) or raw.get(r['id'])
    if w is None or w['date'] != r['date'] or w['abc'] != abc or sorted(w['x']) != xs or w['x'] != x:
        raw_mismatch.append([r['id'], r['date'], x, abc, w and w['x'], w and w['date']])
dates = [r['date'] for r in rows]
out = {'source': src, 'rows': len(rows), 'columns': len(cols), 'column_names': cols,
       'ascending_by_date': dates == sorted(dates), 'derived_column_mismatches': mism, 'mismatch_examples': mism_ex,
       'segments': {k: {**v, 'N_A': sorted(v['N_A']), 'K': sorted(v['K']), 'wd': dict(v['wd'])} for k, v in seg.items()},
       'rows_differing_from_raw_xlsx': raw_mismatch}
dst = os.path.join(ROOT, 'mapping', 'reads', src.replace('/', '__') + '.json')
json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ['rows', 'columns', 'ascending_by_date', 'derived_column_mismatches', 'mismatch_examples', 'rows_differing_from_raw_xlsx']}, ensure_ascii=False))
for k, v in out['segments'].items(): print(k, json.dumps(v))
