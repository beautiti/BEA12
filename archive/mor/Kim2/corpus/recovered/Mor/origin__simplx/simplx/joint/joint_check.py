"""Joint state of S11 on ONE clock (the observation index t), with all three variables:
   x_t = (s_t, C_t, h_t),  s_t = gaps of QWERTY (s0..s6, sum 31),  C_t = Abc,
   h_t = (phi_t, Delta_t): phase of observation t anchored at Tuesday (Z/7) and the interval of days before it.
Computed: (J1) how many distinct joint states; (J2) the directed transition graph x_t -> x_(t+1) on the joint states:
in/out degrees, whether it is a simple directed path, its Betti numbers b0, b1 (as a graph); (J3) the weekly encoding
{0..7}^7 proposed in the pasted text: does it contain s; (J4) the claims in the pasted text about weekly support sets:
which sets occur, and whether the occurring sets are closed under taking subsets (simplicial complex test).
Uses the loader of ../structure_Ch/dlib.py (that file has its own output there)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'structure_Ch'))
from dlib import *
from collections import Counter, defaultdict
from itertools import combinations
import datetime

S = load_s11(); X, C, W, G = arrays(S); n = len(S)
dates = [d for d, _, _ in S]
phi = [(d.weekday() - 1) % 7 for d in dates]
Delta = [None] + [(dates[t] - dates[t - 1]).days for t in range(1, n)]
J = [tuple(G[t].tolist()) + (int(C[t]), phi[t], Delta[t]) for t in range(1, n)]     # t = 1..n-1 (Delta defined)
print('J1. joint states x_t = (s0..s6, C, phi, Delta) for t = 2..1749:', len(J), '; distinct:', len(set(J)))
print('    distinct (s, C) alone:', len({j[:8] for j in J}), '; distinct s alone:', len({j[:7] for j in J}))
outd = Counter(); ind = Counter(); E = set()
for a, b in zip(J, J[1:]):
    E.add((a, b)); outd[a] += 1; ind[b] += 1
V = set(J)
simple_path = max(outd.values()) == 1 and max(ind.values()) == 1 and len(E) == len(V) - 1
# Betti numbers of the underlying graph: b0 = components, b1 = |E| - |V| + b0
parent = {v: v for v in V}
def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]; v = parent[v]
    return v
for a, b in E:
    parent[find(a)] = find(b)
b0 = len({find(v) for v in V}); b1 = len(E) - len(V) + b0
print('J2. directed transition graph on joint states: vertices', len(V), '; edges', len(E), '; max out-degree', max(outd.values()),
      '; max in-degree', max(ind.values()), '; simple directed path:', simple_path, '; b0 =', b0, '; b1 =', b1)
print('    -> every joint state occurs once, so the transition graph is one directed path: no cycle, b1 = 0; any homology of this')
print('       graph (path homology included) is that of a path. A threshold filtration "edges counted >= k" keeps nothing for k >= 2,')
print('       since every edge is counted exactly', max(Counter(zip(J, J[1:])).values()), 'time(s).')
# J3 weekly encoding of the pasted text: v_k in {0..7}^7, day j -> C of the observation on that day, 0 if none
first_tue = dates[0] - datetime.timedelta(days=(dates[0].weekday() - 1) % 7)
weeks = defaultdict(lambda: [0] * 7)
for t, d in enumerate(dates):
    k = (d - first_tue).days // 7
    weeks[k][(d - first_tue).days % 7] = int(C[t])
vecs = [tuple(weeks[k]) for k in sorted(weeks)]
print('J3. weekly vectors v_k in {0..7}^7 (pasted proposal): weeks with observations', len(vecs), '; distinct vectors', len(set(vecs)),
      '; coordinates per vector: 7 values of C or 0; entries of s in the vector: 0 of 7 (s is not encoded)')
# J4 support sets and downward closure
supports = Counter(frozenset(j for j in range(7) if v[j]) for v in vecs)
names = ['Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun', 'Mon']
print('J4. distinct weekly support sets (offsets from Tuesday) that occur:', len(supports))
for sset, c in sorted(supports.items(), key=lambda kv: -kv[1]):
    print(f'      {sorted(names[j] for j in sset)}: {c}')
occ = set(supports)
missing = sorted({frozenset(sub) for sset in occ for r in range(1, len(sset)) for sub in combinations(sorted(sset), r)} - occ,
                 key=lambda s: (len(s), sorted(s)))
print('    nonempty proper subsets of occurring sets that do NOT occur:', [sorted(names[j] for j in m) for m in missing])
print('    occurring sets closed under taking nonempty subsets (abstract simplicial complex):', len(missing) == 0)
