#!/usr/bin/env python3
"""Investigation 2, modules 1-5 on S11 under the pre-registered split.
Train records t=0..873 ; test records t=874..1748.
Order-1 pairs (t -> t+1): train t=0..872 (873 pairs), test t=873..1747 (875 pairs, targets 874..1748).
Order-2 triples (t-1, t -> t+1): train t=1..872 (872), test t=873..1747 (875).
Usage: python3 -I i2_modules.py <seq.json> <sources.json> <out.json>"""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i2_lib import *

seq = json.load(open(sys.argv[1])); src = json.load(open(sys.argv[2]))
z = seq["z"]; S = seq["S"]; G = seq["G"]; A = seq["Abc"]; rank = seq["rank"]; n = len(z)
N = src["D_size_formula"]["value"]; C = src["C37_6"]["value"]
TR1 = list(range(0, 873)); TE1 = list(range(873, n - 1))
TR2 = list(range(1, 873)); TE2 = list(range(873, n - 1))
assert len(TR1) == 873 and len(TE1) == 875 and len(TR2) == 872 and len(TE2) == 875
out = {}
def put(k, v):
    out[k] = v; s = str(v); print(f"{k} = {s if len(s) < 300 else s[:300] + ' ...'}")
put("N", N); put("C", C)
candidates = []      # (family, description, n_candidates, train_ok, test_ok)

# =============== MODULE 1: compression and entropy (informational) ===============
zb = b"".join(v.to_bytes(3, "big") for v in z)
put("M1.1_z_bytes", len(zb)); put("M1.1_z_baseline_bits", 24 * n)
cz = compressed_sizes(zb); put("M1.1_z_compressed_bits", {k: 8 * v for k, v in cz.items()})
put("M1.1_z_any_compressor_below_baseline", any(8 * v < 24 * n for v in cz.values()))
dzm = [(b - a) % N for a, b in zip(z, z[1:])]
put("M1.2_dz_mod_N_reconstructs_z_given_z0", all((z[0] + sum(dzm[:k])) % N == z[k] for k in (1, 2, 10, n - 1)))
db = b"".join(v.to_bytes(3, "big") for v in dzm)
cd = compressed_sizes(db); put("M1.2_dz_baseline_bits", 24 * (n - 1)); put("M1.2_dz_compressed_bits", {k: 8 * v for k, v in cd.items()})
put("M1.2_dz_any_compressor_below_baseline", any(8 * v < 24 * (n - 1) for v in cd.values()))
minbits_delta = src["minbits_Delta"]["value"]
sb = bytes(v for row in S for v in row)
cs = compressed_sizes(sb); put("M1.3_S_bytes", len(sb)); put("M1.3_S_baseline_bits", minbits_delta * n)
put("M1.3_S_compressed_bits", {k: 8 * v for k, v in cs.items()})
put("M1.3_S_any_compressor_below_baseline", any(8 * v < minbits_delta * n for v in cs.values()))
from collections import Counter
ent = {}
for j in range(7):
    cnt = Counter(row[j] for row in S); ent[f"S{j}"] = dict(values=len(cnt), H=entropy_exact(list(cnt.values())))
for k in range(24):
    cnt = Counter(bits(v)[k] for v in z); ent[f"z_bit{k}"] = dict(ones=cnt.get(1, 0), zeros=cnt.get(0, 0), H=entropy_exact(list(cnt.values())))
dz = [b - a for a, b in zip(z, z[1:])]; cdz = Counter(dz)
ent["dz"] = dict(values=len(cdz), max_multiplicity=max(cdz.values()), H=entropy_exact(list(cdz.values())))
put("M1.4_entropy", ent)

