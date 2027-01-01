"""08: convex hulls conv(E_c) relative to P_128, for classes meeting the size condition (n >= 8, aff dim 7):
vertex count, exact 7!·vol (integer), P-vertices contained, Hausdorff_L1(V_P, E_c); pairwise inclusion conv(E_a) ⊆ conv(E_b)
and intersection conv(E_a) ∩ conv(E_b) (witness point). Non-hereditary -> also per block (blocks where both classes meet the condition).
Output: 08_hulls.json"""
import json, os, csv, itertools
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); TC = json.load(open(os.path.join(OUT, "04_time_classes.json")))
P = json.load(open(os.path.join(OUT, "03_P128.json"))); V = np.array(P["vertices"]); VOL = P["certificate"]["volume_7fact"]
m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R]); blocks = [set(range(a, b + 1)) for a, b, _ in TC["blocks"]]
def adim(M): return int(np.linalg.matrix_rank((M[:, :7] - M[0, :7]).astype(float))) if len(M) > 1 else 0
def cond(M): return len(M) >= 8 and adim(M) == 7
def hull_info(M):
    X = M[:, :7].astype(float); h = ConvexHull(X, qhull_options="Qt"); apex = X[h.vertices[0]]
    vol = int(np.rint(np.abs(np.linalg.det(X[h.simplices] - apex))).sum())
    assert abs(vol - h.volume * 5040) <= 1e-6 * vol + 1
    return h, vol
def included(MA, hB):  # all points of A satisfy every facet inequality of conv(B)
    return bool(np.all(MA[:, :7] @ hB.equations[:, :7].T + hB.equations[:, 7] <= 1e-9))
def intersect(MA, MB):  # find lam, mu >= 0, sum 1, A^T lam = B^T mu
    a, b = len(MA), len(MB)
    Aeq = np.zeros((9, a + b)); Aeq[:7, :a] = MA[:, :7].T; Aeq[:7, a:] = -MB[:, :7].T; Aeq[7, :a] = 1; Aeq[8, a:] = 1
    r = linprog(np.zeros(a + b), A_eq=Aeq, b_eq=np.r_[np.zeros(7), 1, 1], bounds=[(0, None)] * (a + b), method="highs")
    if r.status != 0: return False, None
    pt = r.x[:a] @ MA[:, :7]; return True, [round(float(x), 6) for x in pt]
res = {}
for ctype, key in (("phi_classes", "members"), ("transition_classes", "arrival_states")):
    Cs = {k: np.array(sorted(c[key])) for k, c in TC[ctype].items() if c["meets_condition"]}
    info = {}; H = {}
    for k, idx in Cs.items():
        h, vol = hull_info(m[idx]); H[k] = h
        info[k] = dict(n=len(idx), n_hull_vertices=len(h.vertices), vol_7fact=vol, vol_fraction=[vol, VOL],
                       P_vertices_in_E=int((np.abs(V[:, None, :] - m[idx][None]).sum(2) == 0).any(1).sum()),
                       hausdorff_L1_VP_E=int(np.abs(V[:, None, :] - m[idx][None]).sum(2).min(1).max()))
    pairs = {}
    for a, b in itertools.permutations(Cs, 2):
        inc = included(m[Cs[a]], H[b])
        if a < b:
            ok, wit = intersect(m[Cs[a]], m[Cs[b]])
        else:
            ok, wit = pairs[f"{b}|{a}"]["intersect"], pairs[f"{b}|{a}"]["witness"]
        blk = []
        for bi, B in enumerate(blocks):
            ia = np.array([n for n in Cs[a] if n in B]); ib = np.array([n for n in Cs[b] if n in B])
            if len(ia) and len(ib) and cond(m[ia]) and cond(m[ib]):
                hb, _ = hull_info(m[ib]); okb, _ = intersect(m[ia], m[ib])
                blk.append(dict(block=bi, included=included(m[ia], hb), intersect=okb))
        pairs[f"{a}|{b}"] = dict(included_a_in_b=inc, intersect=ok, witness=wit, blocks=blk,
                                 inclusion_consistent=(inc and len(blk) > 0 and all(x["included"] for x in blk)),
                                 intersection_consistent=(ok and len(blk) > 0 and all(x["intersect"] for x in blk)))
    res[ctype] = dict(hulls=info, pairs=pairs)
json.dump(res, open(os.path.join(OUT, "08_hulls.json"), "w"), indent=1)
print("08 done", {ct: (len(d["hulls"]), sum(p["included_a_in_b"] for p in d["pairs"].values()), sum(p["intersect"] for p in d["pairs"].values()), len(d["pairs"])) for ct, d in res.items()})
