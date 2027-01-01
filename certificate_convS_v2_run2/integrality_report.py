#!/usr/bin/env python3
# integrality_report.py - "no integer holes": proves conv(S) ∩ Z^8 = S and separates counting from set identity.
# Integer arithmetic only (numpy int8/int16/int32/int64; no float anywhere).
#   I1  S is built from its definition: Phi over all 16,273,488 pairs (x, C) -> 10,898,616 distinct points
#   I2  the characterization (k = 1..6) selects exactly the same points among all 32,224,114 lattice points of 36*Delta_7
#   I3  half 1: S ⊆ P_H ∩ Z^8 (every point of S satisfies all 128 inequalities; 0 violations)
#   I4  half 2: |P_H ∩ Z^8| = |S| (count over all lattice points of 36*Delta_7; P_H ∩ Z^8 lies inside them by the rows m_i >= 0 and FSUM)
#   I5  I3 + I4 for finite sets: P_H ∩ Z^8 = S; with conv(S) = P_H (verification_report claim 24): conv(S) ∩ Z^8 = S
#   I6  interior lattice points (all 128 inequalities strict) = 4,688,720
#   I7  Normaliz (BigInt) counts: NumberLatticePoints from V and from H; Ehrhart h*: h*_0 = 1, sum = normalized volume,
#       8 + h*_1 = |S|, h*_7 = interior count (Ehrhart-Macdonald reciprocity); all entries integers >= 0
#   I8  IDP (integer decomposition property) is reported only as Normaliz computed it (HilbertBasis on 'polytope' input); never assumed; not used in I1-I7
#   I9  volume ratio to 36*Delta_7 = 33693524850 / 36^7, reduced exactly
# Writes integrality_report.json and integrality_report.txt. Exit 1 on any FAIL.
import sys, os, json, itertools, math, re
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engines"))
from common import *

core = load_core()
A = np.array([h["a"] for h in core["inequalities_a_dot_m_le_b"]], dtype=np.int32).T   # 8 x 128
B = np.array([h["b"] for h in core["inequalities_a_dot_m_le_b"]], dtype=np.int32)
LINES = []; RES = []; REP = {}
def out(cid, ok, msg):
    RES.append(bool(ok)); LINES.append("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg)); print(LINES[-1], flush=True)
W = np.array([37 ** i for i in range(7)], dtype=np.int64)
BOUND = int(np.abs(A).max()) * 36 * 8                       # |a.m| <= max|a_i| * sum m_i <= max|a_i| * 36 (x 8 as slack)
LINES.append("arithmetic: exact integers (numpy int8/int16/int32/int64, not GMP, no float); bound on every |a.m| computed here: %d < 2^31 = %s" % (BOUND, BOUND < 2 ** 31))
assert BOUND < 2 ** 31

X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)
keys = []; Smats = []
for C in range(1, 8):
    Y = np.sort(np.concatenate([X, np.full((len(X), 1), C, np.int16)], axis=1), axis=1)
    M = np.concatenate([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:]], axis=1).astype(np.int8)
    keys.append(M[:, :7].astype(np.int64) @ W)
keys = np.concatenate(keys)
SK, first = np.unique(keys, return_index=True)
out("I1", len(keys) == 16273488 and len(SK) == 10898616, "S = Phi(D): %d pairs -> %d distinct points" % (len(keys), len(SK)))

T = np.arange(37, dtype=np.int8)[:, None]; s = np.arange(37, dtype=np.int16)
for _ in range(6):
    cnt = (37 - s).astype(np.int64)
    rep = np.repeat(np.arange(len(T)), cnt)
    t = (np.arange(int(cnt.sum())) - np.repeat(np.cumsum(cnt) - cnt, cnt)).astype(np.int8)
    T = np.concatenate([T[rep], t[:, None]], axis=1); s = s[rep] + t
