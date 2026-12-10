"""07: section 3a. Facet incidence of P_128 (|T|, dim of minimal face, the 128-facet tight vectors) compared by phi_n (state m_n) and by
exact h_{n+1} (arrival state m_{n+1}); interior / boundary / inner-boundary classification and the binary transition sequences along n.
Every quantity is compared with its Sigma_N range in the full sequence and in each block. Output: 07_facets_boundary.json"""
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
LT = list(range(int(ALL["nT"].max()) + 1)); LD = list(range(8))
def facetL1(Tm, g):
    n = len(Tm); c = Tm.sum(0).astype(np.int64); tot = 0
    for gg in np.unique(g):
        w = g == gg; tot += int(np.abs(n * Tm[w].sum(0) - int(w.sum()) * c).sum())
    return tot
def runs(s):
    ch = np.flatnonzero(np.diff(s) != 0); lens = np.diff(np.r_[-1, ch, len(s) - 1]); return len(lens), int(lens.max())
def Q(D):
    q = {}; phi, h = D["phi"], D["h"]
    q["PHI: L1 dist |T| by phi"] = ("PHI", L1dist(D["nT"], phi, LT)); q["PHI: L1 dist dim face by phi"] = ("PHI", L1dist(D["d"], phi, LD))
    q["PHI: L1 dist 128-facet tight counts by phi"] = ("PHI", facetL1(D["Tm"], phi))
    q["PHI: L1 dist boundary by phi"] = ("PHI", L1dist(D["bnd"], phi, [0, 1])); q["PHI: L1 dist inner boundary by phi"] = ("PHI", L1dist(D["inner"], phi, [0, 1]))
    q["H: L1 dist |T(m_n+1)| by h"] = ("H", L1dist(D["nT"][1:], h, LT)); q["H: L1 dist dim face(m_n+1) by h"] = ("H", L1dist(D["d"][1:], h, LD))
    q["H: L1 dist 128-facet tight counts(m_n+1) by h"] = ("H", facetL1(D["Tm"][1:], h))
    for nm in ("bnd", "inner"):
        s = D[nm]; code = s[:-1] * 2 + s[1:]
        for a in (0, 1):
            for b in (0, 1): q[f"TRANS: {nm} transitions {a}{b}"] = ("TRANS", int((code == a * 2 + b).sum()))
        r, mx = runs(s); q[f"TRANS: {nm} #runs"] = ("TRANS", r); q[f"TRANS: {nm} max run"] = ("TRANS", mx)
        q[f"H: L1 dist {nm} transition (00,01,10,11) by h"] = ("H", L1dist(code, h, [0, 1, 2, 3]))
        q[f"PHI: L1 dist {nm} transition by phi_n"] = ("PHI", L1dist(code, phi[:-1], [0, 1, 2, 3]))
    return q
if __name__ == "__main__":
    D = dataset("full")
    desc = dict(nT_by_phi={str(g): np.bincount(D["nT"][D["phi"] == g], minlength=len(LT)).tolist() for g in range(7) if (D["phi"] == g).any()},
                d_by_phi={str(g): np.bincount(D["d"][D["phi"] == g], minlength=8).tolist() for g in range(7) if (D["phi"] == g).any()},
                nT_next_by_h={str(x): np.bincount(D["nT"][1:][D["h"] == x], minlength=len(LT)).tolist() for x in sorted(set(D["h"].tolist()))},
                d_next_by_h={str(x): np.bincount(D["d"][1:][D["h"] == x], minlength=8).tolist() for x in sorted(set(D["h"].tolist()))},
                interior=int((D["nT"] == 0).sum()), boundary=int((D["nT"] >= 1).sum()), inner=int(D["inner"].sum()))
    json.dump(dict(results=evaluate(), descriptive=desc), open(os.path.join(OUT, "07_facets_boundary.json"), "w"), indent=1); print("07 done")
