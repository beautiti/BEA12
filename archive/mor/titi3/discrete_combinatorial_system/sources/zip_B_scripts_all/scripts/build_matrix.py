"""build_matrix.py — deterministic operators on REAL rows only.
Usage:
  python3 build_matrix.py table7_sorted.csv [new_rows.csv] [out.csv]
new_rows.csv (optional): real rows 329..350 when they exist, columns Q,W,E,R,T,Y,ABC.
No row is ever generated: the script only encodes, decodes and verifies rows it is given."""
import csv, sys
from math import comb

MAX_VAL = 37
slack      = lambda a: (a[0]-1,) + tuple(a[k+1]-a[k]-1 for k in range(5)) + (MAX_VAL-a[5],)
from_slack = lambda s: tuple(1 + sum(s[:k+1]) + k for k in range(6))
rank       = lambda a: sum(comb(a[k]-1, k+1) for k in range(6))

def valid(a, c):
    return 1 <= a[0] and a[5] <= MAX_VAL and all(a[k] < a[k+1] for k in range(5)) and 1 <= c <= 7

def bits(a, c):
    inc = ''.join('1' if v in a else '0' for v in range(1, MAX_VAL+1))      # 37-bit incidence vector
    z = 7*rank(a) + (c-1)                                                    # unique code in [0, 16,273,487]
    return inc, format(c-1, '03b'), z, format(z, '024b')                     # 24 bits = ceil(log2 16,273,488)

def load(path):
    return [(tuple(int(r[k]) for k in 'Q W E R T Y'.split()), int(r['ABC'])) for r in csv.DictReader(open(path))]

base = sys.argv[1]; new = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != '-' else None
out = sys.argv[3] if len(sys.argv) > 3 else 'matrix_350.csv'
rows = load(base) + (load(new) if new else [])
with open(out, 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['row','Q','W','E','R','T','Y','ABC','slack','roundtrip_ok','incidence_37bit','abc_3bit','z','z_24bit'])
    for i, (a, c) in enumerate(rows, 1):
        if not valid(a, c): raise SystemExit(f'row {i} violates the structure: {a}, {c}')
        s = slack(a); ok = from_slack(s) == a
        inc, cb, z, zb = bits(a, c)
        w.writerow([i, *a, c, ' '.join(map(str, s)), ok, inc, cb, z, zb])
print(f'rows written: {len(rows)} (from file: {len(rows) - (len(load(new)) if new else 0)}, new real rows: {len(load(new)) if new else 0}) -> {out}')
if len(rows) < 350: print(f'rows {len(rows)+1}..350 not written: no real data supplied for them')
