#!/usr/bin/env python3
"""Full-state tests requested by the reviewer.
 A. Uniqueness of (m, j) over D by exact row comparison (np.unique on the integer rows, no
    positional encoding), with the range of every coordinate of m printed.
 B. The full calendar vector omega_n for every record, from the date and hebrew.py.
 C. Exact contradiction test with the FULL state X_n = (x_n, C_n) and the full omega, at the
    reviewer's exact key (X_n, X_(n-1), X_(n-2), omega_n) -> X_(n+1), and at every coarser key
    between it and the scalar projections, so the test power (recurring contexts) is visible.
    Causal split as specified by the user: train = targets 4..1400, test = targets 1401..1748.
 D. Within-state relations: is C_n determined by x_n?  exhaustive linear forms over Z_7."""
import sys, os, collections, itertools, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records, enumerate_D, N_D
import hebrew

R = load_records(); n = len(R)
dates = [dt.date.fromisoformat(r["date"]) for r in R]

print("=== A. (x, C) -> (m, j): exact row uniqueness over all of D")
Dd = enumerate_D(); mm = Dd["mm"].astype(np.int64); jj = Dd["j"].astype(np.int64)
print(f"  m coordinate ranges over D: min {mm.min(0).tolist()}  max {mm.max(0).tolist()}")
rows = np.unique(np.c_[mm, jj], axis=0)
print(f"  distinct rows (m_0..m_7, j): {len(rows):,}   |D| = {N_D:,}   bijection: {len(rows) == N_D}")
print(f"  distinct m alone           : {len(np.unique(mm, axis=0)):,}   (Phi alone is not injective)")
del Dd, mm, jj, rows

print("\n=== B. full calendar vector omega for every record")
def omega(i):
    d = dates[i]; t = d.toordinal(); hy, hm, hd = hebrew.hebrew_from_fixed(t)
    lm = hebrew.last_month(hy)
    tishri_month = hm - 6 if hm >= 7 else hm + (lm - 6)          # Tishri = 1
    return dict(t=t, phi=t % 7, Delta=(R[i]["Delta"] if i else 0),
                g_day=d.day, g_month=d.month, g_leap=int(d.year % 4 == 0 and (d.year % 100 != 0 or d.year % 400 == 0)),
                g_400=d.year % 400, h_year=hy, h_month_nisan=hm, h_month_tishri=tishri_month, h_day=hd,
                h_adar=(1 if hm == 12 and hebrew.leap(hy) else 2 if hm == 13 else 0),
                metonic=(hy - 1) % 19 + 1, h_leap=int(hebrew.leap(hy)), h_len=hebrew.year_length(hy),
                rh_phi=hebrew.new_year(hy) % 7)
W = [omega(i) for i in range(n)]
FIELDS = [k for k in W[0] if k not in ("t", "h_year")]
print("  fields:", FIELDS)
print("  record 1748 (2026-11-07):", {k: W[-1][k] for k in FIELDS})
d49 = dt.date(2026, 11, 10); hy, hm, hd = hebrew.hebrew_from_fixed(d49.toordinal())
print(f"  target 1749 (2026-11-10): phi {d49.toordinal() % 7}, Delta 3, hebrew {hd}/{hm}/{hy} (Nisan-numbered), "
      f"year length {hebrew.year_length(hy)}, metonic {(hy-1)%19+1}, rh_phi {hebrew.new_year(hy) % 7}")
print(f"  distinct full omega vectors over the 1,748 targets: {len({tuple(W[i][k] for k in FIELDS) for i in range(1, n)})}")

