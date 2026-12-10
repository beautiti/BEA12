# 05_findings.py - the point <-> finding correspondence on S11: a binary incidence matrix B (1,749 states x labelled features and
# finding-memberships), its weighted relation matrix G = B^T B (co-occurrence counts; diagonal = support sizes), the row and column
# sums with the double-counting identity sum(B) = trace-free check, and the registry of all findings of the three studies with
# their domain, kind and support size. Counting only. Inputs: investigation8_v4/out/{01_states.csv,05_state_geometry.json,
# 04_time_classes.json,16_decision.json}. Outputs: system_report/out/05_findings.json, 05_incidence_B.csv, 05_relation_G.csv
import csv, json, collections, numpy as np
R = list(csv.DictReader(open("investigation8_v4/out/01_states.csv"))); N = len(R)
G5 = json.load(open("investigation8_v4/out/05_state_geometry.json")); TC = json.load(open("investigation8_v4/out/04_time_classes.json"))
DE = json.load(open("investigation8_v4/out/16_decision.json"))
WD = ["Thu", "Fri", "Sat", "Sun", "Mon", "Tue", "Wed"]
J = np.array([int(r["j"]) for r in R]); Fs = np.array([int(r["f"]) for r in R]); INN = np.array([int(r["inner"]) for r in R])
phi = np.array([int(r["t"]) for r in R]) % 7; nT = np.array([len(g["T"]) for g in G5]); dim = np.array([g["d"] for g in G5])
blocks = [range(a, b + 1) for a, b, _ in TC["blocks"]]
cols = {}
cols["class=interior"] = nT == 0; cols["class=boundary(not inner)"] = (nT > 0) & (INN == 0); cols["class=inner(C in x)"] = INN == 1
for v in range(4): cols["j=%d" % v] = J == v
for v in range(1, 6): cols["f=%d" % v] = Fs == v
for v in range(7): cols["phi=%s" % WD[v]] = phi == v
for v in range(2, 8): cols["dim=%d" % v] = dim == v
for b_, rg in enumerate(blocks): cols["block=%d" % (b_ + 1)] = np.isin(np.arange(N), list(rg))
for c in DE["time_constraints"]:
    k = c["cls"]; cols["v4 cone arrival %s" % k] = np.isin(np.arange(N), TC["transition_classes"][k]["arrival_states"])
