"""matrix_350_scan.py — deterministic scan of the structure space D = Delta x {1..7}.
Rows 1..328  : the real data rows (source = data).
Rows 329..350: the points of D with code z = 328..349 in the fixed order z = 7*rank(A) + (c-1)
               (source = scan). They are points of the SPACE, not observed rows and not a forecast.
Usage: python3 matrix_350_scan.py table7_sorted.csv [out.csv]"""
import csv, sys
from math import comb
MAX_VAL = 37
slack      = lambda a: (a[0]-1,) + tuple(a[k+1]-a[k]-1 for k in range(5)) + (MAX_VAL-a[5],)
from_slack = lambda s: tuple(1 + sum(s[:k+1]) + k for k in range(6))
rank       = lambda a: sum(comb(a[k]-1, k+1) for k in range(6))
def unrank(r):
    out = []
    for k in range(6, 0, -1):
        v = k
        while comb(v, k) <= r: v += 1
        out.append(v); r -= comb(v-1, k)
    return tuple(sorted(out))
decode = lambda z: (unrank(z // 7), z % 7 + 1)
data = [(tuple(int(r[k]) for k in 'Q W E R T Y'.split()), int(r['ABC'])) for r in csv.DictReader(open(sys.argv[1]))]
a_last, c_last = data[-1]                                   # row 328 of the sample
z_last = 7*rank(a_last) + (c_last - 1)                     # its ordinal position z in D
print(f'row {len(data)} = {a_last}, ABC={c_last} -> z_last = {z_last}')
scan = [decode(z) for z in range(z_last + 1, z_last + 1 + (350 - len(data)))]   # next 22 steps
out = sys.argv[2] if len(sys.argv) > 2 else 'matrix_350.csv'
with open(out, 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['row','source','Q','W','E','R','T','Y','ABC','slack','roundtrip_ok','incidence_37bit','abc_3bit','z','z_24bit'])
    for i, (a, c) in enumerate(data + scan, 1):
        s = slack(a); z = 7*rank(a) + (c-1)
        w.writerow([i, 'data' if i <= len(data) else 'scan', *a, c, ' '.join(map(str, s)), from_slack(s) == a,
                    ''.join('1' if v in a else '0' for v in range(1, MAX_VAL+1)), format(c-1, '03b'), z, format(z, '024b')])
print(f'wrote {len(data)} data rows + {len(scan)} scan rows -> {out}')
