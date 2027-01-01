#!/usr/bin/env python3
"""Independent check (own code, not the repo's scripts) that the file 06 calls RAW
(stage2_colex_formal.csv, sha256 fd6e00da…) is derived correctly from the earliest raw file in the repo
(analysis_scripts/raw/jspreadsheet.xlsx, sha256 92ef2eb4…, first commit e7abe80 2026-11-10).
usage: python3 -I check_raw.py <jspreadsheet.xlsx> <stage2_colex_formal.csv> <structural_breaks_results.json>"""
import sys, csv, json, hashlib, datetime as dt, warnings
from math import comb
warnings.filterwarnings('ignore')
import openpyxl
X, C, J = sys.argv[1:4]
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
print('sha256', X, sha(X)); print('sha256', C, sha(C)); print('sha256', J, sha(J))
ws = openpyxl.load_workbook(X, read_only=True, data_only=True).worksheets[0]
rows = list(ws.iter_rows(values_only=True)); head, body = rows[0], [r for r in rows[1:] if r[0] is not None]
print('xlsx header:', head[:9], '| data rows:', len(body))
fmt = {}
def pdate(v):
    if isinstance(v, dt.datetime): fmt['datetime'] = fmt.get('datetime', 0) + 1; return v.date()
    s = str(v).strip(); fmt['DD/MM/YYYY string'] = fmt.get('DD/MM/YYYY string', 0) + 1
    d, m, y = s.split('/'); return dt.date(int(y), int(m), int(d))
raw = [dict(id=int(str(r[0]).strip()), date=pdate(r[1]), x=[int(str(v).strip()) for v in r[2:8]], abc=int(str(r[8]).strip())) for r in body]
print('date cell types in xlsx:', fmt)
raw.sort(key=lambda r: r['date'])
csvr = list(csv.DictReader(open(C, encoding='utf-8-sig')))
print('csv rows:', len(csvr))
mism = {'date': 0, 'id': 0, 'x_as_columns': 0, 'x_as_sorted_set': 0, 'Abc': 0}
unsorted_raw = []
for a, b in zip(raw, csvr):
    mism['date'] += a['date'].isoformat() != b['date']
    mism['id'] += a['id'] != int(b['id'])
    bx = [int(b[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')]
    mism['x_as_columns'] += a['x'] != bx
    mism['x_as_sorted_set'] += sorted(a['x']) != sorted(bx)
    mism['Abc'] += a['abc'] != int(b['Abc'])
    if a['x'] != sorted(a['x']): unsorted_raw.append((a['id'], a['date'].isoformat(), a['x']))
print('field mismatches raw -> csv (same row order by date):', mism)
print('raw rows whose Q..y are not ascending:', unsorted_raw)
print('dates strictly increasing in raw:', all(p['date'] < q['date'] for p, q in zip(raw, raw[1:])))
# segment / N_A / K: NOT in the raw file. Where do they come from?
segs = json.load(open(J, encoding='utf-8'))['base_segments']
seg_of = lambda d: next(k for k, s in enumerate(segs, 1) if s['start'] <= d <= s['end'])
bad_seg = sum(f"S{seg_of(b['date'])}" != b['segment'] for b in csvr)
print('csv segment == base_segments of structural_breaks_results.json:', len(csvr) - bad_seg, '/', len(csvr))
for k, s in enumerate(segs, 1):
    xs = [r for r in raw if s['start'] <= r['date'].isoformat() <= s['end']]
    print(f"  S{k}: {s['start']}..{s['end']} rows {len(xs)} | json N_A {s['N_A']} = max(Q..y) {max(max(r['x']) for r in xs)} | json K {s['K']} = max(Abc) {max(r['abc'] for r in xs)}"
          f" | separation(Abc not in x) holds {sum(r['abc'] not in r['x'] for r in xs)}/{len(xs)}")
# colex rank / z recomputed independently
bad = sum(int(b['rank']) != sum(comb(v - 1, i) for i, v in enumerate(sorted(int(b[c]) for c in 'QWERTy'), 1))
          or int(b['z=K*rank+d']) != int(b['K']) * int(b['rank']) + int(b['Abc']) - 1 for b in csvr)
print('rank and z recomputed independently: mismatches', bad)