cols["v4 TRANS row (j=3)"] = J == 3
cols["v4 TRANS successor of j=3"] = np.r_[False, J[:-1] == 3]
names = list(cols); B = np.stack([cols[k] for k in names], axis=1).astype(np.int64)
Gm = B.T @ B
with open("system_report/out/05_incidence_B.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n", "date"] + names); [w.writerow([n, R[n]["date"]] + B[n].tolist()) for n in range(N)]
with open("system_report/out/05_relation_G.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow([""] + names); [w.writerow([names[i]] + Gm[i].tolist()) for i in range(len(names))]
# partitions among the features: each family of columns should partition the 1,749 states
fams = collections.defaultdict(list)
for i, k in enumerate(names): fams[k.split("=")[0] if "=" in k and not k.startswith("v4") else k].append(i)
partition_check = {fam: int(B[:, idx].sum()) for fam, idx in fams.items() if len(idx) > 1}
registry = [
    # (id, statement, domain, domain size, kind, support, source)
    ("T1", "Psi = (Phi, j) is injective on D", "D", 16273488, "theorem (exhaustive)", 16273488, "01_space.json; v4 02; geometric_study 3"),
    ("T2", "|S| = C(37,7) - C(30,7) + 7 C(36,5) = 10,898,616", "S", 10898616, "theorem (exhaustive + closed form)", 10898616, "01_space.json"),
    ("T3", "f(m) = 1 if m in S_dup, else r(m) = #{k : y_k <= 7}", "S", 10898616, "theorem (proof + exhaustive)", 10898616, "01_space.json"),
    ("T4", "fibre j-pattern = {0..r-1} on S_dist, a single j on S_dup", "S", 10898616, "theorem (proof + exhaustive)", 10898616, "01_space.json"),
    ("T5", "C in x <=> Phi(x,C) in S_dup ; then f = 1", "D", 16273488, "theorem", 2638944, "01_space.json"),
    ("T6", "|D_j| = sum_C C(C-1,j) C(38-C,6-j)", "D", 16273488, "theorem", 16273488, "01_space.json"),
    ("T7", "P_128 = {128 facet inequalities}, irredundant", "P_128", 79, "theorem (certificate, 3 engines)", 128, "geometric_study 1,2; simplex_identity_review"),
    ("T8", "exactly 79 vertices, all in S", "P_128", 79, "theorem (certificate)", 79, "geometric_study 2 (B1,B2,C5)"),
    ("T9", "conv(S) cap Z^8 = S", "Q cap Lambda", 32224114, "theorem (exhaustive)", 10898616, "geometric_study 2 L1"),
    ("T10", "f-vector (79,465,1224,1775,1476,665,128), chi = 2", "P_128", 5812, "theorem", 5812, "geometric_study 1 F1-F3"),
    ("T11", "7! Vol = 33,693,524,850 ; Ehrhart h*, 4,688,720 interior points", "P_128", 1, "theorem", 10898616, "geometric_study 2 T4,N1,N2"),
    ("T12", "954 faces carry S-points in their relative interior (79,218,285,223,110,32,6,1 by dim 0..7)", "S", 10898616, "theorem (exhaustive)", 10898616, "03_S_strata.json"),
    ("T13", "the vertex-facet incidence has a discrete stable colouring -> Aut = 1 -> the affine symmetry group of S is trivial", "P_128", 207, "theorem", 207, "02_polytope.json"),
    ("T14", "||y - y'||_1 <= ||x - u||_1 + |C - d| on D x D", "D x D", 16273488 ** 2, "theorem (proof)", 16273488 ** 2, "simplex_identity_review SUMMARY proof 2"),
    ("T15", "same cell j => ||y - y'||_1 = ||x - u||_1 + |C - d|", "D x D", 16273488 ** 2, "theorem (proof)", None, "this report section 5"),
    ("T16", "non-inner (x,C) => f(Phi(x,C)) >= j + 1", "D", 16273488, "theorem", 13634544, "01_space.json joint counts"),
    ("T17", "Phi is affine on each cell, m = A_j u + b_j, singular values of A_j = 2 sin(k pi/16), k = 1..7", "D_j", 16273488, "theorem", 16273488, "v4 13"),
    ("R1", "P (Theorem 4 system) != conv(S): 199 non-integral vertices", "P", 276, "refutation", 199, "geometric_study 1 P2"),
    ("R2", "Phi is not affine on D", "D", 16273488, "refutation (witness)", 3, "geometric_study 3 E8"),
    ("E1", "every S11 record lies in S and in P_128", "S11 states", N, "fact (+ theorem)", N, "04_data.json"),
    ("E2", "all 1,749 S11 states distinct ; all 1,749 x-sets distinct", "S11 states", N, "fact", N, "04_data.json"),
    ("E3", "S11 state counts: 820 interior, 294 inner, 133 minimal faces, 77 facets hit", "S11 states", N, "count", N, "04_data.json"),
    ("E4", "no integer hyperplane separates two weekday classes of states (0/15)", "S11 states", N, "refutation of separation", N, "v4 09; geometric_study 4 (exact)"),
    ("E5", "all weekday hulls intersect, none contains another", "S11 states", N, "refutation of inclusion", N, "v4 08; geometric_study 4"),
    ("E6", "no facet contains a whole weekday class (n >= k+2)", "S11 states", N, "refutation", N, "v4 07"),
    ("E7", "proper step cones in 4 classes with n = 9, 12, 9, 9", "S11 steps", N - 1, "count (decision input)", 39, "v4 10, 16"),
    ("E8", "j-transition 3 -> 3 absent (24 x 24)", "S11 steps", N - 1, "count (decision input)", 24, "v4 13, 16"),
    ("E9", "mean cos(v_n, v_n+1) = -0.459 ; |cos| < 0.02 for lags 2..30 ; D_1 constant ~32", "S11 steps", N - 1, "count", N - 1, "v4 11"),
    ("E10", "Sigma_N (999 permutations): every observed support count inside [min, max]", "S11 states", N, "count (descriptive)", N, "v4 15"),
    ("D1", "v4 verdict 'not A' (Radon-size rule, Sigma_N excluded)", "decision", 1, "decision - not the specified criterion", 1, "v4 16; investigation8_v4/SUMMARY"),
]
reg = [dict(id=a, statement=b, domain=c, domain_size=d, kind=e, support=f_, source=g) for a, b, c, d, e, f_, g in registry]
inverse = collections.defaultdict(list)
for r_ in reg: inverse[r_["domain"]].append(r_["id"])
out = dict(features=names, column_sums=dict(zip(names, B.sum(0).tolist())), row_sum_distribution=dict(sorted(collections.Counter(B.sum(1).tolist()).items())),
           total_incidences=int(B.sum()), total_by_rows=int(B.sum(1).sum()), double_counting=int(B.sum()) == int(np.trace(Gm)),
           partition_check_each_family_sums_to_N=partition_check, registry=reg, inverse_map_domain_to_findings=dict(inverse))
json.dump(out, open("system_report/out/05_findings.json", "w"), indent=1)
print("05 done", len(names), out["double_counting"], partition_check)
