"""Exact algebra helpers (no floating point): rank over F_p, kernel over F_p, monomial bases, Smith normal form over Z."""
from itertools import combinations_with_replacement
from math import gcd
import numpy as np

BIGP = (2147483647, 1000000007)   # two large primes: rank over F_P for large P is the rank over Q unless P divides a minor;
                                  # agreement of two unrelated large primes is the check used here.
SMALLP = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % r for r in range(2, int(q ** 0.5) + 1))]


def rank_mod(M, p):
    """Exact rank of an integer matrix over F_p (Gaussian elimination, int64, p < 2^31)."""
    M = np.array(M, dtype=np.int64) % p
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        if r == rows:
            break
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0:
            continue
        i = r + piv[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r, c:] = (M[r, c:] * inv) % p
        below = M[r + 1:, c]
        nz = np.nonzero(below)[0]
        if len(nz):
            idx = r + 1 + nz
            M[idx, c:] = (M[idx, c:] - (M[idx, c][:, None] * M[r, c:][None, :]) % p) % p
        r += 1
    return r


def kernel_mod(M, p):
    """Basis of the right kernel {v : M v = 0} over F_p (reduced row echelon form)."""
    M = np.array(M, dtype=np.int64) % p
    rows, cols = M.shape
    piv_cols = []
    r = 0
    for c in range(cols):
        if r == rows:
            break
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0:
            continue
        i = r + piv[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        nz = np.nonzero(M[:, c])[0]
        nz = nz[nz != r]
        if len(nz):
            M[nz] = (M[nz] - (M[nz, c][:, None] * M[r][None, :]) % p) % p
        piv_cols.append(c)
        r += 1
    free = [c for c in range(cols) if c not in set(piv_cols)]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.int64)
        v[f] = 1
        for k, pc in enumerate(piv_cols):
            v[pc] = (-M[k, f]) % p
        basis.append(v)
    return basis


def monomials(nvars, deg, caps):
    """All exponent vectors e in Z>=0^nvars with sum(e) <= deg and e_i <= caps[i]. Constant monomial first."""
    out = [tuple([0] * nvars)]
    for d in range(1, deg + 1):
        for combo in combinations_with_replacement(range(nvars), d):
            e = [0] * nvars
            for v in combo:
                e[v] += 1
            if all(e[i] <= caps[i] for i in range(nvars)):
                out.append(tuple(e))
    return out


def eval_monomials(V, mons, p):
    """Evaluate monomials on rows of V (integers) modulo p. Returns int64 matrix len(V) x len(mons)."""
    V = np.array(V, dtype=np.int64) % p
    n, k = V.shape
    maxe = max(max(m) for m in mons) if mons else 0
    pw = np.ones((n, k, maxe + 1), dtype=np.int64)
    for e in range(1, maxe + 1):
        pw[:, :, e] = (pw[:, :, e - 1] * V) % p
    M = np.ones((n, len(mons)), dtype=np.int64)
    for j, m in enumerate(mons):
        col = np.ones(n, dtype=np.int64)
        for i, e in enumerate(m):
            if e:
                col = (col * pw[:, i, e]) % p
        M[:, j] = col
    return M


# ---------- integer lattices: Hermite basis and Smith invariants (exact Python ints) ----------
def row_lattice_basis(rows):
    """Upper-triangular integer basis of the Z-span of the given integer rows (Euclidean row reduction)."""
    A = [list(map(int, r)) for r in rows]
    ncol = len(A[0])
    basis = []
    for c in range(ncol):
        piv = [r for r in A if r[c] != 0]
        A = [r for r in A if r[c] == 0]
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[c]))
            a = piv[0]
            new = [a]
            for r in piv[1:]:
                q = r[c] // a[c]
                rr = [x - q * y for x, y in zip(r, a)]
                if rr[c] != 0:
                    new.append(rr)
                else:
                    A.append(rr)
            piv = new
        if piv:
            basis.append(piv[0])
    return basis


def det_int(M):
    """Exact determinant of a square integer matrix (Bareiss)."""
    M = [list(r) for r in M]
    n = len(M)
    if n == 0:
        return 1
    sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def smith_invariants(rows):
    """Invariant factors d_1 | d_2 | ... of the integer matrix (via determinantal divisors of a lattice basis)."""
    from itertools import combinations
    B = row_lattice_basis(rows)
    r = len(B)
    ncol = len(B[0]) if B else 0
    D = [1]
    for k in range(1, r + 1):
        g = 0
        for R in combinations(range(r), k):
            for Cc in combinations(range(ncol), k):
                g = gcd(g, det_int([[B[i][j] for j in Cc] for i in R]))
                if g == 1:
                    break
            if g == 1:
                break
        D.append(g)
    inv = [D[k] // D[k - 1] for k in range(1, r + 1)]
    return inv, r, ncol
