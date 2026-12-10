# 01_space.py - exhaustive enumeration of D = X x [7]: the map Psi = (Phi, j), the state set S = Phi(D), its fibres,
# the strata S_dup / S_r, the cells D_j, the cell-overlap (incidence) matrix, joint counts over D, closed forms, generating
# functions and double-counting identities. Integer arithmetic only. Output: system_report/out/01_space.json
# Run from the repository root:  python3 -I system_report/code/01_space.py
import itertools, json, math, numpy as np
C = math.comb; NA, K = 37, 7
X = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
key, J, CC, INN = [], [], [], []
for c in range(1, K + 1):
    Y = np.sort(np.c_[X, np.full(len(X), c)], axis=1)
    m = np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), NA - Y[:, 6]]
    key.append((m[:, :7] * (37 ** np.arange(7))).sum(1)); J.append((X < c).sum(1)); CC.append(np.full(len(X), c)); INN.append((X == c).any(1))
key, J, CC, INN = (np.concatenate(a) for a in (key, J, CC, INN))
ND = len(key)
uk, inv = np.unique(key, return_inverse=True); NS = len(uk)
mask = np.zeros(NS, np.int64)
inj = True
for j in range(7):                                   # Psi injective <=> within each cell j the keys are distinct
    sel = inv[J == j]; inj &= len(np.unique(sel)) == len(sel); mask[sel] |= (1 << j)
f = sum(((mask >> b) & 1) for b in range(7))
M = np.stack([(uk // 37 ** i) % 37 for i in range(7)], axis=1); M = np.c_[M, 36 - M.sum(1)]
Yv = 1 + np.cumsum(M[:, :7], axis=1)
dup = (M[:, 1:7] == 0).any(1); r = (Yv <= 7).sum(1)
first_dup_idx = np.where(dup, np.argmax(np.c_[np.zeros(NS, bool), M[:, 1:7] == 0], axis=1) - 1, -1)  # index k-1 of the doubled value
fib_formula = bool(np.array_equal(f, np.where(dup, 1, r)))
pattern_initial = bool(np.all(mask[~dup] == (1 << r[~dup]) - 1))
pattern_dup = bool(np.all(mask[dup] == (1 << first_dup_idx[dup])))
inner_f1 = bool(np.all(f[inv][INN] == 1)); inner_eq_dup = bool(np.array_equal(INN, dup[inv]))
bits = [(mask >> a) & 1 for a in range(7)]
overlap = [[int((bits[a] & bits[b]).sum()) for b in range(7)] for a in range(7)]
Dj = [int((J == j).sum()) for j in range(7)]
Dj_formula = [sum(C(c - 1, j) * C(38 - c, 6 - j) for c in range(1, 8)) for j in range(7)]
Sr = {r_: int(((~dup) & (r == r_)).sum()) for r_ in range(0, 8)}
Sr_formula = {r_: C(7, r_) * C(30, 7 - r_) for r_ in range(0, 8)}
fdist = {int(a): int(b) for a, b in zip(*np.unique(f, return_counts=True))}
fD = f[inv]
jt, jc = np.unique(np.c_[J, INN.astype(int), fD], axis=0, return_counts=True)       # joint counts over D of (j, inner, f(Phi))
joint = {"j=%d,inner=%d,f=%d" % tuple(int(v) for v in t): int(c_) for t, c_ in zip(jt, jc)}
zeroS = int((M == 0).any(1).sum()); zeroD = int((M[inv] == 0).any(1).sum())
gf_fibre = [int(fdist.get(k, 0)) for k in range(8)]                         # sum_m t^f(m)
gf_cells = Dj                                                                # sum_(x,C) s^j
dc = [
    ("|D| = 7*C(37,6)", ND, 7 * C(37, 6)),
    ("|S| = C(37,7) - C(30,7) + 7*C(36,5)", NS, C(37, 7) - C(30, 7) + 7 * C(36, 5)),
    ("sum_m f(m) = |D|  (fibres partition D)", int(f.sum()), ND),
    ("sum_f f * n_f = |D|  (generating function G'(1))", sum(k * v for k, v in enumerate(gf_fibre)), ND),
    ("sum_j |D_j| = |D|", sum(Dj), ND),
    ("sum_j |Phi(D_j)| = |D|  (Phi injective on each cell)", sum(overlap[a][a] for a in range(7)), ND),
    ("|S_dup| = 7*C(36,5)", int(dup.sum()), 7 * C(36, 5)),
    ("sum_{r>=1} |S_r| = C(37,7) - C(30,7)  (Vandermonde)", sum(Sr[r_] for r_ in range(1, 8)), C(37, 7) - C(30, 7)),
    ("|S_dup| + sum_r r*|S_r| = |D|", int(dup.sum()) + sum(r_ * Sr[r_] for r_ in range(1, 8)), ND),
    ("sum_r r*C(7,r)*C(30,7-r) = 7*C(36,6)", sum(r_ * Sr_formula[r_] for r_ in range(1, 8)), 7 * C(36, 6)),
    ("#{(x,C): C in x} = |S_dup| = 7*C(36,5)", int(INN.sum()), 7 * C(36, 5)),
    ("|Q cap Lambda| = C(43,7) = sum_q C(8,q)*C(35,q-1)", C(43, 7), sum(C(8, q) * C(35, q - 1) for q in range(1, 9))),
    ("#{(x,C): C in x} / |D| = 6/37  (numerator*37 = denominator*6)", int(INN.sum()) * 37, ND * 6),
]
out = dict(
    N_D=ND, N_S=NS, Psi_injective=bool(inj), N_Q_cap_Lambda=C(43, 7),
    theorem_fibre_formula_f_eq_1_if_dup_else_r=fib_formula,
    theorem_fibre_pattern_initial_segment_for_distinct=pattern_initial, theorem_fibre_pattern_single_for_dup=pattern_dup,
    theorem_C_in_x_iff_dup=inner_eq_dup, theorem_C_in_x_implies_f1=inner_f1,
    cells_D_j=Dj, cells_D_j_formula=Dj_formula, cells_formula_ok=Dj == Dj_formula,
    cell_overlap_matrix=overlap, strata_S_dup=int(dup.sum()), strata_S_r=Sr, strata_S_r_formula=Sr_formula,
    strata_formula_ok=all(Sr[k] == Sr_formula[k] for k in range(1, 8)) and Sr[0] == 0,
    fibre_size_distribution_over_S=fdist, generating_function_fibres_coeffs_t0_to_t7=gf_fibre,
    generating_function_cells_coeffs_s0_to_s6=gf_cells, joint_counts_over_D_j_inner_f=joint,
    points_of_S_with_a_zero_coordinate=zeroS, pairs_of_D_whose_image_has_a_zero_coordinate=zeroD,
    double_counting=[dict(identity=a, lhs=int(b), rhs=int(c_), holds=int(b) == int(c_)) for a, b, c_ in dc],
)
json.dump(out, open("system_report/out/01_space.json", "w"), indent=1)
print("01 done", all(d["holds"] for d in out["double_counting"]), fib_formula, pattern_initial, pattern_dup, inner_eq_dup)
