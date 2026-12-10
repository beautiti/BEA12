#!/usr/bin/env python3
"""Independent examiner checks (written from scratch; does not import the agent's code)."""
import sys, datetime, itertools, math
from math import comb
from fractions import Fraction
from decimal import Decimal, getcontext
import numpy as np
import openpyxl

XLSX, SEGS = sys.argv[1], sys.argv[2]
N, K = 37, 7
CN = comb(N, 6)

# ---------- independent parser ----------
def to_int(v):
    if isinstance(v, (int, float)): return int(v)
    return int(str(v).strip())
def to_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    d, m, y = str(v).strip().split("/")
    return datetime.date(int(y), int(m), int(d))
wb = openpyxl.load_workbook(XLSX, data_only=True, read_only=True)
ws = wb.worksheets[0]
rows = []
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0] is None: continue
    rows.append((to_int(r[0]), to_date(r[1]), [to_int(v) for v in r[2:8]], to_int(r[8])))
s11 = sorted([r for r in rows if datetime.date(2011, 3, 5) <= r[1] <= datetime.date(2026, 11, 7)], key=lambda r: (r[1], r[0]))
w328 = sorted([r for r in rows if 3649 <= r[0] <= 3976], key=lambda r: (r[1], r[0]))
def colex(x): return sum(comb(x[k] - 1, k + 1) for k in range(6))
def zval(r): return K * colex(r[2]) + r[3] - 1
print("rows", len(rows), "S11", len(s11), "W328", len(w328))

# ---------- (A) independent recomputation of disputed values ----------
print("\n=== (A) disputed values, independent recomputation ===")
f = Fraction(31 ** 6, math.factorial(6))
print("Vol = 31^6/6! =", f, "=", f"{float(f):.12f}")
print("#Delta with Q>23 = C(14,6) =", comb(14, 6), " (C(13,6) =", comb(13, 6), ")")
cnt = sum(1 for c in itertools.combinations(range(1, 38), 6) if c[0] > 23)
print("  by enumeration:", cnt)
rs = np.array([sum(r[2]) for r in s11], float)
print(f"S11 row sum mean={rs.mean():.10f} std0={rs.std():.10f} std1={rs.std(ddof=1):.10f}")
getcontext().prec = 50
L2 = lambda n: Decimal(n).ln() / Decimal(2).ln()
a, b, c, d = L2(CN), L2(7), L2(7 * CN), 6 * L2(37)
print(f"log2 C(37,6)={a:.10f} log2 7={b:.10f} log2|D|={c:.10f} 6log2 37={d:.10f} sum={d+b:.10f} diff={d+b-c:.10f}")
p = Decimal(16242324) / Decimal(16273488) * 100
print(f"E7 pass% = {p:.8f}")
z = np.array([zval(r) for r in s11], float); dz = np.diff(z)
print(f"S11 Corr(dz_t,dz_t+1) = {np.corrcoef(dz[:-1], dz[1:])[0,1]:.10f}")
zw = np.array([zval(r) for r in w328], float); dzw = np.diff(zw)
print(f"W328 Corr(dz_t,dz_t+1) = {np.corrcoef(dzw[:-1], dzw[1:])[0,1]:.10f}")
v = np.array([2, 17, 19, 21, 26, 31])
print("38-x:", sorted((38 - v).tolist()), " 39-x:", sorted((39 - v).tolist()))

# ---------- (4) Mobius: recursion vs claimed vs corrected formula on the same 1866 intervals ----------
print("\n=== (4) Mobius function ===")
def in_delta(w): return w[0] >= 1 and w[5] <= N and all(w[i] < w[i + 1] for i in range(5))
def mobius_rec(x, y):
    el = [w for w in itertools.product(*[range(x[k], y[k] + 1) for k in range(6)]) if in_delta(w)]
    el.sort(key=sum)
    mu = {}
    for w in el:
        if w == x: mu[w] = 1; continue
        mu[w] = -sum(mu[u] for u in mu if all(u[k] <= w[k] for k in range(6)))
    return mu[y], len(el)