# =============== MODULE 2: relations among consecutive triples (hyperplanes) ===============
TR3 = list(range(0, 872)); TE3 = list(range(872, n - 2))
put("M2_triples_train_test", [len(TR3), len(TE3)])
facN = factorize(N); qsN = [p ** e for p, e in facN.items()]
rel_res = {}
for lab, mod in [("mod_N", N)] + [(f"mod_{q}", q) for q in qsN] + [("integers", None)]:
    found, tried = triple_relations_exhaustive(z, TR3, 16, mod=mod)
    passed = [r for r in found if all(((r[0] * z[t] + r[1] * z[t + 1] + r[2] * z[t + 2] + r[3]) % mod if mod else (r[0] * z[t] + r[1] * z[t + 1] + r[2] * z[t + 2] + r[3])) == 0 for t in TE3)]
    rel_res[lab] = dict(tried=tried, note="excludes degenerate relations with a,b,c all = 0 (mod m)", train_relations=len(found), first_train_relations=found[:4], test_passing=len(passed))
    candidates.append(("M2 יחס לינארי בשלשות, מקדמים עד 16, " + lab, tried, len(found), len(passed)))
put("M2.1-2.2_exhaustive_triple_relations_bound16", rel_res)
rel = lll_triple_relations(z, list(range(0, 8)), N, 2 ** 64)
short = rel[0] if rel else None
put("M2.3_lll_relations_on_first_8_train_triples", len(rel)); put("M2.3_lll_shortest", short)
if short:
    hold_tr = sum(1 for t in TR3 if (short[0] * z[t] + short[1] * z[t + 1] + short[2] * z[t + 2] + short[3]) % N == 0)
    hold_te = sum(1 for t in TE3 if (short[0] * z[t] + short[1] * z[t + 1] + short[2] * z[t + 2] + short[3]) % N == 0)
    put("M2.3_lll_shortest_holds_on_train_triples", hold_tr); put("M2.3_lll_shortest_holds_on_test_triples", hold_te)
    put("M2.3_lll_shortest_norm_squared", sum(x * x for x in short))

comp = {}; any_te = False
for q in qsN:
    sols = triple_relations_mod_q_complete(z, TR3, q)
    te = [r for r in sols if all((r[0] * z[t] + r[1] * z[t + 1] + r[2] * z[t + 2] + r[3]) % q == 0 for t in TE3)]
    comp[str(q)] = dict(candidates_abc=q ** 3 - 1, train_relations=len(sols), train_and_test_relations=len(te), examples=sols[:3])
    any_te = any_te or bool(te)
put("M2.4_complete_relations_mod_each_prime_power", comp)
put("M2.4_nondegenerate_relation_mod_N_exists_on_train", any(v["train_relations"] for v in comp.values()))
put("M2.4_nondegenerate_relation_mod_N_passing_test", any_te)
rkQ = rank_over_Q([[z[t], z[t + 1], z[t + 2], 1] for t in TR3])
put("M2.4_rank_over_Q_of_train_triples_with_constant", rkQ)
put("M2.4_integer_relation_exists_on_train", rkQ < 4)
candidates.append(("M2 יחס אפיני בשלשות מודולו |D|, כל גודל מקדמים (שלם, לפי חזקות ראשוני)", "N^3", "חזקות ראשוני: " + ", ".join(f"{q}:{comp[str(q)]['train_relations']}" for q in qsN), "קיים" if any_te else "אין"))
candidates.append(("M2 יחס אפיני בשלשות על המספרים השלמים (דרגה מעל Q)", "כל המקדמים", "דרגה " + str(rkQ), "קיים" if rkQ < 4 else "אין"))

# =============== MODULE 3: bit level ===============
put("M3.1_max_z", max(z)); put("M3.1_all_below_2^24", max(z) < 2 ** 24)
gf = {"consistent_bits_train": [], "ranks": [], "bits_consistent_train_and_test": []}
for j in range(24):
    rows = [affine_gf2_rows(bits(z[t])) for t in TR1]; rhs = [bits(z[t + 1])[j] for t in TR1]
    cons, rk, sol = gf2_solve(rows, rhs, 25); gf["ranks"].append(rk)
    if cons: gf["consistent_bits_train"].append(j)
    rows2 = rows + [affine_gf2_rows(bits(z[t])) for t in TE1]; rhs2 = rhs + [bits(z[t + 1])[j] for t in TE1]
    cons2, _, _ = gf2_solve(rows2, rhs2, 25)
    if cons2: gf["bits_consistent_train_and_test"].append(j)