m7 = (36 - s).astype(np.int8)
NL = len(T)
Z = T[:, 1:7] == 0
pref = np.cumsum(T[:, :6], axis=1, dtype=np.int16)
inS = (T[:, 0] <= 6) & (Z.sum(1) <= 1) & ~(Z & (pref > 6)).any(1)
EK = np.sort(T[inS].astype(np.int64) @ W)
out("I2", NL == math.comb(43, 7) and np.array_equal(EK, SK),
    "all %d lattice points of 36*Delta_7 enumerated; the characterization (k = 1..6) selects %d points, equal to Phi(D) point by point" % (NL, int(inS.sum())))

# I2b explicit sum over k = 1..6: points of S with m_k = 0 (the repeated value v = y_k = y_(k+1) <= 7 sits at positions k, k+1:
#     k-1 smaller values from {1..v-1}, 6-k larger values from {v+1..37}) -> N_k = sum_{v=1..7} C(v-1, k-1) C(37-v, 6-k)
Nk = [sum(math.comb(v - 1, k - 1) * math.comb(37 - v, 6 - k) for v in range(1, 8)) for k in range(1, 7)]
Ek = [int((inS & (T[:, k] == 0)).sum()) for k in range(1, 7)]
n0 = int((inS & ~Z.any(1)).sum())
out("I2b", Nk == Ek and sum(Nk) == 7 * math.comb(36, 5) == 2638944 and n0 == math.comb(37, 7) - math.comb(30, 7) == 8259672 and n0 + sum(Nk) == len(SK),
    "explicit sum: |S| = (no zero among m1..m6: C(37,7) - C(30,7) = %d, counted %d) + sum_{k=1..6} N_k, N_k = sum_{v=1..7} C(v-1,k-1) C(37-v,6-k) = %s "
    "(counted in the enumeration: %s); sum N_k = %d = 7*C(36,5); total %d" % (math.comb(37, 7) - math.comb(30, 7), n0, Nk, Ek, sum(Nk), n0 + sum(Nk)))
REP["size_S_by_k"] = {"no_zero_among_m1_to_m6": n0, "m_k_equal_0": dict(zip(range(1, 7), Nk))}
inP = np.empty(NL, dtype=bool); strict = np.empty(NL, dtype=bool)
for lo in range(0, NL, 250000):
    hi = min(NL, lo + 250000)
    blk = np.concatenate([T[lo:hi], m7[lo:hi, None]], axis=1).astype(np.int32)
    r = blk @ A                                   # exact int32: |entries| <= 36*36*8 << 2^31
    inP[lo:hi] = (r <= B).all(1); strict[lo:hi] = (r < B).all(1)
viol = int((inS & ~inP).sum())
out("I3", viol == 0, "half 1: S ⊆ P_H ∩ Z^8: points of S violating some inequality: %d (of %d)" % (viol, int(inS.sum())))
nP = int(inP.sum())
rowset = {(tuple(h["a"]), h["b"]) for h in core["inequalities_a_dot_m_le_b"]}
need = [(tuple(-1 if j == i else 0 for j in range(8)), 0) for i in range(7)] + [(tuple([1] * 7 + [0]), 36)]
box_rows = all(r in rowset for r in need)   # m_i >= 0 (i = 0..6) and m0+...+m6 <= 36 (i.e. m7 >= 0) are rows of P_H
out("I4", nP == len(SK) and box_rows, "half 2: |P_H ∩ Z^8| = %d = |S|; P_H ∩ Z^8 ⊆ lattice points of 36*Delta_7 because the 8 rows -m_i <= 0 (i = 0..6) and m0+...+m6 <= 36 are in the list: %s" % (nP, box_rows))
out("I5", viol == 0 and nP == len(SK) and np.array_equal(inP, inS),
    "I3 + I4 (finite sets, S ⊆ X and |X| = |S|) give P_H ∩ Z^8 = S; also checked point by point: identical membership on all %d points" % NL)
nint = int(strict.sum())
out("I6", nint == 4688720, "interior lattice points (all 128 inequalities strict): %d" % nint)
REP.update(n_lattice_points_36Delta7=NL, size_S=len(SK), violations_S_outside_PH=viol, lattice_points_PH=nP, interior_lattice_points=nint)

