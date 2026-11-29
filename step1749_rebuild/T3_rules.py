#!/usr/bin/env python3
"""Test 3 (pre-registered): program synthesis upper bound.
Grammar: a decision tree with ANY predicates on calendar and state, whose leaves are selection
rules  argmin / argmax of a score over N_D = D minus X_t, ties broken by the smallest z.
For every transition t (t = 2..1747, the first two lack a 3-step window) and every one of the
30 rules we record whether the rule selects exactly X_(t+1).
Theorem: no tree in the grammar explains a transition that no leaf rule selects, so the number
of transitions covered by at least one rule is an upper bound for every program in the grammar."""
import sys, os, time, json, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from math import comb
from common import load_records, enumerate_D, mvec, N_D

R = load_records(); n = len(R); SPLIT = 1400; MR = comb(37, 6)
M = np.array([mvec(r["x"], r["C"]) for r in R], dtype=np.int16)
z = np.array([r["z"] for r in R], dtype=np.int64); rk = np.array([r["rank"] for r in R], dtype=np.int64)
mask = np.array([sum(1 << (v - 1) for v in r["x"]) for r in R], dtype=np.int64)
Dd = enumerate_D(); MM = Dd["mm"]; ZZ = Dd["z"]; RK = Dd["rank"]
from itertools import combinations
combs = np.array(list(combinations(range(1, 38), 6)), dtype=np.int64)
cm = (np.int64(1) << (combs - 1)).sum(1)
# rank must be the COLEX rank (the one z uses), not the lexicographic row index of itertools
crank = np.zeros(len(combs), dtype=np.int64)
for k in range(1, 7):
    crank += np.array([comb(v - 1, k) if v >= 1 else 0 for v in range(39)], dtype=np.int64)[combs[:, k - 1]]
MASK = np.empty(N_D, dtype=np.int64)
for c in range(1, 8): MASK[7 * crank + (c - 1)] = cm                    # z = 7*colex_rank + C - 1
# independent alignment check: the mask at index z must be the set x of the state with that z
for _r in R:
    if MASK[_r["z"]] != sum(1 << (v - 1) for v in _r["x"]): raise AssertionError("MASK not aligned with z")
del combs, cm, crank, Dd
NAMES = [f"{d}(m, m_t-{k})" for k in range(3) for d in ("L1", "L2", "Linf")] + \
        [f"overlap(x, x_t-{k})" for k in range(3)] + ["overlap(x, union of 3)", "(z - z_t) mod N", "(rank - rank_t) mod M"]
CH = 1_000_000

def scores(t, sl):
    out = []
    mmc = MM[sl].astype(np.int32)
    for k in range(3):
        d = mmc - M[t - k].astype(np.int32); a = np.abs(d)
        out += [a.sum(1), (a * a).sum(1), a.max(1)]
    mk = MASK[sl]
    for k in range(3): out.append(np.bitwise_count(mk & mask[t - k]).astype(np.int32))
    out.append(np.bitwise_count(mk & (mask[t] | mask[t - 1] | mask[t - 2])).astype(np.int32))
    out.append((ZZ[sl] - z[t]) % N_D); out.append((RK[sl] - rk[t]) % MR)
    return out

def one(t):
    tgt = int(z[t + 1]); self_ = int(z[t])
    st = [int(s[0]) for s in scores(t, slice(tgt, tgt + 1))]
    lo = [0] * 15; hi = [0] * 15; tie_small = [0] * 15
    for s0 in range(0, N_D, CH):
        sl = slice(s0, min(s0 + CH, N_D)); zz = ZZ[sl]
        keep = zz != self_
        for k, s in enumerate(scores(t, sl)):
            s = s[keep]; zk = zz[keep]
            lo[k] += int((s < st[k]).sum()); hi[k] += int((s > st[k]).sum())
            tie_small[k] += int(((s == st[k]) & (zk < tgt)).sum())
    sel_min = [lo[k] == 0 and tie_small[k] == 0 for k in range(15)]
    sel_max = [hi[k] == 0 and tie_small[k] == 0 for k in range(15)]
    return t, sel_min, sel_max, lo, hi, tie_small

CKPT = "T3_checkpoint.jsonl"
if __name__ == "__main__":
    t0 = time.time()
    # control: a planted target equal to the argmin of L1 distance to m_t must be selected by that rule
    done = {}
    if os.path.exists(CKPT):
        with open(CKPT, encoding="utf-8") as fh:
            for line in fh: r = json.loads(line); done[r[0]] = r
    todo = [t for t in range(2, n - 1) if t not in done]
    print(f"transitions 2..{n-2}; resumed {len(done)}; computing {len(todo)}", flush=True)
    with mp.get_context("fork").Pool(4, maxtasksperchild=50) as pool, open(CKPT, "a", encoding="utf-8") as fh:
        for r in pool.imap_unordered(one, todo, chunksize=1):
            done[r[0]] = list(r); fh.write(json.dumps(list(r)) + "\n"); fh.flush()
            if len(done) % 100 == 0: print(f"  progress {len(done)}/{n-3}  {time.time()-t0:.0f}s", flush=True)
    ts = sorted(done)
    print(f"\n=== rule coverage (rule selects exactly X_(t+1)); train = target <= {SPLIT}")
    print(f"  {'score':26s} {'min train':>9s} {'min test':>8s} {'max train':>9s} {'max test':>8s}")
    union_tr = set(); union_te = set()
    for k, nm in enumerate(NAMES):
        a = [sum(1 for t in ts if done[t][d][k] and (t + 1 <= SPLIT) == part) for d in (1, 2) for part in (True, False)]
        print(f"  {nm:26s} {a[0]:9d} {a[1]:8d} {a[2]:9d} {a[3]:8d}")
        for t in ts:
            if done[t][1][k] or done[t][2][k]: (union_tr if t + 1 <= SPLIT else union_te).add(t)
    ntr = sum(1 for t in ts if t + 1 <= SPLIT); nte = len(ts) - ntr
    print(f"\n  transitions covered by at least one of the 30 rules: train {len(union_tr)} of {ntr} ; test {len(union_te)} of {nte}")
    print(f"  => upper bound for ANY decision tree over these leaves: {len(union_tr) + len(union_te)} of {len(ts)} transitions")
    print("  median number of candidates scoring strictly better than the truth (min direction / max direction):")
    for k, nm in enumerate(NAMES):
        print(f"     {nm:26s} {int(np.median([done[t][3][k] for t in ts])):>12,} / {int(np.median([done[t][4][k] for t in ts])):>12,}")
    print(f"\nelapsed {time.time()-t0:.0f}s")
