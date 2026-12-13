"""Shared exact helpers for the examiner's recomputation (written from scratch)."""
import sys, os, datetime, itertools, json
from math import comb
from fractions import Fraction as Fr
from decimal import Decimal, getcontext, ROUND_DOWN
import numpy as np
import openpyxl

getcontext().prec = 130
N, K = 37, 7
CN = comb(N, 6)
ND = K * CN

def d50(x):
    """Decimal string truncated (toward zero) to 50 digits after the point. x: Fraction|int|Decimal."""
    if isinstance(x, (int, Fr)):
        x = Fr(x); v = Decimal(x.numerator) / Decimal(x.denominator)
    else:
        v = x
    out = format(v.quantize(Decimal(1).scaleb(-50), rounding=ROUND_DOWN), "f")
    if out.startswith("-") and set(out[1:]) <= set("0."): out = out[1:]      # truncated negative zero -> 0.000...
    return out

def dsqrt(fr):
    fr = Fr(fr); return (Decimal(fr.numerator) / Decimal(fr.denominator)).sqrt()

def fstr(fr):
    fr = Fr(fr); return str(fr.numerator) if fr.denominator == 1 else f"{fr.numerator}/{fr.denominator}"

class Store:
    def __init__(self, path):
        self.path = path; self.d = {}
    def put(self, key, value, kind, how=""):
        if key in self.d and self.d[key]["value"] != value:
            raise RuntimeError(f"CONTRADICTION on {key}: {self.d[key]['value']} vs {value}")
        self.d[key] = dict(value=value, kind=kind, how=how)
        s = str(value); print(f"[{kind}] {key} = {s if len(s) < 400 else s[:400] + ' ...'}")
    def save(self):
        json.dump(self.d, open(self.path, "w"), ensure_ascii=False, indent=1, default=str)

def as_int(v):
    if isinstance(v, bool): raise ValueError(v)
    if isinstance(v, int): return v
    if isinstance(v, float):
        if v != int(v): raise ValueError(v)
        return int(v)
    s = str(v).strip()
    if not s.lstrip("+-").isdigit(): raise ValueError(repr(v))
    return int(s)

def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    d, m, y = str(v).strip().split("/")          # dd/mm/yyyy proven in stage 0
    return datetime.date(int(y), int(m), int(d))

def load(xlsx):
    wb = openpyxl.load_workbook(xlsx, data_only=True)
    raw = [r for r in list(wb.worksheets[0].iter_rows(values_only=True))[1:] if any(v is not None for v in r)]
    rows = [dict(id=as_int(r[0]), date=as_date(r[1]), x=[as_int(v) for v in r[2:8]], abc=as_int(r[8])) for r in raw]
    chron = sorted(rows, key=lambda r: (r["date"], r["id"]))
    last_gt7 = max(t for t, r in enumerate(chron) if r["abc"] > 7)
    s11 = chron[last_gt7 + 1:]                       # model-free definition (stage 0)
    w328 = sorted([r for r in rows if 3649 <= r["id"] <= 3976], key=lambda r: (r["date"], r["id"]))
    return rows, chron, s11, w328

def enum_delta():
    it = itertools.chain.from_iterable(itertools.combinations(range(1, N + 1), 6))
    return np.fromiter(it, dtype=np.int64).reshape(-1, 6)   # lexicographic order

TABS = [np.array([comb(c, k + 1) for c in range(0, 64)], dtype=np.int64) for k in range(6)]
def colex_np(X):
    X = np.asarray(X, dtype=np.int64); return sum(TABS[k][X[:, k] - 1] for k in range(6))
def colex(x): return sum(comb(int(x[k]) - 1, k + 1) for k in range(6))

def in_delta_np(X):
    X = np.asarray(X); return (X[:, 0] >= 1) & (X[:, 5] <= N) & (np.diff(X, axis=1) >= 1).all(1)

A_GAP = np.array([[1, 0, 0, 0, 0, 0], [-1, 1, 0, 0, 0, 0], [0, -1, 1, 0, 0, 0], [0, 0, -1, 1, 0, 0],
                  [0, 0, 0, -1, 1, 0], [0, 0, 0, 0, -1, 1], [0, 0, 0, 0, 0, -1]], dtype=np.int64)
B_GAP = np.array([-1, 0, 0, 0, 0, 0, 37], dtype=np.int64)
B_SLACK = np.array([-1, -1, -1, -1, -1, -1, 37], dtype=np.int64)
def G_np(X): return np.asarray(X, dtype=np.int64) @ A_GAP.T + B_GAP
def S_np(X): return np.asarray(X, dtype=np.int64) @ A_GAP.T + B_SLACK

# ---------- exact statistics ----------
def mean(v): v = [int(t) for t in v]; return Fr(sum(v), len(v))
def var(v, ddof):
    v = [int(t) for t in v]; n = len(v); s = sum(v); ss = sum(t * t for t in v)
    return Fr(n * ss - s * s, n * (n - ddof))
def corr2_sign(a, b):
    a = [int(t) for t in a]; b = [int(t) for t in b]; n = len(a)
    sa, sb = sum(a), sum(b); saa = sum(t * t for t in a); sbb = sum(t * t for t in b); sab = sum(x * y for x, y in zip(a, b))
    cov = n * sab - sa * sb; va = n * saa - sa * sa; vb = n * sbb - sb * sb
    return Fr(cov * cov, va * vb), (1 if cov > 0 else (-1 if cov < 0 else 0))
def corr_decimal(c2, sg): return d50(sg * dsqrt(c2))
