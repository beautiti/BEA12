"""12: transition operator (case A requires that no operator F links (x_n, C_n) to (x_{n+1}, C_{n+1})). Dependence of the next state on the
current state, without time: dependence functional for (j_n, j_{n+1}), (|T|_n, |T|_{n+1}), (d_n, d_{n+1}), (f_n, f_{n+1}), boundary and inner
boundary; D_1(Δn = 1); cos(v_n, v_{n+1}); rank of m_{n+1} among all states of the data set by L1 distance from m_n (sum of ranks).
Output: 12_transition_operator.json"""
# ---- loader + Sigma_N evaluator (repeated verbatim in every quantity script 07-14; no shared module) ----
import csv, json, os, sys
import numpy as np
from multiprocessing import Pool
OUT = os.environ["OUT"]; CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../config_v5.json")))
_R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); _G = json.load(open(os.path.join(OUT, "06_state_geometry.json")))
_PZ = {k: v for k, v in np.load(os.path.join(OUT, "05_permutations.npz")).items() if k != "sha"}
NALL = len(_R)
ALL = dict(t=np.array([int(r["t"]) for r in _R]), m=np.array([[int(r[f"m{i}"]) for i in range(8)] for r in _R]),
           u=np.array([[int(r[c]) for c in ("x1", "x2", "x3", "x4", "x5", "x6", "C")] for r in _R]),
           j=np.array([int(r["j"]) for r in _R]), f=np.array([int(r["f"]) for r in _R]), inner=np.array([int(r["inner"]) for r in _R]),
           nT=np.array([g["nT"] for g in _G]), d=np.array([g["d"] for g in _G]))
ALL["Tm"] = np.zeros((NALL, 128), bool)
for i, g in enumerate(_G): ALL["Tm"][i, g["T"]] = True
ALL["bnd"] = (ALL["nT"] >= 1).astype(int)
ALL["sid"] = np.arange(NALL)
STATE_KEYS = ["m", "u", "j", "f", "inner", "nT", "d", "Tm", "bnd", "sid"]
_BL = np.array_split(np.arange(NALL), 4)
DATASETS = {"full": np.arange(NALL), **{f"block{i}": b for i, b in enumerate(_BL)}}
def dataset(name):
    idx = DATASETS[name]; D = {k: ALL[k][idx] for k in STATE_KEYS}; D["t"] = ALL["t"][idx]; D["idx"] = idx
    D["phi"] = D["t"] % 7; D["h"] = np.diff(D["t"]); D["q"] = D["h"] // 7; return D
def permuted(D, p):
    E = dict(D)
    for k in STATE_KEYS: E[k] = D[k][p]
    return E
def L1dist(a, g, levels):   # distribution functional: sum_g sum_v |n * c_gv - n_g * c_v|   (exact integer)
    a = np.asarray(a); g = np.asarray(g); n = len(a); lv = np.asarray(sorted(levels))
    ai = np.searchsorted(lv, a); assert np.all(lv[np.minimum(ai, len(lv) - 1)] == a), "value outside levels"
    gu, gi = np.unique(g, return_inverse=True)
    C = np.zeros((len(gu), len(lv)), np.int64); np.add.at(C, (gi.ravel(), ai), 1)
    return int(np.abs(n * C - C.sum(1, keepdims=True) * C.sum(0, keepdims=True)).sum())
def dep(a, b):               # dependence functional on a contingency table: sum |N * N_ab - N_a * N_b|
    a = np.asarray(a); b = np.asarray(b); N = len(a); tot = 0
    for x in np.unique(a):
        for y in np.unique(b):
            tot += abs(N * int(((a == x) & (b == y)).sum()) - int((a == x).sum()) * int((b == y).sum()))
    return int(tot)
def _job(args):
    name, rows = args; D = dataset(name); P = _PZ[name]
    return [Q(permuted(D, P[r])) for r in rows]
def evaluate(nw=4):
    res = {}
    for name in DATASETS:
        D = dataset(name); obs = Q(D); B = len(_PZ[name])
        with Pool(nw) as pool:
            rows = [x for ch in pool.map(_job, [(name, c) for c in np.array_split(np.arange(B), nw * 4)]) for x in ch]
        out = {}
        for k, (comp, val) in obs.items():
            vals = [r[k][1] for r in rows if k in r]
            if val is None or len(vals) < B or any(v is None for v in vals): out[k] = dict(component=comp, observed=val, status="undefined"); continue
            lo, hi = min(vals), max(vals)
            st = "degenerate" if lo == hi == val else ("above" if val > hi else ("below" if val < lo else "inside"))
            out[k] = dict(component=comp, observed=val, min=lo, max=hi, status=st)
        res[name] = out
    return res
# ---- end of repeated block ----
_DM = {}
def rankmat(sid):
    key = (int(sid.min()), int(sid.max()))
    if key not in _DM:
        S = np.sort(sid); M = ALL["m"][S]; Dl = np.abs(M[:, None, :] - M[None, :, :]).sum(2)
        np.fill_diagonal(Dl, 10 ** 6); Rk = (Dl[:, None, :] < Dl[:, :, None]).sum(2) if len(S) <= 500 else None
        if Rk is None:
            Rk = np.empty_like(Dl)
            for a in range(len(S)): Rk[a] = np.searchsorted(np.sort(Dl[a]), Dl[a], side="left")
        _DM[key] = (S, Rk)
    return _DM[key]
def Q(D):
    q = {}; S, Rk = rankmat(D["sid"]); pos = np.searchsorted(S, D["sid"])
    for nm in ("j", "nT", "d", "f", "bnd", "inner"):
        a = D[nm]; q[f"TRANS: dependence ({nm}_n, {nm}_n+1)"] = ("TRANS", dep(a[:-1], a[1:]))
    m = D["m"]; v = np.diff(m, axis=0); nv = np.sqrt((v * v).sum(1))
    q["TRANS: D1(1) sum"] = ("TRANS", int(np.abs(v).sum())); q["TRANS: cos(v_n,v_n+1) sum"] = ("TRANS", float(((v[:-1] * v[1:]).sum(1) / (nv[:-1] * nv[1:])).sum()))
    q["TRANS: sum rank of m_n+1 among states by L1 distance from m_n"] = ("TRANS", int(Rk[pos[:-1], pos[1:]].sum()))
    return q
if __name__ == "__main__":
    json.dump(dict(results=evaluate()), open(os.path.join(OUT, "12_transition_operator.json"), "w"), indent=1); print("12 done")
