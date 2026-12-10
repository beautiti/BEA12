# 04_data.py - the S11 layer (N = 1,749) as a sub-structure of the space: coverage chain record -> (x,C) -> m -> (m,j) -> face,
# fibres of every record, state-facet incidence, counts beside the space references (S and D), shared x, lattice-move distances and
# threshold-graph components, time-axis decomposition into regular runs, transition graphs (components, strongly connected
# components, cycle rank), and the deterministic step lemmas. Integer arithmetic for every decision.
# Inputs: investigation8_v4/out/{01_states.csv,03_P128.json,05_state_geometry.json}, system_report/out/{01_space.json,03_S_strata.json}
# Outputs: system_report/out/04_data.json, 04_fibres.csv, 04_state_facet_incidence.csv
import csv, json, collections, itertools, datetime, numpy as np
R = list(csv.DictReader(open("investigation8_v4/out/01_states.csv"))); N = len(R)
G = json.load(open("investigation8_v4/out/05_state_geometry.json")); P = json.load(open("investigation8_v4/out/03_P128.json"))
SP = json.load(open("system_report/out/01_space.json")); ST = json.load(open("system_report/out/03_S_strata.json"))
X = np.array([[int(r[c]) for c in ("x1", "x2", "x3", "x4", "x5", "x6")] for r in R]); Cc = np.array([int(r["C"]) for r in R])
M = np.array([[int(r["m%d" % i]) for i in range(8)] for r in R]); J = np.array([int(r["j"]) for r in R]); Fs = np.array([int(r["f"]) for r in R])
INN = np.array([int(r["inner"]) for r in R]); t = np.array([int(r["t"]) for r in R]); phi = t % 7; h = np.diff(t)
Y = np.sort(np.c_[X, Cc], axis=1); dup = (M[:, 1:7] == 0).any(1); rr = (Y <= 7).sum(1)
WD = {p: (datetime.date(1970, 1, 1) + datetime.timedelta(int(p))).strftime("%a") for p in range(7)}
out = {"N": N, "first_date": R[0]["date"], "last_date": R[-1]["date"], "phi_weekday": WD}
# ---- coverage chain and bijectivity ----
xc = {(tuple(X[n]), int(Cc[n])) for n in range(N)}; ms = {tuple(M[n]) for n in range(N)}; mj = {(tuple(M[n]), int(J[n])) for n in range(N)}
faces = [tuple(g["face"]) for g in G]; car = [tuple(g["carrier_face"]) for g in G]
face_fibre = collections.Counter(faces)
out["coverage_chain"] = dict(records=N, distinct_xC=len(xc), distinct_m=len(ms), distinct_m_j=len(mj), distinct_minimal_faces=len(face_fibre),
                             distinct_carrier_faces=len(set(car)), states_per_minimal_face_distribution=dict(sorted(collections.Counter(face_fibre.values()).items())),
                             record_to_m_injective=len(ms) == N, Psi_inverse_ok=all(Y[n, J[n]] == Cc[n] and (J[n] == 0 or Y[n, J[n] - 1] < Cc[n]) for n in range(N)))
# ---- fibres of every record ----
fib_rows = []; formula_ok = True
for n in range(N):
    y = list(Y[n]); alts = []
    if dup[n]: alts = [(tuple(X[n]), int(Cc[n]), int(J[n]))]
    else:
        for k in range(7):
            if y[k] <= 7: alts.append((tuple(y[:k] + y[k + 1:]), int(y[k]), k))
    formula_ok &= len(alts) == Fs[n] and (tuple(X[n]), int(Cc[n]), int(J[n])) in alts
    for a in alts: fib_rows.append([n, R[n]["date"], " ".join(map(str, a[0])), a[1], a[2], int(a[:2] == (tuple(X[n]), int(Cc[n])))])
