#!/usr/bin/env python3
"""Explicit transition operators F(X_n, omega_n) -> X_(n+1), counted exactly over the 1,748 steps.
Each hypothesis class is tested in two ways:
  (i)  class level: on how many transitions does SOME member of the class map X_n to X_(n+1)?
       If that count is small, no assignment of members to omega-fibers can explain the series.
  (ii) fiber level: inside each omega-fiber, the best single member and how many of the fiber's
       transitions it explains (k / size), plus train (target <= 1400) -> test (target > 1400).
Classes:
  H1  permutation of the gap coordinates m (sigma in S_8)
  H2  reflection of m_n in a facet hyperplane of P128 (all 128 facets)
  H3  rotation of x on Z_37:  x_(n+1) = x_n + s (mod 37)
  H4  affine map of x on the field F_37:  x_(n+1) = a*x_n + s (mod 37), a != 0
  H5  affine map of z on Z_N per fiber:  z_(n+1) = a*z_n + b (mod N), N = |D|
  H6  affine map of rank on Z_M per fiber: rank_(n+1) = a*rank_n + b (mod M), M = C(37,6)
  H7  step vector v_n as a function of structural features (A(m_n), j_n, C_n) and an omega field
Labels of x use 0..36 (value - 1) for the arithmetic on Z_37."""
import sys, os, collections, itertools, datetime as dt
from math import gcd, comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records, load_facets, mvec, N_D
import hebrew

R = load_records(); n = len(R); T = n - 1; SPLIT = 1400
A, b, _ = load_facets()
M = np.array([mvec(r["x"], r["C"]) for r in R], dtype=np.int64)
X = [frozenset(v - 1 for v in r["x"]) for r in R]
z = [r["z"] for r in R]; rk = [r["rank"] for r in R]; Cs = [r["C"] for r in R]
js = [sum(1 for v in r["x"] if v < r["C"]) for r in R]
dates = [dt.date.fromisoformat(r["date"]) for r in R]; H = [hebrew.hebrew_from_fixed(d.toordinal()) for d in dates]
phi = [r["phi"] for r in R]; D = [0] + [R[i]["Delta"] for i in range(1, n)]
act = [tuple(np.flatnonzero((b - A @ M[i, :7]) == 0).tolist()) for i in range(n)]
FIB = {
    "(phi_n, Delta)":           lambda i: (phi[i], D[i + 1]),
    "(phi_n, Delta, heb month)": lambda i: (phi[i], D[i + 1], H[i + 1][1]),
    "(phi_n, Delta, metonic)":   lambda i: (phi[i], D[i + 1], (H[i + 1][0] - 1) % 19 + 1),
    "(phi_n, Delta, heb len)":   lambda i: (phi[i], D[i + 1], hebrew.year_length(H[i + 1][0])),
    "(phi_n, Delta, rh weekday)":lambda i: (phi[i], D[i + 1], hebrew.new_year(H[i + 1][0]) % 7),
}

def members_H1(i):
    a, c = M[i], M[i + 1]
    return {"perm"} if sorted(a.tolist()) == sorted(c.tolist()) else set()
