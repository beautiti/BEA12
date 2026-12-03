#!/usr/bin/env python3
"""Computation 2: does an order-k transition map exist, component by component (CRT)?

Mathematical basis.
 * z is a bijection D -> Z_N with N = |D| = 7*C(37,6) = 2^4 * 3 * 7^2 * 11 * 17 * 37
   (rank in [0, C(37,6)), C-1 in [0,7), z = 7*rank + C-1).  Verified below.
 * CRT: Z_N = Z_16 x Z_3 x Z_49 x Z_11 x Z_17 x Z_37.  z mod 7 = C - 1 exactly.
 * If z_(n+1) = P(z_n, ..., z_(n-k+1), omega_n) with P a polynomial over Z_N (any degree),
   then for every q | N:  z_(n+1) mod q = P_q(z_n mod q, ..., omega_n)  (reduction is a ring map).
 * Over F_p every function F_p^k -> F_p is a polynomial (Lagrange interpolation), and over any
   finite Z_q a function table is the most general form. Hence:
       a map  (inputs mod q, omega) -> z_(n+1) mod q  exists on the data
       <=>  no two transitions have equal inputs and different outputs.
   A contradiction is an exact disproof (a witness pair is printed). Consistency is evidence
   only on contexts that RECUR; a context seen once tests nothing. Both counts are printed.
 * Generalisation is measured on a split fixed in advance: tables built on transitions with
   target index <= 1500, applied to target indices 1501..1748.
Controls (deterministic, no randomness): a planted order-3 map must give 0 contradictions and
full transfer; a planted order-4 dependence must give contradictions at order 3."""
import sys, os, collections, itertools, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import comb
import numpy as np
from common import load_records, N_D
import hebrew

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
fs = lambda f: " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(f.items()))

R = load_records(); n = len(R)
z = np.array([r["z"] for r in R], dtype=np.int64)
dates = [dt.date.fromisoformat(r["date"]) for r in R]
phi = [r["phi"] for r in R]; Dl = [0] + [R[i]["Delta"] for i in range(1, n)]
bad, rt, ndays = hebrew.selftest()
if bad or rt: raise AssertionError(f"hebrew calendar self-test failed: {bad} {rt}")
H = [hebrew.hebrew_from_fixed(d.toordinal()) for d in dates]

print("=== 0. the modulus")
print(f"  N = |D| = 7*C(37,6) = {N_D:,} = {fs(factor(N_D))}")
print(f"  z in [0, N) on all records: {bool((z >= 0).all() and (z < N_D).all())} ; all distinct: {len(set(z.tolist())) == n}")
print(f"  z mod 7 == C - 1 on all records: {all(r['z'] % 7 == r['C'] - 1 for r in R)}")
for lbl, v in (("16,244,296 (= |C_1749|, not |D|)", 16244296), ("8*7*290077", 8 * 7 * 290077), ("290077", 290077)):
    print(f"  {lbl:34s} = {fs(factor(v))}")
print(f"  hebrew calendar: 6 reference dates exact, round trip on {ndays:,} days exact")

SPLIT = 1500            # transition i -> i+1 belongs to train iff i < SPLIT
OMEGA = {
    "none":                         lambda i: (),
    "Delta":                        lambda i: (Dl[i + 1],),
    "phi_n":                        lambda i: (phi[i],),
    "(phi_n, Delta)":               lambda i: (phi[i], Dl[i + 1]),
    "(phi_n, Delta, greg month)":   lambda i: (phi[i], Dl[i + 1], dates[i + 1].month),
    "(phi_n, Delta, heb month)":    lambda i: (phi[i], Dl[i + 1], H[i + 1][1]),
    "(phi_n, Delta, metonic pos)":  lambda i: (phi[i], Dl[i + 1], (H[i + 1][0] - 1) % 19 + 1),
    "(phi_n, Delta, heb yr length)":lambda i: (phi[i], Dl[i + 1], hebrew.year_length(H[i + 1][0])),
    "(phi_n, Delta, heb day)":      lambda i: (phi[i], Dl[i + 1], H[i + 1][2]),
}
MODS = [2, 3, 4, 7, 8, 11, 16, 17, 37, 49]

