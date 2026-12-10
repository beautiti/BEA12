"""G1 - GEOMETRIC AND ALGEBRAIC STRUCTURE OF C (= Abc). Exact, exhaustive; no probability.
 Geometry: the map c -> (c-1, 7-c) is a bijection {1..7} -> lattice points of the segment 6*Delta_1 = {(a,b) in Z>=0^2 : a+b=6};
           the integer order on C equals the componentwise order on 6*Delta_1 (a chain).
 Algebra (computed by brute force over ALL 7! = 5040 bijections of {1..7}):
   order automorphisms, order anti-automorphisms, isometries of {1..7} in Z (|a-b| preserved),
   symmetries of the cyclic adjacency c ~ c+1 (mod 7) (dihedral D7), automorphisms of (Z/7,+) after c -> c-1;
   closure of +, of min/max (lattice) on {1..7}; distributivity on all triples.
 Link with S: C and the 6 values of S lie on the same integer line (C equals one of the 6 values of S on some elements).
 Transitions: the set of ordered pairs (C_t, C_{t+1}) that occur, compared with the full product {1..7}^2."""
import os, csv, datetime, warnings
from itertools import permutations, product
warnings.filterwarnings('ignore')
import openpyxl
Cset = list(range(1, 8))
seg = {c: (c - 1, 7 - c) for c in Cset}
print('GEOMETRY: c -> (c-1, 7-c):', seg, '; injective:', len(set(seg.values())) == 7,
      '; all points satisfy a+b=6, a,b>=0:', all(a + b == 6 and a >= 0 and b >= 0 for a, b in seg.values()),
      '; |6*Delta_1| =', len([(a, 6 - a) for a in range(7)]))
print('  order: c<=c\' <=> (c-1,7-c) <= (c\'-1,7-c\') in the first coordinate, for all pairs:',
      all((c <= d) == (seg[c][0] <= seg[d][0]) for c in Cset for d in Cset))
cnt = dict(order_aut=0, order_anti=0, isometry=0, D7=0, Z7_aut=0)
for p in permutations(Cset):
    f = dict(zip(Cset, p))
    if all((a < b) == (f[a] < f[b]) for a in Cset for b in Cset): cnt['order_aut'] += 1
    if all((a < b) == (f[a] > f[b]) for a in Cset for b in Cset): cnt['order_anti'] += 1
    if all(abs(a - b) == abs(f[a] - f[b]) for a in Cset for b in Cset): cnt['isometry'] += 1
    if all(((f[a] - f[a % 7 + 1]) % 7) in (1, 6) for a in Cset): cnt['D7'] += 1
    if all((f[(a - 1 + b - 1) % 7 + 1] - 1) % 7 == (f[a] - 1 + f[b] - 1) % 7 for a in Cset for b in Cset): cnt['Z7_aut'] += 1
print('ALGEBRA (brute force over 5040 bijections):', cnt)
print('  the order anti-automorphism:', [p for p in permutations(Cset) if all((a < b) == (dict(zip(Cset, p))[a] > dict(zip(Cset, p))[b]) for a in Cset for b in Cset)])
print('  + closed on {1..7} (a+b in {1..7} for all a,b):', all(a + b in Cset for a in Cset for b in Cset),
      '; pairs with a+b outside:', sum(1 for a in Cset for b in Cset if a + b not in Cset), 'of 49')
print('  min/max closed:', all(min(a, b) in Cset and max(a, b) in Cset for a in Cset for b in Cset),
      '; distributivity failures on all 343 triples:', sum(min(a, max(b, c)) != max(min(a, b), min(a, c)) for a in Cset for b in Cset for c in Cset),
      '; rank c-1 in 0..6, height 6')
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), [int(v) for v in r[2:8]], int(r[8])))
rows.sort()
sg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
E = [r for r in rows if sg[r[0].isoformat()] == 'S11']
print('DATA: C value set', sorted({e[2] for e in E}), '; every value attained:', sorted({e[2] for e in E}) == Cset)
print('  elements where C equals one of the 6 values of S (same integer line):', sum(1 for e in E if e[2] in e[1]), 'of', len(E))
pairs = {(E[t][2], E[t + 1][2]) for t in range(len(E) - 1)}
print('  ordered pairs (C_t, C_t+1) that occur:', len(pairs), 'of 49; equal to the full product {1..7}^2:', pairs == set(product(Cset, Cset)))
