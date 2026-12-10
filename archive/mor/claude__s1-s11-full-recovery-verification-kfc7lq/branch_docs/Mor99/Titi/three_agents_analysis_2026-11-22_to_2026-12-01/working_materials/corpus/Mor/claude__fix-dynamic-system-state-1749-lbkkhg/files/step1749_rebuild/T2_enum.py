#!/usr/bin/env python3
"""Test 2 (pre-registered): exhaustive search of expression trees, size <= 5 nodes (<= 2 operators).
Operators + - * mod floordiv xor ; leaves = 18 inputs + constants {1,2,3,7,37}.
Bottom-up enumeration with observational equivalence on the TRAIN rows (two expressions with the
same train values are one).  An expression must be defined on every row (no division by 0, no
value outside +-2^62).  For each of 9 targets: the best train exact-match count, the expression,
and its exact-match count on the 348 TEST rows.  Zero error = all train rows and all test rows."""
import sys, os, time, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records
import hebrew

R = load_records(); n = len(R); SPLIT = 1400
dates = [dt.date.fromisoformat(r["date"]) for r in R]; H = [hebrew.hebrew_from_fixed(d.toordinal()) for d in dates]
TS = np.arange(2, n - 1); TRm = (TS + 1) <= SPLIT; TEm = ~TRm
col = lambda f: np.array([f(t) for t in TS], dtype=np.int64)
z = [r["z"] for r in R]; rk = [r["rank"] for r in R]; C = [r["C"] for r in R]; X = [r["x"] for r in R]
phi = [r["phi"] for r in R]; D = [0] + [R[i]["Delta"] for i in range(1, n)]
LEAVES = {"z_t": col(lambda t: z[t]), "z_t-1": col(lambda t: z[t-1]), "z_t-2": col(lambda t: z[t-2]),
          "rank_t": col(lambda t: rk[t]), "C_t": col(lambda t: C[t]),
          **{f"x_t{i+1}": col(lambda t, i=i: X[t][i]) for i in range(6)},
          "phi_t": col(lambda t: phi[t]), "phi_t+1": col(lambda t: phi[t+1]), "Delta": col(lambda t: D[t+1]),
          "heb_month": col(lambda t: H[t+1][1]), "heb_day": col(lambda t: H[t+1][2]),
          "metonic": col(lambda t: (H[t+1][0]-1) % 19 + 1), "heb_len": col(lambda t: hebrew.year_length(H[t+1][0])),
          **{str(c): np.full(len(TS), c, dtype=np.int64) for c in (1, 2, 3, 7, 37)}}
TARGETS = {"C_t+1": col(lambda t: C[t+1]), **{f"x_t+1,{i+1}": col(lambda t, i=i: X[t+1][i]) for i in range(6)},
           "z_t+1": col(lambda t: z[t+1]), "rank_t+1": col(lambda t: rk[t+1])}
if len(sys.argv) > 1 and sys.argv[1] == "--control":
    TARGETS = {"planted (z_t + Delta) mod 7": (LEAVES["z_t"] + LEAVES["Delta"]) % 7,
               "planted (x_t3 xor phi_t) - 2": (LEAVES["x_t3"] ^ LEAVES["phi_t"]) - 2}
LIM = 1 << 62
OPS = ["+", "-", "*", "mod", "//", "xor"]
def apply(op, a, b):
    if op in ("mod", "//") and (b == 0).any(): return None
    if op == "*":
        if (np.abs(a.astype(np.float64) * b.astype(np.float64)) >= LIM).any(): return None
        return a * b
    v = {"+": lambda: a + b, "-": lambda: a - b, "mod": lambda: np.mod(a, b), "//": lambda: np.floor_divide(a, b), "xor": lambda: a ^ b}[op]()
    if (np.abs(v) >= LIM).any(): return None
    return v

t0 = time.time()
seen = {}; levels = {1: []}
def add(level, name, v):
    k = v[TRm].tobytes()
    if k in seen: return
    seen[k] = name; levels[level].append((name, v))
for nm, v in LEAVES.items(): add(1, nm, v)
levels[3] = []
for na, a in levels[1]:
    for nb, b in levels[1]:
        for op in OPS:
            v = apply(op, a, b)
            if v is not None: add(3, f"({na} {op} {nb})", v)
levels[5] = []
for (A, B) in ((3, 1), (1, 3)):
    for na, a in levels[A]:
        for nb, b in levels[B]:
            for op in OPS:
                v = apply(op, a, b)
                if v is not None: add(5, f"({na} {op} {nb})", v)
print(f"distinct expressions (by train values): size1 {len(levels[1])}, size3 {len(levels[3])}, size5 {len(levels[5])}   ({time.time()-t0:.0f}s)")
ntr, nte = int(TRm.sum()), int(TEm.sum())
print(f"train rows {ntr}, test rows {nte}\n")
print(f"{'target':30s} {'best train':>10s} {'its test':>9s} {'#ties':>6s} {'mode-const tr/te':>17s}  expression (first among ties)")
for tn, y in TARGETS.items():
    best = -1; bexp = None; bv = None; ties = 0
    for L in (1, 3, 5):
        for nm, v in levels[L]:
            k = int((v[TRm] == y[TRm]).sum())
            if k > best: best, bexp, bv, ties = k, nm, v, 1
            elif k == best: ties += 1
    te = int((bv[TEm] == y[TEm]).sum())
    vals, cnts = np.unique(y[TRm], return_counts=True); md = vals[cnts.argmax()]
    mc = f"{int(cnts.max())}/{int((y[TEm] == md).sum())}"
    print(f"{tn:30s} {best:6d}/{ntr} {te:5d}/{nte} {ties:6d} {mc:>17s}  {bexp}")
print("  mode-const = the single most frequent train value used as a constant prediction (train count / test count)")
print(f"\nelapsed {time.time()-t0:.0f}s")
