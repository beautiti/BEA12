"""kim3_verified/space_check.py - the spaces D, S = Phi(D), the fibres, and Omega, as exact checked properties.

Two definitions of Omega exist in the corpus and are BOTH computed here, each under its own name:
  Omega_Kim2  = D ∩ M4                (archive/mor/Kim2/DEFINITIONS_KIM2.md §6 L2 = 16,263,286 ; used by kim3/theta.py)
  Omega_canon = D ∩ M2 ∩ M4           (robot/06_LAWS_DEFINITIONS_S.md, formal_spec/out/kernel_checks.out = 16,211,398)
No choice between them is made silently: theta_verified.Law takes omega = "kim2" | "canon" explicitly.
M2 for S11 (robot/06): x1 1-24 ; x2 2-32 without 29,30,31 ; x3 3-34 ; x4 4-35 ; x5 7-36 without 8 ; x6 11-37 without 12,14 ; C 1-7.
M4 for S11: C <= x4.
"""
import math
import os
import time

import numpy as np

from common import Report, unrank_vec, rank_vec, phi_m, inS, N_A, K_C, KCH

ND = K_C * math.comb(N_A, KCH)
M2_LO = [1, 2, 3, 4, 7, 11]; M2_HI = [24, 32, 34, 35, 36, 37]
M2_HOLES = {1: (29, 30, 31), 4: (8,), 5: (12, 14)}          # 0-based component index -> excluded values
W7 = np.array([37 ** i for i in range(7)], dtype=np.int64)


def m2_mask(x, C, x6_holes=True):
    ok = np.ones(len(x), dtype=bool)
    for k in range(6):
        ok &= (x[:, k] >= M2_LO[k]) & (x[:, k] <= M2_HI[k])
    for k, vals in M2_HOLES.items():
        if k == 5 and not x6_holes:
            continue
        for v in vals:
            ok &= x[:, k] != v
    return ok & (C >= 1) & (C <= 7)


def m4_mask(x, C):
    return C <= x[:, 3]


