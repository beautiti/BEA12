"""Investigation 8 library: spaces, maps Phi / Psi / pi, P128 hooks, statistics.

Every definition is taken from config.json. No probabilistic model is assumed;
the only randomness is the documented, seeded permutation control Sigma_N.
"""
import csv, json, datetime as dt
import numpy as np

CFG = None


def load_cfg(path="config.json"):
    global CFG
    with open(path) as f:
        CFG = json.load(f)
    return CFG


# ---------------------------------------------------------------- data
def load_data(cfg):
    d = cfg["data"]
    rows = [r for r in csv.DictReader(open(d["csv"])) if r["segment"] == d["segment"]]
    X = np.array([[int(r[c]) for c in d["x_columns"]] for r in rows], dtype=np.int64)
    C = np.array([int(r[d["C_column"]]) for r in rows], dtype=np.int64)
    epoch = dt.date(1970, 1, 1)
    t = np.array([(dt.date.fromisoformat(r["date"]) - epoch).days for r in rows], dtype=np.int64)
    ids = [r["id"] for r in rows]
    dates = [r["date"] for r in rows]
    return X, C, t, ids, dates


# ---------------------------------------------------------------- Phi, Psi, pi
def Phi_Psi(X, C, N_A, tie="before"):
    """X: (n,6) strictly increasing in [1,N_A]; C: (n,).  Returns m (n,8), j (n,)."""
    assert tie == "before"
    X = np.asarray(X); C = np.asarray(C)
    j = (X < C[:, None]).sum(1)                       # #x_k < C
    n = len(C)
    Y = np.empty((n, 7), dtype=np.int64)
    idx = np.arange(7)[None, :]
    # positions < j take X[:, pos]; pos == j takes C; pos > j takes X[:, pos-1]
    Xpad_lo = np.concatenate([X, X[:, -1:]], 1)       # (n,7) X[:, pos]
    Xpad_hi = np.concatenate([X[:, :1], X], 1)        # (n,7) X[:, pos-1]
    Y = np.where(idx < j[:, None], Xpad_lo, np.where(idx == j[:, None], C[:, None], Xpad_hi))
    m = np.empty((n, 8), dtype=np.int64)
    m[:, 0] = Y[:, 0] - 1
    m[:, 1:7] = np.diff(Y, axis=1)
    m[:, 7] = N_A - Y[:, 6]
    return m, j


def Psi_inv(m, j):
    m = np.asarray(m); j = np.asarray(j)
    Y = 1 + np.cumsum(m[:, :7], axis=1)
    n = len(j)
    Cc = Y[np.arange(n), j]
    keep = np.ones((n, 7), bool); keep[np.arange(n), j] = False
    X = Y[keep].reshape(n, 6)
    return X, Cc


def fiber_size(m, N_A, K):
    """f(m) = #{j in 0..6 : Psi^{-1}(m,j) in D and respects the tie rule}."""
    m = np.asarray(m)
    Y = 1 + np.cumsum(m[:, :7], axis=1)
    n = len(m)
    f = np.zeros(n, dtype=np.int64)
    for jj in range(7):
        ok = Y[:, jj] <= K
        if jj > 0:
            ok &= Y[:, jj - 1] < Y[:, jj]             # tie rule "before"
        keep = [k for k in range(7) if k != jj]
        Xr = Y[:, keep]
        ok &= np.all(np.diff(Xr, axis=1) > 0, axis=1) & (Xr[:, 0] >= 1) & (Xr[:, -1] <= N_A)
        f += ok
    return f


# ---------------------------------------------------------------- faces of an H-polytope {z: A z <= b, 1.z = s}
def tight_sets(M, A, b):
    return (M @ A.T == b[None, :])                    # integer data: exact equality


def face_dim(M, A, b):
    T = tight_sets(M, A, b)
    one = np.ones((1, A.shape[1]), dtype=np.int64)
    out = np.empty(len(M), dtype=np.int64)
    cache = {}
    for i, row in enumerate(T):
        key = row.tobytes()
        if key not in cache:
            Ar = np.vstack([A[row], one]).astype(float)
            cache[key] = A.shape[1] - np.linalg.matrix_rank(Ar)
        out[i] = cache[key]
    return T, out


def Q_H(dim=8):
    return -np.eye(dim, dtype=np.int64), np.zeros(dim, dtype=np.int64)  # m_i >= 0


def load_P128(cfg):
    p = cfg["P128"]
    res = {}
    if p.get("H_csv"):
        a = np.loadtxt(p["H_csv"], delimiter=",", dtype=np.int64, ndmin=2)
        res["A"], res["b"] = a[:, :8], a[:, 8]
    if p.get("vertices_csv"):
        res["V"] = np.loadtxt(p["vertices_csv"], delimiter=",", dtype=np.int64, ndmin=2)
    if p.get("edges_csv"):
        res["E"] = np.loadtxt(p["edges_csv"], delimiter=",", dtype=np.int64, ndmin=2)
    if p.get("simplices_csv"):
        res["S"] = np.loadtxt(p["simplices_csv"], delimiter=",", dtype=np.int64, ndmin=2)
    res["rule"] = p.get("state_to_vertex_rule")
    return res


def graph_apsp(nv, E):
    INF = 10 ** 9
    Dm = np.full((nv, nv), INF, dtype=np.int64)
    adj = [[] for _ in range(nv)]
    for u, v in E:
        adj[u].append(v); adj[v].append(u)
    for s in range(nv):
        Dm[s, s] = 0; fr = [s]
        while fr:
            nx = []
            for u in fr:
                for w in adj[u]:
                    if Dm[s, w] == INF:
                        Dm[s, w] = Dm[s, u] + 1; nx.append(w)
            fr = nx
    return Dm


# ---------------------------------------------------------------- contraction ratio (user must choose)
def _cr_l1(X, C, m):
    din = np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(C))
    dout = np.abs(np.diff(m, axis=0)).sum(1)
    return np.where(din > 0, dout / np.maximum(din, 1), np.nan)


CONTRACTION_REGISTRY = {
    "L1_out_over_L1_in": _cr_l1,  # ||m_{n+1}-m_n||_1 / (||x_{n+1}-x_n||_1 + |C_{n+1}-C_n|)
}


# ---------------------------------------------------------------- information statistics (plug-in, bits)
def _codes(*cols):
    key = np.zeros(len(cols[0]), dtype=np.int64)
    for c in cols:
        c = np.asarray(c, dtype=np.int64)
        lo = c.min(); c = c - lo
        key = key * (int(c.max()) + 1) + c
    _, inv = np.unique(key, return_inverse=True)
    return inv.ravel()


def H(*cols):
    c = np.bincount(_codes(*cols)).astype(float)
    p = c[c > 0] / c.sum()
    return float(-(p * np.log2(p)).sum())


def MI(a, b):
    return H(a) + H(b) - H(a, b)


def CMI(a, b, c):
    """I(a; b | c)"""
    return H(a, c) + H(b, c) - H(a, b, c) - H(c)


def eta2(y, g):
    y = np.asarray(y, float); g = _codes(g)
    mu = y.mean(); tot = ((y - mu) ** 2).sum()
    if tot == 0:
        return 0.0
    s = np.bincount(g, y); n = np.bincount(g)
    between = (n[n > 0] * (s[n > 0] / n[n > 0] - mu) ** 2).sum()
    return float(between / tot)