def members_H2(i):
    out = set(); m = M[i, :7].astype(np.int64)
    for r in range(128):
        a = A[r]; s = int(a @ a); t = int(a @ m) - int(b[r])
        if (2 * t) % s: continue
        img = m - (2 * t // s) * a
        full = np.r_[img, 36 - img.sum()]
        if (full == M[i + 1]).all(): out.add(r)
    return out
def members_H3(i):
    return {s for s in range(37) if frozenset((v + s) % 37 for v in X[i]) == X[i + 1]}
def members_H4(i):
    return {(a, s) for a in range(1, 37) for s in range(37) if frozenset((a * v + s) % 37 for v in X[i]) == X[i + 1]}

print(f"transitions {T}; train = targets <= {SPLIT}, test = targets > {SPLIT}")
print("\n=== (i) class level: transitions explained by at least one member of the class")
CLS = {"H1 permutation of m (S_8)": members_H1, "H2 reflection in a P128 facet": members_H2,
       "H3 rotation of x on Z_37": members_H3, "H4 affine map of x on F_37": members_H4}
MEM = {}
for nm, f in CLS.items():
    MEM[nm] = [f(i) for i in range(T)]
    k = sum(1 for s in MEM[nm] if s)
    print(f"  {nm:32s} {k:5d} of {T}")

print("\n=== (ii) fiber level for H5 / H6: one affine map per fiber, exact over the fiber")
def affine_fit(pairs, N):
    """All (a, b) mod N with y = a*x + b on every pair; returns the set (may be large) or empty."""
    if len(pairs) < 2: return None
    (x0, y0) = pairs[0]
    sols = None
    for (x1, y1) in pairs[1:]:
        d = (x1 - x0) % N; e = (y1 - y0) % N; g = gcd(d, N)
        if e % g: return set()
        if g <= 64:
            a0 = (e // g) * pow(d // g, -1, N // g) % (N // g) if g < N else 0
            cand = {(a0 + k * (N // g)) % N for k in range(g)}
            sols = cand if sols is None else sols & cand
            break
    if sols is None: return None                       # every difference shares a large factor with N
    return {(a, (y0 - a * x0) % N) for a in sols if all((a * x + (y0 - a * x0) - y) % N == 0 for x, y in pairs)}
for lbl, seq, N in (("H5 z mod |D|", z, N_D), ("H6 rank mod C(37,6)", rk, comb(37, 6))):
    for fn, f in FIB.items():
        fib = collections.defaultdict(list)
        for i in range(T): fib[f(i)].append(i)
        tested = exact = undecided = 0
        for c, ix in fib.items():
            if len(ix) < 3: continue
            tested += 1
            s = affine_fit([(seq[i], seq[i + 1]) for i in ix], N)
            if s is None: undecided += 1
            elif s: exact += 1
        print(f"  {lbl:20s} {fn:28s} fibers with >=3 steps {tested:4d} ; with an exact affine map {exact:3d} ; undecidable {undecided}")

print("\n=== (ii) fiber level for H1-H4: best single member per fiber (k of fiber size), train -> test")
for nm in CLS:
    for fn, f in FIB.items():
        fib = collections.defaultdict(list)
        for i in range(T): fib[f(i)].append(i)
        tot_best = tot = test_seen = test_right = 0
        for c, ix in fib.items():
            cnt = collections.Counter(m for i in ix if i + 1 <= SPLIT for m in MEM[nm][i])
            best = cnt.most_common(1)[0] if cnt else (None, 0)
            tot += len(ix); tot_best += max([sum(1 for i in ix if m in MEM[nm][i]) for m in cnt] or [0])
            if best[0] is not None:
                for i in ix:
                    if i + 1 > SPLIT: test_seen += 1; test_right += best[0] in MEM[nm][i]
        print(f"  {nm:32s} {fn:28s} best-member coverage {tot_best:4d} of {tot} ; test right {test_right} of {test_seen}")

print("\n=== H7: step vector v_n as a function of structural features (exact contradiction test)")
V = [tuple((M[i + 1] - M[i]).tolist()) for i in range(T)]
KEYS = {"(A(m_n))": lambda i: act[i], "(j_n, C_n)": lambda i: (js[i], Cs[i]),
        "(A(m_n), j_n, C_n)": lambda i: (act[i], js[i], Cs[i]),
        "(A(m_n), j_n, C_n, phi_n, Delta)": lambda i: (act[i], js[i], Cs[i], phi[i], D[i + 1]),
        "(j_n, C_n, phi_n, Delta, heb month)": lambda i: (js[i], Cs[i], phi[i], D[i + 1], H[i + 1][1])}
print(f"  distinct step vectors v_n: {len(set(V))} of {T}")
for kn, kf in KEYS.items():
    g = collections.defaultdict(list)
    for i in range(T): g[kf(i)].append(V[i])
    rec = sum(1 for v in g.values() if len(v) > 1); con = sum(1 for v in g.values() if len(set(v)) > 1)
    print(f"  {kn:38s} contexts {len(g):5d} recurring {rec:5d} contradictory {con:5d}")

print("\n=== controls (deterministic, planted)")
X0 = X[0]; img = frozenset((3 * v + 7) % 37 for v in X0)
saved = X[1]; X[1] = img
print(f"  H4 recovers planted x -> 3x+7 (mod 37) on one step: {(3, 7) in members_H4(0)}")
X[1] = saved
pairs = [(z[i], (123457 * z[i] + 98765) % N_D) for i in range(0, 40)]
print(f"  H5 recovers planted z -> 123457 z + 98765 (mod |D|) from 40 real z: {(123457, 98765) in (affine_fit(pairs, N_D) or set())}")
m0 = M[0, :7].copy(); r = 1; a = A[r]; s = int(a @ a); t = int(a @ m0) - int(b[r])
print(f"  H2 reflection formula: facet {r} normal {a.tolist()} ; 2t/|a|^2 integral for m_0: {(2*t) % s == 0}")
