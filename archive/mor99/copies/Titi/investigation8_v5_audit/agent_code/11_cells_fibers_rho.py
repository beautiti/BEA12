"""11: section 3c. Insertion cells j: distribution of j by phi, transitions (j_n -> j_{n+1}) by exact h and by phi_n, and each transition cell
count. Contraction ratio, both formulas of config_v5.json: rho_L1 = ||Δm||_1/||Δu||_1 and rho_L2 = ||Δm||_2/||Δu||_2, sums per exact h and per
(j_n, j_{n+1}). Fibers: f_{n+1} given (f_n, phi_n); after f_n = 1: f_{n+1} for C_n in x vs C_n not in x. Output: 11_cells_fibers_rho.json"""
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
    q = {}; j = D["j"]; f = D["f"]; inner = D["inner"]; h = D["h"]; phi = D["phi"]
    jj = j[:-1] * 7 + j[1:]
    q["PHI: L1 dist j by phi"] = ("PHI", L1dist(j, phi, list(range(7)))); q["PHI: L1 dist (j_n,j_n+1) by phi_n"] = ("PHI", L1dist(jj, phi[:-1], list(range(49))))
    q["H: L1 dist (j_n,j_n+1) by h"] = ("H", L1dist(jj, h, list(range(49))))
    for a in range(4):
        for b in range(4): q[f"TRANS: #(j {a}->{b})"] = ("TRANS", int((jj == a * 7 + b).sum()))
    dm = np.diff(D["m"], axis=0); du = np.diff(D["u"], axis=0)
    r1 = np.abs(dm).sum(1) / np.abs(du).sum(1); r2 = np.sqrt((dm * dm).sum(1)) / np.sqrt((du * du).sum(1))
    for x in sorted(set(h.tolist())):
        w = h == x; q[f"H: h={x} sum rho_L1"] = ("H", float(r1[w].sum())); q[f"H: h={x} sum rho_L2"] = ("H", float(r2[w].sum()))
    JV = np.unique(ALL["j"])                       # values of j in the multiset (identical under every permutation)
    for c in [a * 7 + b for a in JV for b in JV]:  # every cell is defined; the sum over an empty cell is 0
        w = jj == c; q[f"TRANS: (j {c // 7}->{c % 7}) sum rho_L1"] = ("TRANS", float(r1[w].sum())); q[f"TRANS: (j {c // 7}->{c % 7}) sum rho_L2"] = ("TRANS", float(r2[w].sum()))
    tot = 0
    for a in np.unique(f[:-1]):
        w = f[:-1] == a; tot += L1dist(f[1:][w], phi[:-1][w], list(range(1, 8)))
    q["PHI: sum_f_n L1 dist f_n+1 by phi_n"] = ("PHI", tot)
    w = f[:-1] == 1
    q["TRANS: after f_n=1: L1 dist f_n+1 by [C_n in x]"] = ("TRANS", L1dist(f[1:][w], inner[:-1][w], list(range(1, 8))))
    q["PHI: L1 dist [f=1 and C not in x] by phi"] = ("PHI", L1dist(((f == 1) & (inner == 0)).astype(int), phi, [0, 1]))
    return q
if __name__ == "__main__":
    D = dataset("full"); j, f, inner, phi, h = D["j"], D["f"], D["inner"], D["phi"], D["h"]
    desc = dict(j_by_phi={str(g): np.bincount(j[phi == g], minlength=7).tolist() for g in range(7) if (phi == g).any()},
                j_transitions_by_h={str(x): [[int(((j[:-1] == a) & (j[1:] == b) & (h == x)).sum()) for b in range(4)] for a in range(4)] for x in sorted(set(h.tolist()))},
                f1_C_in_x=[int(((f == 1) & (inner == 1)).sum()), int(inner.sum())],
                after_f1={"C_in_x": np.bincount(f[1:][(f[:-1] == 1) & (inner[:-1] == 1)], minlength=8).tolist(),
                          "C_not_in_x": np.bincount(f[1:][(f[:-1] == 1) & (inner[:-1] == 0)], minlength=8).tolist()},
                rho_formulas=CFG["contraction_ratio"])
    json.dump(dict(results=evaluate(), descriptive=desc), open(os.path.join(OUT, "11_cells_fibers_rho.json"), "w"), indent=1); print("11 done")
