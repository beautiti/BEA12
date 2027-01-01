"""Investigation 8 (v2) library: maps Phi / Psi / pi, P_128 tools, statistics."""
import csv, json, hashlib, datetime as dt
import numpy as np

# ---------------------------------------------------------------- config / data
def load_cfg(path="config.json"):
    with open(path) as f:
        return json.load(f)


def load_data(cfg):
    d = cfg["data"]
    raw = open(d["csv"], "rb").read()
    rows = [r for r in csv.DictReader(open(d["csv"])) if r["segment"] == d["segment"]]
    X = np.array([[int(r[c]) for c in d["x_columns"]] for r in rows], dtype=np.int64)
    C = np.array([int(r[d["C_column"]]) for r in rows], dtype=np.int64)
    epoch = dt.date.fromisoformat(cfg["time"]["epoch"])
    t = np.array([(dt.date.fromisoformat(r["date"]) - epoch).days for r in rows], dtype=np.int64)
    return dict(X=X, C=C, t=t, ids=[r["id"] for r in rows], dates=[r["date"] for r in rows],
                csv_sha256=hashlib.sha256(raw).hexdigest())


# ---------------------------------------------------------------- Phi, Psi, pi
def Phi_Psi(X, C, N_A, tie="before"):
    """Psi(x,C) = (m, j).  y = sorted multiset x ∪ {C}; j = #{x_k < C} ('before') or #{x_k <= C} ('after').
    m_0 = y_0 - 1, m_i = y_i - y_{i-1} (i=1..6), m_7 = N_A - y_6."""
    X = np.asarray(X); C = np.asarray(C)
    j = (X < C[:, None]).sum(1) if tie == "before" else (X <= C[:, None]).sum(1)
    idx = np.arange(7)[None, :]
    lo = np.concatenate([X, X[:, -1:]], 1); hi = np.concatenate([X[:, :1], X], 1)
    Y = np.where(idx < j[:, None], lo, np.where(idx == j[:, None], C[:, None], hi))
    m = np.empty((len(C), 8), dtype=np.int64)
    m[:, 0] = Y[:, 0] - 1; m[:, 1:7] = np.diff(Y, axis=1); m[:, 7] = N_A - Y[:, 6]
    return m, j


def Psi_inv(m, j):
    Y = 1 + np.cumsum(np.asarray(m)[:, :7], axis=1); n = len(j)
    keep = np.ones((n, 7), bool); keep[np.arange(n), j] = False
    return Y[keep].reshape(n, 6), Y[np.arange(n), j]


def fiber_size(m, N_A, K):
    """f(m) = |pi^{-1}(m)|, pi(m,j) = m on Psi(D):  #{j : Psi^{-1}(m,j) ∈ D, tie rule 'before'}."""
    Y = 1 + np.cumsum(np.asarray(m)[:, :7], axis=1); f = np.zeros(len(m), dtype=np.int64)
    for jj in range(7):
        ok = Y[:, jj] <= K
        if jj > 0: ok &= Y[:, jj - 1] < Y[:, jj]
        Xr = Y[:, [k for k in range(7) if k != jj]]
        ok &= np.all(np.diff(Xr, axis=1) > 0, axis=1) & (Xr[:, 0] >= 1) & (Xr[:, -1] <= N_A)
        f += ok
    return f


def cell_matrix(j):
    """Linear part A_j of Phi on insertion cell j: m = A_j (x_1..x_6, C) + c.  (8 x 7, input order x_1..x_6, C)"""
    # y as linear function of input u = (x1..x6, C)
    Ysel = np.zeros((7, 7), dtype=np.int64)
    for pos in range(7):
        if pos < j: Ysel[pos, pos] = 1
        elif pos == j: Ysel[pos, 6] = 1
        else: Ysel[pos, pos - 1] = 1
    A = np.zeros((8, 7), dtype=np.int64)
    A[0] = Ysel[0]
    for i in range(1, 7): A[i] = Ysel[i] - Ysel[i - 1]
    A[7] = -Ysel[6]
    return A