bases = [(1, 2, 3, 4, 5, 6), (5, 6, 7, 8, 9, 10), (3, 4, 10, 11, 20, 21), (1, 4, 7, 10, 13, 16),
         (2, 17, 19, 21, 26, 31), (10, 11, 12, 20, 25, 30), (30, 31, 32, 33, 34, 35)]
tested = dis_claim = dis_corr = 0
nonzero_rec = 0
for x in bases:
    for dd in itertools.product((0, 1, 2), repeat=6):
        y = tuple(x[k] + dd[k] for k in range(6))
        if not in_delta(y): continue
        m, _ = mobius_rec(x, y)
        claim = (-1) ** sum(dd) if all(t in (0, 1) for t in dd) else 0
        S = [k for k in range(6) if dd[k] == 1]
        ok = all(t in (0, 1) for t in dd) and all(in_delta(tuple(x[j] + (j == k) for j in range(6))) for k in S)
        corr = (-1) ** len(S) if ok else 0
        tested += 1; dis_claim += (m != claim); dis_corr += (m != corr); nonzero_rec += (m != 0)
print("intervals tested =", tested, "; disagreements: claimed formula =", dis_claim, "; corrected formula =", dis_corr,
      "; intervals with mu != 0 =", nonzero_rec)

# ---------- (5) dual rank over all Delta ----------
print("\n=== (5) dual rank ===")
D = np.array(list(itertools.combinations(range(1, N + 1), 6)), dtype=np.int64)   # lexicographic order
lex = np.arange(len(D), dtype=np.int64)
tabs = [np.array([comb(c, k + 1) for c in range(0, 40)], dtype=np.int64) for k in range(6)]
def colex_np(X): return sum(tabs[k][X[:, k] - 1] for k in range(6))
R = colex_np(D)
M = 38 - D[:, ::-1]
RM = colex_np(M)
print("|Delta| =", len(D))
print("claimed  rank(mu x) == C-1 - colex(x):", int((RM == CN - 1 - R).sum()), "holds")
print("corrected rank(mu x) == C-1 - lex(x):  ", int((RM == CN - 1 - lex).sum()), "holds")
enc = lambda X: sum(X[:, k] * (64 ** (5 - k)) for k in range(6))
keyD = enc(D); assert np.all(np.diff(keyD) > 0)
lexM = np.searchsorted(keyD, enc(M))
print("symmetric form lex(mu x) == C-1 - colex(x): ", int((lexM == CN - 1 - R).sum()), "holds")

# ---------- (6) autocorrelation identities ----------
print("\n=== (6) ACF of z and identities ===")
def acf(x, k):
    x = x - x.mean(); return float((x[:-k] * x[k:]).sum() / (x * x).sum())
def report(lab, zz):
    dz = np.diff(zz); d2 = zz[2:] - 2 * zz[1:-1] + zz[:-2]
    r1, r2 = acf(zz, 1), acf(zz, 2)
    obs1 = np.corrcoef(zz[:-1], dz)[0, 1]; obs2 = np.corrcoef(dz[:-1], dz[1:])[0, 1]; obs3 = np.corrcoef(zz[1:-1], d2)[0, 1]
    p1 = -math.sqrt((1 - r1) / 2); p2 = (2 * r1 - r2 - 1) / (2 * (1 - r1)); p3 = 2 * (r1 - 1) / math.sqrt(6 - 8 * r1 + 2 * r2)
    print(f"{lab}: n={len(zz)} rho1={r1:.6f} rho2={r2:.6f}")
    print(f"   Corr(z,dz):    observed {obs1:.6f}  identity {p1:.6f}  diff {obs1-p1:+.6f}")
    print(f"   Corr(dz,dz+1): observed {obs2:.6f}  identity {p2:.6f}  diff {obs2-p2:+.6f}")
    print(f"   Corr(z,d2z):   observed {obs3:.6f}  identity {p3:.6f}  diff {obs3-p3:+.6f}")
    print(f"   mean dz = {dz.mean():.6f} ; (z_last-z_first)/(n-1) = {(zz[-1]-zz[0])/(len(zz)-1):.6f}")
report("S11 chrono", z)
report("W328 chrono", zw)
report("W328 reverse", zw[::-1].copy())