with open("system_report/out/04_fibres.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n", "date", "x_alt", "C_alt", "j_alt", "is_record"]); w.writerows(fib_rows)
alt_x = collections.Counter(r_[2] for r_ in fib_rows); rec_x = collections.Counter(" ".join(map(str, X[n])) for n in range(N))
out["fibres"] = dict(total_fibre_elements=len(fib_rows), sum_f=int(Fs.sum()), double_counting=len(fib_rows) == int(Fs.sum()),
                     f_formula_1_if_dup_else_r_on_records=bool(formula_ok), f_distribution=dict(sorted(collections.Counter(Fs.tolist()).items())),
                     stratum_counts={("dup" if k == 0 else "r=%d" % k): int(v) for k, v in sorted(collections.Counter(np.where(dup, 0, rr).tolist()).items())},
                     records_sharing_x_with_another_record=sum(c for c in rec_x.values() if c > 1), distinct_x_among_records=len(rec_x),
                     x_sets_occurring_in_two_or_more_records=sum(1 for c in rec_x.values() if c > 1),
                     fibre_alternatives_whose_x_is_some_record_x=sum(1 for r_ in fib_rows if not r_[5] and r_[2] in rec_x))
# ---- state-facet incidence ----
with open("system_report/out/04_state_facet_incidence.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n", "facet"]); [w.writerow([n, k]) for n in range(N) for k in G[n]["T"]]
fac_freq = collections.Counter(k for g in G for k in g["T"]); sumT = sum(len(g["T"]) for g in G)
out["state_facet_incidence"] = dict(total=sumT, sum_by_facets=sum(fac_freq.values()), double_counting=sumT == sum(fac_freq.values()),
                                    facets_hit=len(fac_freq), per_facet_S11_vs_S={k: [fac_freq.get(k, 0), ST["S_points_per_facet"][k]] for k in range(128)},
                                    nT_distribution=dict(sorted(collections.Counter(len(g["T"]) for g in G).items())),
                                    dim_distribution_S11=dict(sorted(collections.Counter(g["d"] for g in G).items())),
                                    dim_distribution_S=ST["min_face_dim_distribution_over_S"])
