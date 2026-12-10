#!/usr/bin/env python3
"""Direct coupling between the weekly phase phi_n = t_n mod 7 (Sunday = 0) and the state residue
C_n - 1 = z_n mod 7, over all records. Exact contradiction counts and exhaustive affine search
over Z_7; Hebrew-calendar facts used by the phase argument; bijectivity of (x, C) -> (m, j)."""
import sys, os, collections, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records, enumerate_D, N_D
import hebrew
R = load_records(); n = len(R)
C = [r["C"] - 1 for r in R]; ph = [r["phi"] for r in R]; D = [0] + [R[i]["Delta"] for i in range(1, n)]
def cons(keyf, outf, rng):
    g = collections.defaultdict(set); cnt = collections.Counter()
    for i in rng: g[keyf(i)].add(outf(i)); cnt[keyf(i)] += 1
    return f"contexts {len(g)}, recurring {sum(1 for k in g if cnt[k] > 1)}, contradictory {sum(1 for v in g.values() if len(v) > 1)}"
print("=== 1. is C a function of the phase?  (0 contradictory = a function exists on the data)")
print("  C_n from phi_n                              :", cons(lambda i: ph[i], lambda i: C[i], range(n)))
print("  C_(n+1) from (phi_n, phi_(n+1))             :", cons(lambda i: (ph[i], ph[i + 1]), lambda i: C[i + 1], range(n - 1)))
print("  C_(n+1) from (C_n, phi_n, Delta)            :", cons(lambda i: (C[i], ph[i], D[i + 1]), lambda i: C[i + 1], range(n - 1)))
print("  C_(n+1) from (C_n, C_n-1, C_n-2, phi_n, Delta):", cons(lambda i: (C[i], C[i-1], C[i-2], ph[i], D[i + 1]), lambda i: C[i + 1], range(2, n - 1)))
print("  inside fiber phi 6 -> 2 (Sat->Tue), from (C_n, C_n-1, C_n-2):",
      cons(lambda i: (C[i], C[i-1], C[i-2]), lambda i: C[i + 1], [i for i in range(2, n - 1) if ph[i] == 6 and ph[i + 1] == 2]))
print("\n=== 2. exhaustive homomorphism / affine maps over Z_7 (exact match counts)")
b = max((sum((C[i+1] - a*C[i] - p*ph[i] - q*ph[i+1] - d) % 7 == 0 for i in range(n - 1)), (a, p, q, d)) for a, p, q, d in itertools.product(range(7), repeat=4))
print(f"  C_(n+1) = a C_n + b phi_n + c phi_(n+1) + d : best {b[0]} of {n-1}  (a,b,c,d)={b[1]}")
b = max((sum((C[i+1] - C[i] - a*D[i+1] - d) % 7 == 0 for i in range(n - 1)), (a, d)) for a in range(7) for d in range(7))
print(f"  C_(n+1) - C_n = a Delta + d                : best {b[0]} of {n-1}  (a,d)={b[1]}")
b = max((sum((C[i] - a*ph[i] - d) % 7 == 0 for i in range(n)), (a, d)) for a in range(7) for d in range(7))
print(f"  C_n = a phi_n + d                          : best {b[0]} of {n}  (a,d)={b[1]}")
T = collections.Counter((ph[i], C[i]) for i in range(n))
print("  counts of (phi_n, C_n - 1):  rows phi = 0..6 (Sun..Sat), columns C-1 = 0..6")
for p in range(7): print(f"     phi {p}: {[T[(p, c)] for c in range(7)]}")
print("\n=== 3. Hebrew calendar facts (years 5000..5999)")
print("  weekday (Sun=0) of 1 Tishri:", sorted({hebrew.new_year(y) % 7 for y in range(5000, 6000)}), " (lo ADU: never 0, 3, 5)")
print("  (year length, length mod 7):", sorted({(hebrew.year_length(y), hebrew.year_length(y) % 7) for y in range(5000, 6000)}))
print("\n=== 4. (x, C) -> (m, j) over all of D")
Dd = enumerate_D(); mm = Dd["mm"].astype(np.int64); j = Dd["j"].astype(np.int64)
code = (mm * (37 ** np.arange(8, dtype=np.int64))).sum(1) * 7 + j
print(f"  distinct (m, j): {len(np.unique(code)):,}  |D| = {N_D:,}  -> bijection: {len(np.unique(code)) == N_D} ; j range on D {int(j.min())}..{int(j.max())}")
