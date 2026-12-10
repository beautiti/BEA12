#!/usr/bin/env python3
"""Computation 1, validation and the tie-break rule sigma.

Split fixed in advance: train = transitions 0..1499 (state i -> i+1), test = 1500..1747.
 (1) Bounds are learned on train only. For every test transition we report whether the true
     next state survives (coverage) and the size |C_(n+1)|.
 (2) Rule sigma: for every transition (train and test) the position of the true next state
     inside C_(n+1) under ten fixed scoring functions. A scoring function is selected on train
     only; its positions on test are then reported.  "first" = no surviving candidate scores
     strictly better and the truth is the only one with its score.
 (3) Active facets: is the set of tight facets of m_(n+1) a function of (omega_n), of the
     tight-facet set of m_n, or of both?  Exact contradiction count + train/test transfer.
Positions are counts of candidates; no probability model is used anywhere."""
import sys, os, time, collections, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load_records, load_facets, enumerate_D, step_bounds, mvec, N_D

SPLIT = 1500
R = load_records(); n = len(R)
A, b, _ = load_facets()
M = np.array([mvec(r["x"], r["C"]) for r in R], dtype=np.int64)
z = np.array([r["z"] for r in R], dtype=np.int64); rk = np.array([r["rank"] for r in R], dtype=np.int64)
Cs = np.array([r["C"] for r in R], dtype=np.int64)
js = np.array([sum(1 for v in r["x"] if v < r["C"]) for r in R])
phi = np.array([r["phi"] for r in R]); Dl = np.array([0] + [R[i]["Delta"] for i in range(1, n)])
BND = step_bounds(M, z, rk, Cs, np.arange(SPLIT)); BND["j"] = (0, int(js[:SPLIT + 1].max()))

Dd = enumerate_D()
MM = Dd["mm"]; RK = Dd["rank"]; CC = Dd["C"].astype(np.int64); JJ = Dd["j"]; ZZ = Dd["z"]
SL = np.empty((N_D,), dtype=np.int16); NA_ = np.empty((N_D,), dtype=np.int16)
for s0 in range(0, N_D, 1_000_000):
    s = b[None, :].astype(np.int32) - MM[s0:s0 + 1_000_000, :7].astype(np.int32) @ A.T.astype(np.int32)
    SL[s0:s0 + 1_000_000] = s.min(1); NA_[s0:s0 + 1_000_000] = (s == 0).sum(1)
codes = (MM.astype(np.int64) * (37 ** np.arange(8, dtype=np.int64))).sum(1)
_, first_idx = np.unique(codes, return_index=True)
cent = MM[first_idx].astype(np.float64).mean(0)                       # centroid of S (distinct m)
DC = np.rint(((MM.astype(np.float64) - cent) ** 2).sum(1) * 1e4).astype(np.int64)
LEXW = 73 ** np.arange(7, -1, -1, dtype=np.int64)
NAMES = ["||v||_1", "||v||_2^2", "||v||_inf", "nnz(v)", "|dz|", "|drank|",
         "min slack(m')", "#active facets(m')", "dist^2(m', centroid S)", "lex(v)"]

CH = 1_000_000                     # rows of D per chunk; keeps each worker well under 1 GB

def _scores(i, sl):
    base = M[i].astype(np.int16)
    v = (MM[sl] - base).astype(np.int16)
    av = np.abs(v).astype(np.int32)
    l1 = av.sum(1); li = av.max(1); nz = (v != 0).sum(1); l2 = (av * av).sum(1)
    dz = np.abs(ZZ[sl] - z[i]); dr = np.abs(RK[sl] - rk[i]); dC = CC[sl] - Cs[i]
    keep = ((l1 >= BND["l1"][0]) & (l1 <= BND["l1"][1]) & (li >= BND["linf"][0]) & (li <= BND["linf"][1])
            & (nz >= BND["nnz"][0]) & (nz <= BND["nnz"][1]) & (JJ[sl] <= BND["j"][1])
            & (dC >= BND["dC"][0]) & (dC <= BND["dC"][1]) & (dr >= BND["drank"][0]) & (dr <= BND["drank"][1])
            & (dz >= BND["dz"][0]) & (dz <= BND["dz"][1]) & (((ZZ[sl] - z[i]) - dC) % 7 == 0))
    lex = ((v.astype(np.int64) + 36) * LEXW).sum(1)
    return keep, [l1, l2, li, nz, dz, dr, SL[sl], NA_[sl], DC[sl], lex]

def one(i):
    t = int(z[i + 1])
    tk, ts = _scores(i, slice(t, t + 1))
    cov = bool(tk[0]); st = [int(s[0]) for s in ts]
    acc = [[0, 0, 0] for _ in NAMES]; size = 0
    for s0 in range(0, N_D, CH):
        keep, sc = _scores(i, slice(s0, s0 + CH))
        size += int(keep.sum())
        for k, s in enumerate(sc):
            sk = s[keep]
            acc[k][0] += int((sk < st[k]).sum()); acc[k][1] += int((sk == st[k]).sum()); acc[k][2] += int((sk > st[k]).sum())
    return i, cov, size, [tuple(a) for a in acc]

CKPT = "C1_validate_checkpoint.jsonl"

