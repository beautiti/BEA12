#!/usr/bin/env python3
"""Computation 1, stages 1-3: the candidate set C_1749, built twice by independent routes.

Route A (lattice-first, as specified): enumerate every m in Lambda with m >= 0, i.e. all
  compositions of 36 into 8 parts (C(43,7) = 32,224,114), form v = m - m_1748, keep v that
  satisfies the step bounds, keep m in P128, then expand each m through Psi^{-1} to every
  (x, C) with Phi(x, C) = m and apply the state-level bounds.
Route B (state-first): enumerate all of D directly and apply the same bounds.
The two routes share no enumeration code. Their z-sets must be identical.

All bounds are computed from s11.json (transitions 0..1747); nothing is typed in by hand."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations
import numpy as np
from common import (load_records, load_facets, enumerate_D, step_bounds, mvec, psi_inverse,
                    NA, K, N_D, N_S)
from math import comb

t0 = time.time()
R = load_records(); n = len(R)
A, b, hdr = load_facets()
M = np.array([mvec(r["x"], r["C"]) for r in R], dtype=np.int64)
z = np.array([r["z"] for r in R], dtype=np.int64); rk = np.array([r["rank"] for r in R], dtype=np.int64)
Cs = np.array([r["C"] for r in R], dtype=np.int64)
js = np.array([sum(1 for v in r["x"] if v < r["C"]) for r in R])
BND = step_bounds(M, z, rk, Cs, np.arange(n - 1)); BND["j"] = (int(js.min()), int(js.max()))
base = M[-1]; z0, r0, C0 = int(z[-1]), int(rk[-1]), int(Cs[-1])
print(f"records {n}  transitions {n-1}  last date {R[-1]['date']}")
print(f"m_1748 = {base.tolist()}   z = {z0:,}  rank = {r0:,}  C = {C0}")
print("bounds computed from all 1,748 transitions (min, max):")
for k_, v_ in BND.items(): print(f"   {k_:6s} {v_}")

def vmask(v):
    l1 = np.abs(v).sum(1); li = np.abs(v).max(1); nz = (v != 0).sum(1)
    return ((l1 >= BND["l1"][0]) & (l1 <= BND["l1"][1]) & (li >= BND["linf"][0]) & (li <= BND["linf"][1])
            & (nz >= BND["nnz"][0]) & (nz <= BND["nnz"][1]))

def state_masks(zz, rr, cc, jj):
    dC = cc - C0; dr = np.abs(rr - r0); dz = zz - z0
    return [("j <= %d" % BND["j"][1], jj <= BND["j"][1]),
            ("dC in [%d,%d]" % BND["dC"], (dC >= BND["dC"][0]) & (dC <= BND["dC"][1])),
            ("|drank| in [%d,%d]" % BND["drank"], (dr >= BND["drank"][0]) & (dr <= BND["drank"][1])),
            ("|dz| in [%d,%d]" % BND["dz"], (np.abs(dz) >= BND["dz"][0]) & (np.abs(dz) <= BND["dz"][1])),
            ("dz = dC (mod 7)", ((dz - dC) % 7) == 0)]

# ---------------------------------------------------------------- Route A
print("\n=== Route A: lattice-first")
c6 = np.array(list(combinations(range(43), 6)), dtype=np.int8)
first = c6[:, 0]
TBL = [np.array([comb(v - 1, k) if v >= 1 else 0 for v in range(NA + 2)], dtype=np.int64) for k in range(7)]
nLam = nP = nV = nVP = 0
z_A = []; m_A = []
for a in range(43):
    s = np.searchsorted(first, a + 1)           # rows with first element > a (lexicographic order)
    P = np.c_[np.full(len(c6) - s, a, dtype=np.int16), c6[s:].astype(np.int16)]
    if len(P) == 0: continue
    m = np.c_[P[:, 0], np.diff(P, axis=1) - 1, 42 - P[:, 6]].astype(np.int16)
    if not ((m >= 0).all() and (m.astype(np.int32).sum(1) == 36).all()):
        raise AssertionError("stars-and-bars produced a point outside Lambda_{>=0}")
    nLam += len(m)
    inP = np.ones(len(m), bool)
    for s0 in range(0, len(m), 1_000_000):
        mc = m[s0:s0 + 1_000_000, :7].astype(np.int32)
        inP[s0:s0 + 1_000_000] = ((b[None, :] - mc @ A.T.astype(np.int32)) >= 0).all(1)
    vm = vmask(m.astype(np.int32) - base.astype(np.int32))
    nP += int(inP.sum()); nV += int(vm.sum()); nVP += int((inP & vm).sum())
    m_A.append(m[inP & vm])
if nLam != comb(43, 7): raise AssertionError(f"|Lambda>=0| = {nLam}, expected C(43,7)")
print(f"  points of Lambda with m >= 0                 : {nLam:,}   (= C(43,7) = {comb(43,7):,})")
print(f"  of them in P128                              : {nP:,}   (|S| in the repository = {N_S:,}; equal: {nP == N_S})")
print(f"  of them satisfying the v-bounds              : {nV:,}")
print(f"  in P128 AND satisfying the v-bounds  (m-level): {nVP:,}")
m_A = np.concatenate(m_A).astype(np.int64)
# Psi^{-1}, vectorised: y = cumulative positions; C = y_i (<= 7) with x = y minus index i strictly increasing
Y = np.cumsum(np.c_[m_A[:, 0] + 1, m_A[:, 1:7]], axis=1)
parts = []
for i in range(7):
    c = Y[:, i]
    x = np.delete(Y, i, axis=1)
    ok = (c <= K) & (np.diff(x, axis=1) > 0).all(1)
    xr = x[ok]; rr = sum(TBL[k][xr[:, k - 1]] for k in range(1, 7))
    parts.append(np.c_[K * rr + c[ok] - 1, rr, c[ok], (xr < c[ok][:, None]).sum(1)])
ST = np.unique(np.concatenate(parts), axis=0)        # duplicate entries (C equal to a repeated y) collapse
if len(np.unique(ST[:, 0])) != len(ST): raise AssertionError("one z with two different records")
print(f"  states (x, C) in Psi^-1 of those m           : {len(ST):,}")
cum = np.ones(len(ST), bool)
print(f"  {'state-level bound':26s} {'alone':>12s} {'cumulative':>12s}")
for nm, mk in state_masks(ST[:, 0], ST[:, 1], ST[:, 2], ST[:, 3]):
    cum &= mk; print(f"  {nm:26s} {int(mk.sum()):12,} {int(cum.sum()):12,}")
zA = np.sort(ST[cum, 0])
print(f"  |C_1749| route A = {len(zA):,}")

# spot check of the vectorised Psi^-1 against the scalar reference psi_inverse on 2,000 m
rng_idx = np.linspace(0, len(m_A) - 1, 2000).astype(int)
bad = 0
for i in rng_idx:
    ref = {7 * sum(comb(v - 1, k) for k, v in enumerate(x, 1)) + c - 1 for x, c in psi_inverse(m_A[i].tolist())}
    got = set()
    mm_ = m_A[i]; yy = np.cumsum([mm_[0] + 1] + list(mm_[1:7]))
    for t in range(7):
        c = int(yy[t]); x = [int(u) for u in np.delete(yy, t)]
        if c <= K and all(x[q] < x[q + 1] for q in range(5)):
            got.add(7 * sum(comb(v - 1, k) for k, v in enumerate(x, 1)) + c - 1)
    bad += ref != got
print(f"  Psi^-1 vectorised vs scalar reference on 2,000 m: mismatches {bad}")
if bad: raise AssertionError("Psi^-1 mismatch")

# ---------------------------------------------------------------- Route B
print("\n=== Route B: state-first over all of D")
Dd = enumerate_D()
mmD = Dd["mm"].astype(np.int32)
v = mmD - base.astype(np.int32)
inPD = np.ones(N_D, bool)
for s0 in range(0, N_D, 1_000_000):
    inPD[s0:s0 + 1_000_000] = ((b[None, :] - mmD[s0:s0 + 1_000_000, :7] @ A.T.astype(np.int32)) >= 0).all(1)
print(f"  |D| = {N_D:,} ; states with Phi in P128: {int(inPD.sum()):,}  ; Phi(D) in Lambda: {bool((mmD.sum(1)==36).all())}")
codes = (mmD.astype(np.int64) * (37 ** np.arange(8, dtype=np.int64))).sum(1)
print(f"  distinct m over D = |Phi(D)| = {len(np.unique(codes)):,}")
l1 = np.abs(v).sum(1); li = np.abs(v).max(1); nz = (v != 0).sum(1)
masks = [("||v||_1 in [%d,%d]" % BND["l1"], (l1 >= BND["l1"][0]) & (l1 <= BND["l1"][1])),
         ("||v||_inf in [%d,%d]" % BND["linf"], (li >= BND["linf"][0]) & (li <= BND["linf"][1])),
         ("nnz(v) in [%d,%d]" % BND["nnz"], (nz >= BND["nnz"][0]) & (nz <= BND["nnz"][1])),
         ("m in P128", inPD)] + state_masks(Dd["z"], Dd["rank"], Dd["C"].astype(np.int64), Dd["j"])
cum = np.ones(N_D, bool)
print(f"  {'bound':26s} {'alone':>12s} {'cumulative':>12s} {'distinct m':>12s}")
for nm, mk in masks:
    cum &= mk
    print(f"  {nm:26s} {int(mk.sum()):12,} {int(cum.sum()):12,} {len(np.unique(codes[cum])):12,}")
zB = np.flatnonzero(cum)
print(f"  |C_1749| route B = {len(zB):,}")

print("\n=== agreement of the two routes")
same = len(zA) == len(zB) and bool((zA == zB).all())
print(f"  identical z-sets: {same}")
if not same: raise AssertionError("routes A and B disagree")

print("\n=== which bounds carry information (proved, not sampled)")
print(f"  'dz = dC (mod 7)' on all of D: {bool(((Dd['z'] - z0 - (Dd['C'].astype(np.int64) - C0)) % 7 == 0).all())}"
      "   (identity: z = 7*rank + C - 1)")
print(f"  'dC in [-6,6]'   on all of D: {bool((np.abs(Dd['C'].astype(np.int64) - C0) <= 6).all())}"
      "   (identity: C in 1..7)")
print(f"  'm in P128'      on all of D: {bool(inPD.all())}   (identity: S = Phi(D) = P128 cap Lambda)")
print(f"\n|C_1749| = {len(zB):,} states  ({len(np.unique(codes[cum])):,} distinct m)  of |D| = {N_D:,}")
np.save("C1749_z.npy", zB)
print(f"saved C1749_z.npy   elapsed {time.time()-t0:.0f}s")
