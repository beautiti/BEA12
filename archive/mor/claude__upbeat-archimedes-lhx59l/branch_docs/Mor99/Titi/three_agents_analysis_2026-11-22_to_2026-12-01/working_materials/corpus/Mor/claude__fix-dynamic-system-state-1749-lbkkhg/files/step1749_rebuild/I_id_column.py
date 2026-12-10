#!/usr/bin/env python3
"""Structure of the 'id' column of stage2_colex_formal.csv (all 4,558 records, all segments)."""
import csv, collections, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1", "data", "stage2_colex_formal.csv")
rows = sorted(csv.DictReader(open(SRC, encoding="utf-8")), key=lambda r: (r["date"], int(r["id"])))
print(f"records {len(rows)} ; ids distinct: {len({r['id'] for r in rows}) == len(rows)}")
print("\n=== per segment: dates, id range, consecutive id steps")
seg = collections.defaultdict(list)
for r in rows: seg[r["segment"]].append((r["date"], int(r["id"])))
for s in sorted(seg, key=lambda s: seg[s][0][0]):
    v = seg[s]; ids = [i for _, i in v]; st = collections.Counter(ids[k] - ids[k-1] for k in range(1, len(ids)))
    print(f"  {s:4s} {v[0][0]}..{v[-1][0]}  n={len(v):4d}  id {ids[0]}..{ids[-1]}  steps {dict(st)}")
print("\n=== year-coded format: id // 100 == year mod 100 (id = YY*100 + number within the year)")
yc = [r for r in rows if int(r["id"]) // 100 == int(r["date"][:4]) % 100]
print(f"  year-coded records: {len(yc)} ; last one: {yc[-1]['date']} id {yc[-1]['id']} ; numbers within a year: 1..{max(int(r['id']) % 100 for r in yc)}")
nxt = rows[rows.index(yc[-1]) + 1]
print(f"  next record: {nxt['date']} id {nxt['id']}  -> from here the id is a running serial number")
ser = rows[rows.index(yc[-1]) + 1:]
print(f"  serial part: {len(ser)} records, steps {dict(collections.Counter(int(ser[k]['id']) - int(ser[k-1]['id']) for k in range(1, len(ser))))}")
print("\n=== every place where the id skips (step other than 1 inside a year or inside the serial part)")
for k in range(1, len(rows)):
    a, b = rows[k-1], rows[k]; ia, ib = int(a["id"]), int(b["id"])
    same_year_code = ia // 100 == int(a["date"][:4]) % 100 and ib // 100 == int(b["date"][:4]) % 100 and ia // 100 == ib // 100
    serial = ia // 100 != int(a["date"][:4]) % 100 and ib // 100 != int(b["date"][:4]) % 100
    if (same_year_code or serial) and ib - ia != 1:
        print(f"  {a['date']} id {ia} -> {b['date']} id {ib}  (step {ib-ia}, {a['segment']})")
print("\n=== S11")
s11 = [i for _, i in seg["S11"]]
print(f"  id = {s11[0]} + n for every n = 0..{len(s11)-1}: {all(i == s11[0] + k for k, i in enumerate(s11))}")
