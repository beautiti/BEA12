"""07: universal face statements. For each class c: T_cap(c) = ∩_{n in c} T(m_n); minimal face of P_128 containing E_c
(vertices tight on all of T_cap); k = 7 - rank(A_{T_cap}). Counted (decision A) iff T_cap != ∅ and n_c >= k + 2.
Constraint against other classes: points of other classes outside that face. Hereditary -> consistent in every part.
Output: 07_universal_faces.json"""
import csv, json, os
import numpy as np
OUT = os.environ["OUT"]
G = json.load(open(os.path.join(OUT, "05_state_geometry.json"))); TC = json.load(open(os.path.join(OUT, "04_time_classes.json")))
P = json.load(open(os.path.join(OUT, "03_P128.json"))); F = np.array(P["facets"]); A = F[:, :7]
N = len(G); Tsets = [set(g["T"]) for g in G]
res = {}
for ctype, key in (("phi_classes", "members"), ("transition_classes", "arrival_states")):
    out = {}
    allstates = set()
    for c in TC[ctype].values(): allstates |= set(c[key])
    for k, c in TC[ctype].items():
        st = c[key]; tcap = set.intersection(*[Tsets[n] for n in st])
        kdim = 7 - (int(np.linalg.matrix_rank(A[sorted(tcap)].astype(float))) if tcap else 0)
        others_outside = [n for n in allstates - set(st) if not tcap <= Tsets[n]] if tcap else []
        counted = bool(tcap) and len(st) >= kdim + 2
        out[k] = dict(n=len(st), T_cap=sorted(tcap), face_dim=kdim, counted=counted,
                      n_other_points_outside_face=len(others_outside), constraint=bool(counted and others_outside))
    res[ctype] = out
json.dump(res, open(os.path.join(OUT, "07_universal_faces.json"), "w"), indent=1)
print("07 done", {ct: [k for k, v in d.items() if v["constraint"]] for ct, d in res.items()})
