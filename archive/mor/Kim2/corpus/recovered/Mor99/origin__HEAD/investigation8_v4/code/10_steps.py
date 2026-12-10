"""10: step vectors v_n = m_{n+1} - m_n ∈ V_0. Exact multisets of ||v||_1, ||v||_2^2, ||v||_inf for every exact h and every transition
class; direct comparison h=3, h=4, h>=7 (exact fractions); values occurring in one transition class only (>= 8 steps, class meets
condition, consistent over blocks); cone{v_n : class} for classes with n >= 8 and rank 7: whole V_0, or a universal half-space w·v >= 0
(proper cone: missing basis directions listed). Output: 10_steps.json"""
import csv, json, os, collections
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); TC = json.load(open(os.path.join(OUT, "04_time_classes.json")))
m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R]); t = np.array([int(r["t"]) for r in R]); h = np.diff(t)
v = np.diff(m, axis=0); L1 = np.abs(v).sum(1); L2 = (v * v).sum(1); Li = np.abs(v).max(1)
blocks = [set(range(a, b + 1)) for a, b, _ in TC["blocks"]]
ms = lambda a: {str(k): int(c) for k, c in zip(*np.unique(a, return_counts=True))}
by_h = {}
for hv in sorted(set(h.tolist())):
    w = h == hv; by_h[str(hv)] = dict(n=int(w.sum()), L1=ms(L1[w]), L2sq=ms(L2[w]), Linf=ms(Li[w]),
                                     mean_L1=str(Fr(int(L1[w].sum()), int(w.sum()))), mean_L2sq=str(Fr(int(L2[w].sum()), int(w.sum()))),
                                     mean_Linf=str(Fr(int(Li[w].sum()), int(w.sum()))))
g7 = h >= 7; g3 = h == 3; g4 = h == 4; g34 = g3 | g4
mean = lambda a, w: Fr(int(a[w].sum()), int(w.sum())) if w.sum() else None
diff = lambda x, y: "undefined (empty group)" if x is None or y is None else str(x - y)
comp = {nm: dict(mean_h4_minus_h3=diff(mean(a, g4), mean(a, g3)),
                 mean_hge7_minus_h34=diff(mean(a, g7), mean(a, g34)),
                 values_h_ge7=a[g7].tolist(), min_max_h3=[int(a[g3].min()), int(a[g3].max())] if g3.any() else None, min_max_h4=[int(a[g4].min()), int(a[g4].max())] if g4.any() else None)
        for nm, a in (("L1", L1), ("L2sq", L2), ("Linf", Li))}
# transition classes: supports of norm values, exclusive values
TCl = TC["transition_classes"]; occ = collections.defaultdict(lambda: collections.defaultdict(list))
for k, c in TCl.items():
    for n in c["steps"]:
        for nm, a in (("L1", L1), ("L2sq", L2), ("Linf", Li)): occ[(nm, int(a[n]))][k].append(n)
excl = []
for it, d in occ.items():
    if len(d) != 1: continue
    (k, idx), = d.items()
    if not (TCl[k]["meets_condition"] and len(idx) >= 8): continue
    cons = [len([n for n in idx if n + 1 in B]) >= 8 for bi, B in enumerate(blocks) if TCl[k]["blocks"][bi]["meets_condition"]]
    excl.append(dict(norm=it[0], value=it[1], cls=k, count=len(idx), status="undecidable" if not cons else ("consistent" if all(cons) else "not consistent")))
# cones
def in_cone(Vs, target):
    r = linprog(np.zeros(len(Vs)), A_eq=Vs[:, :7].T.astype(float), b_eq=target, bounds=[(0, None)] * len(Vs), method="highs")
    return r.status == 0
basis = [np.eye(8)[i] - np.eye(8)[7] for i in range(7)]          # basis of V_0 in coordinates 0..6 (v_7 = -sum)
cones = {}
for k, c in TCl.items():
    st = c["steps"]; Vs = v[st]
    if not (len(st) >= 8 and np.linalg.matrix_rank(Vs[:, :7].astype(float)) == 7):
        cones[k] = dict(n=len(st), counted=False); continue
    whole = all(in_cone(Vs, s * b_[:7]) for b_ in basis for s in (1, -1))
    entry = dict(n=len(st), counted=True, cone_is_whole_V0=whole)
    if not whole:
        entry["basis_directions_not_in_cone"] = [f"{'+' if s > 0 else '-'}(e{i}-e7)" for i, b_ in enumerate(basis) for s in (1, -1) if not in_cone(Vs, s * b_[:7])]
        others = [n for kk, cc in TCl.items() if kk != k for n in cc["steps"]]
        entry["n_other_steps_outside_cone"] = sum(1 for n in others if not in_cone(Vs, v[n, :7].astype(float)))
    cones[k] = entry
json.dump(dict(by_exact_h=by_h, comparison_h3_h4_hge7=comp, exclusive_norm_values=excl, cones=cones),
          open(os.path.join(OUT, "10_steps.json"), "w"), indent=1)
print("10 done", len(excl), {k: c.get("cone_is_whole_V0") for k, c in cones.items() if c["counted"]})
