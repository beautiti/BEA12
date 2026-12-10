"""14: case B vs case C. In a skew product (case B) the time coordinate evolves independently of the state; in an extended phase space with
two-way coupling (case C) the next time coordinate depends on the state. FEEDBACK: given phi_n, L1 distance of phi_{n+1} by j_n, by d(m_n),
by |T|_n, by [C_n in x]. HQ: dependence on floor(h/7) beyond (phi_n, phi_{n+1}) (the coordinate absent from M): L1 distance of ||v||_1 by
floor(h/7) within each (phi_n, phi_{n+1}). Output: 14_feedback_caseC.json"""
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
def Q(D):
    q = {}; phi = D["phi"]
    for nm, lv in (("j", range(7)), ("d", range(8)), ("nT", range(int(ALL["nT"].max()) + 1)), ("inner", range(2))):
        a = D[nm]; tot = 0
        for g in np.unique(phi[:-1]):
            w = phi[:-1] == g; tot += L1dist(a[:-1][w], phi[1:][w], list(lv))
        q[f"FEEDBACK: sum_phi_n L1 dist {nm}_n by phi_n+1"] = ("FEEDBACK", tot)
    v = np.diff(D["m"], axis=0); L1 = np.abs(v).sum(1); pair = phi[:-1] * 7 + phi[1:]; tot = 0
    for pp in np.unique(pair):
        w = pair == pp
        if len(np.unique(D["q"][w])) > 1: tot += L1dist(L1[w], D["q"][w], list(range(73)))
    q["HQ: sum_pair L1 dist ||v||_1 by floor(h/7)"] = ("HQ", tot)
    return q
if __name__ == "__main__":
    json.dump(dict(results=evaluate()), open(os.path.join(OUT, "14_feedback_caseC.json"), "w"), indent=1); print("14 done")
