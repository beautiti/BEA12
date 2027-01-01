#!/usr/bin/env python3
"""Demo (15 rows) of the owner's spec: item ID = hash of the five-tuple + level + epistemic type;
aliases are display-only; every claim carries an explicit population; verification = rerunnable
procedure returning {pass/fail, n, k, witness}. One output file per population, no mixing.
Input: mapping/decisions/input_from_raw_S.csv (4,558 records, column 'segment' = S1..S11)."""
import csv, hashlib, json, os, sys
from math import comb
SRC = '/home/user/Mor/mapping/decisions/input_from_raw_S.csv'
OUT = os.path.dirname(os.path.abspath(__file__)) + '/out15'
R = list(csv.DictReader(open(SRC, encoding='utf-8')))
sha = hashlib.sha256(open(SRC, 'rb').read()).hexdigest()

def rec(r):
    raw = [int(r[k]) for k in ('Q', 'W', 'E', 'R', 'T', 'y')]
    x = sorted(raw); K = int(r['K']); C = int(r['Abc'])
    rk = sum(comb(x[i] - 1, i + 1) for i in range(6))
    return dict(id=r['id'], date=r['date'], raw=raw, x=x, K=K, C=C, z=K * rk + (C - 1))

# claims: object, encoding, norm, convention, level, epistemic type, aliases, predicate
CLAIMS = [
 dict(object='z mod 7 = C−1', encoding='z = K·colex_rank(sorted x) + (C−1); colex_rank = Σ C(x_k−1,k)',
      norm='לא חל', convention='C מאונדקס מ-1; x ממוין עולה', level='לא חל (זהות קידוד)',
      etype='ANALYTIC', aliases=['M4 (ניסוח "z mod 7 = C−1")'],
      pred=lambda d: d['z'] % 7 == d['C'] - 1),
 dict(object='C ∉ x', encoding='x כקבוצה של 6 ערכים; C ערך שלם', norm='לא חל',
      convention='C מאונדקס מ-1', level='טבלה נצפית', etype='EMPIRICAL',
      aliases=['M4 (ניסוח "C∉x")'], pred=lambda d: d['C'] not in d['x']),
 dict(object='x עולה ממש בסדר הרשומה כפי שנרשם', encoding='x = (Q,W,E,R,T,y) בסדר העמודות, לא ממוין',
      norm='לא חל', convention='סדר העמודות Q<W<E<R<T<y', level='טבלה נצפית', etype='EMPIRICAL',
      aliases=['M1 (שרשרת)'], pred=lambda d: all(a < b for a, b in zip(d['raw'], d['raw'][1:]))),
]
POPS = [('all', lambda r: True), ('S11', lambda r: r['segment'] == 'S11'),
        ('S9', lambda r: r['segment'] == 'S9'), ('S7', lambda r: r['segment'] == 'S7'),
        ('S2', lambda r: r['segment'] == 'S2')]

os.makedirs(OUT, exist_ok=True)
hdr = ['item_id', 'aliases(display only)', 'object', 'encoding', 'norm', 'population', 'convention',
       'level', 'epistemic_type', 'decisive_source', 'verdict', 'n', 'k', 'witness']
for pname, pf in POPS:
    rows = [r for r in R if pf(r)]
    popdef = f"{'כל הרשומות' if pname == 'all' else 'segment == ' + pname} | n={len(rows)}"
    with open(f'{OUT}/{pname}.tsv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(hdr)
        for c in CLAIMS:
            five = [c['object'], c['encoding'], c['norm'], popdef, c['convention'], c['level'], c['etype']]
            iid = hashlib.sha256(json.dumps(five, ensure_ascii=False).encode()).hexdigest()[:12]
            ds = [rec(r) for r in rows]
            fails = [d for d in ds if not c['pred'](d)]
            k = len(ds) - len(fails)
            wit = f"id={fails[0]['id']} {fails[0]['date']} raw={fails[0]['raw']} C={fails[0]['C']}" if fails else '—'
            w.writerow([iid, ';'.join(c['aliases'])] + five[:7] +
                       [f'input_from_raw_S.csv sha256={sha[:16]}… + demo15.py',
                        'pass' if not fails else 'fail', len(ds), k, wit])
print('wrote', sorted(os.listdir(OUT)))
