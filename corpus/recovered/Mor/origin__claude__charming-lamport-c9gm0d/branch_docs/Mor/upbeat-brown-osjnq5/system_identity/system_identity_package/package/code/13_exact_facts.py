# Exact (integer-only) verification of facts used in the facts map. No floating point decisions.
import numpy as np, pandas as pd, sympy
from collections import Counter
m = pd.read_pickle("work/m.pkl")                      # from 07_loader_final.py
X = m[["Q","W","E","R","T","y"]].values
print("rows", len(m), "| first", m.date.min().date(), "| last", m.date.max().date())
g = m.groupby("segment", sort=False)
seg = pd.DataFrame({"n": g.size(), "first": g.date.min().dt.date, "last": g.date.max().dt.date,
    "N_A": g.N_A.first(), "max_x": g.y.max(), "K": g.K.first(), "max_Abc": g.Abc.max(),
    "Abc_in_x": g.apply(lambda d: int((d[["Q","W","E","R","T","y"]].values == d.Abc.values[:, None]).any(1).sum()))})
seg = seg.sort_values("first"); print(seg.to_string())
print("N_A == max_x in all segments:", bool((seg.N_A == seg.max_x).all()), "| K == max_Abc in all segments:", bool((seg.K == seg.max_Abc).all()))
print("Abc in x, segments S1,S3..S8 total:", int(seg.loc[["S1","S3","S4","S5","S6","S7","S8"], "Abc_in_x"].sum()), "of", int(seg.loc[["S1","S3","S4","S5","S6","S7","S8"], "n"].sum()))
srt = np.sort(X, axis=1); nonsorted = m[(X != srt).any(1)]
print("raw rows not increasing:", nonsorted[["id","date","Q","W","E","R","T","y"]].to_string())
sx = Counter(map(tuple, srt)); rep = {k: v for k, v in sx.items() if v > 1}
print("sextets (as sets) occurring more than once:", len(rep))
for k in rep:
    d = m[[tuple(r) == k for r in srt]]; print("  ", k, list(zip(d.id, d.date.dt.date, d.segment, d.Abc)))
full = Counter(map(tuple, np.column_stack([srt, m.Abc.values]))); print("full rows (set,Abc) occurring more than once:", {k: v for k, v in full.items() if v > 1})
# exact ranks over Q
s = np.column_stack([X[:,0]-1, np.diff(X,axis=1)-1, 37-X[:,5]])
h = m.date.diff().dt.days.values; phi = ((m.date - pd.Timestamp("2026-11-03")).dt.days % 7).values
T = [2,3,4,5,7,9,11,21,33,39]
inX = (s>=0).all(1) & m.Abc.between(1,7).values & np.isin(h, T)
def exact_affrank(M):
    M = np.asarray(M, dtype=np.int64); D = M - M[0]
    rows = np.unique(D, axis=0)
    return sympy.Matrix(rows.tolist()).rank()
for nm, mk in [("in-space 2501", inX), ("S11", inX & (m.segment.values == "S11"))]:
    V = np.column_stack([s[mk], m.Abc.values[mk], phi[mk], h[mk].astype(int)])
    C = m.Abc.values[mk]; ph = phi[mk]; hh = h[mk].astype(int)
    OH = np.column_stack([s[mk], np.eye(7, dtype=int)[C-1], np.eye(7, dtype=int)[ph], np.array([[int(v == t) for t in T] for v in hh])])
    print(nm, "| exact affine rank V:", exact_affrank(V), "| exact affine rank (s|onehot C|onehot phi|onehot h):", exact_affrank(OH),
          "| distinct V:", len(set(map(tuple, V))))
