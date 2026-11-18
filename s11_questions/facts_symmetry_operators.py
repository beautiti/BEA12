"""Exact facts for: symmetry group of the simplex, coding invariance, identities vs conservation laws, linear/affine operators.
Usage: python3 -I facts_symmetry_operators.py   (pure enumeration; no data)"""
import itertools, math
import numpy as np
from math import comb
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64)
def slack(X): return np.column_stack([X[:, 0] - 1] + [X[:, i+1] - X[:, i] - 1 for i in range(5)] + [37 - X[:, 5]])
S = slack(X)
print("[A] every x maps to s >= 0 with sum s = 31:", bool((S >= 0).all() and (S.sum(1) == 31).all()), "| points:", len(S), "= C(37,6):", len(S) == comb(37, 6))
# S7 acts on slack coordinates: maps the lattice-point set onto itself
Sset = set(map(tuple, S)); ok = True
for p in itertools.permutations(range(7)):
    if p == tuple(range(7)): continue
    T = S[:, list(p)]
    if not set(map(tuple, T[:2000])) <= Sset: ok = False; break
print("[B] every permutation of the 7 slack coordinates maps simplex lattice points to simplex lattice points (checked on 2000 points x 5039 perms):", ok)
# mu in slack coordinates = reversal of s ; rank(mu x) = 186 - rank(x)
MU = 38 - X[:, ::-1]
print("[C] S(mu x) = reverse(S(x)) on all of Delta:", bool((slack(MU) == S[:, ::-1]).all()))
rk = (X - np.arange(1, 7)).sum(1); rkm = (MU - np.arange(1, 7)).sum(1)
print("    rank(mu x) = 186 - rank(x) on all of Delta:", bool((rkm == 186 - rk).all()))
# small analogue: which permutations of slack coordinates preserve / reverse the componentwise order on x?
n, k = 7, 3                     # 3-subsets of [7]: slack has k+1 = 4 coordinates, sum n-k = 4
Y = list(itertools.combinations(range(1, n + 1), k))
def sl(x): return (x[0]-1,) + tuple(x[i+1]-x[i]-1 for i in range(k-1)) + (n - x[-1],)
inv = {sl(x): x for x in Y}
leq = lambda a, b: all(i <= j for i, j in zip(a, b))
pres, rev = [], []
for p in itertools.permutations(range(k + 1)):
    f = {x: inv[tuple(sl(x)[i] for i in p)] for x in Y}
    if all(leq(f[a], f[b]) == leq(a, b) for a in Y for b in Y): pres.append(p)
    if all(leq(f[b], f[a]) == leq(a, b) for a in Y for b in Y): rev.append(p)
print(f"[D] analogue 3-subsets of [7]: slack permutations that preserve the lattice order: {pres}; that reverse it: {rev}")
# element orders
def orders_S(m):
    o = set()
    for p in itertools.permutations(range(m)):
        seen, cyc = set(), []
        for i in range(m):
            if i in seen: continue
            j, L = i, 0
            while j not in seen: seen.add(j); j = p[j]; L += 1
            cyc.append(L)
        o.add(math.lcm(*cyc))
    return sorted(o)
def orders_AGL(p):
    o = set()
    for a in range(1, p):
        for b in range(p):
            x, k2 = 1, 0
            # order of x -> a x + b
            f = lambda v: (a * v + b) % p
            k2 = 1; perm = [f(v) for v in range(p)]; cur = perm[:]
            while cur != list(range(p)): cur = [perm[v] for v in cur]; k2 += 1
            o.add(k2)
    return sorted(o)
oS7, oA7, oA37 = orders_S(7), orders_AGL(7), orders_AGL(37)
print("[E] element orders: S7", oS7, "| AGL(1,7)", oA7, "| AGL(1,37)", oA37)
best = max(math.lcm(a, b) for a in oS7 for b in oS7 + oA7)
best37 = max(math.lcm(a, b) for a in oA37 for b in oS7 + oA7)
print(f"    largest orbit of (S7 on s) x (S7 or AGL(1,7) on c): {best} states; of (AGL(1,37) on elements) x (same on c): {best37} states")
print("    distinct states observed in S11: 1749 (facts_identifiability_output.txt)")
# [F] linear integer maps on slack coordinates that keep the simplex for every state are 0/1 column-stochastic
#     matrices, i.e. s'_j = sum_{i: phi(i)=j} s_i for some phi: [7] -> [7]. The orbit of s visits at most
#     (number of distinct powers phi^k) states. Exhaustive over all 7^7 maps phi:
best_powers, best_idx, best_per = 0, 0, 0
for phi in itertools.product(range(7), repeat=7):
    seen = {}; cur = phi; k = 1
    while cur not in seen:
        seen[cur] = k; cur = tuple(phi[c] for c in cur); k += 1
    idx = seen[cur] - 1; per = k - seen[cur]
    best_powers = max(best_powers, len(seen)); best_idx = max(best_idx, idx); best_per = max(best_per, per)
print(f"[F] maps phi:[7]->[7]: max distinct powers = {best_powers}; max pre-period = {best_idx}; max period = {best_per}")
print(f"    pair (phi on s, psi on c): distinct states on an orbit <= max pre-period + lcm(periods) <= {best_idx} + 84 = {best_idx + 84}")
