"""10: section 3b. Shortest path in the 465-edge graph of P_128 between consecutive states: d_P between minimal faces F(m) (intrinsic; an interior
point has F = P, so d_P = 0 to every state: this is reported as a count) and d_T between carrier faces of the lex pulling triangulation
(2,915 simplices). Sums per exact h, distributions by h and by phi_n, totals. Output: 10_skeleton.json"""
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
import collections
_P = json.load(open(os.path.join(OUT, "03_P128.json"))); nV = len(_P["vertices"])
_adj = collections.defaultdict(list)
for a, b in _P["edges"]: _adj[a].append(b); _adj[b].append(a)
GV = np.full((nV, nV), 10 ** 9, int)
for s0 in range(nV):
    GV[s0, s0] = 0; fr = [s0]
    while fr:
        nx = []
        for u0 in fr:
            for w0 in _adj[u0]:
                if GV[s0, w0] > GV[s0, u0] + 1: GV[s0, w0] = GV[s0, u0] + 1; nx.append(w0)
        fr = nx
def setdist(sets):
    M = np.zeros((len(sets), nV), bool)
    for i, s0 in enumerate(sets): M[i, s0] = True
    dmin = np.where(M[:, None, :], GV.T[None], 10 ** 9).min(2); Dm = np.empty((len(sets), len(sets)), int)
    for k in range(len(sets)): Dm[:, k] = dmin[:, M[k]].min(1)
    return Dm
DP = setdist([g["face"] for g in _G]); DT_ = setdist([g["carrier_face"] for g in _G])
def Q(D):
    q = {}; s = D["sid"]; h = D["h"]; phi = D["phi"]
    dP = DP[s[:-1], s[1:]]; dT = DT_[s[:-1], s[1:]]
    for x in sorted(set(h.tolist())):
        w = h == x; q[f"H: h={x} sum d_P"] = ("H", int(dP[w].sum())); q[f"H: h={x} sum d_T"] = ("H", int(dT[w].sum()))
    q["H: L1 dist d_P by h"] = ("H", L1dist(dP, h, [0, 1, 2, 3])); q["H: L1 dist d_T by h"] = ("H", L1dist(dT, h, [0, 1, 2, 3]))
    q["PHI: L1 dist d_P by phi_n"] = ("PHI", L1dist(dP, phi[:-1], [0, 1, 2, 3])); q["PHI: L1 dist d_T by phi_n"] = ("PHI", L1dist(dT, phi[:-1], [0, 1, 2, 3]))
    q["TRANS: sum d_P"] = ("TRANS", int(dP.sum())); q["TRANS: sum d_T"] = ("TRANS", int(dT.sum())); q["TRANS: #(d_P = 0)"] = ("TRANS", int((dP == 0).sum()))
    return q
if __name__ == "__main__":
    json.dump(dict(results=evaluate(), graph_diameter=int(GV.max()), n_interior_states=int(sum(1 for g in _G if g["nT"] == 0))),
              open(os.path.join(OUT, "10_skeleton.json"), "w"), indent=1); print("10 done")
