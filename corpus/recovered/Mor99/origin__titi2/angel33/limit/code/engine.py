"""engine.py -- deterministic determination tests.

defect(a, b): a, b integer label arrays of equal length n.
    D(a->b) = n - sum over classes c of a of (max multiplicity of a b-value inside c)
            = minimum number of records that must be removed so that a->b becomes a well-defined function.
    D = 0  <=>  a determines b on the records (no contradiction).
    ncontra(a,b) = number of a-classes in which b is not constant (contradicting classes).
shift_defects(a, b): D(a -> b shifted cyclically by s) for every s = 0..n-1 (s=0 is the observed value).
    Split control: the target sequence is decoupled from the key by every cyclic shift inside the domain;
    the partition of the key (number of classes and their sizes) is unchanged.  A zero defect that is also
    reached under some shift s != 0 is reported as split closure (not information).
"""
import numpy as np


def codes(seq):
    """dense integer codes for a sequence of hashable values"""
    m = {}
    return np.fromiter((m.setdefault(v, len(m)) for v in seq), dtype=np.int64, count=len(seq)), len(m)


def combine(*arrs):
    """dense codes of the tuple of several label arrays"""
    if len(arrs) == 1:
        return codes(arrs[0].tolist())
    return codes(list(zip(*[a.tolist() for a in arrs])))


def defect(a, b):
    n = len(a)
    if n == 0:
        return 0, 0
    nb = int(b.max()) + 1
    c = a * nb + b
    u, cnt = np.unique(c, return_counts=True)
    cls = u // nb
    # per class: max count and number of distinct b values
    bnd = np.flatnonzero(np.r_[True, cls[1:] != cls[:-1]])
    mx = np.maximum.reduceat(cnt, bnd)
    nvals = np.diff(np.r_[bnd, len(cls)])
    return int(n - mx.sum()), int((nvals > 1).sum())


def shift_defects(a, b):
    n = len(a)
    if n == 0:
        return np.zeros(0, dtype=np.int64)
    nb = int(b.max()) + 1
    na = int(a.max()) + 1
    idx = (np.arange(n)[None, :] + np.arange(n)[:, None]) % n
    B = b[idx]                                   # row s = target shifted by s
    code = a[None, :] * nb + B                   # < na*nb
    BIG = na * nb
    flat = (np.arange(n, dtype=np.int64)[:, None] * BIG + code).ravel()
    flat.sort()
    u, cnt = np.unique(flat, return_counts=True)
    grp = u // nb                                # (row, class) combined, sorted
    bnd = np.flatnonzero(np.r_[True, grp[1:] != grp[:-1]])
    mx = np.maximum.reduceat(cnt, bnd)
    row = grp[bnd] // na
    tot = np.bincount(row, weights=mx, minlength=n)
    return (n - tot).astype(np.int64)


def class_sizes(a):
    _, cnt = np.unique(a, return_counts=True)
    return cnt


def valid_shifts(n, excl=(1, 2, 3)):
    """cyclic shifts s=1..n-1 of the target, excluding s = n-e (e in excl): those put the target of transition n
    on record n, n-1, n-2, i.e. on a record the key itself reads."""
    bad = {(n - e) % n for e in excl}
    return np.array([s for s in range(1, n) if s not in bad], dtype=np.int64)


def ctrl_defects(a, b):
    """defects under every valid shift (array aligned with valid_shifts(len(a)))"""
    n = len(a)
    vs = valid_shifts(n)
    if len(vs) == 0:
        return vs, vs
    return vs, shift_defects(a, b)[vs]


def zero_shifts(a, b):
    """number of valid shifts s with D(a -> b shifted by s) = 0, computed from the within-class chains only
    (D_s = 0 iff b_{i+s} = b_{i'+s} for every consecutive pair i<i' of the same class)."""
    n = len(a)
    vs = valid_shifts(n)
    if len(vs) == 0:
        return 0, 0
    order = np.lexsort((np.arange(n), a))
    sa = a[order]
    same = sa[1:] == sa[:-1]
    I = order[:-1][same]; J = order[1:][same]
    if len(I) == 0:
        return len(vs), len(vs)
    ok = np.ones(len(vs), dtype=bool)
    for k0 in range(0, len(I), 256):
        i = I[k0:k0 + 256, None]; j = J[k0:k0 + 256, None]
        ok &= np.all(b[(i + vs[None, :]) % n] == b[(j + vs[None, :]) % n], axis=0)
    return int(ok.sum()), len(vs)


def multi_defect(a, na, b, nb, shifts):
    """D(a -> b) and D(a -> b shifted by s) for each s in shifts, exact; one bincount when the table is small."""
    n = len(a)
    k = len(shifts) + 1
    if k * na * nb <= 4_000_000:
        B = np.empty((k, n), dtype=np.int64); B[0] = b
        for r, s in enumerate(shifts):
            B[r + 1] = np.roll(b, -int(s))
        code = (np.arange(k, dtype=np.int64)[:, None] * (na * nb) + a[None, :] * nb + B).ravel()
        cnt = np.bincount(code, minlength=k * na * nb).reshape(k, na, nb)
        return (n - cnt.max(2).sum(1)).tolist()
    return [defect(a, b)[0]] + [defect(a, np.roll(b, -int(s)))[0] for s in shifts]
