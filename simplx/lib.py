"""Shared library for the simplx investigation.

Everything here is deterministic. There are no probability models, no
random sampling, no shuffling and no comparison with any uniform or
other reference distribution anywhere in this package.
"""
import json, os, hashlib, datetime
from math import comb
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, '..', 'R1', 'data', 'jspreadsheet.xlsx')
SEG = os.path.join(HERE, '..', 'R1', 'data', 'stage2_colex_formal.csv')
RES = os.path.join(HERE, 'results')

# Weekday coordinate w. Hebrew day numbers: Sunday=1 (ראשון) ... Saturday=7 (שבת).
# Python date.weekday(): Monday=0 ... Sunday=6.  w = (weekday()+1) % 7 + 1.
DAY_NAMES = {1: 'Sun', 2: 'Mon', 3: 'Tue', 4: 'Wed', 5: 'Thu', 6: 'Fri', 7: 'Sat'}


def weekday_coord(d):
    return (d.weekday() + 1) % 7 + 1


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def save(name, obj):
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, name + '.json'), 'w') as f:
        json.dump(obj, f, indent=1, ensure_ascii=False, default=_conv)


def load(name):
    with open(os.path.join(RES, name + '.json')) as f:
        return json.load(f)


def _conv(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (datetime.date, datetime.datetime)):
        return o.isoformat()
    raise TypeError(type(o))


# ---------------------------------------------------------------- data
def load_rows():
    """Read the raw workbook (all 4,558 rows) and attach the regime label
    from the regime file by date.  Returns rows sorted by date (time order)."""
    import openpyxl, csv, warnings
    warnings.filterwarnings('ignore')
    wb = openpyxl.load_workbook(RAW, read_only=True)
    ws = wb.worksheets[0]
    rows = []
    for i, r in enumerate(ws.iter_rows(values_only=True)):
        if i == 0:
            continue
        if r[0] is None:
            continue
        rid = int(r[0])
        d = r[1]
        if isinstance(d, str):
            d = datetime.datetime.strptime(d.strip(), '%d/%m/%Y')
        d = d.date()
        xr = tuple(int(v) for v in r[2:8])
        x = tuple(sorted(xr))          # the state is a SET; one raw row is not in ascending order
        a = int(r[8])
        rows.append(dict(id=rid, date=d, x=x, x_raw=xr, abc=a))
    seg = {}
    with open(SEG) as f:
        for r in csv.DictReader(f):
            seg[r['date']] = (r['segment'], int(r['N_A']), int(r['K']),
                              tuple(int(r[k]) for k in 'QWERTy'), int(r['Abc']))
    for r in rows:
        s = seg[r['date'].isoformat()]
        r['segment'] = s[0]
        r['csv_match'] = (s[3] == r['x_raw'] and s[4] == r['abc'])
        r['w'] = weekday_coord(r['date'])
    rows.sort(key=lambda r: r['date'])
    return rows


REGIMES = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'S10', 'S11']
FIELD = {'S11': 37, 'S10': 37, 'S9': 37, 'S1': 41, 'S3': 41, 'S4': 41,
         'S5': 43, 'S6': 47, 'S8': 47, 'S7': 53}


def regime_params(rows):
    """Observed N (max number), K (max Abc) and whether Abc can be in x."""
    out = {}
    for s in REGIMES:
        g = [r for r in rows if r['segment'] == s]
        out[s] = dict(n=len(g), N=max(max(r['x']) for r in g),
                      K=max(r['abc'] for r in g),
                      abc_in_x=sum(r['abc'] in r['x'] for r in g))
    return out


def structure(s, P):
    """'set6xC'  : state = (6-subset x of [N], C in [K]),   C may equal an element of x
       'set7mark': state = (7-subset y of [N], marked position m in [7]), Abc never in x"""
    return 'set6xC' if P[s]['abc_in_x'] > 0 else 'set7mark'