put("M3.2_gf2_affine_order1", gf)
candidates.append(("M3 העתקה אפינית מעל GF(2), סדר 1 (24 ביטים)", 24, len(gf["consistent_bits_train"]), len(gf["bits_consistent_train_and_test"])))
mask = (1 << 24) - 1
fam = [(f"rot{r}", (lambda r: lambda v: ((v << r) | (v >> (24 - r))) & mask)(r)) for r in range(24)]
fam += [(f"shl{s}", (lambda s: lambda v: (v << s) & mask)(s)) for s in range(1, 24)]
fam += [(f"shr{s}", (lambda s: lambda v: v >> s)(s)) for s in range(1, 24)]
sh_tr = []; sh_te = []
for nm, R in fam:
    c = R(z[TR1[0]]) ^ z[TR1[0] + 1]
    if all((R(z[t]) ^ c) == z[t + 1] for t in TR1):
        sh_tr.append(nm)
        if all((R(z[t]) ^ c) == z[t + 1] for t in TE1): sh_te.append(nm)
put("M3.3_shift_rotation_family_size", len(fam)); put("M3.3_train_matches", sh_tr); put("M3.3_test_matches", sh_te)
candidates.append(("M3 סיבוב/הזזה ועוד XOR של קבוע", len(fam), len(sh_tr), len(sh_te)))
bm = []
for j in range(24):
    b = [bits(v)[j] for v in z]
    L, Cc = berlekamp_massey(b[:874])
    correct = sum(1 for k in range(874, n) if lfsr_predict_next(b[:k], Cc) == b[k])
    bm.append(dict(bit=j, L_train=L, test_correct=correct, test_total=n - 874))
put("M3.4_berlekamp_massey_per_bit", bm)
put("M3.4_bits_fully_predicted_on_test", [r["bit"] for r in bm if r["test_correct"] == r["test_total"]])
candidates.append(("M3 LFSR לכל ביט (Berlekamp–Massey)", 24, 24, len([r for r in bm if r["test_correct"] == r["test_total"]])))

# =============== MODULE 4: affine recurrences of order 1 and 2 ===============
def per_q(seqv, modfac, order):
    res = {}; allq_test = True
    for q in modfac:
        if order == 1:
            sol = affine1_solutions_mod_q(seqv, TR1, q); te = [s_ for s_ in sol if holds1(seqv, TE1, s_[0], s_[1], q)]
        else:
            sol = affine2_solutions_mod_q(seqv, TR2, q); te = [s_ for s_ in sol if holds2(seqv, TE2, s_[0], s_[1], s_[2], q)]
        res[str(q)] = dict(candidates=q ** (order + 1), train_solutions=len(sol), train_and_test_solutions=len(te), examples=sol[:3])
        if not te: allq_test = False
    return res, allq_test
