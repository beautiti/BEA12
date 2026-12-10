"""Shared, validated loaders and exact maps for the step-1749 rebuild.

Every loader validates its input and raises on any inconsistency; nothing is assumed silently.
Definitions (from the repository, deterministic_system_map/00_MAP.md and
domain_documentation_K7/02_PG_polytopes_lattice_points.md):
  D      = {(x, C) : x a 6-subset of 1..37, C in 1..7}                |D| = 7*C(37,6) = 16,273,488
  Phi    : y = sort(x U {C}) (multiset), m = (y1-1, y2-y1, ..., y7-y6, 37-y7)   in Z^8, sum m = 36
  Lambda = {m in Z^8 : sum m = 36}
  S      = Phi(D) = P128 cap Lambda                                    |S| = 10,898,616
  rank   = colex rank of x = sum_k C(x_k - 1, k), k = 1..6, x ascending
  z      = 7*rank + (C - 1)
"""
import csv, json, datetime as dt
from math import comb
import numpy as np

NA, K, KX = 37, 7, 6
N_D = K * comb(NA, KX)            # 16,273,488
N_S = 10_898_616

# ---------------------------------------------------------------- exact maps
def colex_rank(x):
    xs = sorted(x)
    return sum(comb(v - 1, k) for k, v in enumerate(xs, 1))

def mvec(x, C):
    y = sorted(list(x) + [C])
    return [y[0] - 1] + [y[i + 1] - y[i] for i in range(KX)] + [NA - y[KX]]

def psi_inverse(m):
    """All (x, C) in D with Phi(x, C) = m.  Returns a list of (tuple x, C)."""
    m = list(m)
    if len(m) != 8 or sum(m) != 36 or min(m) < 0:
        return []
    y = [m[0] + 1]
    for k in range(1, 7):
        y.append(y[-1] + m[k])
    out = set()
    for i, c in enumerate(y):
        if c > K:
            continue
        x = y[:i] + y[i + 1:]
        if all(x[t] < x[t + 1] for t in range(5)) and 1 <= x[0] and x[-1] <= NA:
            out.add((tuple(x), c))
    return sorted(out)

# ---------------------------------------------------------------- loaders
def load_records(path="s11.json"):
    with open(path, encoding="utf-8") as fh:
        R = json.load(fh)
    n = len(R)
    if n < 4:
        raise ValueError(f"{path}: {n} records, need at least 4")
    dates = [dt.date.fromisoformat(r["date"]) for r in R]
    for i in range(1, n):
        if not dates[i] > dates[i - 1]:
            raise ValueError(f"{path}: records not strictly increasing in date at index {i}")
        if R[i]["Delta"] != (dates[i] - dates[i - 1]).days:
            raise ValueError(f"{path}: Delta mismatch at index {i}")
    for i, r in enumerate(R):
        x, C = r["x"], r["C"]
        if len(x) != 6 or len(set(x)) != 6 or min(x) < 1 or max(x) > NA:
            raise ValueError(f"{path}: bad x at index {i}: {x}")
        if not 1 <= C <= K:
            raise ValueError(f"{path}: bad C at index {i}: {C}")
        if colex_rank(x) != r["rank"]:
            raise ValueError(f"{path}: stored rank differs from colex rank at index {i}")
        if r["z"] != K * r["rank"] + C - 1:
            raise ValueError(f"{path}: z != 7*rank + C - 1 at index {i}")
        if r["phi"] != (dates[i].weekday() - 1) % 7:
            raise ValueError(f"{path}: stored phi (repository convention, Tue = 0) mismatch at index {i}")
    # The system's definition: phi_n = t_n mod 7, t_n = continuous day count (R.D. ordinal),
    # Sunday = 0 ... Saturday = 6.  It equals (stored phi + 2) mod 7.  Labels only: every test here
    # uses phi as a class label, so a constant shift on Z/7 changes no count.
    for i, r in enumerate(R):
        r["phi_repo"] = r["phi"]
        r["t"] = dates[i].toordinal()
        r["phi"] = r["t"] % 7
        if r["phi"] != (r["phi_repo"] + 2) % 7:
            raise ValueError(f"{path}: phi = t mod 7 differs from stored phi + 2 at index {i}")
    return R

def load_facets(path="P128_facets.csv"):
    with open(path, encoding="utf-8") as fh:
        header = fh.readline().strip()
        if not header.startswith("a0,a1,a2,a3,a4,a5,a6,b"):
            raise ValueError(f"{path}: unexpected header {header!r}")
        rows = []
        for ln, line in enumerate(fh, 2):
            line = line.strip()
            if not line:
                continue
            p = [int(t) for t in line.split(",")]
            if len(p) != 8:
                raise ValueError(f"{path} line {ln}: expected 8 values, got {len(p)}")
            rows.append(p)
    if len(rows) != 128:
        raise ValueError(f"{path}: expected 128 facets, got {len(rows)}")
    A = np.array([r[:7] for r in rows], dtype=np.int64)
    b = np.array([r[7] for r in rows], dtype=np.int64)
    return A, b, header

# ---------------------------------------------------------------- enumeration of D
def enumerate_D():
    """All of D as arrays indexed by z (row z is the state with that z).
    Returns dict with mm (N x 8 int16), rank, C, j, z (all int64/int8)."""
    from itertools import combinations
    combs = np.array(list(combinations(range(1, NA + 1), KX)), dtype=np.int16)
    rank = np.zeros(len(combs), dtype=np.int64)
    for k in range(1, KX + 1):
        tbl = np.array([comb(v - 1, k) if v >= 1 else 0 for v in range(NA + 2)], dtype=np.int64)
        rank += tbl[combs[:, k - 1]]
    nc = len(combs)
    if sorted(rank.tolist()) != list(range(nc)):
        raise AssertionError("colex rank is not a bijection onto 0..C(37,6)-1")
    mm = np.empty((N_D, 8), dtype=np.int16)
    C = np.empty(N_D, dtype=np.int8); j = np.empty(N_D, dtype=np.int8)
    rk = np.empty(N_D, dtype=np.int64)
    for c in range(1, K + 1):
        Y = np.sort(np.c_[combs, np.full(nc, c, dtype=np.int16)], axis=1)
        m = np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), NA - Y[:, 6]]
        zz = K * rank + (c - 1)
        mm[zz] = m; C[zz] = c; j[zz] = (combs < c).sum(1); rk[zz] = rank
    if not (mm.astype(np.int32).sum(1) == 36).all():
        raise AssertionError("sum m != 36 somewhere in D")
    if not (K * rk + C.astype(np.int64) - 1 == np.arange(N_D)).all():
        raise AssertionError("z is not a bijection D -> [0, |D|)")
    return dict(mm=mm, rank=rk, C=C, j=j, z=np.arange(N_D, dtype=np.int64))

def step_bounds(M, z, rk, C, idx):
    """Exceptionless bounds of the step quantities over transitions i in idx (i -> i+1)."""
    idx = np.asarray(idx)
    V = M[idx + 1] - M[idx]
    l1 = np.abs(V).sum(1); li = np.abs(V).max(1); nz = (V != 0).sum(1)
    dr = np.abs(rk[idx + 1] - rk[idx]); dzz = np.abs(z[idx + 1] - z[idx]); dC = C[idx + 1] - C[idx]
    return dict(l1=(int(l1.min()), int(l1.max())), linf=(int(li.min()), int(li.max())),
                nnz=(int(nz.min()), int(nz.max())), drank=(int(dr.min()), int(dr.max())),
                dz=(int(dzz.min()), int(dzz.max())), dC=(int(dC.min()), int(dC.max())))
