#!/usr/bin/env python3
"""Side by side, both read from the sources (no interpretation):
  (a) PARAMS R1–R9 in analysis_scripts/stage1_sec2/stage1_sec2_params.py (the script labels each row's source, e.g. 'הגדרת המשתמש')
  (b) base_segments S1–S11 in structural_breaks_results.json (BIC partition; N_A, K per segment)
For each, computed directly from the raw xlsx: rows, observed max(Q..y), observed max(Abc) in the date range.
usage: regimes_side_by_side.py <jspreadsheet.xlsx> <stage1_sec2_params.py> <structural_breaks_results.json>"""
import sys, ast, json, datetime as dt, csv, openpyxl
xl, p1, sb = sys.argv[1:4]
ws = openpyxl.load_workbook(xl, read_only=True, data_only=True).worksheets[0]
R = []
for r in ws.iter_rows(min_row=2, values_only=True):
    d = r[1]
    d = d.date() if isinstance(d, dt.datetime) else dt.datetime.strptime(str(d).strip(), '%d/%m/%Y').date()
    v = [int(str(x).strip()) for x in r[2:9]]; R.append((d, v[:6], v[6]))
tree = ast.parse(open(p1, encoding='utf-8').read())
PARAMS = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'PARAMS')
SEG = json.load(open(sb, encoding='utf-8'))['base_segments']
def obs(a, b):
    a, b = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    rs = [x for x in R if a <= x[0] <= b]
    return len(rs), (max(max(x[1]) for x in rs) if rs else None), (max(x[2] for x in rs) if rs else None)
out = [['source', 'name', 'from', 'to', 'K_stated', 'N_A_stated', 'label_in_source', 'raw_rows', 'raw_max_Q..y', 'raw_max_Abc', 'N_A_stated==raw_max', 'K_stated==raw_max']]
for k, (a, b, K, NA, sep, src) in PARAMS.items():
    n, mx, mc = obs(a, b); out.append(['stage1 PARAMS', k, a, b, K, NA, src, n, mx, mc, NA == mx, K == mc])
for i, s in enumerate(SEG, 1):
    n, mx, mc = obs(s['start'], s['end']); out.append(['structural_breaks', f'S{i}', s['start'], s['end'], s['K'], s['N_A'], 'BIC partition (structural_breaks.py)', n, mx, mc, s['N_A'] == mx, s['K'] == mc])
with open('regimes_side_by_side.tsv', 'w', encoding='utf-8') as f: csv.writer(f, delimiter='\t', lineterminator='\n').writerows(out)
for r in out: print('\t'.join(map(str, r)))
print('rows covered: PARAMS', sum(r[7] for r in out[1:10]), ' segments', sum(r[7] for r in out[10:]), ' raw', len(R))