facC = factorize(C); qsC = [p ** e for p, e in facC.items()]
for order in (1, 2):
    r_z, ok_z = per_q(z, qsN, order); r_r, ok_r = per_q(rank, qsC, order); r_a, ok_a = per_q([a - 1 for a in A], [7], order)
    put(f"M4.{order}_z_mod_prime_powers_of_N", r_z); put(f"M4.{order}_z_formula_mod_N_exists_passing_test", ok_z)
    put(f"M4.{order}_rank_mod_prime_powers_of_C", r_r); put(f"M4.{order}_rank_formula_mod_C_exists_passing_test", ok_r)
    put(f"M4.{order}_Abc_mod7", r_a); put(f"M4.{order}_Abc_formula_mod7_exists_passing_test", ok_a)
    # count of candidates mod N = N^(order+1): a formula exists mod N iff it exists mod every prime power (CRT)
    candidates.append((f"M4 רקורסיה אפינית מסדר {order}, z מודולו |D|", f"N^{order + 1}", "כל חזקות הראשוני: " + ", ".join(f"{q}:{r_z[str(q)]['train_solutions']}" for q in qsN), "קיימת" if ok_z else "אין"))
    candidates.append((f"M4 רקורסיה אפינית מסדר {order}, rank מודולו C(37,6)", f"C^{order + 1}", "כל חזקות הראשוני: " + ", ".join(f"{q}:{r_r[str(q)]['train_solutions']}" for q in qsC), "קיימת" if ok_r else "אין"))
    candidates.append((f"M4 רקורסיה אפינית מסדר {order}, Abc מודולו 7", 7 ** (order + 1), r_a["7"]["train_solutions"], r_a["7"]["train_and_test_solutions"]))
ra = rational_affine1(z, TR1)
put("M4.1_integers_rational_fit_from_first_pairs", [str(x) for x in ra] if ra else None)
put("M4.1_integers_fit_holds_on_train_pairs", sum(1 for t in TR1 if ra and ra[0] * z[t] + ra[1] == z[t + 1]))
put("M4.1_integers_fit_holds_on_test_pairs", sum(1 for t in TE1 if ra and ra[0] * z[t] + ra[1] == z[t + 1]))
rb = rational_affine2(z, TR2)
put("M4.2_integers_rational_fit_from_first_triples", [str(x) for x in rb] if rb else None)
put("M4.2_integers_fit_holds_on_train", sum(1 for t in TR2 if rb and rb[0] * z[t] + rb[1] * z[t - 1] + rb[2] == z[t + 1]))
put("M4.2_integers_fit_holds_on_test", sum(1 for t in TE2 if rb and rb[0] * z[t] + rb[1] * z[t - 1] + rb[2] == z[t + 1]))
gf2b = {"consistent_bits_train": [], "ranks": [], "bits_consistent_train_and_test": []}
for j in range(24):
    rows = [affine_gf2_rows(bits(z[t]) + bits(z[t - 1])) for t in TR2]; rhs = [bits(z[t + 1])[j] for t in TR2]
    cons, rk, _ = gf2_solve(rows, rhs, 49); gf2b["ranks"].append(rk)
    if cons: gf2b["consistent_bits_train"].append(j)
    rows2 = rows + [affine_gf2_rows(bits(z[t]) + bits(z[t - 1])) for t in TE2]; rhs2 = rhs + [bits(z[t + 1])[j] for t in TE2]
    if gf2_solve(rows2, rhs2, 49)[0]: gf2b["bits_consistent_train_and_test"].append(j)
put("M4.3_gf2_affine_order2", gf2b)
candidates.append(("M4 העתקה אפינית מעל GF(2), סדר 2 (24 ביטים)", 24, len(gf2b["consistent_bits_train"]), len(gf2b["bits_consistent_train_and_test"])))

# =============== MODULE 5: symbolic search in S and G space ===============
Sx = np.array(S, dtype=np.int64); Gx = np.array(G, dtype=np.int64); Ax = np.array(A, dtype=np.int64)
names = [f"S{j}" for j in range(7)] + [f"G{j}" for j in range(7)] + ["Abc"] + [f"c{c}" for c in range(32)]
def terminals(idx): return [Sx[idx, j] for j in range(7)] + [Gx[idx, j] for j in range(7)] + [Ax[idx]] + [np.full(len(idx), c) for c in range(32)]
Ttr = terminals(np.array(TR1)); Tte = terminals(np.array(TE1))
put("M5.1_grammar", dict(terminals=len(names), terminal_names="S0..S6, G0..G6, Abc, c0..c31", ops="+ - min max", depth=3, wraps="raw, mod 32",
                         forms="E1=terminal; E2=op(E1,E1); E3=op(E2,E1) or E1-E2"))
