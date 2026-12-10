"""09: exact separation by an integer hyperplane between classes meeting the size condition (n >= 8, aff dim 7):
find w ∈ Z^7, c with w·a < c < w·b strictly; verified in exact integer arithmetic. Hereditary -> consistent in every part.
Also verifies the simplex facts behind the size condition: 8 affinely independent points of S -> every bipartition separable;
9 points -> a Radon partition (non-separable bipartition) exists. Output: 09_separation.json"""
import json, os, csv, itertools
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); TC = json.load(open(os.path.join(OUT, "04_time_classes.json")))
m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R])
def sep(MA, MB):
    A7, B7 = MA[:, :7].astype(float), MB[:, :7].astype(float)
    Aub = np.vstack([np.c_[A7, -np.ones(len(A7))], np.c_[-B7, np.ones(len(B7))]])
    r = linprog(np.zeros(8), A_ub=Aub, b_ub=-np.ones(len(A7) + len(B7)), bounds=[(None, None)] * 8, method="highs")
    if r.status != 0: return None
    fr = [Fraction(x).limit_denominator(10 ** 6) for x in r.x]; den = int(np.lcm.reduce([q.denominator for q in fr]))
    w = [int(q * den) for q in fr]; c = w[7]
    ok = all(int(np.dot(w[:7], a[:7])) < c for a in MA) and all(int(np.dot(w[:7], b[:7])) > c for b in MB)
    return dict(w=w[:7], c=c) if ok else "LP feasible but integer certificate failed"
res = {}
for ctype, key in (("phi_classes", "members"), ("transition_classes", "arrival_states")):
    Cs = {k: sorted(c[key]) for k, c in TC[ctype].items() if c["meets_condition"]}
    out = {}
    for a, b in itertools.combinations(Cs, 2):
        s = sep(m[Cs[a]], m[Cs[b]]); out[f"{a}|{b}"] = dict(separable=s is not None and not isinstance(s, str), certificate=s)
    res[ctype] = dict(pairs=out, n_pairs=len(out), n_separable=sum(v["separable"] for v in out.values()))
# simplex / Radon facts on points of S
rng = np.random.default_rng(0)
while True:
    p8 = m[rng.choice(len(m), 8, replace=False)]
    if np.linalg.matrix_rank((p8[:, :7] - p8[0, :7]).astype(float)) == 7: break
bip8 = [S for r_ in range(1, 5) for S in itertools.combinations(range(8), r_) if not (r_ == 4 and 0 not in S)]
all8 = all(isinstance(sep(p8[list(S)], p8[[i for i in range(8) if i not in S]]), dict) for S in bip8)
p9 = np.vstack([p8, m[rng.choice(len(m), 1)]])
non9 = [list(S) for r_ in range(1, 5) for S in itertools.combinations(range(9), r_)
        if sep(p9[list(S)], p9[[i for i in range(9) if i not in S]]) is None]
res["simplex_facts"] = dict(points8=p8.tolist(), n_bipartitions_8=len(bip8), all_8_bipartitions_separable=all8,
                            points9=p9.tolist(), radon_partitions_9=non9)
json.dump(res, open(os.path.join(OUT, "09_separation.json"), "w"), indent=1)
print("09 done", {k: (v["n_separable"], v["n_pairs"]) for k, v in res.items() if k != "simplex_facts"}, all8, len(non9))
