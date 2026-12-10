#!/usr/bin/env python3
"""Full read of the raw spreadsheet: every row parsed; structural summary only (no tests).
Writes mapping/reads/<name>.json."""
import datetime, json, os, sys, collections, warnings
warnings.filterwarnings('ignore')
import openpyxl
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
src = sys.argv[1]
ws = openpyxl.load_workbook(os.path.join(ROOT, src), read_only=True).worksheets[0]
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
cell_types = collections.Counter()
recs, problems = [], []
for i, r in enumerate(rows[1:], 2):
    kinds = tuple(type(v).__name__ for v in r[:9])
    cell_types['numeric' if all(k in ('int', 'datetime') for k in kinds) else
               'string' if all(k == 'str' for k in kinds) else 'mixed'] += 1
    if any(v is not None for v in r[9:]):
        problems.append([i, 'extra columns non-empty', list(r[9:])])
    try:
        rid = int(r[0])
        d = r[1] if isinstance(r[1], datetime.datetime) else datetime.datetime.strptime(str(r[1]).strip(), '%d/%m/%Y')
        x = [int(v) for v in r[2:8]]
        abc = int(r[8])
    except Exception as e:
        problems.append([i, 'parse error', str(e), list(r)])
        continue
    recs.append({'row': i, 'id': rid, 'date': d.date().isoformat(), 'wd': d.strftime('%A'), 'x': x, 'abc': abc})
wd = collections.Counter(r['wd'] for r in recs)
chron = sorted(recs, key=lambda r: (r['date'], r['id']))
gaps = collections.Counter()
pairs = collections.Counter()
for a, b in zip(chron, chron[1:]):
    g = (datetime.date.fromisoformat(b['date']) - datetime.date.fromisoformat(a['date'])).days
    gaps[g] += 1
    pairs[a['wd'] + '->' + b['wd']] += 1
not_inc = [[r['row'], r['id'], r['date'], r['x']] for r in recs if any(r['x'][k] >= r['x'][k + 1] for k in range(5))]
dup_dates = [d for d, c in collections.Counter(r['date'] for r in recs).items() if c > 1]
by_year_wd = collections.defaultdict(collections.Counter)
for r in recs:
    by_year_wd[r['date'][:4]][r['wd']] += 1
out = {'source': src, 'header': [str(h) for h in header], 'data_rows': len(rows) - 1, 'parsed': len(recs),
       'cell_types': cell_types, 'problems': problems,
       'date_min': chron[0]['date'], 'date_max': chron[-1]['date'],
       'id_min': min(r['id'] for r in recs), 'id_max': max(r['id'] for r in recs),
       'weekday_counts': wd, 'consecutive_weekday_pairs_chronological': pairs,
       'gap_days_counts': dict(sorted(gaps.items())), 'not_strictly_increasing_x': not_inc,
       'duplicate_dates': dup_dates,
       'x_range': [min(min(r['x']) for r in recs), max(max(r['x']) for r in recs)],
       'abc_range': [min(r['abc'] for r in recs), max(r['abc'] for r in recs)],
       'weekday_by_year': {y: dict(c) for y, c in sorted(by_year_wd.items())},
       'file_order_is_chronological': [r['row'] for r in recs] == [r['row'] for r in chron] or
                                      [r['row'] for r in recs] == [r['row'] for r in reversed(chron)]}
dst = os.path.join(ROOT, 'mapping', 'reads', os.path.basename(src) + '.json')
json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
json.dump({'records': recs}, open(dst.replace('.json', '.records.json'), 'w'), separators=(',', ':'))
for k in ['data_rows', 'parsed', 'cell_types', 'problems', 'date_min', 'date_max', 'id_min', 'id_max', 'weekday_counts',
          'consecutive_weekday_pairs_chronological', 'gap_days_counts', 'not_strictly_increasing_x', 'duplicate_dates',
          'x_range', 'abc_range', 'file_order_is_chronological']:
    print(k, ':', json.dumps(out[k], ensure_ascii=False, default=str)[:600])
