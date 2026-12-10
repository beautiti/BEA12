"""09: section 3b. Step vectors v_n = m_{n+1} - m_n in V_0: exact sums of ||v||_1, ||v||_2^2, ||v||_inf for every exact h (fixed group sizes, so
sums are equivalent to means), L1 distance of the norm distributions by h and by phi_n, direct comparisons h=4 vs h=3 and h>=7 vs h in {3,4}
(exact integer numerators), D_1 and cos by Δn = k (k = 1..30) and by Δt (all pairs with Δt <= 105 days, no cap on k).
Output: 09_steps_lags.json"""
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
K = CFG["lags"]["k_max"]; DTMAX = CFG["lags"]["dt_max_days"]
def Q(D):
    q = {}; m = D["m"]; h = D["h"]; phi = D["phi"]; t = D["t"]
    v = np.diff(m, axis=0); L1 = np.abs(v).sum(1); L2 = (v * v).sum(1); Li = np.abs(v).max(1); nv = np.sqrt(L2)
    for x in sorted(set(h.tolist())):
        w = h == x
        q[f"H: h={x} sum||v||_1"] = ("H", int(L1[w].sum())); q[f"H: h={x} sum||v||_2^2"] = ("H", int(L2[w].sum())); q[f"H: h={x} sum||v||_inf"] = ("H", int(Li[w].sum()))
    for nm, a, lv in (("||v||_1", L1, range(73)), ("||v||_2^2", L2, range(2 * 36 * 36 + 1)), ("||v||_inf", Li, range(37))):
        q[f"H: L1 dist {nm} distribution by h"] = ("H", L1dist(a, h, list(lv))); q[f"PHI: L1 dist {nm} distribution by phi_n"] = ("PHI", L1dist(a, phi[:-1], list(lv)))
        g4, g3, g7, g34 = h == 4, h == 3, h >= 7, (h == 3) | (h == 4)
        if g4.any() and g3.any(): q[f"H: [mean{nm}(h=4)-mean(h=3)] num"] = ("H", int(a[g4].sum() * g3.sum() - a[g3].sum() * g4.sum()))
        if g7.any(): q[f"H: [mean{nm}(h>=7)-mean(h in 3,4)] num"] = ("H", int(a[g7].sum() * g34.sum() - a[g34].sum() * g7.sum()))
    for k in range(1, min(K, len(m) - 2) + 1):
        q[f"TRANS: D1(k={k}) sum"] = ("TRANS", int(np.abs(m[k:] - m[:-k]).sum()))
        q[f"TRANS: cos(k={k}) sum"] = ("TRANS", float(((v[:-k] * v[k:]).sum(1) / (nv[:-k] * nv[k:])).sum()))
    I, J = np.triu_indices(len(m), 1); s = (t[J] - t[I]) <= DTMAX; I, J = I[s], J[s]; DT = t[J] - t[I]
    d1 = np.abs(m[J] - m[I]).sum(1)
    for dt in np.unique(DT): q[f"H: D1(dt={dt}) sum"] = ("H", int(d1[DT == dt].sum()))
    sv = J <= len(m) - 2; Iv, Jv, DTv = I[sv], J[sv], DT[sv]; cv = (v[Iv] * v[Jv]).sum(1) / (nv[Iv] * nv[Jv])
    for dt in np.unique(DTv): q[f"H: cos(dt={dt}) sum"] = ("H", float(cv[DTv == dt].sum()))
    return q

if __name__ == "__main__":
    D = dataset("full"); m = D["m"]; h = D["h"]; v = np.diff(m, axis=0); L1 = np.abs(v).sum(1); L2 = (v * v).sum(1); Li = np.abs(v).max(1)
    ms = lambda a: {str(k): int(c) for k, c in zip(*np.unique(a, return_counts=True))}
    desc = {str(x): dict(n=int((h == x).sum()), L1=ms(L1[h == x]), L2sq=ms(L2[h == x]), Linf=ms(Li[h == x])) for x in sorted(set(h.tolist()))}
    json.dump(dict(results=evaluate(), descriptive_exact_norm_distributions_by_h=desc), open(os.path.join(OUT, "09_steps_lags.json"), "w"), indent=1); print("09 done")