sym = {}; total_eval = 0
for tgt_name, M in [("S", Sx), ("G", Gx)]:
    for i in range(7):
        Ytr = M[np.array(TR1) + 1, i]; Yte = M[np.array(TE1) + 1, i]
        matches, cnt = symbolic_search(Ttr, names, Ytr); total_eval += cnt
        passing = [e for e in matches if np.array_equal(eval_expression_on(Tte, names, e), Yte)]
        sym[f"{tgt_name}{i}_next"] = dict(evaluations=cnt, train_matches=len(matches), train_examples=matches[:3], test_passing=passing[:5], test_passing_count=len(passing))
put("M5.2_symbolic_search", sym); put("M5.2_total_expression_evaluations", total_eval)
put("M5.2_components_with_a_passing_expression", [k for k, v in sym.items() if v["test_passing_count"] > 0])
candidates.append(("M5 דקדוק סימבולי, 14 רכיבי יעד (S ו־G)", total_eval, sum(v["train_matches"] for v in sym.values()), sum(v["test_passing_count"] for v in sym.values())))
perm_tr = []; perm_counts = []
for pi in itertools.permutations(range(7)):
    ok_tr = sum(1 for t in TR1 if all(S[t][pi[i]] == S[t + 1][i] for i in range(7)))
    ok_te = sum(1 for t in TE1 if all(S[t][pi[i]] == S[t + 1][i] for i in range(7)))
    perm_counts.append((ok_tr, ok_te, pi))
    if ok_tr == len(TR1): perm_tr.append(pi)
perm_counts.sort(reverse=True)
put("M5.3_permutations_scanned", len(perm_counts)); put("M5.3_permutations_matching_all_train", len(perm_tr))
put("M5.3_best_permutations_by_train_matches", [dict(pi=list(p), train=a, test=b) for a, b, p in perm_counts[:5]])
cond = {}
for a in range(1, 8):
    tr_a = [t for t in TR1 if A[t] == a]; te_a = [t for t in TE1 if A[t] == a]
    good = [pi for pi in itertools.permutations(range(7)) if all(all(S[t][pi[i]] == S[t + 1][i] for i in range(7)) for t in tr_a)]
    cond[str(a)] = dict(train_pairs=len(tr_a), test_pairs=len(te_a), perms_matching_all_train=len(good))
put("M5.3_abc_conditioned_permutations", cond)
candidates.append(("M5 תמורה של S (5,040)", 5040, len(perm_tr), 0 if not perm_tr else sum(1 for pi in perm_tr if all(all(S[t][pi[i]] == S[t + 1][i] for i in range(7)) for t in TE1))))
put("M5.4_G_minus_S_constant", all((Gx - Sx == np.array([0, 1, 1, 1, 1, 1, 0])).all(axis=1)))

# =============== MODULE 6 inputs: consolidated table ===============
put("M6.1_table", [dict(family=f, candidates=str(c), train=str(tr), test=str(te)) for f, c, tr, te in candidates])
passing_any = (out["M4.1_z_formula_mod_N_exists_passing_test"] or out["M4.2_z_formula_mod_N_exists_passing_test"]
               or len(out["M3.4_bits_fully_predicted_on_test"]) == 24 or len(gf["bits_consistent_train_and_test"]) == 24
               or len(gf2b["bits_consistent_train_and_test"]) == 24 or any(r["test_passing"] for r in rel_res.values())
               or len(sh_te) > 0 or out["M2.4_nondegenerate_relation_mod_N_passing_test"] or out["M2.4_integer_relation_exists_on_train"] or all(sym[f"S{i}_next"]["test_passing_count"] > 0 for i in range(7)))
put("M6.2_a_full_state_formula_passed", passing_any)
json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1, default=str)
