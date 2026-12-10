"""15: Sigma_N, descriptive only (outside the decision). B = 999 permutations of the state index, time axis fixed, seed 20261121.
For each phi-class and transition class: number of distinct facets, minimal faces, j values and f values occupied; reported as the
range [min, max] over Sigma_N next to the observed value. Output: 15_sigmaN.json"""
import csv, json, os, hashlib
import numpy as np
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); G = json.load(open(os.path.join(OUT, "05_state_geometry.json")))
TC = json.load(open(os.path.join(OUT, "04_time_classes.json"))); N = len(R)
j = np.array([int(r["j"]) for r in R]); f = np.array([int(r["f"]) for r in R])
T = [frozenset(g["T"]) for g in G]; face = [tuple(g["face"]) for g in G]
cls = {f"phi {k}": c["members"] for k, c in TC["phi_classes"].items()}
cls.update({f"tr {k}": c["arrival_states"] for k, c in TC["transition_classes"].items()})
def q(p):
    o = {}
    for k, idx in cls.items():
        s = p[idx]
        o[k] = (len(set().union(*[T[i] for i in s])), len({face[i] for i in s}), len(set(j[s].tolist())), len(set(f[s].tolist())))
    return o
obs = q(np.arange(N)); rng = np.random.default_rng(20261121); P = np.stack([rng.permutation(N) for _ in range(999)])
rows = [q(p) for p in P]
names = ["#facets", "#minimal faces", "#j values", "#f values"]
out = {k: {names[i]: dict(observed=obs[k][i], min=min(r[k][i] for r in rows), max=max(r[k][i] for r in rows)) for i in range(4)} for k in cls}
json.dump(dict(B=999, seed=20261121, permutations_sha256=hashlib.sha256(P.astype(np.int32).tobytes()).hexdigest(),
               note="descriptive only; not used in the decision", classes=out), open(os.path.join(OUT, "15_sigmaN.json"), "w"), indent=1)
print("15 done")
