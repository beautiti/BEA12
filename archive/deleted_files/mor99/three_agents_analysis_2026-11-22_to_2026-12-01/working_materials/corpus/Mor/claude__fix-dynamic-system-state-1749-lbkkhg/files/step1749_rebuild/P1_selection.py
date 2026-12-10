#!/usr/bin/env python3
"""P1 (pre-registered): selection rule inside the candidate set M_t = D minus X_t, conditioned on the
calendar context and on a window of Hebrew years, decided by description length.
Usage: P1_selection.py <T3 checkpoint jsonl> [records.json]
Per step and per rule (15 scores x {min, max} of T3_rules.py), the exact tie-broken rank r of the true next
state (r = 0: the rule selects it).  Codes, both exact prefix codes:
   flag code : 1 bit + (0 if r == 0 else log2(N-1))          -> a rule with exceptions
   gamma code: Elias gamma of r+1 = 2*floor(log2(r+1)) + 1     -> a rule that puts the truth near the top
Base: log2(N-1) bits per step (the truth among N-1 candidates).  For a hypothesis
(family, value, window, rule) the cheaper code is used (+1 bit to say which), and
   net gain = n*base - code - 1 - selection,  selection = log2(#families * #values * #windows * 30)."""
import sys, os, json, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records, N_D
import P_contexts

ck = sys.argv[1]; path = sys.argv[2] if len(sys.argv) > 2 else "s11.json"
R = load_records(path); n = len(R)
ctx, year = P_contexts.build(R)
rec = {}
for line in open(ck, encoding="utf-8"):
    r = json.loads(line); rec[r[0]] = r
ts = sorted(rec); NR = 30
NAMES = [f"{d}(m, m_t-{k})" for k in range(3) for d in ("L1", "L2", "Linf")] + \
        [f"overlap(x, x_t-{k})" for k in range(3)] + ["overlap(x, union of 3)", "(z - z_t) mod N", "(rank - rank_t) mod M"]
RULES = [(k, d) for k in range(15) for d in ("min", "max")]
base = math.log2(N_D - 1)
rank = np.zeros((len(ts), NR), dtype=np.int64)
for i, t in enumerate(ts):
    _, smin, smax, lo, hi, tie = rec[t]
    for k in range(15):
        rank[i, 2 * k] = lo[k] + tie[k]; rank[i, 2 * k + 1] = hi[k] + tie[k]
flag = 1 + np.where(rank == 0, 0.0, base)
gamma = 2 * np.floor(np.log2(rank + 1)) + 1
print(f"records {path}; steps with ranks: {len(ts)} (t = {ts[0]}..{ts[-1]})")
print(f"steps where at least one of the 30 rules selects the truth (r = 0): {int((rank == 0).any(1).sum())}")
Y = sorted(set(year[t] for t in ts)); yi = {y: k for k, y in enumerate(Y)}; NY = len(Y)
WINDOWS = [(a, b) for a in range(NY) for b in range(a, NY)]
FAM = list(ctx)
res = []
for fam in FAM:
    vals = sorted(set(ctx[fam][t] for t in ts), key=str)
    sel = math.log2(len(FAM)) + math.log2(max(1, len(vals))) + math.log2(len(WINDOWS)) + math.log2(NR)
    for v in vals:
        Sf = np.zeros((NY + 1, NR)); Sg = np.zeros((NY + 1, NR)); Cn = np.zeros(NY + 1)
        for i, t in enumerate(ts):
            if ctx[fam][t] == v:
                y = yi[year[t]] + 1; Sf[y] += flag[i]; Sg[y] += gamma[i]; Cn[y] += 1
        Pf, Pg, Pc = np.cumsum(Sf, 0), np.cumsum(Sg, 0), np.cumsum(Cn)
        for a, b in WINDOWS:
            nn = Pc[b + 1] - Pc[a]
            if nn < 3: continue
            cf = Pf[b + 1] - Pf[a]; cg = Pg[b + 1] - Pg[a]
            code = np.minimum(cf, cg) + 1
            g = nn * base - code - sel
            k = int(np.argmax(g))
            res.append((float(g[k]), fam, str(v), Y[a], Y[b], NAMES[RULES[k][0]], RULES[k][1], int(nn)))
res.sort(reverse=True)
print(f"hypotheses (best rule per family/value/window): {len(res):,} ; with positive net gain: {sum(1 for r in res if r[0] > 0)}")
print(f"{'net bits':>9s}  {'family':9s} {'value':16s} {'window':11s} {'rule':30s} {'steps':>5s}")
for r in res[:15]: print(f"{r[0]:9.2f}  {r[1]:9s} {r[2][:16]:16s} {r[3]}-{r[4]} {r[6]+' '+r[5]:30s} {r[7]:5d}")
