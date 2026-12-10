#!/usr/bin/env python3
"""Blind plant B (PREREG_P.md): a context-conditioned deterministic update of C, planted in the middle of
the real series.  All parameters are drawn from the operating-system random source and written ONLY to
sealed/plant_B.json (not in git); the detector never reads it.  Output: planted_B.json (same format as
s11.json).  The sha256 of the sealed key is printed so it can be committed before detection."""
import sys, os, json, hashlib, secrets
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_records
import P_contexts

rng = secrets.SystemRandom()
R = load_records("s11.json"); n = len(R)
ctx, year = P_contexts.build(R)
FAMS = [f for f in ctx if f != "all"]
while True:
    fam = rng.choice(FAMS); vals = sorted(set(ctx[fam]), key=str); val = rng.choice(vals)
    y0 = rng.randint(5774, 5782); y1 = min(5784, y0 + rng.randint(1, 5))
    elig = [t for t in range(1, n - 1) if ctx[fam][t] == val and y0 <= year[t] <= y1]
    if len(elig) >= 25: break
p = rng.choice([1.0, 0.75, 0.5])
table = {c: rng.randint(1, 7) for c in range(1, 8)}            # C_(t+1) := table[C_t]
salt = secrets.token_hex(8)
applied = []
for t in elig:
    h = int(hashlib.sha256(f"{salt}:{t}".encode()).hexdigest(), 16) / 2**256
    if h < p:
        r = R[t + 1]; newC = table[R[t]["C"]]
        r["C"] = newC; r["z"] = 7 * r["rank"] + newC - 1; applied.append(t)
for r in R:
    r["phi"] = r["phi_repo"]; r.pop("phi_repo", None); r.pop("t", None)  # store in the file's own convention
json.dump(R, open("planted_B.json", "w"))
os.makedirs("sealed", exist_ok=True)
key = dict(family=fam, value=str(val), window=[y0, y1], target="C_t+1", key="(C_t)", table=table,
           fraction=p, eligible=len(elig), applied=len(applied), salt=salt)
json.dump(key, open("sealed/plant_B.json", "w"), indent=1)
print("planted_B.json written ; sealed key sha256:", hashlib.sha256(open("sealed/plant_B.json", "rb").read()).hexdigest())