def coords(r, s, P):
    """Free integer coordinates of a state, plus the full (redundant) gap vector.
    set6xC  : gaps s_0..s_6 of x in [N]:  s_0=x1-1, s_i=x_{i+1}-x_i-1, s_6=N-x6;  sum = N-6.
              free coords = (s_0..s_5, C, w)                                   -> 8
    set7mark: y = sorted(x + {Abc}); gaps s_0..s_7, sum = N-7; m = 1-based position of Abc in y.
              free coords = (s_0..s_6, m, w)                                    -> 9
    """
    N = P[s]['N']
    if structure(s, P) == 'set6xC':
        x = r['x']
        g = [x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [N - x[5]]
        return g[:-1] + [r['abc'], r['w']], g
    y = sorted(list(r['x']) + [r['abc']])
    g = [y[0] - 1] + [y[i + 1] - y[i] - 1 for i in range(6)] + [N - y[6]]
    m = y.index(r['abc']) + 1
    return g[:-1] + [m, r['w']], g


def coord_names(s, P):
    if structure(s, P) == 'set6xC':
        return ['s0', 's1', 's2', 's3', 's4', 's5', 'C', 'w']
    return ['s0', 's1', 's2', 's3', 's4', 's5', 's6', 'm', 'w']


def regime_arrays(rows, s, P):
    g = [r for r in rows if r['segment'] == s]
    X = np.array([coords(r, s, P)[0] for r in g], dtype=np.int64)
    G = np.array([coords(r, s, P)[1] for r in g], dtype=np.int64)
    return g, X, G


# ---------------------------------------------------------------- linear algebra mod p
def inv_mod(a, p):
    return pow(int(a) % p, p - 2, p)


def echelon_mod(A, p, ncols_pivot=None):
    """Row echelon form of A over F_p (p prime), pivoting only on the first
    ncols_pivot columns.  Returns (E, pivots) where pivots = list of (row, col)."""
    A = np.array(A, dtype=np.int64) % p
    n, m = A.shape
    mp = m if ncols_pivot is None else ncols_pivot
    r = 0
    piv = []
    for c in range(mp):
        if r >= n:
            break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        k = r + nz[0]
        if k != r:
            A[[r, k]] = A[[k, r]]
        A[r] = (A[r] * inv_mod(A[r, c], p)) % p
        below = A[r + 1:, c]
        idx = np.nonzero(below)[0]
        if idx.size:
            rows_ = r + 1 + idx
            A[rows_] = (A[rows_] - np.outer(A[rows_, c], A[r])) % p
        piv.append((r, c))
        r += 1
    return A, piv


def reduce_by(E, piv, T, p):
    """Reduce rows T by the echelon rows (E, piv). Returns residual."""
    T = np.array(T, dtype=np.int64) % p
    for (r, c) in piv:
        f = T[:, c]
        idx = np.nonzero(f)[0]
        if idx.size:
            T[idx] = (T[idx] - np.outer(f[idx], E[r])) % p
    return T


BIGP = 2147483647  # 2^31-1, prime; used to certify statements over Q (see s04 docstring)


# ---------------------------------------------------------------- monomials
def monomials(nvars, deg):
    """All exponent vectors with total degree <= deg (constant included)."""
    out = []

    def rec(i, left, cur):
        if i == nvars:
            out.append(tuple(cur))
            return
        for e in range(left + 1):
            cur.append(e)
            rec(i + 1, left - e, cur)
            cur.pop()
    rec(0, deg, [])
    out.sort(key=lambda e: (sum(e), e))
    return out


def design(X, mons, p):
    """Matrix of monomial values mod p.  X: n x v integer array."""
    n = X.shape[0]
    Xp = X % p
    maxe = max(max(e) for e in mons) if mons else 0
    pw = [np.ones_like(Xp)]
    for k in range(1, maxe + 1):
        pw.append((pw[-1] * Xp) % p)
    M = np.ones((n, len(mons)), dtype=np.int64)
    for j, e in enumerate(mons):
        col = np.ones(n, dtype=np.int64)
        for v, k in enumerate(e):
            if k:
                col = (col * pw[k][:, v]) % p
        M[:, j] = col
    return M


# ---------------------------------------------------------------- integer HNF / SNF
def hnf_rows(M):
    """Row Hermite normal form over Z (python ints). Returns nonzero rows."""
    A = [list(map(int, r)) for r in M]
    n = len(A)
    m = len(A[0]) if n else 0
    r = 0
    for c in range(m):
        # bring gcd to row r by repeated euclid
        while True:
            nz = [i for i in range(r, n) if A[i][c] != 0]
            if not nz:
                break
            k = min(nz, key=lambda i: abs(A[i][c]))
            A[r], A[k] = A[k], A[r]
            done = True
            for i in range(r + 1, n):
                if A[i][c]:
                    q = A[i][c] // A[r][c]
                    A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                    if A[i][c]:
                        done = False
            if done:
                break
        if r < n and A[r][c] != 0:
            if A[r][c] < 0:
                A[r] = [-a for a in A[r]]
            for i in range(r):
                q = A[i][c] // A[r][c]
                A[i] = [a - q * b for a, b in zip(A[i], A[r])]
            r += 1
            if r == n:
                break
    return [row for row in A if any(row)]


def snf_diag(M):
    """Invariant factors of an integer matrix (Smith normal form diagonal) and
    the column transform W such that the kernel mod m can be read off.
    Returns (d, W) with  U*M*W = diag(d) (padded),  W unimodular (m x m)."""
    A = [list(map(int, r)) for r in M]
    n = len(A)
    m = len(A[0])
    W = [[int(i == j) for j in range(m)] for i in range(m)]

    def colop(j, k, q):  # col_k -= q*col_j
        for row in A:
            row[k] -= q * row[j]
        for row in W:
            row[k] -= q * row[j]

    def colswap(j, k):
        for row in A:
            row[j], row[k] = row[k], row[j]
        for row in W:
            row[j], row[k] = row[k], row[j]
    t = 0
    while t < min(n, m):
        nzs = [(abs(A[i][j]), i, j) for i in range(t, n) for j in range(t, m) if A[i][j]]
        if not nzs:
            break
        _, i, j = min(nzs)
        A[t], A[i] = A[i], A[t]
        colswap(t, j)
        while True:
            changed = False
            for i in range(t + 1, n):
                if A[i][t]:
                    q = A[i][t] // A[t][t]
                    A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                    if A[i][t]:
                        A[t], A[i] = A[i], A[t]
                        changed = True
            for k in range(t + 1, m):
                if A[t][k]:
                    q = A[t][k] // A[t][t]
                    colop(t, k, q)
                    if A[t][k]:
                        colswap(t, k)
                        changed = True
            if not changed:
                # divisibility condition
                bad = None
                for i in range(t + 1, n):
                    for k in range(t + 1, m):
                        if A[i][k] % A[t][t]:
                            bad = i
                            break
                    if bad is not None:
                        break
                if bad is None:
                    break
                A[t] = [a + b for a, b in zip(A[t], A[bad])]
        t += 1
    d = [abs(A[i][i]) if i < n else 0 for i in range(m)]
    return d, W


def gale_leq(x, y):
    return all(a <= b for a, b in zip(x, y))