# ---------------------------------------------------------------- P_128
def load_P(cfg):
    p = cfg["P128"]
    V = np.loadtxt(p["vertices_csv"], delimiter=",", dtype=np.int64, skiprows=1, ndmin=2)
    F = np.loadtxt(p["facets_csv"], delimiter=",", dtype=np.int64, skiprows=1, ndmin=2)
    E = np.loadtxt(p["edges_csv"], delimiter=",", dtype=np.int64, skiprows=1, ndmin=2)
    T = np.loadtxt(p["simplices_csv"], delimiter=",", dtype=np.int64, skiprows=1, ndmin=2)
    return dict(V=V, A=F[:, :7], b=F[:, 7], E=E, T=T)


def tight(M, A, b):
    return M[:, :7] @ A.T == b[None, :]


def face_dim(T, A):
    """dimension of the minimal face of P containing m  =  7 - rank(tight normals)."""
    out = np.empty(len(T), dtype=np.int64); cache = {}
    for i, row in enumerate(T):
        k = row.tobytes()
        if k not in cache:
            cache[k] = 7 - (np.linalg.matrix_rank(A[row].astype(float)) if row.any() else 0)
        out[i] = cache[k]
    return out


def graph_apsp(nv, E):
    INF = 10 ** 9; D = np.full((nv, nv), INF, dtype=np.int64)
    adj = [[] for _ in range(nv)]
    for u, v in E: adj[u].append(v); adj[v].append(u)
    for s in range(nv):
        D[s, s] = 0; fr = [s]
        while fr:
            nx = []
            for u in fr:
                for w in adj[u]:
                    if D[s, w] == INF: D[s, w] = D[s, u] + 1; nx.append(w)
            fr = nx
    return D


def locate(M, V, T, tol=1e-9):
    """For each m: a top simplex containing it, its barycentric coordinates, and the carrier face
    (vertices with positive coordinate) = the unique simplex of the triangulation containing m in its relative interior."""
    Vh = np.concatenate([V[:, :7].astype(float), np.ones((len(V), 1))], 1)
    inv = np.linalg.inv(np.stack([Vh[s].T for s in T]))          # (nT, 8, 8)
    Mh = np.concatenate([M[:, :7].astype(float), np.ones((len(M), 1))], 1)
    top = np.full(len(M), -1); lam = np.zeros((len(M), 8))
    for ti in range(len(T)):
        L = Mh @ inv[ti].T
        ok = (L.min(1) >= -tol) & (top < 0)
        top[ok] = ti; lam[ok] = L[ok]
    assert np.all(top >= 0), "point outside triangulation"
    carrier = [tuple(int(T[top[i]][k]) for k in range(8) if lam[i, k] > tol) for i in range(len(M))]
    recon = np.abs(np.einsum("nk,nkd->nd", lam, Vh[T[top]]) - Mh).max()
    assert recon < 1e-8
    return top, lam, carrier


# ---------------------------------------------------------------- information statistics (plug-in, bits)
def codes(*cols):
    key = np.zeros(len(cols[0]), dtype=np.int64)
    for c in cols:
        c = np.asarray(c, dtype=np.int64); c = c - c.min()
        key = key * (int(c.max()) + 1) + c
    _, inv = np.unique(key, return_inverse=True)
    return inv.ravel()


def H(*cols):
    c = np.bincount(codes(*cols)).astype(float); p = c[c > 0] / c.sum()
    return float(-(p * np.log2(p)).sum())


def MI(a, b): return H(a) + H(b) - H(a, b)
def CMI(a, b, c): return H(a, c) + H(b, c) - H(a, b, c) - H(c)


def eta2(y, g):
    y = np.asarray(y, float); g = codes(g); mu = y.mean(); tot = ((y - mu) ** 2).sum()
    if tot == 0: return 0.0
    s = np.bincount(g, y); n = np.bincount(g); w = n > 0
    return float((n[w] * (s[w] / n[w] - mu) ** 2).sum() / tot)


def cramers_v(a, b):
    a = codes(a); b = codes(b); n = len(a)
    O = np.zeros((a.max() + 1, b.max() + 1)); np.add.at(O, (a, b), 1)
    E = O.sum(1, keepdims=True) * O.sum(0, keepdims=True) / n
    chi2 = ((O - E) ** 2 / np.where(E > 0, E, 1)).sum()
    k = min(O.shape) - 1
    return float(np.sqrt(chi2 / (n * k))) if k > 0 else 0.0
