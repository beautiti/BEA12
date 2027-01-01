#!/usr/bin/env python3
"""E6 (06 §14: 'S11 has 8 memory blocks, not 16') uses the regime boundary of S11 (derived, structural_breaks BIC).
Recompute the block count from the RAW xlsx dates only, under both boundaries found in the sources:
  S11 start 2011-03-05 (structural_breaks base_segments) and R9 start 2011-03-03 (stage1 PARAMS, labelled 'הגדרת המשתמש').
Block rule as written in verify.py V052/V057 for S8–S11: a break is a transition with h >= 7 days.
usage: e6_sensitivity.py <jspreadsheet.xlsx>"""
import sys, datetime as dt, openpyxl
ws = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True).worksheets[0]
D = []
for r in ws.iter_rows(min_row=2, values_only=True):
    d = r[1]; D.append(d.date() if isinstance(d, dt.datetime) else dt.datetime.strptime(str(d).strip(), '%d/%m/%Y').date())
D.sort()
for name, a, b in (('S11 (structural_breaks)', '2011-03-05', '2026-11-07'), ('R9 (stage1 PARAMS)', '2011-03-03', '2026-12-31')):
    ds = [d for d in D if dt.date.fromisoformat(a) <= d <= dt.date.fromisoformat(b)]
    br = [(i, (ds[i + 1] - ds[i]).days) for i in range(len(ds) - 1) if (ds[i + 1] - ds[i]).days >= 7]
    sizes, prev = [], 0
    for i, _ in br: sizes.append(i + 1 - prev); prev = i + 1
    sizes.append(len(ds) - prev)
    print(f'{name}: records {len(ds)}, first {ds[0]}, breaks {len(br)} h={[h for _, h in br]}, blocks {len(sizes)}, sizes {sorted(sizes)}')