print("\n=== C. contradiction test with the full state; causal split train <= 1400 < test")
X = [(tuple(r["x"]), r["C"]) for r in R]
OM = lambda i: tuple(W[i + 1][k] for k in FIELDS)                 # calendar of the step n -> n+1
SPLIT = 1400
def cons(keyf, outf, lo=2):
    g = collections.defaultdict(list)
    for i in range(lo, n - 1): g[keyf(i)].append((i + 1, outf(i)))
    rec = sum(1 for v in g.values() if len(v) > 1)
    con = sum(1 for v in g.values() if len({o for _, o in v}) > 1)
    tr = collections.defaultdict(set)
    for k, v in g.items():
        for tgt, o in v:
            if tgt <= SPLIT: tr[k].add(o)
    seen = right = 0
    for k, v in g.items():
        for tgt, o in v:
            if tgt > SPLIT and len(tr.get(k, ())) == 1:
                seen += 1; right += next(iter(tr[k])) == o
    return len(g), rec, con, seen, right
TESTS = [
 ("(X_n, X_n-1, X_n-2, omega) -> X_n+1  [reviewer's key]", lambda i: (X[i], X[i-1], X[i-2], OM(i)), lambda i: X[i+1]),
 ("(X_n, omega)               -> X_n+1", lambda i: (X[i], OM(i)), lambda i: X[i+1]),
 ("(X_n)                      -> X_n+1", lambda i: X[i], lambda i: X[i+1]),
 ("(omega)                    -> X_n+1", lambda i: OM(i), lambda i: X[i+1]),
 ("(x_n, x_n-1, x_n-2, omega) -> C_n+1", lambda i: (X[i][0], X[i-1][0], X[i-2][0], OM(i)), lambda i: X[i+1][1]),
 ("(x_n, omega)               -> C_n+1", lambda i: (X[i][0], OM(i)), lambda i: X[i+1][1]),
 ("(x_n)                      -> C_n+1", lambda i: X[i][0], lambda i: X[i+1][1]),
 ("(omega)                    -> C_n+1", lambda i: OM(i), lambda i: X[i+1][1]),
 ("(C_n, omega)               -> C_n+1", lambda i: (X[i][1], OM(i)), lambda i: X[i+1][1]),
 ("(sum x_n mod 7, C_n, omega)-> C_n+1", lambda i: (sum(X[i][0]) % 7, X[i][1], OM(i)), lambda i: X[i+1][1]),
]
print(f"  {'key -> target':54s} {'contexts':>8s} {'recurring':>9s} {'contradict':>10s} {'test seen':>9s} {'test right':>10s}")
for nm, kf, of in TESTS:
    c, rec, con, seen, right = cons(kf, of)
    print(f"  {nm:54s} {c:8d} {rec:9d} {con:10d} {seen:9d} {right:10d}")
print("  reading: 'recurring' = contexts seen at least twice; a context seen once can never contradict,")
print("  so 0 contradictions with 0 recurring contexts is consistent with every possible map (no test).")
print("  omega fields one at a time, target C_n+1, key (C_n, field):")
for k in FIELDS:
    c, rec, con, seen, right = cons(lambda i, k=k: (X[i][1], W[i + 1][k]), lambda i: X[i+1][1])
    print(f"     {k:16s} contexts {c:4d} recurring {rec:4d} contradictory {con:4d}")

print("\n=== D. is C_n determined by x_n inside the same record?")
xs = collections.defaultdict(set)
for x, c in X: xs[x].add(c)
print(f"  distinct x: {len(xs)} of {n}; x seen more than once: {sum(1 for x in xs if sum(1 for y in X if y[0]==x) > 1)};"
      f" x with two different C: {sum(1 for v in xs.values() if len(v) > 1)}")
XA = np.array([r["x"] for r in R], dtype=np.int64); CA = np.array([r["C"] - 1 for r in R])
best = (0, None)
for a in itertools.product(range(7), repeat=6):
    r = (XA @ np.array(a) - CA) % 7
    k = int(np.bincount(r, minlength=7).max())
    if k > best[0]: best = (k, a)
print(f"  best linear form  C - 1 = a . x_sorted + b (mod 7), over all 7^6 a and 7 b: {best[0]} of {n}  a = {best[1]}")
print(f"  C - 1 = sum(x) mod 7 holds on {int(((XA.sum(1) - CA) % 7 == 0).sum())} of {n}")