def omega_mask(name):
    """bool over z = 7 rank_colex(x) + C - 1 for the named Omega."""
    out = np.empty(ND, dtype=bool)
    for z0 in range(0, ND, 2_000_000):
        z = np.arange(z0, min(ND, z0 + 2_000_000), dtype=np.int64); x = unrank_vec(z // K_C); C = z % K_C + 1
        out[z0:z0 + len(z)] = m4_mask(x, C) if name == "kim2" else (m4_mask(x, C) & m2_mask(x, C))
    return out


def run(R: Report):
    T0 = time.time()
    R.section("spaces: D, Phi, S, fibres, Omega")
    R.ok("D1", ND == 16273488 == 7 * math.comb(37, 6), "|D_S11| = 7 * C(37,6) = %d  (D = {(x, C) : 1 <= x1 < ... < x6 <= 37, 1 <= C <= 7})" % ND)
    keys = np.empty(ND, dtype=np.int64); J = np.empty(ND, dtype=np.int8); dup = np.empty(ND, dtype=bool)
    cnt = dict(m4=0, m2=0, m2m4=0, m2m4_nox6=0, m2_nox6=0, m1=0, sum36=0, nonneg=0, psi=0, zrt=0)
    for z0 in range(0, ND, 2_000_000):
        z = np.arange(z0, min(ND, z0 + 2_000_000), dtype=np.int64); x = unrank_vec(z // K_C); C = z % K_C + 1
        cnt["zrt"] += int((K_C * rank_vec(x) + C - 1 == z).sum())
        m = phi_m(x, C); sl = slice(z0, z0 + len(z))
        keys[sl] = m[:, :7] @ W7
        J[sl] = (x < C[:, None]).sum(1); dup[sl] = (x == C[:, None]).any(1)
        y = np.sort(np.hstack([x, C[:, None]]), axis=1); jj = (x < C[:, None]).sum(1)
        cnt["psi"] += int((y[np.arange(len(z)), jj] == C).sum())
        cnt["sum36"] += int((m.sum(1) == 36).sum()); cnt["nonneg"] += int((m >= 0).all(1).sum())
        cnt["m1"] += int(((x >= np.arange(1, 7)) & (x <= np.arange(N_A - 5, N_A + 1))).all(1).sum())
        a4, a2, a2n = m4_mask(x, C), m2_mask(x, C), m2_mask(x, C, x6_holes=False)
        cnt["m4"] += int(a4.sum()); cnt["m2"] += int(a2.sum()); cnt["m2m4"] += int((a2 & a4).sum())
        cnt["m2m4_nox6"] += int((a2n & a4).sum()); cnt["m2_nox6"] += int(a2n.sum())
    R.ok("D2", cnt["zrt"] == ND, "index z = 7 rank_colex(x) + C - 1 is a bijection D -> {0..|D|-1} (unrank then rank, all z)")
    R.ok("D3", cnt["m1"] == ND, "M1 (k <= x_k <= N_A - 6 + k) holds on all of D: it is implied by the definition of D")
    R.ok("PHI1", cnt["sum36"] == cnt["nonneg"] == ND, "Phi(x, C) in 36*Delta_7 ∩ Z^8 for all of D: m >= 0 and sum m = 36")
    R.ok("PSI1", cnt["psi"] == ND and int(J.min()) == 0 and int(J.max()) == 6,
         "j = #{k : x_k < C} in 0..6 is the position of the first occurrence of C in y (Psi), on all of D")
    uk, inv, f = np.unique(keys, return_inverse=True, return_counts=True); del keys
    R.ok("S1", len(uk) == 10898616 and int(f.sum()) == ND, "|S| = |Phi(D)| = %d ; sum of fibre sizes = |D|" % len(uk))
    pts = np.stack([(uk // 37 ** i) % 37 for i in range(7)], axis=1)
    pts8 = np.hstack([pts, 36 - pts.sum(1, keepdims=True)])
    Zr = pts8[:, 1:7] == 0; pref = np.cumsum(pts8[:, :6], axis=1)
    cor = (pts8[:, 0] <= 6) & (Zr.sum(1) <= 1) & ~(Zr & (pref > 6)).any(1)
    R.ok("S2", bool(cor.all()) and all(inS(list(map(int, pts8[i]))) for i in range(0, len(pts8), 99991)),
         "every point of Phi(D) satisfies Corollary 2.1 (vectorised on all points, and the scalar predicate on every 99,991st point)")
    hist = np.bincount(f)
    def fibre(m):                                                 # 4_time_layer_v6.py fibre(), independent of the enumeration
        y = [1 + sum(m[:k]) for k in range(1, 8)]; out = []
        for c in range(1, 8):
            if c in y:
                r = list(y); r.remove(c)
                if all(a < b for a, b in zip(r, r[1:])) and r[0] >= 1 and r[-1] <= N_A: out.append((tuple(r), c))
        return out
    smp = range(0, len(uk), 9973)
    R.ok("FIB1", int(f.min()) == 1 and int(f.max()) == 7 and sum(k * int(v) for k, v in enumerate(hist)) == ND
         and all(len(fibre(list(map(int, pts8[i])))) == int(f[i]) for i in smp),
         "fibre sizes f = |pi^-1(m)| on S range over 1..7 ; histogram {f: #points} = %s ; sum f * count = |D| ; "
         "v6 fibre() recomputes f exactly on %d sampled points (every 9,973rd). Note: config expected_range [1, 5] concerns the 1749 observations only"
         % ({k: int(v) for k, v in enumerate(hist) if v}, len(smp)))
    fz = f[inv]
    R.ok("DUP1", int(dup.sum()) == 2638944 == 7 * math.comb(36, 5) and bool((fz[dup] == 1).all()),
         "D_dup = {C in x}: %d = 7 C(36,5) points, every one has fibre size f = 1" % int(dup.sum()))
    kd = np.unique(inv[dup]); zero_cnt = (pts8[kd, 1:7] == 0).sum(1)
    R.ok("DUP2", len(kd) == int(dup.sum()) and bool((zero_cnt == 1).all()) and int((Zr.sum(1) == 1).sum()) == len(kd),
         "Phi is injective on D_dup ; its image = the points of S with exactly one zero among m1..m6 (%d points)" % len(kd))
    R.ok("FIB2", bool(((fz[~dup]) >= J[~dup].astype(np.int64) + 1).all()),
         "L4 on all of D: if C not in x then f >= j + 1 (and f = 1 when C in x, DUP1)")
    del fz
    R.ok("OM1", cnt["m4"] == 16263286, "Omega_Kim2 = D ∩ M4 (C <= x4): %d (Kim2 §6 L2: 16,263,286)" % cnt["m4"])
    R.ok("OM2", cnt["m2m4"] == 16211398, "Omega_canon = D ∩ M2 ∩ M4: %d (robot/06 and kernel_checks.out: 16,211,398)" % cnt["m2m4"])
    R.ok("OM3", cnt["m2m4_nox6"] == 16222857, "D ∩ M2 (without the x6 holes 12, 14) ∩ M4: %d (robot/06: 16,222,857 ; robot/06 P15)" % cnt["m2m4_nox6"])
    R.info("OM4", "D ∩ M2 without M4: %d ; D ∩ M2 without M4 and without x6 holes: %d" % (cnt["m2"], cnt["m2_nox6"]))
    om4 = np.zeros(len(uk), dtype=bool); z = 0
    for z0 in range(0, ND, 2_000_000):
        zz = np.arange(z0, min(ND, z0 + 2_000_000), dtype=np.int64); x = unrank_vec(zz // K_C); C = zz % K_C + 1
        om4[inv[z0:z0 + len(zz)][m4_mask(x, C)]] = True
    R.ok("OM5", int(om4.sum()) == 10897972 and len(uk) - int(om4.sum()) == 644,
         "Phi(Omega_Kim2) = %d points ; %d points of S have no preimage in Omega_Kim2" % (int(om4.sum()), len(uk) - int(om4.sum())))
    R.open_("OM6", "which Omega is the state space of Theta (Kim2: D ∩ M4, or canonical: D ∩ M2 ∩ M4) is a definition, not a theorem: owner's decision")
    R.info("SP", "section time %.0fs" % (time.time() - T0))


if __name__ == "__main__":
    R = Report(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_space_check.txt"))
    run(R); R.line("space_check: all checks passed")
