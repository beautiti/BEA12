"""08: section 3a. For every phi: E_phi, conv(E_phi) relative to P_128 (number of hull vertices, exact 7!vol, P-vertices in E_phi, P-facets
touched), barycenter (exact; quantity ||N S_phi - n_phi S||^2) and inertia matrix (exact; quantity trace numerator n sum||m||^2 - ||S_phi||^2). Sigma_N range in the full sequence and in each block.
Output: 08_hulls_barycenter.json"""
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
from scipy.spatial import ConvexHull
from fractions import Fraction as Fr
_P = json.load(open(os.path.join(OUT, "03_P128.json"))); VP = np.array(_P["vertices"])
def hull(M):
    if len(M) < 8 or np.linalg.matrix_rank((M[:, :7] - M[0, :7]).astype(float)) < 7: return 0, 0
    X = M[:, :7].astype(float); hh = ConvexHull(X, qhull_options="Qt"); apex = X[hh.vertices[0]]
    vol = int(np.rint(np.abs(np.linalg.det(X[hh.simplices] - apex))).sum()); assert abs(vol - hh.volume * 5040) <= 1e-6 * vol + 1
    return len(hh.vertices), vol
def Q(D):
    q = {}; m = D["m"]; phi = D["phi"]; N = len(m); S = m.sum(0)
    for g in range(7):
        w = phi == g; n = int(w.sum())
        if n == 0: continue
        Mg = m[w]; Sg = Mg.sum(0)
        q[f"PHI: phi={g} ||bary - bary_all||^2 num"] = ("PHI", int(((N * Sg - n * S) ** 2).sum()))
        q[f"PHI: phi={g} trace inertia num"] = ("PHI", int(n * (Mg * Mg).sum() - (Sg ** 2).sum()))
        nv, vol = hull(Mg)
        q[f"PHI: phi={g} #vertices conv(E_phi)"] = ("PHI", nv); q[f"PHI: phi={g} 7!vol conv(E_phi)"] = ("PHI", vol)
        q[f"PHI: phi={g} #P-vertices in E_phi"] = ("PHI", int((np.abs(VP[:, None, :] - Mg[None]).sum(2) == 0).any(1).sum()))
        q[f"PHI: phi={g} #P-facets touched"] = ("PHI", int(D["Tm"][w].any(0).sum()))
    return q
if __name__ == "__main__":
    D = dataset("full"); m = D["m"]; desc = {}
    for g in range(7):
        w = D["phi"] == g; n = int(w.sum())
        if n == 0: continue
        Mg = m[w]; Sg = Mg.sum(0)
        bary = [str(Fr(int(x), n)) for x in Sg]
        inert = [[str(Fr(int(n * (Mg[:, a] * Mg[:, b]).sum() - Sg[a] * Sg[b]), n * n)) for b in range(8)] for a in range(8)]
        desc[str(g)] = dict(n=n, barycenter=bary, inertia=inert)
    json.dump(dict(results=evaluate(), descriptive=desc), open(os.path.join(OUT, "08_hulls_barycenter.json"), "w"), indent=1); print("08 done")
