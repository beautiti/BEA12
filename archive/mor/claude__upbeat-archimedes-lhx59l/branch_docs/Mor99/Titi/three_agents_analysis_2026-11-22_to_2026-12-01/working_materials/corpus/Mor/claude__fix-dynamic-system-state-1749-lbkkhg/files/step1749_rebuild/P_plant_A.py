#!/usr/bin/env python3
"""Blind plant A (PREREG_P.md): a context-conditioned SELECTION rule planted in the middle of the real series.
For eligible transitions (one context value, a window of Hebrew years inside 5774..5784, a hidden fraction p),
the true next state is replaced by the state that one of the 30 rules of T3_rules.py selects from D minus X_t
(ties -> smallest z), computed sequentially on the planted history.
Writes planted_A.json and sealed/plant_A.json (key + affected steps, not in git).  Prints the key's sha256."""
import sys, os, json, hashlib, secrets
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import T3_rules as T
import P_contexts
from common import load_records, N_D

rng = secrets.SystemRandom()
R = load_records("s11.json"); n = len(R)
ctx, year = P_contexts.build(R)
FAMS = [f for f in ctx if f != "all"]
while True:
    fam = rng.choice(FAMS); val = rng.choice(sorted(set(ctx[fam]), key=str))
    y0 = rng.randint(5774, 5782); y1 = min(5784, y0 + rng.randint(1, 5))
    elig = [t for t in range(2, n - 1) if ctx[fam][t] == val and y0 <= year[t] <= y1]
    if 20 <= len(elig) <= 90: break
k = rng.randrange(15); direction = rng.choice(["min", "max"]); p = rng.choice([1.0, 0.75, 0.5])
salt = secrets.token_hex(8)

def unrank(rk):
    x = []
    for kk in range(6, 0, -1):
        c = kk - 1
        while comb(c + 1, kk) <= rk: c += 1
        x.append(c + 1); rk -= comb(c, kk)
    return sorted(x)

applied = []
for t in elig:
    if int(hashlib.sha256(f"{salt}:{t}".encode()).hexdigest(), 16) / 2**256 >= p: continue
    best = None
    for s0 in range(0, N_D, T.CH):
        sl = slice(s0, min(s0 + T.CH, N_D)); s = T.scores(t, sl)[k].astype(np.int64); zz = T.ZZ[sl]
        s = s if direction == "min" else -s
        s = np.where(zz == T.z[t], np.iinfo(np.int64).max, s)
        m = s.min(); cand = int(zz[s == m].min())
        if best is None or m < best[0] or (m == best[0] and cand < best[1]): best = (m, cand)
    zn = best[1]; C = zn % 7 + 1; rk = zn // 7; x = unrank(rk)
    from common import mvec
    R[t + 1].update(x=x, C=C, rank=rk, z=zn)
    T.M[t + 1] = mvec(x, C); T.z[t + 1] = zn; T.rk[t + 1] = rk; T.mask[t + 1] = sum(1 << (v - 1) for v in x)
    applied.append(t)
affected = sorted({u for t in applied for u in (t, t + 1, t + 2, t + 3) if 2 <= u <= n - 2})
for r in R:
    r["phi"] = r["phi_repo"]; r.pop("phi_repo", None); r.pop("t", None)
json.dump(R, open("planted_A.json", "w"))
os.makedirs("sealed", exist_ok=True)
json.dump(dict(family=fam, value=str(val), window=[y0, y1], rule=[T.NAMES[k], direction], fraction=p,
               eligible=len(elig), applied=applied, affected=affected, salt=salt), open("sealed/plant_A.json", "w"), indent=1)
print("planted_A.json written ; sealed key sha256:", hashlib.sha256(open("sealed/plant_A.json", "rb").read()).hexdigest())