def test(series, q, k, om, keep_witness=False):
    """series: integer array; target series[i+1] mod q from (series[i..i-k+1] mod q, omega_i)."""
    s = series % q
    g = collections.defaultdict(list)
    for i in range(k - 1, n - 1):
        g[(tuple(s[i - t] for t in range(k)), om(i))].append((i, int(s[i + 1])))
    rec = sum(1 for v in g.values() if len(v) > 1)
    con = [v for v in g.values() if len({o for _, o in v}) > 1]
    tr = {}
    for key, v in g.items():
        outs = {o for i, o in v if i < SPLIT}
        if len(outs) == 1: tr[key] = outs.pop()
        elif len(outs) > 1: tr[key] = None
    seen = right = 0
    for key, v in g.items():
        for i, o in v:
            if i >= SPLIT and tr.get(key) is not None:
                seen += 1; right += tr[key] == o
    wit = None
    if keep_witness and con:
        v = con[0]; a = v[0]
        b_ = next(p for p in v if p[1] != a[1]); wit = (a, b_)
    return len(g), rec, len(con), seen, right, wit

def table(series, label, mods=MODS, ks=(1, 2, 3), oms=OMEGA):
    print(f"\n=== {label}")
    print(f"  {'q':>3s} {'k':>2s} {'omega':30s} {'contexts':>8s} {'recurring':>9s} {'contradict':>10s} {'test seen':>9s} {'test right':>10s}")
    rows = []
    for q in mods:
        for k in ks:
            for on, om in oms.items():
                c, rec, con, seen, right, _ = test(series, q, k, om)
                rows.append((q, k, on, c, rec, con, seen, right))
                print(f"  {q:3d} {k:2d} {on:30s} {c:8d} {rec:9d} {con:10d} {seen:9d} {right:10d}")
    return rows

rows = table(z, "1. real data: z_(n+1) mod q from (z_n..z_(n-k+1) mod q, omega_n)")
cons = [r for r in rows if r[5] == 0]
print("\n  summary:")
print(f"  combinations tested: {len(rows)}")
print(f"  with >= 1 contradiction (map disproved on the data): {len(rows) - len(cons)}")
print(f"  with 0 contradictions: {len(cons)}")
for r in cons:
    print(f"     q={r[0]} k={r[1]} omega={r[2]} : contexts {r[3]}, recurring {r[4]}, test seen {r[6]}, right {r[7]}")

print("\n=== 2. explicit witnesses (q = 7, i.e. the component C; order 3)")
for on in ("(phi_n, Delta)", "(phi_n, Delta, heb month)"):
    c, rec, con, seen, right, wit = test(z, 7, 3, OMEGA[on], keep_witness=True)
    if wit:
        (i, oi), (j, oj) = wit
        print(f"  omega={on}: transitions {i}->{i+1} ({R[i+1]['date']}) and {j}->{j+1} ({R[j+1]['date']})")
        print(f"     same inputs (z mod 7 at n, n-1, n-2) = {tuple(int(z[i-t] % 7) for t in range(3))}, same omega {OMEGA[on](i)}")
        print(f"     outputs differ: {oi} vs {oj}   => no map of these inputs exists")

print("\n=== 3. controls (deterministic)")
pos = z.copy() % 7
for i in range(2, n - 1):
    pos[i + 1] = (3 * pos[i] * pos[i - 1] + pos[i - 2] ** 2 + phi[i] + Dl[i + 1]) % 7
c, rec, con, seen, right, _ = test(pos, 7, 3, OMEGA["(phi_n, Delta)"])
print(f"  planted order-3 map over F_7 with omega=(phi,Delta): contradictions {con}, recurring {rec},"
      f" test right {right}/{seen}  -> PASS={con == 0 and seen > 0 and right == seen}")
neg = z.copy() % 7
for i in range(3, n - 1):
    neg[i + 1] = (neg[i] + 2 * (z[i - 3] % 7) + phi[i]) % 7          # depends on lag 4, from the real series
c, rec, con, seen, right, _ = test(neg, 7, 3, OMEGA["(phi_n, Delta)"])
print(f"  planted order-4 dependence, tested at order 3: contradictions {con} of {rec} recurring"
      f"  -> PASS={con > 0}")