# ---- Normaliz (BigInt) results, read from its own output files with the strict parsers of engines/common.py
nlpV = nmz_lattice_points(nmz_text("normaliz_lattice_points_from_V")); nlpH = nmz_lattice_points(nmz_text("normaliz_lattice_points_from_H"))
out("I7a", nlpV == len(SK) and nlpH == len(SK), "Normaliz -B NumberLatticePoints: from V %s, from H %s (= |S| = %d)" % (nlpV, nlpH, len(SK)))
se = nmz_series(nmz_text("normaliz_ehrhart_from_V"))
hstar = (se["numerator"] + [0] * 8)[:8] if se else []
okh = (se is not None and se["denominator_factors"] == {1: 8} and all(x >= 0 for x in hstar) and hstar[0] == 1 and sum(hstar) == 33693524850
       and 8 + hstar[1] == len(SK) and hstar[7] == nint)
out("I7b", okh, "Normaliz EhrhartSeries: denominator %s; h* = %s: integers >= 0; h*_0 = 1; sum = %s (normalized volume); 8 + h*_1 = %s (= |S|); "
    "h*_7 = %s = interior count of I6 (exact enumeration)" % (se["denominator_factors"] if se else None, hstar, sum(hstar) if hstar else None,
                                                             8 + hstar[1] if hstar else None, hstar[7] if hstar else None))
REP["ehrhart_h_star"] = hstar
if se:
    REP["ehrhart_polynomial_times_5040"] = [str(Fr(c, se["polynomial_common_denominator"]) * 5040) for c in se["polynomial"]]
ti = nmz_text("normaliz_idp_hilbert_basis")
if "Hilbert basis elements are of degree 1" in ti:
    REP["IDP"] = "holds (Normaliz: 'Hilbert basis elements are of degree 1' for the cone over P x {1})"
elif "Hilbert basis elements are not of degree 1" in ti:
    REP["IDP"] = "fails (Normaliz: 'Hilbert basis elements are not of degree 1' for the cone over P x {1})"
elif os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "engines", "run_idp_metadata.json")):
    REP["IDP"] = "not determined (the Normaliz HilbertBasis run on 'polytope' input, without limits, ended without an answer; see engines/run_idp_metadata.json)"
else:
    REP["IDP"] = "pending (the IDP run, engines/run_idp.py, without time or memory limit, had not been run when this report was made; run_all.sh runs it next and then rebuilds every report)"
REP["IDP_definition"] = ("P has the integer decomposition property iff every lattice point of tP (t >= 1) is a sum of t lattice points of P, "
                         "iff the Hilbert basis of the cone over P x {1} lies in degree 1 (Normaliz manual 3.10.2, section 2.4). "
                         "Normaliz's IsIntegrallyClosed is a different property (integral closedness of the monoid generated by the input vectors, "
                         "section 5.2.15) and is not used.")
LINES.append("I8   INFO  IDP: %s. Not a claim of this certificate; not used by I1-I7." % REP["IDP"]); print(LINES[-1])
g = math.gcd(33693524850, 36 ** 7)
REP["vol_ratio_vs_36Delta7"] = "%d/%d" % (33693524850 // g, 36 ** 7 // g)
out("I9", (33693524850 // g, 36 ** 7 // g) == (5615587475, 13060694016),
    "volume ratio to 36*Delta_7 (normalized volume 36^7 = %d): %s" % (36 ** 7, REP["vol_ratio_vs_36Delta7"]))
json.dump(REP, open("integrality_report.json", "w"), indent=1)
nf = RES.count(False)
LINES.append("TOTAL: %d checks, %d PASS, %d FAIL" % (len(RES), len(RES) - nf, nf)); print(LINES[-1])
open("integrality_report.txt", "w").write("\n".join(LINES) + "\n")
sys.exit(1 if nf else 0)
