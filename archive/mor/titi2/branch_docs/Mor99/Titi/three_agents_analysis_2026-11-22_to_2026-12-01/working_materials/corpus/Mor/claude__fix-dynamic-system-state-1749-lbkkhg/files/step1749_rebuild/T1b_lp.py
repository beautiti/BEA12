#!/usr/bin/env python3
"""Test 1, stage B (pre-registered): f(y, c) = w(c) . phi(y), phi(y) = (m(y), m(y)^2) in Z^16, on the calendar
classes that passed stage A (no revealed-preference cycle) and contain >= 1 train and >= 1 test step.
w is solved in exact rational arithmetic (z3) from the TRAIN steps of the class by cutting planes:
   w . (phi(X_(t+1)) - phi(y)) >= 1   for every y in N(x_t), y != X_(t+1), y != X_t.
Then, unchanged, it predicts every TEST step of the class as argmax over N(x_t) (ties -> smallest z)."""
import sys, os, io, contextlib, collections, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, z3
with contextlib.redirect_stdout(io.StringIO()):
    import T1_garp as g
from common import enumerate_D, mvec, N_D
from itertools import combinations

SPLIT = 1400
Dd = enumerate_D(); MM = Dd["mm"].astype(np.float64); ZZ = Dd["z"]; del Dd
PHI_D = np.c_[MM, MM ** 2]                                   # 16 features over all of D (float64, exact for these ints)
combs = np.array(list(combinations(range(1, 38), 6)), dtype=np.int64)
cm = (np.int64(1) << (combs - 1)).sum(1); MASK = np.empty(N_D, dtype=np.int64)
from math import comb as _comb
crank = np.zeros(len(combs), dtype=np.int64)
for k in range(1, 7):
    crank += np.array([_comb(v - 1, k) if v >= 1 else 0 for v in range(39)], dtype=np.int64)[combs[:, k - 1]]
for c in range(1, 8): MASK[7 * crank + (c - 1)] = cm                    # z = 7*colex_rank + C - 1
for _r in g.R:
    if MASK[_r["z"]] != sum(1 << (v - 1) for v in _r["x"]): raise AssertionError("MASK not aligned with z")
del combs, cm, crank
R = g.R; z = [r["z"] for r in R]
mk = [sum(1 << (v - 1) for v in r["x"]) for r in R]
phi_s = lambda i: np.array(mvec(R[i]["x"], R[i]["C"]) + [v * v for v in mvec(R[i]["x"], R[i]["C"])], dtype=np.int64)

def nbr(t, kmin):
    keep = np.bitwise_count(MASK & mk[t]) >= kmin
    keep[z[t]] = False
    return keep

def fit(train, kmin, max_iter=300):
    w = [z3.Real(f"w{i}") for i in range(16)]; s = z3.Solver(); nb = {t: nbr(t, kmin) for t in train}
    for it in range(max_iter):
        if s.check() != z3.sat: return "infeasible", None, it
        mdl = s.model()
        wf = np.array([float(Fraction(str(mdl.eval(v, model_completion=True).as_fraction()))) for v in w])
        sc = PHI_D @ wf; added = 0
        for t in train:
            tgt = z[t + 1]; st = sc[tgt]
            m = nb[t].copy(); m[tgt] = False
            viol = np.flatnonzero(m & (sc >= st - 1 + 1e-9))
            if len(viol):
                top = viol[np.argsort(-sc[viol])[:30]]
                for y in top:
                    d = phi_s(t + 1) - np.r_[MM[y], MM[y] ** 2].astype(np.int64)
                    s.add(z3.Sum([w[i] * int(d[i]) for i in range(16)]) >= 1); added += 1
        if added == 0: return "feasible", wf, it
    return "undecided", None, max_iter

def predict(t, wf, kmin):
    sc = PHI_D @ wf; m = nbr(t, kmin); cand = np.flatnonzero(m)
    best = sc[cand].max(); top = cand[sc[cand] >= best - 1e-9]
    return int(ZZ[top].min()) == z[t + 1]

t0 = time.time()
PARTS = (("N_J1 (|x cap x_t| >= 1)", 1), ("N_J2 (|x cap x_t| >= 2)", 2))
if "--nj1-only" in sys.argv: PARTS = PARTS[:1]
for nn, kmin in PARTS:
    inN = g.NB[nn]; cov = [t for t in range(g.T) if inN(t, t + 1)]
    for cn in list(g.CL)[:3]:
        cls = collections.defaultdict(list)
        for t in cov: cls[g.CL[cn](t)].append(t)
        res = collections.Counter(); te_seen = te_right = 0
        for c, ix in cls.items():
            if len(ix) < 2: continue
            adj = {t: [s for s in ix if s != t and g.ST[s + 1] != g.ST[t + 1] and inN(t, s + 1)] for t in ix}
            if [x for x in g.sccs(ix, adj) if len(x) > 1]: continue
            tr = [t for t in ix if t + 1 <= SPLIT]; te = [t for t in ix if t + 1 > SPLIT]
            if not tr or not te: res["acyclic, no train/test pair"] += 1; continue
            status, wf, it = fit(tr, kmin); res[status] += 1
            if status == "feasible":
                for t in te: te_seen += 1; te_right += predict(t, wf, kmin)
        print(f"{nn}  classes {cn:26s}: {dict(res)} ; test steps predicted {te_seen}, correct {te_right}   ({time.time()-t0:.0f}s)", flush=True)

print("\ncontrol: a planted linear objective must be recovered and predict its own held-out step")
wtrue = np.array([3, -1, 2, 0, 1, -2, 1, 0, -0.5, -0.25, -0.75, -0.5, -0.1, -0.3, -0.6, -0.2])
sc = PHI_D @ wtrue
picks = []
TRP = list(range(100, 1600, 100)); HO = 1650
for t in TRP + [HO]:
    m = nbr(t, 2); cand = np.flatnonzero(m); best = sc[cand].max(); picks.append(int(ZZ[cand[sc[cand] >= best - 1e-9]].min()))
save = [z[t + 1] for t in TRP + [HO]]
for t, p in zip(TRP + [HO], picks): z[t + 1] = p
status, wf, it = fit(TRP, 2)
print(f"  fit on {len(TRP)} planted steps: {status} after {it} rounds ; held-out planted step predicted: {predict(HO, wf, 2) if wf is not None else None}")
for t, v in zip(TRP + [HO], save): z[t + 1] = v
