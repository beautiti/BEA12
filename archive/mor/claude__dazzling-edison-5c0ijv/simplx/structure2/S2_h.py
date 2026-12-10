"""S2 - h = days between Tuesday and Saturday and between Saturday and Tuesday, anchored at Tuesday. Exact; no probability.
Levels are kept separate (resolves contradiction 2): ELEMENT level (one gap per element) and WEEK level (one point per week).
Definitions; for each: [ALG] algebraic proof, [GEO] geometric proof, [SHAPE] geometric shape.
 D-h1 week circle: phases Z/7, Tue = 0. Un-anchored vs anchored (cut at Tue).
 D-h2 weekly point: for the week [Tue, next Tue) the occupancy vector b in {0,1}^7 (b_j = 1 iff some element has phase j).
 D-h3 gap map: a weekly point with b_0 = 1 <-> the composition of 7 given by the gaps between its phases (anchored at Tue);
      the nominal weekly point v* = e_0 + e_4 (Tue, Sat) <-> (4,3) = (Tue->Sat, Sat->Tue).
 D-h4 symmetry vs dynamics (resolves contradiction 4): the reflection x -> 4 - x is a SYMMETRY of v*; the step map
      sigma(h) = 7 - h is DYNAMICS along the trajectory. They are reported separately.
Data: every S11 element is placed; empty weeks are weekly points b = 0 (resolves contradiction 1: gaps > 7 cross empty weeks).
The element gaps are re-derived from the weekly points: this is a CHECK that the weekly representation loses nothing, not a
finding about the system (resolves contradiction 3). Combinatorial dynamics: the week-to-week relation on weekly points as a
finite directed graph; strongly connected components = Morse sets; their partial order (condensation)."""
import os, csv, datetime, warnings
from itertools import combinations, product
from collections import Counter
warnings.filterwarnings('ignore')
import openpyxl
def rank_f2(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows]; r = 0
    while rows:
        piv = max(rows)
        if piv == 0: break
        rows.remove(piv); r += 1; top = piv.bit_length() - 1
        rows = [x ^ piv if (x >> top) & 1 else x for x in rows]
    return r
def betti(nv, E):
    d1 = [[1 if v in e else 0 for e in E] for v in range(nv)]
    r = rank_f2(d1) if E else 0
    return nv - r, len(E) - r
rot = lambda b, k: tuple(b[(j - k) % 7] for j in range(7))      # phase j -> j + k
comp = lambda b: (lambda o: tuple(o[i + 1] - o[i] for i in range(len(o) - 1)) + (7 + o[0] - o[-1],))([j for j in range(7) if b[j]])
vstar = tuple(1 if j in (0, 4) else 0 for j in range(7))
# D-h1
print('D-h1 week circle Z/7 (Tue = 0)')
b = betti(7, [(j, (j + 1) % 7) for j in range(7)])
print(f'  [GEO] un-anchored: cycle on 7 phases, b0 = {b[0]}, b1 = {b[1]} (a circle)')
b = betti(8, [(j, j + 1) for j in range(7)])
print(f'  [GEO] anchored = cut at Tue: path 0-1-...-7 (Tue .. next Tue), b0 = {b[0]}, b1 = {b[1]} (a segment of length 7)')
print('  [ALG] rotations k: phase -> phase + k form Z/7; fixing Tue (k = 0) leaves only the identity:',
      [k for k in range(7) if (0 + k) % 7 == 0] == [0])
print('  [SHAPE] un-anchored: circle; anchored: segment [0,7] with Sat at 4, i.e. the point (4,3) of the 1-simplex 7*Delta_1 (a segment)')
# D-h2
print('D-h2 weekly point b in {0,1}^7')
cube = list(product((0, 1), repeat=7))
print('  [ALG] Boolean lattice: OR/AND closed on all', len(cube) ** 2, 'pairs:', all(tuple(x | y for x, y in zip(a, c)) in set(cube) for a in cube for c in cube),
      '; XOR group (Z/2)^7 closed:', all(tuple(x ^ y for x, y in zip(a, c)) in set(cube) for a in cube[:16] for c in cube))
orbits = {min(rot(b_, k) for k in range(7)) for b_ in cube}
print('  [ALG] Z/7 rotation orbits (necklaces) on {0,1}^7:', len(orbits), '; orbit of v* has size', len({rot(vstar, k) for k in range(7)}))
anch = sorted({rot(vstar, k) for k in range(7) if rot(vstar, k)[0] == 1})
print('  [ALG] members of the orbit of v* that contain Tue (anchored readings):', anch, '-> gap compositions', [comp(a) for a in anch])
print('  [GEO] {0,1}^7 = vertices of the 7-cube; weekly points with Tue present = the face b_0 = 1, a 6-cube with', sum(1 for c in cube if c[0]), 'vertices')
print('  [SHAPE] vertices of the 7-cube, rotated by Z/7 (cyclic shift of coordinates)')
# D-h3
print('D-h3 gap map (anchored at Tue)')
F = [c for c in cube if c[0] == 1]
def compositions(n):
    if n == 0: yield (); return
    for a in range(1, n + 1):
        for r in compositions(n - a): yield (a,) + r
CP = set(compositions(7))
img = {comp(c) for c in F}
print('  [ALG] weekly points with b_0 = 1:', len(F), '; compositions of 7:', len(CP), '; gap map injective:', len(img) == len(F), '; onto:', img == CP)
print('  [GEO] a composition with k parts is an interior lattice point of 7*Delta_{k-1}; parts sum to 7 for all:', all(sum(x) == 7 for x in img))
print('  [ALG] gap(v*) =', comp(vstar), '(Tue, Sat); the rotation of v* that puts Sat on phase 0 is', anch[1], '(Tue, Fri) with gap', comp(anch[1]),
      '-> (4,3) and (3,4) are distinct anchored points of one rotation orbit')
