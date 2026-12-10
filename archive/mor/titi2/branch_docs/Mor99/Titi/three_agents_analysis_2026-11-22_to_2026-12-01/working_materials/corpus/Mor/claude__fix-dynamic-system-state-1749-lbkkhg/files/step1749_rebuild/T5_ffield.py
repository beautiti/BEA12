#!/usr/bin/env python3
"""Test 5 (pre-registered): exact sparse identification over finite fields (SINDy without rounding).
For a library Theta of monomials (degree <= 2) of features over F_p, solve Theta w = y exactly by
Gaussian elimination mod p on the TRAIN rows (target index <= 1400).
Theorem: if the full system is inconsistent, no sparse subset of columns (2-5 terms or any number)
is consistent either, because a sparse solution is a solution of the full system.
Reported: columns, rank, consistency, and the first train row at which consistency breaks
(rows are added in time order).  If consistent: unique predictions on test rows, and accuracy."""
import sys, os, datetime as dt, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records
import hebrew

R = load_records(); n = len(R); SPLIT = 1400
dates = [dt.date.fromisoformat(r["date"]) for r in R]; H = [hebrew.hebrew_from_fixed(d.toordinal()) for d in dates]
C = [r["C"] for r in R]; phi = [r["phi"] for r in R]; D = [0] + [R[i]["Delta"] for i in range(1, n)]
XS = [r["x"] for r in R]; z = [r["z"] for r in R]
TS = list(range(2, n - 1))                                  # transitions with a 3-step window
TR = [t for t in TS if t + 1 <= SPLIT]; TE = [t for t in TS if t + 1 > SPLIT]

def library(F, deg2_cols=None):
    """F: rows x k feature matrix (ints). Returns [1, F, all products F_i F_j (i<=j)]."""
    cols = [np.ones(len(F), dtype=np.int64)] + [F[:, i] for i in range(F.shape[1])]
    idx = range(F.shape[1]) if deg2_cols is None else deg2_cols
    for i, j in itertools.combinations_with_replacement(idx, 2): cols.append(F[:, i] * F[:, j])
    return np.stack(cols, 1)

class Echelon:
    """Incremental row echelon basis over F_p for augmented rows [a | y]."""
    def __init__(s, p, ncol): s.p = p; s.rows = {}; s.ncol = ncol
    def reduce(s, v):
        v = v % s.p
        for piv, r in s.rows.items():
            if v[piv]: v = (v - v[piv] * r) % s.p
        return v
    def add(s, v):
        v = s.reduce(v); nz = np.flatnonzero(v[:s.ncol])
        if len(nz) == 0: return v[s.ncol] == 0            # False -> inconsistent row
        piv = nz[0]; v = v * pow(int(v[piv]), -1, s.p) % s.p
        for k in list(s.rows):
            r = s.rows[k]
            if r[piv]: s.rows[k] = (r - r[piv] * v) % s.p
        s.rows[piv] = v; return True
    def predict(s, a):
        """Unique value of a.w on the solution set, or None if a is not in the row space."""
        v = np.r_[a % s.p, 0]; v = s.reduce(v)
        if np.any(v[:s.ncol]): return None
        return (-v[s.ncol]) % s.p

def run(label, Theta, y, p):
    rowpos = {t: i for i, t in enumerate(TS)}
    E = Echelon(p, Theta.shape[1]); broke = None
    for k, t in enumerate(TR):
        ok = E.add(np.r_[Theta[rowpos[t]], y[rowpos[t]]].astype(np.int64))
        if not ok and broke is None: broke = k + 1
    rank = len(E.rows)
    if broke is not None:
        print(f"  {label:44s} cols {Theta.shape[1]:4d} rank {rank:4d}  INCONSISTENT ; first contradiction at train row {broke} of {len(TR)}")
        return False
    seen = right = 0
    for t in TE:
        pv = E.predict(Theta[rowpos[t]].astype(np.int64))
        if pv is not None: seen += 1; right += pv == y[rowpos[t]] % p
    print(f"  {label:44s} cols {Theta.shape[1]:4d} rank {rank:4d}  consistent on {len(TR)} train rows ; test: determined {seen}, correct {right} of {len(TE)}")
    return True

def g(t, f): return f(t)
print(f"train rows {len(TR)} (targets 3..{SPLIT}) ; test rows {len(TE)}")

print("\n=== F_7 : target C_(t+1) - 1")
F7 = np.array([[C[t]-1, C[t-1]-1, C[t-2]-1, phi[t], phi[t+1], D[t+1] % 7] + [v % 7 for v in XS[t]] +
               [H[t+1][1] % 7, H[t+1][2] % 7, ((H[t+1][0]-1) % 19 + 1) % 7, hebrew.year_length(H[t+1][0]) % 7,
                hebrew.new_year(H[t+1][0]) % 7, dates[t+1].day % 7, dates[t+1].month % 7] for t in TS], dtype=np.int64)
y7 = np.array([C[t+1]-1 for t in TS], dtype=np.int64)
run("degree 1, 19 features", library(F7, deg2_cols=[]), y7, 7)
run("degree <= 2, 19 features", library(F7), y7, 7)

print("\n=== F_37 : targets x_(t+1),i - 1  (sorted coordinates)")
F37 = np.array([[v - 1 for v in XS[t]] + [v - 1 for v in XS[t-1]] +
                [C[t], phi[t], phi[t+1], D[t+1], H[t+1][1], H[t+1][2], (H[t+1][0]-1) % 19 + 1, dates[t+1].day, dates[t+1].month]
                for t in TS], dtype=np.int64) % 37
for i in range(6):
    y = np.array([XS[t+1][i] - 1 for t in TS], dtype=np.int64)
    run(f"x_(t+1),{i+1}  degree <= 2, 21 features", library(F37), y, 37)

print("\n=== F_2 (XOR) : the 24 bits of z_(t+1)   (|D| < 2^24)")
bits = lambda v, k: [(v >> b) & 1 for b in range(k)]
F2a = np.array([bits(z[t], 24) + bits(z[t-1], 24) + bits(z[t-2], 24) + bits(phi[t], 3) + bits(phi[t+1], 3) + bits(D[t+1], 6) for t in TS], dtype=np.int64)
F2b = np.array([bits(z[t], 24) for t in TS], dtype=np.int64)
cons1 = cons2 = 0
for b in range(24):
    y = np.array([(z[t+1] >> b) & 1 for t in TS], dtype=np.int64)
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        c1 = run("", library(F2a, deg2_cols=[]), y, 2); c2 = run("", library(F2b), y, 2)
    cons1 += c1; cons2 += c2
    if b in (0, 1, 12, 23): print(f"  bit {b:2d}:" + buf.getvalue().replace("\n  ", "\n          ").rstrip())
print(f"  bits with a consistent XOR-affine law (85 cols: z_t, z_t-1, z_t-2, phi, Delta bits): {cons1} of 24")
print(f"  bits with a consistent degree-2 law on the bits of z_t (301 cols)                : {cons2} of 24")

print("\n=== controls (planted laws inside each library)")
yp = (3 * F7[:, 0] * F7[:, 3] + F7[:, 4] + 2 * F7[:, 7] + 5) % 7
run("planted F_7 quadratic", library(F7), yp, 7)
yp = (F37[:, 0] * F37[:, 12] + 5 * F37[:, 6] + 11) % 37
run("planted F_37 quadratic", library(F37), yp, 37)
yp = (F2a[:, 3] ^ F2a[:, 30] ^ F2a[:, 72] ^ 1)
run("planted F_2 XOR-affine", library(F2a, deg2_cols=[]), yp, 2)
