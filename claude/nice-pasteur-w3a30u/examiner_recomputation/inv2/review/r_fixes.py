#!/usr/bin/env python3
"""Review of investigation 2 - substantive fixes with computational proofs (R1.1-R3.2).
Usage: python3 -I r_fixes.py <inv2/results/seq.json> <results/sources.json> <out.json>"""
import sys, os, json, itertools
from fractions import Fraction as Fr
from decimal import Decimal
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
from i2_lib import *
from xcommon import colex, G_np, S_np, in_delta_np
import numpy as np

seq = json.load(open(sys.argv[1])); src = json.load(open(sys.argv[2]))
z = seq["z"]; S = seq["S"]; A = seq["Abc"]; n = len(z)
N = src["D_size_formula"]["value"]
out = {}
def put(k, v):
    out[k] = v; s = str(v); print(f"{k} = {s if len(s) < 300 else s[:300] + ' ...'}")

# ---------- control sequence: deterministic, distinct, inside D, with a KNOWN compact formula ----------
fac = factorize(N)
a_ctl = 7919
put("R_control_multiplier", a_ctl); put("R_control_multiplier_coprime_to_N", gcd(a_ctl, N) == 1)
b_ctl = z[0]
zc = [(a_ctl * t + b_ctl) % N for t in range(n)]          # z_c(t+1) = z_c(t) + a_ctl (mod N): an affine recurrence with a=1, b=a_ctl
put("R_control_distinct", len(set(zc)) == n)
def unrank_x(r):
    xs = [0] * 6
    for k in range(6, 0, -1):
        c = k - 1
        while comb(c + 1, k) <= r: c += 1
        xs[k - 1] = c + 1; r -= comb(c, k)
    return xs
