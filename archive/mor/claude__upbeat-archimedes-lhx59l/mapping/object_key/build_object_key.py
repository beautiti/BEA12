#!/usr/bin/env python3
"""Object-key table: one row per (string, meaning) from duplicates/raw/curated_meanings.tsv.
Key = string#meaning_id. Object = the meaning text, verbatim.
Population: copied only if the meaning text itself contains a population token
(S1..S11, R1..R9, 4,558/4558, 1,749/1749, 328, 1,748/1748); otherwise "לא נמצא".
Encoding / norm / convention: "לא נמצא" (no field for them in the source).
Source: first quote row for that key in curated_quotes.tsv (ref:path:line), verbatim quote."""
import csv, re, sys
csv.field_size_limit(10**9)
D = '/home/user/Mor/mapping/duplicates/raw/'
limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
q = {}
for r in csv.DictReader(open(D+'curated_quotes.tsv', encoding='utf-8'), delimiter='\t'):
    q.setdefault((r['string'], r['meaning_id']), r)
POP = re.compile(r'\b(S1[01]|S[1-9]|R[1-9]|4,?558|1,?749|1,?748|328)\b')
rows = []
for r in csv.DictReader(open(D+'curated_meanings.tsv', encoding='utf-8'), delimiter='\t'):
    if r['meaning_id'] == '__unmatched':
        continue
    k = (r['string'], r['meaning_id'])
    src = q.get(k)
    pops = sorted(set(POP.findall(r['meaning'])))
    rows.append([f"{r['string']}#{r['meaning_id']}", r['kind'], r['string'], r['meaning'],
                 'לא נמצא', 'לא נמצא', ';'.join(pops) if pops else 'לא נמצא', 'לא נמצא',
                 f"{src['location']}:{src['line']}" if src else 'לא נמצא',
                 (src['quote'][:300] if src else 'לא נמצא')])
hdr = ['key','kind','string','object(verbatim meaning)','encoding','norm','population','convention','source(ref:path:line)','source_quote(first 300 chars)']
out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
out.writerow(hdr)
for row in rows[:limit] if limit else rows:
    out.writerow(row)
print(f"# rows={len(rows)}", file=sys.stderr)
