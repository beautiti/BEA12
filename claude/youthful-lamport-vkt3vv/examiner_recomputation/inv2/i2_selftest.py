#!/usr/bin/env python3
"""M0.3-M0.8: validate every algorithm on synthetic sequences with a PLANTED answer.
A test passes only if the planted answer is recovered exactly. Deterministic (fixed seeds).
Usage: python3 -I i2_selftest.py <out.json> <S_train.json>"""
import sys, os, json, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i2_lib import *
from functools import reduce

out = {}
def put(k, v): out[k] = v; print(f"{k} = {v}")
N = 16273488
fac = factorize(N); qs = [p ** e for p, e in fac.items()]
put("N_factorization", {str(p): e for p, e in fac.items()}); put("N_prime_powers", qs)
put("N_equals_product_of_prime_powers", reduce(lambda a, b: a * b, qs) == N)
train = list(range(0, 873)); test = list(range(873, 1748))       # pair index t: (s[t] -> s[t+1])

# ---- M0.3 modular affine order 1 and 2 ----
rng = random.Random(20261113)
a0, b0 = 5, 12345; s = [rng.randrange(N)]
for _ in range(1748): s.append((a0 * s[-1] + b0) % N)
ok = True
for q in qs:
    sol = affine1_solutions_mod_q(s, train, q)
    if (a0 % q, b0 % q) not in sol: ok = False
    if not any(holds1(s, test, a, b, q) for a, b in sol): ok = False
put("M0.3_order1_planted_(5,12345)_recovered_mod_every_prime_power_and_passes_test", ok)
a1, b1, c1 = 3, 7, 1001; s2 = [rng.randrange(N), rng.randrange(N)]
for _ in range(1747): s2.append((a1 * s2[-1] + b1 * s2[-2] + c1) % N)
idx_tr = list(range(1, 873)); idx_te = list(range(873, 1748))
ok2 = True
for q in qs:
    sol = affine2_solutions_mod_q(s2, idx_tr, q)
    if (a1 % q, b1 % q, c1 % q) not in sol: ok2 = False
    if not any(holds2(s2, idx_te, a, b, c, q) for a, b, c in sol): ok2 = False
put("M0.3_order2_planted_(3,7,1001)_recovered_mod_every_prime_power_and_passes_test", ok2)
lin = [rng.randrange(10 ** 6)]
for _ in range(1748): lin.append(4 * lin[-1] - 9)
put("M0.3_rational_order1_planted_(4,-9)_recovered", rational_affine1(lin, train) == (Fr(4), Fr(-9)))
lin2 = [2, 3]
for _ in range(60): lin2.append(2 * lin2[-1] + 3 * lin2[-2] + 5)
put("M0.3_rational_order2_planted_(2,3,5)_recovered", rational_affine2(lin2, list(range(1, 50))) == (Fr(2), Fr(3), Fr(5)))

# ---- M0.4 GF(2) affine map ----
W = 24; Mrows = [rng.getrandbits(W) for _ in range(W)]; cvec = rng.getrandbits(W)
def apply(v):
    xb = bits(v); r = 0
    for j in range(W):
        bit = (bin(Mrows[j] & int("".join(map(str, xb)), 2)).count("1") & 1) ^ ((cvec >> (W - 1 - j)) & 1)
        r = (r << 1) | bit
    return r
g = [rng.getrandbits(W)]
for _ in range(1748): g.append(apply(g[-1]))
rec_ok = True; ranks = []
for j in range(W):
    rows = [affine_gf2_rows(bits(g[t])) for t in train]; rhs = [bits(g[t + 1])[j] for t in train]
    cons, rk, sol = gf2_solve(rows, rhs, W + 1); ranks.append(rk)
    if not cons: rec_ok = False; continue
    if not all(gf2_eval(sol, affine_gf2_rows(bits(g[t]))) == bits(g[t + 1])[j] for t in test): rec_ok = False
put("M0.4_gf2_affine_planted_map_reproduces_all_test_bits", rec_ok); put("M0.4_gf2_ranks_per_output_bit_min_max", [min(ranks), max(ranks)])

# ---- M0.5 Berlekamp-Massey ----
taps = [1, 0, 0, 1, 0, 0, 0, 0, 1, 1]     # C1..C10, planted length 10
st = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1]
seq = st[:]
for _ in range(990): seq.append(reduce(lambda u, v: u ^ v, [taps[i] & seq[-1 - i] for i in range(10)]))
L, C = berlekamp_massey(seq[:500])
put("M0.5_bm_length_recovered", L); put("M0.5_bm_connection_equals_planted", C == [1] + taps)
pred_ok = all(lfsr_predict_next(seq[:n], C) == seq[n] for n in range(500, 1000))
put("M0.5_bm_predicts_all_500_held_out_bits", pred_ok)

