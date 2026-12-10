"""Shared loader and exact algebra for the decision scripts d01-d10 (S11 only).
Deterministic: no randomness, no sampling, no probability, no uniform weighting of D."""
import os, csv, datetime, warnings
from math import comb
from itertools import combinations_with_replacement
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, '..', 'data', 'jspreadsheet.xlsx')
SEG = os.path.join(HERE, '..', 'data', 'stage2_colex_formal.csv')


def load_s11():
    warnings.filterwarnings('ignore')
    import openpyxl
    ws = openpyxl.load_workbook(RAW, read_only=True).worksheets[0]
    rows = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or r[0] is None:
            continue
        d = r[1]
        if isinstance(d, str):
            d = datetime.datetime.strptime(d.strip(), '%d/%m/%Y')
        rows.append((d.date(), tuple(int(v) for v in r[2:8]), int(r[8])))
    seg = {}
    with open(SEG) as f:
        for r in csv.DictReader(f):
            seg[r['date']] = r['segment']
    rows.sort()
    S = [(d, xr, a) for d, xr, a in rows if seg[d.isoformat()] == 'S11']
    return S


def weekday(d):           # Sun=1 .. Sat=7
    return (d.weekday() + 1) % 7 + 1


def arrays(S):
    X = np.array([sorted(x) for _, x, _ in S], dtype=np.int64)
    C = np.array([a for *_, a in S], dtype=np.int64)
    W = np.array([weekday(d) for d, _, _ in S], dtype=np.int64)
    G = np.concatenate([X[:, :1] - 1, np.diff(X, axis=1) - 1, 37 - X[:, 5:]], axis=1)
    return X, C, W, G


def design(V, d, p):
    """monomials of total degree <= d in the columns of V, mod p (constant first)."""
    n, v = V.shape
    cols = [np.ones(n, dtype=np.int64)]
    for k in range(1, d + 1):
        for cmb in combinations_with_replacement(range(v), k):
            c = np.ones(n, dtype=np.int64)
            for j in cmb:
                c = (c * (V[:, j] % p)) % p
            cols.append(c)
    return np.array(cols).T % p


def rank_mod(M, p):
    M = np.array(M, dtype=np.int64) % p
    r = 0
    for c in range(M.shape[1]):
        if r == M.shape[0]:
            break
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            continue
        k = r + nz[0]
        M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        idx = np.nonzero(M[r + 1:, c])[0] + r + 1
        if idx.size:
            M[idx] = (M[idx] - np.outer(M[idx, c], M[r])) % p
        r += 1
    return r


def solve_mod(A, y, p):
    """unique solution of A a = y (A square-or-tall with full column rank) mod p, else None."""
    A = np.array(A, dtype=np.int64) % p
    y = np.array(y, dtype=np.int64) % p
    M = np.concatenate([A, y[:, None]], axis=1)
    n, m = A.shape
    r = 0
    piv = []
    for c in range(m):
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            return None
        k = r + nz[0]
        M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        idx = np.nonzero(M[:, c])[0]
        idx = idx[idx != r]
        if idx.size:
            M[idx] = (M[idx] - np.outer(M[idx, c], M[r])) % p
        piv.append(c)
        r += 1
    if (M[r:, m] != 0).any():
        return None
    return M[:m, m]


def rank_Q(M):
    """exact rank over Q by fraction-free Gaussian elimination (Bareiss) on Python integers."""
    A = [list(map(int, row)) for row in M]
    n = len(A)
    m = len(A[0]) if n else 0
    r = 0
    prev = 1
    for c in range(m):
        piv = next((i for i in range(r, n) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r + 1, n):
            if A[i][c] != 0 or True:
                A[i] = [(A[i][j] * A[r][c] - A[r][j] * A[i][c]) // prev if j > c else 0 for j in range(m)]
        prev = A[r][c]
        r += 1
        if r == n:
            break
    return r


if __name__ == '__main__':
    # self-test, so that this library also has its own output
    S = load_s11(); X, C, W, G = arrays(S)
    print('dlib self-test: S11 states', len(S), '; gap vectors sum to 31 on all:', bool((G.sum(1) == 31).all()))
    M = [[1, 2, 3], [2, 4, 6], [1, 0, 1]]
    print('rank_mod of a rank-2 matrix mod 37:', rank_mod(M, 37), '; rank_Q:', rank_Q(M))