# ---- distances, nearest neighbours, threshold components ----
D = np.zeros((N, N), np.int32)
for s in range(0, N, 200): D[s:s + 200] = np.abs(M[s:s + 200, None, :] - M[None, :, :]).sum(2) // 2
np.fill_diagonal(D, 10 ** 6); nn = D.min(1); np.fill_diagonal(D, 0)
cons = np.array([D[n, n + 1] for n in range(N - 1)])
def components(th):
    par = list(range(N))
    def fd(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    iu = np.argwhere(np.triu(D <= th, 1)); E = len(iu)
    for a, b in iu: ra, rb = fd(a), fd(b); par[ra] = rb if ra != rb else rb
    C_ = len({fd(a) for a in range(N)}); return C_, E
thr = {}; th = 0
while True:
    th += 1; C_, E = components(th); thr[th] = dict(components=C_, edges=E, cycle_rank=E - N + C_)
    if C_ == 1: break
out["lattice_move_distances"] = dict(metric="d(m,m') = (1/2)||m-m'||_1", min_pairwise=int(nn.min()), nearest_neighbour_distribution=dict(sorted(collections.Counter(nn.tolist()).items())),
                                     consecutive_distance_distribution=dict(sorted(collections.Counter(cons.tolist()).items())),
                                     diameter=int(D.max()), threshold_graphs=thr, connected_at=th)
# ---- time axis: regular runs and weekday x year table ----
cls = ["%d->%d|%d" % (phi[n], phi[n + 1], h[n] // 7) for n in range(N - 1)]
regular = {"2->5|0", "5->2|0"}
runs, cur = [], 0
for c in cls:
    if c in regular: cur += 1
    else: runs.append(cur); cur = 0
runs.append(cur)
breaks = [dict(n=n, date=R[n]["date"], cls=cls[n], h=int(h[n])) for n in range(N - 1) if cls[n] not in regular]
yt = collections.defaultdict(collections.Counter)
for n in range(N): yt[R[n]["date"][:4]][WD[phi[n]]] += 1
out["time_axis"] = dict(regular_step_classes=sorted(regular), regular_steps=sum(c in regular for c in cls), irregular_steps=len(breaks),
                        maximal_regular_runs=len(runs), run_length_distribution=dict(sorted(collections.Counter(runs).items())),
                        irregular_step_classes=dict(sorted(collections.Counter(b_["cls"] for b_ in breaks).items())),
                        weekday_by_year={y_: dict(c) for y_, c in sorted(yt.items())})
# ---- transition graphs ----
def scc(nodes, edges):
    idx, low, st, on, out_, cnt = {}, {}, [], set(), [], [0]
    adj = collections.defaultdict(list)
    for a, b in edges: adj[a].append(b)
    import sys; sys.setrecursionlimit(10000)
    def sc(v):
        idx[v] = low[v] = cnt[0]; cnt[0] += 1; st.append(v); on.add(v)
        for w_ in adj[v]:
            if w_ not in idx: sc(w_); low[v] = min(low[v], low[w_])
            elif w_ in on: low[v] = min(low[v], idx[w_])
        if low[v] == idx[v]:
            comp = []
            while True:
                w_ = st.pop(); on.discard(w_); comp.append(w_)
                if w_ == v: break
            out_.append(comp)
    for v in nodes:
        if v not in idx: sc(v)
    return out_
def graph_stats(seq):
    nodes = list(dict.fromkeys(seq)); edges = set(zip(seq[:-1], seq[1:]))
    und = {frozenset(e) for e in edges if e[0] != e[1]}
    par = {v: v for v in nodes}
    def fd(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for e in und:
        a, b = tuple(e); par[fd(a)] = fd(b)
    wc = len({fd(v) for v in nodes}); S_ = scc(nodes, edges)
    return dict(nodes=len(nodes), distinct_directed_edges=len(edges), self_loops=sum(1 for a, b in edges if a == b),
                weak_components=wc, strongly_connected_components=len(S_), largest_scc=max(len(c) for c in S_),
                undirected_cycle_rank=len(und) - len(nodes) + wc)
out["transition_graphs"] = dict(j=graph_stats(J.tolist()), class_interior_boundary_inner=graph_stats(np.where(INN == 1, 2, np.where(np.array([len(g["T"]) for g in G]) > 0, 1, 0)).tolist()),
                                f=graph_stats(Fs.tolist()), minimal_face=graph_stats([str(fc) for fc in faces]))
# ---- deterministic step lemmas ----
dinL1 = np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(Cc)); doutL1 = np.abs(np.diff(Y, axis=0)).sum(1)
same = J[:-1] == J[1:]
allpairs_viol = 0
for s in range(0, N, 200):
    din = np.abs(X[s:s + 200, None, :] - X[None, :, :]).sum(2) + np.abs(Cc[s:s + 200, None] - Cc[None, :])
    dou = np.abs(Y[s:s + 200, None, :] - Y[None, :, :]).sum(2); allpairs_viol += int((dou > din).sum())
out["step_lemmas"] = dict(L1_nonexpansion_consecutive_violations=int((doutL1 > dinL1).sum()), L1_nonexpansion_all_ordered_pairs_violations=allpairs_viol,
                          same_cell_steps=int(same.sum()), same_cell_implies_isometry_violations=int((doutL1[same] != dinL1[same]).sum()),
                          inner_implies_f1_violations=int(((INN == 1) & (Fs != 1)).sum()), inner_iff_dup=bool(np.array_equal(INN == 1, dup)),
                          noninner_f_ge_j_plus_1_violations=int(((INN == 0) & (Fs < J + 1)).sum()), step_sum_zero=bool((np.diff(M, axis=0).sum(1) == 0).all()))
# ---- counts beside space references (counting on S and on D; no inference) ----
out["counts_vs_space"] = dict(
    C_in_x=[int(INN.sum()), N, SP["strata_S_dup"], SP["N_S"], 2638944, SP["N_D"]],
    zero_coordinate=[int((M == 0).any(1).sum()), N, SP["points_of_S_with_a_zero_coordinate"], SP["N_S"], SP["pairs_of_D_whose_image_has_a_zero_coordinate"], SP["N_D"]],
    interior_of_P128=[int(sum(len(g["T"]) == 0 for g in G)), N, ST["interior_points"], SP["N_S"]],
    legend="[count in S11, N, count in S, |S|, count in D, |D|]")
json.dump(out, open("system_report/out/04_data.json", "w"), indent=1)
print("04 done", out["coverage_chain"], out["fibres"]["double_counting"], out["step_lemmas"], out["lattice_move_distances"]["connected_at"])