# ---- M0.6 triple relations (hyperplanes) of a planted congruential generator ----
lcg = [rng.randrange(N)]
for _ in range(1748): lcg.append((5 * lcg[-1] + 777) % N)
idx3 = list(range(0, 871))
found, tried = triple_relations_exhaustive(lcg, idx3, 6, mod=N)
put("M0.6_exhaustive_relations_found_bound6", found[:6]); put("M0.6_exhaustive_planted_(5,-6,1,0)_found", (5, -6, 1, 0) in found)
rel = lll_triple_relations(lcg, list(range(0, 8)), N, 2 ** 64)
put("M0.6_lll_shortest_relation", rel[0] if rel else None)
put("M0.6_lll_shortest_holds_on_all_triples", bool(rel) and all((rel[0][0] * lcg[t] + rel[0][1] * lcg[t + 1] + rel[0][2] * lcg[t + 2] + rel[0][3]) % N == 0 for t in range(0, 1747)))

comp = {q: triple_relations_mod_q_complete(lcg, idx3, q) for q in qs}
put("M0.6_complete_mod_q_planted_relation_found_for_every_q", all((5 % q, (-6) % q, 1 % q, 0) in comp[q] for q in qs))
prog = [7 + 13 * t for t in range(40)]          # s_t - 2 s_(t+1) + s_(t+2) = 0 over Z: relation exists
cubes = [t ** 3 for t in range(40)]             # second difference 6t+6 is not constant: no affine triple relation
put("M0.6_rank_over_Q_progression_below_4", rank_over_Q([[prog[t], prog[t + 1], prog[t + 2], 1] for t in range(30)]) < 4)
put("M0.6_rank_over_Q_cubes_equals_4", rank_over_Q([[cubes[t], cubes[t + 1], cubes[t + 2], 1] for t in range(30)]) == 4)

# ---- M0.7 symbolic search and permutation scan on planted targets (inputs: real S train vectors) ----
Str = json.load(open(sys.argv[2]))          # list of S vectors for t = 0..873 (inputs only)
Sx = np.array(Str, dtype=np.int64)
Gx = Sx + np.array([0, 1, 1, 1, 1, 1, 0])
names = [f"S{j}" for j in range(7)] + [f"G{j}" for j in range(7)] + ["Abc"] + [f"c{c}" for c in range(32)]
abc_fake = (Sx[:, 0] % 7) + 1
terms = [Sx[:-1, j] for j in range(7)] + [Gx[:-1, j] for j in range(7)] + [abc_fake[:-1]] + [np.full(len(Sx) - 1, c) for c in range(32)]
Y2 = (Sx[:-1, 2] + Sx[:-1, 5]) % 32
m2, cnt2 = symbolic_search(terms, names, Y2)
put("M0.7_symbolic_depth2_planted_(S2+S5)mod32_found", "(S2 + S5) mod 32" in m2)
Y3 = np.maximum(Sx[:-1, 1] - Sx[:-1, 3], Gx[:-1, 6])
m3, cnt3 = symbolic_search(terms, names, Y3)
put("M0.7_symbolic_depth3_planted_max(S1-S3,G6)_found", "((S1 - S3) max G6)" in m3)
put("M0.7_symbolic_evaluations_per_target", cnt3)
tt = [t[:5] for t in terms]
put("M0.7_expression_reevaluation_matches", all(np.array_equal(eval_expression_on(tt, names, e), Y3[:5]) for e in m3[:20]))
pi0 = (3, 0, 6, 1, 5, 2, 4)
Ssyn = [list(Str[0])]
for _ in range(873): Ssyn.append([Ssyn[-1][pi0[i]] for i in range(7)])
cnt = 0; found_pi = []
for pi in itertools.permutations(range(7)):
    cnt += 1
    if all([Ssyn[t][pi[i]] for i in range(7)] == Ssyn[t + 1] for t in range(873)): found_pi.append(pi)
put("M0.7_permutations_scanned", cnt); put("M0.7_planted_permutation_found", pi0 in found_pi)

# ---- M0.8 compressors on a repetitive sequence ----
rep = [12345, 678901, 2345678] * 583
data = b"".join(v.to_bytes(3, "big") for v in rep)
cs = compressed_sizes(data); base = 24 * len(rep)
put("M0.8_repetitive_compressed_bits", {k: 8 * v for k, v in cs.items()}); put("M0.8_repetitive_baseline_bits", base)
put("M0.8_every_compressor_below_baseline_on_repetitive_input", all(8 * v < base for v in cs.values()))

json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1, default=str)
