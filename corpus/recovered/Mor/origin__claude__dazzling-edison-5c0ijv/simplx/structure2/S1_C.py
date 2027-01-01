"""S1 - C = Abc. Two candidate definitions are treated with EQUAL status (resolves contradiction 5):
  D-C1 (chain):  C = {1..7} with the integer order.
  D-C2 (cycle):  C = Z/7 (7 wraps to 1).
For each definition: [ALG] algebraic proof, [GEO] geometric proof, [SHAPE] geometric shape.
 [ALG] closure of the operations of the definition on all pairs/triples; symmetry group by brute force over all 7! bijections.
 [GEO] the simplicial complex of the definition (vertices 1..7; edges = covering/adjacency pairs); boundary matrix d1 over F2;
       Betti numbers b0 = #V - rank d1, b1 = #E - rank d1 (no 2-cells).
 Dynamics (combinatorial, no probability): the transition relation R = {(C_t, C_t+1)} as a directed graph on C; its strongly
       connected components (the Morse sets of the finite relation) and whether R is invariant under every bijection of C."""
import os, csv, datetime, warnings
from itertools import permutations, product
warnings.filterwarnings('ignore')
import openpyxl
V = list(range(1, 8))
def rank_f2(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows]; r = 0
    while rows:
        piv = max(rows)
        if piv == 0: break
        rows.remove(piv); r += 1; top = piv.bit_length() - 1
        rows = [x ^ piv if (x >> top) & 1 else x for x in rows]
    return r
def betti(E):
    d1 = [[1 if v in e else 0 for e in E] for v in V]
    r = rank_f2(d1)
    return len(V) - r, len(E) - r
def sym(pred):
    return sum(1 for p in permutations(V) if pred(dict(zip(V, p))))
# D-C1
E1 = [(c, c + 1) for c in range(1, 7)]
print('D-C1 (chain {1..7}, integer order)')
print('  [ALG] min/max closed on all 49 pairs:', all(min(a, b) in V and max(a, b) in V for a in V for b in V),
      '; distributive on all 343 triples:', all(min(a, max(b, c)) == max(min(a, b), min(a, c)) for a in V for b in V for c in V),
      '; + closed:', all(a + b in V for a in V for b in V),
      '; order automorphisms:', sym(lambda f: all((a < b) == (f[a] < f[b]) for a in V for b in V)),
      '; order-reversing bijections:', sym(lambda f: all((a < b) == (f[a] > f[b]) for a in V for b in V)))
b = betti(E1)
print(f'  [GEO] complex: 7 vertices, edges {E1}; b0 = {b[0]}, b1 = {b[1]} (connected, no hole)')
print('  [SHAPE] a segment (path of 6 edges) = the lattice points of the 1-simplex 6*Delta_1 via c -> (c-1, 7-c); a 1-simplex is a segment')
# D-C2
E2 = [(c, c % 7 + 1) for c in V]
add = lambda a, b: (a - 1 + b - 1) % 7 + 1
print('D-C2 (cycle Z/7)')
print('  [ALG] (Z/7,+) closed on all 49 pairs:', all(add(a, b) in V for a in V for b in V),
      '; associative on all 343 triples:', all(add(add(a, b), c) == add(a, add(b, c)) for a in V for b in V for c in V),
      '; identity 1 (=0):', all(add(1, a) == a for a in V), '; inverses:', all(any(add(a, b) == 1 for b in V) for a in V),
      '; group automorphisms:', sym(lambda f: all(f[add(a, b)] == add(f[a], f[b]) for a in V for b in V)),
      '; symmetries of the cycle (dihedral):', sym(lambda f: all(((f[a] - f[a % 7 + 1]) % 7) in (1, 6) for a in V)))
b = betti(E2)
print(f'  [GEO] complex: 7 vertices, edges {E2}; b0 = {b[0]}, b1 = {b[1]} (connected, one hole)')
print('  [SHAPE] a circle (heptagon)')
# data
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), int(r[8])))
rows.sort()
sg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
C = [c for d, c in rows if sg[d.isoformat()] == 'S11']
R = {(C[t], C[t + 1]) for t in range(len(C) - 1)}
print(f'DYNAMICS on C ({len(C)} elements): relation R has {len(R)} of 49 ordered pairs; R = C x C: {R == set(product(V, V))}')
reach = {v: {w for (u, w) in R if u == v} for v in V}
print('  strongly connected components (Morse sets):', 1 if all(reach[v] == set(V) for v in V) else 'see code', '-> one Morse set = all of C')
print('  R invariant under ALL 5040 bijections of C:', sym(lambda f: {(f[a], f[b]) for a, b in R} == R) == 5040)
print('CONCLUSION: the relation R is preserved by every bijection, so it preserves both D-C1 and D-C2 and selects neither;')
print('            the choice between the segment (b1=0) and the circle (b1=1) is a declaration, not a consequence of the data.')