from math import comb
Xc = np.array([unrank_x(v // 7) for v in zc], dtype=np.int64); Ac = [v % 7 + 1 for v in zc]
put("R_control_reencodes_exactly", all(7 * colex(x) + a - 1 == v for x, a, v in zip(Xc.tolist(), Ac, zc)))
put("R_control_all_in_Delta", bool(in_delta_np(Xc).all()))

# ---------- R1.1 degenerate relations ----------
TR3 = list(range(0, 872))
deg = {}
for lab, mod in [("mod_N", N)] + [(f"mod_{p ** e}", p ** e) for p, e in fac.items()]:
    cnt = 0; hold_data = 0; hold_ctl = 0
    for a in range(-16, 17):
        for b in range(-16, 17):
            for c in range(-16, 17):
                if a == b == c == 0: continue
                if a % mod == 0 and b % mod == 0 and c % mod == 0:
                    cnt += 1
                    d = (-(a * z[0] + b * z[1] + c * z[2])) % mod
                    if all((a * z[t] + b * z[t + 1] + c * z[t + 2] + d) % mod == 0 for t in TR3): hold_data += 1
                    dc = (-(a * zc[0] + b * zc[1] + c * zc[2])) % mod
                    if all((a * zc[t] + b * zc[t + 1] + c * zc[t + 2] + dc) % mod == 0 for t in TR3): hold_ctl += 1
    deg[lab] = dict(degenerate_in_bound16=cnt, hold_on_data=hold_data, hold_on_control=hold_ctl)
put("R1.1_degenerate_relations_per_modulus", deg)
put("R1.1_every_degenerate_holds_on_both_data_and_control", all(v["degenerate_in_bound16"] == v["hold_on_data"] == v["hold_on_control"] for v in deg.values()))
put("R1.1_total_degenerate_counted_in_first_run", sum(v["degenerate_in_bound16"] for v in deg.values()))

# ---------- R1.2 the vacuous check ----------
cubes = [t ** 3 for t in range(40)]; prog = [7 + 13 * t for t in range(40)]
rk_c = rank_over_Q([[cubes[t], cubes[t + 1], cubes[t + 2], 1] for t in range(30)])
rk_p = rank_over_Q([[prog[t], prog[t + 1], prog[t + 2], 1] for t in range(30)])
put("R1.2_rank_cubes", rk_c); put("R1.2_rank_progression", rk_p)
put("R1.2_old_check_on_cubes_(rank<4 or True)", (rk_c < 4) or True)
put("R1.2_new_check_cubes_rank_equals_4", rk_c == 4); put("R1.2_new_check_progression_rank_below_4", rk_p < 4)

# ---------- R2 prequential (sequential, adaptive) coding with the KT estimator ----------
L2 = lambda v: Decimal(v).ln() / Decimal(2).ln()
def code_bits(prob_fracs):
    """exact code length -log2(prod p) from a list of rational probabilities"""
    num = 1; den = 1
    for p in prob_fracs: num *= p.numerator; den *= p.denominator
    return L2(den) - L2(num), (num, den)
def kt_seq(symbols, K, ctx=None):
    """KT: p(a) = (2 c_a + 1) / (2 n + K) with counts per context; returns rational probabilities"""
    counts = {}; probs = []
    for i, s_ in enumerate(symbols):
        key = ctx[i] if ctx else None
        c = counts.setdefault(key, [0] * K); tot = sum(c)
        probs.append(Fr(2 * c[s_] + 1, 2 * tot + K)); c[s_] += 1
    return probs
def kt_S(vectors):
    """S vectors coded component by component; component j restricted to 0..R (R = 31 - sum so far); last forced"""
    counts = [[0] * 32 for _ in range(7)]; probs = []
    for v in vectors:
        R = 31
        for j in range(7):
            if j == 6:
                assert v[j] == R; probs.append(Fr(1)); break
            c = counts[j]; tot = sum(c[: R + 1])
            probs.append(Fr(2 * c[v[j]] + 1, 2 * tot + (R + 1))); c[v[j]] += 1; R -= v[j]
    return probs
# self-tests (R2.1)
def kraft_sum_kt(counts_vec):
    tot = sum(counts_vec); K = len(counts_vec)
    return sum(Fr(2 * c + 1, 2 * tot + K) for c in counts_vec)
put("R2.1_kt_probabilities_sum_to_1", all(kraft_sum_kt(cv) == 1 for cv in ([0] * 7, [3, 0, 5, 1, 0, 0, 2], [0] * 32, list(range(32)))))
const_S = [S[0]] * 500
bS, _ = code_bits(kt_S(const_S)); put("R2.1_constant_S_bits", d50(bS)); put("R2.1_constant_S_baseline", 22 * 500)
put("R2.1_constant_S_below_baseline", bS < 22 * 500)
cyc = [t % 7 for t in range(700)]
bA1, _ = code_bits(kt_seq(cyc, 7, ctx=[None] + cyc[:-1])); put("R2.1_cyclic_Abc_order1_bits", d50(bA1)); put("R2.1_cyclic_Abc_baseline_3bits", 3 * 700)
put("R2.1_cyclic_Abc_order1_below_baseline", bA1 < 3 * 700)
# on S11 (R2.2)
Asym = [a - 1 for a in A]
bA0, _ = code_bits(kt_seq(Asym, 7)); bA1d, _ = code_bits(kt_seq(Asym, 7, ctx=[None] + Asym[:-1]))
bSd, _ = code_bits(kt_S(S))
put("R2.2_Abc_order0_bits", d50(bA0)); put("R2.2_Abc_order1_bits", d50(bA1d)); put("R2.2_Abc_fixed_baseline_bits", 3 * n)
put("R2.2_S_bits", d50(bSd)); put("R2.2_S_fixed_baseline_bits", 22 * n)
best_A = min(bA0, bA1d)
tot_z = bSd + best_A
put("R2.2_z_total_bits_(S + best Abc model)", d50(tot_z)); put("R2.2_z_fixed_baseline_bits", 24 * n)
put("R2.2_z_bits_per_record", d50(tot_z / n)); put("R2.2_S_bits_per_record", d50(bSd / n))
put("R2.2_compression_found_z_below_24n", tot_z < 24 * n)
put("R2.2_compression_found_S_below_22n", bSd < 22 * n)
put("R2.2_compression_found_Abc_below_3n", best_A < 3 * n)
put("R2.2_note_bits_per_record_reference_log2D", d50(L2(N)))
# exact enumerative (index) code lengths: arithmetic coding of the index sequence achieves n*log2(|set|) bits
C6 = src["C37_6"]["value"]
enumS = n * L2(C6); enumA = n * L2(7); enumZ = n * L2(N)
put("R2.2_enumerative_code_S_bits_(n*log2 C(37,6))", d50(enumS)); put("R2.2_enumerative_code_Abc_bits_(n*log2 7)", d50(enumA))
put("R2.2_enumerative_code_z_bits_(n*log2 |D|)", d50(enumZ))
put("R2.2_S_adaptive_minus_enumerative_bits", d50(bSd - enumS)); put("R2.2_Abc_adaptive_minus_enumerative_bits", d50(best_A - enumA))
put("R2.2_z_adaptive_minus_enumerative_bits", d50(tot_z - enumZ))
put("R2.2_S_below_enumerative_code", bSd < enumS); put("R2.2_Abc_below_enumerative_code", best_A < enumA); put("R2.2_z_below_enumerative_code", tot_z < enumZ)
put("R2.2_fixed22_minus_enumerative_S_bits", d50(22 * n - enumS)); put("R2.2_fixed3_minus_enumerative_Abc_bits", d50(3 * n - enumA))

# ---------- R3.1 tautology detector: every claim evaluated on data AND on the control sequence ----------
Xd = np.array(seq["x"], dtype=np.int64)
def claims(X, zz):
    G = G_np(X); Sv = S_np(X)
    sm = X.sum(1)
    pert_ok = True
    for k in range(6):
        for dl in (1, -1):
            P = X.copy(); P[:, k] += dl; dG = G_np(P) - G
            e = np.zeros(7, dtype=np.int64); e[k] = dl; e[k + 1] = -dl
            pert_ok = pert_ok and bool((dG == e).all())
    return {
     "sumG_eq_36_all": bool((G.sum(1) == 36).all()), "sumS_eq_31_all": bool((Sv.sum(1) == 31).all()),
     "span_identity_all": bool((G[:, 1:6].sum(1) == X[:, 5] - X[:, 0]).all()),
     "one_T_dG_zero_all_steps": bool((np.diff(G, axis=0).sum(1) == 0).all()),
     "G_ge_gmin_all": bool((G >= np.array([0, 1, 1, 1, 1, 1, 0])).all()),
     "addresses_distinct_(f_exists)": len(set(zz)) == len(zz),
     "perturbation_two_adjacent_gaps": pert_ok,
     "Q_max": int(X[:, 0].max()), "y_min": int(X[:, 5].min()), "rowsum_min": int(sm.min()), "rowsum_max": int(sm.max()),
     "E4_Q_le_23_count": int((X[:, 0] <= 23).sum()), "E7_count": int(((sm >= 41) & (sm <= 182)).sum()),
    }
cd = claims(Xd, z); cc = claims(Xc, zc)
put("R3.1_claims_on_data", cd); put("R3.1_claims_on_control", cc)
space_props = [k for k in cd if isinstance(cd[k], bool) and cd[k] is True and cc[k] is True]
data_props = [k for k in cd if cd[k] != cc[k]]
unclassified = [k for k in cd if k not in space_props and k not in data_props]
put("R3.1_classified_as_space_property", space_props); put("R3.1_classified_as_data_property", data_props)
put("R3.1_equal_value_on_both_not_classified", unclassified)

# ---------- R3.2 positive control for the whole pipeline ----------
TR1 = list(range(0, 873)); TE1 = list(range(873, n - 1))
ok_all = True; recovered = {}
for p, e in fac.items():
    q = p ** e
    sol = affine1_solutions_mod_q(zc, TR1, q)
    te = [s_ for s_ in sol if holds1(zc, TE1, s_[0], s_[1], q)]
    recovered[str(q)] = dict(train_solutions=len(sol), contains_true=(1 % q, a_ctl % q) in sol, passing_test=len(te))
    ok_all = ok_all and (1 % q, a_ctl % q) in te
put("R3.2_control_order1_per_prime_power", recovered); put("R3.2_control_formula_found_and_passes_test", ok_all)
nxt = (zc[-1] + a_ctl) % N
put("R3.2_control_next_step_by_formula", nxt); put("R3.2_control_next_step_true", (a_ctl * n + b_ctl) % N)
put("R3.2_control_next_step_correct", nxt == (a_ctl * n + b_ctl) % N)
json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1, default=str)
