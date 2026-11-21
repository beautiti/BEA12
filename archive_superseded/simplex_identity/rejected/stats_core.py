# stats_core.py - the statistical functions used by time_layer_S11.py, isolated so they can be unit-tested.
# No probabilistic model is assumed; these are descriptive functionals and permutation-test bookkeeping.
import math
import numpy as np

def ids(a):
    """Integer codes of the distinct values (rows for 2-D input)."""
    a = np.asarray(a)
    return np.unique(a, axis=0, return_inverse=True)[1].ravel() if a.ndim > 1 else np.unique(a, return_inverse=True)[1]

def mi(a, b):
    """Plug-in mutual information in bits between two discrete sequences of equal length."""
    ia, ib = ids(a), ids(b)
    if len(ia) != len(ib): raise ValueError("mi: sequences of different length")
    na, nb = ia.max() + 1, ib.max() + 1
    c = np.bincount(ia * nb + ib, minlength=na * nb).reshape(na, nb).astype(float); p = c / c.sum()
    pa = p.sum(1, keepdims=True); pb = p.sum(0, keepdims=True); nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (pa @ pb)[nz])).sum())

def cmi(a, b, cnd):
    """Plug-in conditional mutual information I(a; b | cnd) in bits."""
    ic = ids(cnd); a = np.asarray(a); b = np.asarray(b); tot = 0.0
    for v in range(ic.max() + 1):
        s = ic == v; tot += s.mean() * mi(a[s], b[s])
    return tot

def between(vals, groups):
    """Between-group sum of squares of group means (weighted by group size)."""
    vals = np.asarray(vals, dtype=float); ig = ids(groups); mu = vals.mean(); tot = 0.0
    for v in range(ig.max() + 1):
        s = ig == v; tot += s.sum() * (vals[s].mean() - mu) ** 2
    return tot

def ks(a, b):
    """Two-sample Kolmogorov-Smirnov distance sup |F_a - F_b|."""
    a = np.sort(a); b = np.sort(b); z = np.concatenate([a, b])
    return float(np.abs(np.searchsorted(a, z, side="right") / len(a) - np.searchsorted(b, z, side="right") / len(b)).max())

def dcenter(D):
    """Double centring of a distance matrix (Szekely-Rizzo-Bakirov)."""
    return D - D.mean(0, keepdims=True) - D.mean(1, keepdims=True) + D.mean()

def dcor(Ac, Bc):
    """Distance correlation from two double-centred distance matrices (V-statistic form)."""
    v = (Ac * Bc).mean(); va = (Ac * Ac).mean(); vb = (Bc * Bc).mean()
    return float(np.sqrt(max(v, 0) / np.sqrt(va * vb))) if va > 0 and vb > 0 else 0.0

def perm_p_two_sided(obs, null):
    """Two-sided permutation p-value: 2 * min of the (1+b)/(B+1) tail fractions (Phipson & Smyth 2010), capped at 1."""
    null = np.asarray(null); B = len(null)
    pl = (1 + (null <= obs + 1e-12).sum()) / (B + 1); pu = (1 + (null >= obs - 1e-12).sum()) / (B + 1)
    return min(1.0, 2 * min(pl, pu))

def bh_by(pvals):
    """Benjamini-Hochberg and Benjamini-Yekutieli adjusted q-values, same order as the input."""
    p = np.asarray(pvals, dtype=float); m = len(p); order = np.argsort(p); q = np.empty(m); prev = 1.0
    for r in range(m, 0, -1):
        i = order[r - 1]; prev = min(prev, p[i] * m / r); q[i] = prev
    c = sum(1.0 / i for i in range(1, m + 1))
    return q, np.minimum(1.0, q * c)