print('  [SHAPE] the nominal week is the point (4,3) of the segment 7*Delta_1 (2 parts); other weekly points lie in 7*Delta_{k-1}, k = number of phases')
# D-h4
print('D-h4 symmetry versus dynamics')
D7 = [(e, s) for e in (1, -1) for s in range(7)]
act = lambda g, b_: tuple(b_[(g[0] * (j - g[1])) % 7] if g[0] == 1 else b_[(g[1] - j) % 7] for j in range(7))
stab = [g for g in D7 if tuple(vstar[j] for j in range(7)) == tuple(vstar[((g[0] * j + g[1]) % 7)] for j in range(7))]
print('  [ALG] SYMMETRY: maps x -> e*x + s of Z/7 with v*(e*x+s) = v*(x) for all x:', stab, '; those fixing Tue (0 -> 0):', [g for g in stab if g[1] == 0])
print('  [ALG] DYNAMICS: sigma(h) = 7 - h: sigma(4) =', 7 - 4, ', sigma(3) =', 7 - 3, '; sigma o sigma = id on {3,4}:', all(7 - (7 - h) == h for h in (3, 4)))
print('  [GEO] symmetry = reflection of the circle through the axis between Tue and Sat (fixes the set {Tue, Sat});'
      ' dynamics = walking around the circle by 4 then 3 (returns to Tue after one turn: 4+3 =', 4 + 3, ')')
print('  [SHAPE] symmetry: a mirror axis of the heptagon; dynamics: a closed walk of two steps on the heptagon')
# DATA
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
dates = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    dates.append(d.date())
dates.sort()
sg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
E = [d for d in dates if sg[d.isoformat()] == 'S11']
start = E[0] - datetime.timedelta(days=(E[0].weekday() - 1) % 7)
nW = (E[-1] - start).days // 7 + 1
B = [[0] * 7 for _ in range(nW)]
for d in E:
    k, j = divmod((d - start).days, 7); B[k][j] = 1
B = [tuple(b_) for b_ in B]
print(f'DATA: {len(E)} elements placed in {nW} Tuesday-anchored weeks (first Tue {start}); elements placed: {sum(map(sum, B))}')
cnt = Counter(B)
print('  distinct weekly points:', len(cnt))
for b_, c in sorted(cnt.items(), key=lambda z: -z[1]):
    lab = comp(b_) if b_[0] == 1 else ('empty week' if not any(b_) else 'Tue absent: anchored gap map not defined')
    print(f'    b = {b_}  phases {[j for j in range(7) if b_[j]]}  anchored composition: {lab}  weeks: {c}')
print('  weeks equal to v* (composition (4,3)):', cnt[vstar], 'of', nW)
word = [x for b_ in B for x in b_]
pos = [i for i, x in enumerate(word) if x]
hw = [pos[i] - pos[i - 1] for i in range(1, len(pos))]
he = [(E[t] - E[t - 1]).days for t in range(1, len(E))]
print('  CHECK (representation, not a finding): element gaps h_2..h_n re-derived from the weekly points equal the gaps from the dates:', hw == he, f'({len(he)} gaps)')
print('  gaps > 7, each with the weekly points strictly between the two elements:')
for t in range(1, len(pos)):
    if hw[t - 1] > 7:
        k0, k1 = pos[t - 1] // 7, pos[t] // 7
        mid = list(range(k0 + 1, k1))
        print(f'    element {t + 1}: h = {hw[t - 1]}; from week {k0} phase {pos[t - 1] % 7} to week {k1} phase {pos[t] % 7}; '
              f'weeks between: {len(mid)}; of them empty: {sum(1 for k in mid if not any(B[k]))}')
print('  every element gap is a sum of day steps on the day line; values > 7 need no new structure: h lies in Z>0, its')
print('  residue h mod 7 is the displacement on the week circle')
# combinatorial dynamics on weekly points
R = Counter((B[k], B[k + 1]) for k in range(nW - 1))
nodes = sorted(set(B))
succ = {u: {v for (a, v) in R if a == u} for u in nodes}
def reach(u):
    seen, st = {u}, [u]
    while st:
        x = st.pop()
        for y in succ[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen
Rch = {u: reach(u) for u in nodes}
sccs = []
for u in nodes:
    comp_u = frozenset(v for v in nodes if v in Rch[u] and u in Rch[v])
    if comp_u not in sccs: sccs.append(comp_u)
rec = [s for s in sccs if len(s) > 1 or any((u, u) in R for u in s)]
print(f'  DYNAMICS week -> next week: {len(nodes)} weekly points, {len(R)} distinct directed edges, {nW - 1} week steps')
print('  strongly connected components (Morse sets):', len(sccs), '; recurrent ones (cycle or self-loop):', len(rec),
      '; sizes:', sorted(len(s) for s in sccs))
print('  v* has a self-loop (week (4,3) followed by week (4,3)):', (vstar, vstar) in R, '; such steps:', R[(vstar, vstar)])
big_scc = max(sccs, key=len)
print('  v* lies in the largest Morse set:', vstar in big_scc, '; size of that set:', len(big_scc))
print('  Morse sets that are not recurrent (transient weekly points):', [sorted(s) for s in sccs if s not in rec])