if __name__ == "__main__":
    t0 = time.time()
    print(f"train transitions 0..{SPLIT-1} ({SPLIT}) ; test {SPLIT}..{n-2} ({n-1-SPLIT})")
    print("bounds learned on train only:", BND)
    import json
    done = {}
    if os.path.exists(CKPT):
        with open(CKPT, encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line); done[r[0]] = (r[0], r[1], r[2], [tuple(a) for a in r[3]])
    todo = [i for i in range(n - 1) if i not in done]
    print(f"resumed {len(done)} transitions from checkpoint; computing {len(todo)}")
    with mp.get_context("fork").Pool(4, maxtasksperchild=50) as pool, open(CKPT, "a", encoding="utf-8") as fh:
        for r in pool.imap_unordered(one, todo, chunksize=1):
            done[r[0]] = r; fh.write(json.dumps(r) + "\n"); fh.flush()
            if len(done) % 100 == 0: print(f"  progress {len(done)}/{n-1}  {time.time()-t0:.0f}s", flush=True)
    if len(done) != n - 1: raise AssertionError("missing transitions")
    res = [done[i] for i in range(n - 1)]
    print(f"computed {len(res)} transitions in {time.time()-t0:.0f}s")
    cov = np.array([r[1] for r in res]); size = np.array([r[2] for r in res])
    print("\n=== (1) coverage and size of C_(n+1) with train-learned bounds")
    for nm, sl in (("train", slice(0, SPLIT)), ("test", slice(SPLIT, n - 1))):
        print(f"  {nm:5s}: true next state kept in {int(cov[sl].sum())} of {len(cov[sl])} ;"
              f" |C| min {int(size[sl].min()):,}  median {int(np.median(size[sl])):,}  max {int(size[sl].max()):,}")
    miss = [i for i in range(SPLIT, n - 1) if not cov[i]]
    print(f"  test transitions whose true next state violates a train bound: {miss}")
    print("\n=== (2) rule sigma: position of the true next state inside C_(n+1)")
    print("  'below' = surviving candidates with a strictly smaller score; 'first(min)' = below 0 and tie 1;"
          " 'first(max)' = above 0 and tie 1")
    print(f"  {'score':24s} {'part':5s} {'first(min)':>10s} {'first(max)':>10s} {'median below/|C|':>17s} {'median above/|C|':>17s}")
    summ = {}
    for k, nm in enumerate(NAMES):
        for part, sl in (("train", range(0, SPLIT)), ("test", range(SPLIT, n - 1))):
            rows = [res[i][3][k] for i in sl if cov[i]]
            fm = sum(1 for bl, tie, ab in rows if bl == 0 and tie == 1)
            fx = sum(1 for bl, tie, ab in rows if ab == 0 and tie == 1)
            fb = np.median([bl / (bl + tie + ab) for bl, tie, ab in rows])
            fa = np.median([ab / (bl + tie + ab) for bl, tie, ab in rows])
            summ[(nm, part)] = (fm, fx, fb, fa, len(rows))
            print(f"  {nm:24s} {part:5s} {fm:6d}/{len(rows):<4d} {fx:6d}/{len(rows):<4d} {fb:17.4f} {fa:17.4f}")
    # selection on train: the score+direction with the smallest median fraction of better candidates
    cand = []
    for nm in NAMES:
        fm, fx, fb, fa, _ = summ[(nm, "train")]
        cand.append((fb, nm, "min")); cand.append((fa, nm, "max"))
    best = min(cand)
    tb = summ[(best[1], "test")]
    print(f"\n  selected on train: {best[2]} {best[1]}  (train median fraction of better-scoring candidates {best[0]:.4f})")
    print(f"  on test: truth first in {tb[0] if best[2]=='min' else tb[1]} of {tb[4]} ;"
          f" median fraction of better-scoring candidates {tb[2] if best[2]=='min' else tb[3]:.4f}")

    print("\n=== (3) active facets of m_(n+1): function of what?")
    act = [tuple(np.flatnonzero((b - A @ M[i, :7]) == 0).tolist()) for i in range(n)]
    keys = {"omega=(phi_n, Delta_n+1)": lambda i: (int(phi[i]), int(Dl[i + 1])),
            "A(m_n)": lambda i: act[i],
            "(A(m_n), omega)": lambda i: (act[i], int(phi[i]), int(Dl[i + 1]))}
    print(f"  distinct active-facet sets over the 1,749 states: {len(set(act))}")
    print(f"  {'key':26s} {'contexts':>8s} {'recurring':>9s} {'contradict':>10s} {'test seen':>9s} {'test right':>10s}")
    for nm, f in keys.items():
        g = collections.defaultdict(list)
        for i in range(n - 1): g[f(i)].append(act[i + 1])
        rec = sum(1 for v in g.values() if len(v) > 1); con = sum(1 for v in g.values() if len(set(v)) > 1)
        tr = collections.defaultdict(set)
        for i in range(SPLIT): tr[f(i)].add(act[i + 1])
        seen = right = 0
        for i in range(SPLIT, n - 1):
            k = f(i)
            if k in tr and len(tr[k]) == 1:
                seen += 1; right += next(iter(tr[k])) == act[i + 1]
        print(f"  {nm:26s} {len(g):8d} {rec:9d} {con:10d} {seen:9d} {right:10d}")
    print(f"\nelapsed {time.time()-t0:.0f}s")
