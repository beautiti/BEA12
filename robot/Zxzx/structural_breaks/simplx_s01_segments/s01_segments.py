"""Step 1. Regime boundaries: which are forced by an explicit system criterion and which are not.

Criterion (state-space criterion). A regime is a maximal contiguous block on which ONE state space D is defined:
   D(N,K,mu) = {(x,c): x a 6-subset of [N], c in [K], and (mu=1 or c not in x)}.
For a regime s the parameters are theta_s = (N_s, K_s, mu_s) with N_s = max x6, K_s = max Abc, mu_s = 1 iff some row has Abc in x.
Test A (tautology check): if theta is DEFINED as the block maxima, then EVERY partition into blocks is self-consistent.
         So the maxima alone cannot locate a boundary. This is shown by computing it.
Test B (witness interval): with theta_s and theta_{s+1} fixed, the cut b between two adjacent regimes is feasible iff
         all rows of the joint block before b lie in D(theta_s) and all rows from b on lie in D(theta_{s+1}).
         If exactly one b is feasible, the boundary is forced by the data. Otherwise it is not.
Test C (clock criterion): weekday set and day-gap set on each side of the boundary.
"""
from lib import *

d = load()
A = d[COLS].to_numpy(int)
c = d["Abc"].to_numpy(int)
merge = (A == c[:, None]).any(1)
out("=== 01 SEGMENTS ===")
theta = {}
out("regime | N=max x6 | K=max Abc | min x1 | min Abc | rows with Abc in x | mu")
for s in SEG_ORDER:
    i = (d.segment == s).to_numpy()
    th = (int(A[i, 5].max()), int(c[i].max()), int(merge[i].any()))
    theta[s] = th
    out(f"{s:4s} | {th[0]:3d} | {th[1]:3d} | {A[i,0].min():2d} | {c[i].min():2d} | {int(merge[i].sum()):4d}/{int(i.sum())} | {th[2]}")


def inD(rows, th):
    N, K, mu = th
    return (A[rows, 5] <= N) & (c[rows] <= K) & (c[rows] >= 1) & (A[rows, 0] >= 1) & (bool(mu) | ~merge[rows])


out("\n--- Test A: does the max-criterion reject ANY partition? ---")
# Every block is in D(its own maxima) by construction; verify on the given partition and on a shifted one.
ok = all(inD(np.where(d.segment == s)[0], theta[s]).all() for s in SEG_ORDER)
out("given partition: every row in D(theta of its own block):", ok)
idx = np.arange(len(d))
for shift in (-5, 5, 50):
    bnd = [int(np.where(d.segment == s)[0][0]) + shift for s in SEG_ORDER[1:]]
    cuts = [0] + bnd + [len(d)]
    allok = True
    for a, b in zip(cuts[:-1], cuts[1:]):
        r = idx[a:b]
        th = (int(A[r, 5].max()), int(c[r].max()), int(merge[r].any()))
        allok &= bool(inD(r, th).all())
    out(f"all boundaries shifted by {shift:+d} rows, theta recomputed as block maxima: every row in its block's D: {allok}")
out("=> with theta := block maxima, the criterion accepts every partition (tautology). It cannot locate boundaries.")

out("\n--- Test B: witness interval of each boundary, theta fixed ---")
out("boundary | theta_left -> theta_right | changed | feasible cut rows (first row of right regime) | #feasible | given cut | dates of feasible range")
for s, t in zip(SEG_ORDER[:-1], SEG_ORDER[1:]):
    L = np.where(d.segment == s)[0]
    R = np.where(d.segment == t)[0]
    J = np.concatenate([L, R])
    inL = inD(J, theta[s])
    inR = inD(J, theta[t])
    feas = []
    for k in range(1, len(J)):  # both regimes keep at least one row
        if inL[:k].all() and inR[k:].all():
            feas.append(int(J[k]))
    ch = [n for n, a, b in zip("NKmu", theta[s], theta[t]) if a != b] if False else \
        [nm for nm, a, b in zip(["N", "K", "mu"], theta[s], theta[t]) if a != b]
    rng = f"{d.date[feas[0]].date()}..{d.date[feas[-1]].date()}" if feas else "-"
    out(f"{s}|{t} | {theta[s]} -> {theta[t]} | {','.join(ch)} | {feas[0] if feas else None}..{feas[-1] if feas else None} | "
        f"{len(feas)} | {int(R[0])} | {rng}")

out("\n--- Test C: clock on each side (weekday multiset, day gaps) ---")
for s in SEG_ORDER:
    g = d[d.segment == s]
    wdc = g.wd.value_counts().reindex(range(7), fill_value=0)
    gp = g.gap.iloc[1:].value_counts().sort_index()
    out(f"{s:4s} weekdays {dict(zip(WD, wdc.tolist()))} | gaps(days):count {dict(zip(gp.index.astype(int).tolist(), gp.tolist()))}")
# first Saturday ever, first non-7 gap pattern
sat = d[d.wd == 5]
out("first Saturday in the file:", sat.date.iloc[0].date(), "regime", sat.segment.iloc[0])
