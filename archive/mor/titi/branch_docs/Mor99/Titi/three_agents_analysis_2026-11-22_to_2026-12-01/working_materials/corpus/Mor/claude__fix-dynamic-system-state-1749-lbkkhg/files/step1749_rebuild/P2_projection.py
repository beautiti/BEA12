#!/usr/bin/env python3
"""P2: context-conditioned update on projections, decided by exact description lengths.
Usage: P2_projection.py [records.json]          (default s11.json)

DEVIATION from PREREG_P.md (recorded, with the reason): the pre-registered hit/miss code is not an
efficient code (it is longer than the uniform code even on its own base), so a "gain" of a keyed table
over it can come from that inefficiency.  It is replaced by the exact Krichevsky-Trofimov universal code:
   KT(k_1..k_A) = log2 G(n + A/2) - log2 G(A/2) - sum_y [log2 G(k_y + 1/2) - log2 G(1/2)]   bits,
an exact prefix-code length computed from counts (no asymptotics); every table cell pays its own
learning cost.  Second correction (found on the first run, recorded): on near-uniform data KT charges a
learning cost to a large cell while a one-observation cell costs only log2 A, so splitting into many tiny
cells looked "cheaper".  Each cell is therefore coded with 1 flag bit + min(uniform n*log2 A, KT), so every
extra cell costs at least one bit.

(i)  CONTEXT effect: does the calendar family change the law?   for every family, key, target, window:
        gain = sum_keys KT(counts in window)  -  sum_values sum_keys KT(counts in value)  -  selection
(ii) KEY effect inside one context value and window:
        gain = KT(counts ignoring key)  -  sum_keys KT(counts per key)  -  selection
selection = log2 of the number of alternatives searched in that analysis."""
import sys, os, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records
import P_contexts

LN2 = math.log(2)
def kt(c):
    c = np.asarray(c).ravel(); A = len(c); n = int(c.sum())
    if n == 0: return 0.0
    return (math.lgamma(n + A / 2) - math.lgamma(A / 2) - sum(math.lgamma(k + 0.5) - math.lgamma(0.5) for k in c)) / LN2
def code(c):
    """Cell code: 1 flag bit + the shorter of the uniform code (n*log2 A) and the KT code."""
    c = np.asarray(c).ravel(); n = int(c.sum())
    if n == 0: return 0.0
    return 1 + min(n * math.log2(len(c)), kt(c))
def kt_rows(M): return sum(code(r) for r in M if r.sum() > 0)

path = sys.argv[1] if len(sys.argv) > 1 else "s11.json"
R = load_records(path); n = len(R); T = n - 1
ctx, year = P_contexts.build(R)
C = [r["C"] for r in R]; J = [sum(1 for v in r["x"] if v < r["C"]) for r in R]
Y = sorted(set(year)); yi = {y: k for k, y in enumerate(Y)}; NY = len(Y)
WINDOWS = [(a, b) for a in range(NY) for b in range(a, NY)]
TARGETS = {"C_t+1": (lambda t: C[t + 1] - 1, 7), "j_t+1": (lambda t: J[t + 1], 7)}
KEYS = {"()": lambda t: 0, "(C_t)": lambda t: C[t], "(C_t,C_t-1)": lambda t: C[t] * 8 + C[t - 1],
        "(j_t)": lambda t: J[t], "(C_t,j_t)": lambda t: C[t] * 8 + J[t]}
FAM = [f for f in ctx if f != "all"]
print(f"records {path}: {n}; transitions {T}; Hebrew years {Y[0]}..{Y[-1]} ({len(WINDOWS)} windows)")

# count tensor per (family value, year, key, out)
def tensor(fam, keyc, K, out, A):
    vals = sorted(set(ctx[fam]), key=str); vi = {v: k for k, v in enumerate(vals)}
    cnt = np.zeros((len(vals), NY + 1, K, A), dtype=np.int64)
    for t in range(1, T): cnt[vi[ctx[fam][t]], yi[year[t]] + 1, keyc[t], out[t]] += 1
    return vals, np.cumsum(cnt, axis=1)

res_i, res_ii = [], []
sel_i = math.log2(len(FAM) * len(KEYS) * len(TARGETS) * len(WINDOWS))
for tn, (tf, A) in TARGETS.items():
    out = [tf(t) for t in range(T)]
    for kn, kf in KEYS.items():
        kv = {}; keyc = [kv.setdefault(kf(t), len(kv)) if t >= 1 else 0 for t in range(T)]; K = len(kv)
        for fam in FAM + ["all"]:
            vals, P = tensor(fam, keyc, K, out, A)
            sel_ii = math.log2(len(FAM) + 1) + math.log2(len(vals)) + math.log2(len(WINDOWS)) + math.log2(len(TARGETS)) + math.log2(len(KEYS) - 1)
            for a, b in WINDOWS:
                W = P[:, b + 1] - P[:, a]                       # values x keys x A
                if fam != "all":
                    base = kt_rows(W.sum(0)); model = sum(kt_rows(W[v]) for v in range(len(vals)))
                    res_i.append((base - model - sel_i, fam, Y[a], Y[b], tn, kn, int(W.sum())))
                if kn != "()":
                    for v in range(len(vals)):
                        Wv = W[v]; nn = int(Wv.sum())
                        if nn < 5: continue
                        g = code(Wv.sum(0)) - kt_rows(Wv) - sel_ii
                        res_ii.append((g, fam, str(vals[v]), Y[a], Y[b], tn, kn, nn))
res_i.sort(reverse=True); res_ii.sort(reverse=True)
print(f"\n=== (i) context effect: {len(res_i):,} hypotheses; positive net gain: {sum(1 for r in res_i if r[0] > 0)}")
print(f"{'net bits':>9s}  {'family':9s} {'window':11s} {'target':6s} {'key':12s} {'steps':>5s}")
for r in res_i[:12]: print(f"{r[0]:9.2f}  {r[1]:9s} {r[2]}-{r[3]} {r[4]:6s} {r[5]:12s} {r[6]:5d}")
print(f"\n=== (ii) key effect inside a context value: {len(res_ii):,} hypotheses; positive net gain: {sum(1 for r in res_ii if r[0] > 0)}")
print(f"{'net bits':>9s}  {'family':9s} {'value':22s} {'window':11s} {'target':6s} {'key':12s} {'steps':>5s}")
for r in res_ii[:12]: print(f"{r[0]:9.2f}  {r[1]:9s} {r[2][:22]:22s} {r[3]}-{r[4]} {r[5]:6s} {r[6]:12s} {r[7]:5d}")
