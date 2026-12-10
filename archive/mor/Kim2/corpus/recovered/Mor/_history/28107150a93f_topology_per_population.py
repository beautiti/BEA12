#!/usr/bin/env python3
"""Combinatorial-topological description of the observed system, computed SEPARATELY for
each population (never pooled across populations except population A, which IS the pooled file):

  A    : the full record file, 4,558 rows, segments S1-S11 (disjoint union of fibres)
  S1..S10 : each segment on its own
  S11  : the last segment

Deterministic only: exact enumeration, exact homology over finite fields, exact persistence.
No probability model, no sampling, no shuffling.

For each population P:
  (1) system      : rows, distinct states, fibre parameters (N, K), |D_P|, coverage
  (2) simplex     : every state s = (Q-1, W-Q-1, ..., N-y) lies in (N-6)Delta_6 cap Z^7 ;
                    for K = N segments also the merged identity (A,c), c not in A  <->  marked 7-subset
  (3) completeness: record complex K_P = downward closure of the 6-sets {Q..y} (abstract 5-simplices)
                    f-vector, full-skeleton index, purity, strong connectivity, pseudomanifold test,
                    coverage of the state space
  (4) equivalence : Betti numbers of K_P over F_2, F_3, F_5, F_7, F_46337 (torsion screen),
                    Euler characteristic, simple connectivity (full 2-skeleton => pi_1 = 1),
                    homotopy type when the conditions of the Hurewicz-Whitehead argument hold
  (5) persistence : (F1) Vietoris-Rips filtration of the observed point cloud (all scales <= cap), metric
                    d(x,x') = ||x - x'||_1 on the sorted 6-vectors = graph distance in the box
                    lattice L(6, N-6) (Young's lattice / Gale order Hasse graph); H0, H1 (ripser) and
                    H2 (gudhi + edge collapse) up to cap = (max finite H0 death) + 6
                    (F2) record-time filtration of K_P: a simplex enters at the index of the first
                    record that contains it (the process / growth model); H0..H4 over F_2
  (6) higher order: 6-uniform hypergraph of records; 2-section; k-subset coverage and multiplicity;
                    simplicial closure of triangles; C-augmented incidences (number, Abc)

Output: research_mapping/topology/results.json, diagrams/*.png
"""
import io, json, os, subprocess, sys, time
from collections import Counter
from itertools import combinations
from math import comb

import numpy as np
import pandas as pd
import gudhi
from ripser import ripser
from scipy.spatial.distance import pdist, squareform
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
OUT = os.path.join(ROOT, "research_mapping", "topology")
os.makedirs(os.path.join(OUT, "diagrams"), exist_ok=True)
SRC = "origin/claude/fervent-knuth-gd0wpk:R1/data/stage2_colex_formal.csv"
raw = subprocess.check_output(["git", "-C", ROOT, "show", SRC])
import hashlib
SHA = hashlib.sha256(raw).hexdigest()
df = pd.read_csv(io.BytesIO(raw))
X6 = np.sort(df[["Q", "W", "E", "R", "T", "y"]].values, axis=1)   # sorting fixes row 1983-04-19 (as the file does)
df[["x1", "x2", "x3", "x4", "x5", "x6"]] = X6
df["c"] = df["Abc"]
PRIMES = [2, 3, 5, 7, 46337]


def fvector_and_faces(sets):
    faces = [Counter() for _ in range(6)]          # faces[k] : k-faces (k+1 vertices) with multiplicity
    for S in sets:
        for k in range(6):
            faces[k].update(combinations(S, k + 1))
    return faces


def record_complex(sets, filt=None):
    st = gudhi.SimplexTree()
    for i, S in enumerate(sets):
        st.insert(list(S), filtration=float(i if filt is None else filt[i]))
    st.make_filtration_non_decreasing()
    return st


def betti(sets):
    st = record_complex(sets, filt=[0.0] * len(sets))
    out = {}
    for p in PRIMES:
        st.compute_persistence(homology_coeff_field=p, persistence_dim_max=True)
        b = st.betti_numbers()
        out[p] = (b + [0] * 6)[:6]
    return out


def strong_components(distinct_sets):
    """facets adjacent iff they share a 4-face (5 common vertices)."""
    idx = {S: i for i, S in enumerate(distinct_sets)}
    parent = list(range(len(distinct_sets)))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    ridge = {}
    for S in distinct_sets:
        for r in combinations(S, 5):
            if r in ridge:
                a, b = find(idx[S]), find(ridge[r])
                if a != b: parent[a] = b
            else:
                ridge[r] = idx[S]
    return len({find(i) for i in range(len(distinct_sets))})


def plot_dgm(dgms, title, fn, cap=None):
    fig, ax = plt.subplots(figsize=(5.2, 5.2), dpi=110)
    cols = ["#1b6ca8", "#d1495b", "#2a9d8f"]
    allf = np.concatenate([d[np.isfinite(d[:, 1])] for d in dgms if len(d)] or [np.zeros((1, 2))])
    hi = (cap if cap else allf.max()) + 2
    for k, D in enumerate(dgms):
        if not len(D): continue
        fin = D[np.isfinite(D[:, 1])]; inf = D[~np.isfinite(D[:, 1])]
        # multiplicity as marker size (many points coincide on the integer grid)
        pts = Counter(map(tuple, fin))
        if pts:
            P = np.array(list(pts)); m = np.array(list(pts.values()))
            ax.scatter(P[:, 0], P[:, 1], s=8 + 6 * np.sqrt(m), c=cols[k], alpha=.75, label=f"H{k} ({len(fin)})", edgecolors="none")
        if len(inf):
            ax.scatter(inf[:, 0], np.full(len(inf), hi - 0.5), marker="^", c=cols[k], s=40, label=f"H{k} ∞ ({len(inf)})")
    ax.plot([0, hi], [0, hi], c="#888", lw=.8)
    if cap: ax.axhline(cap, ls=":", c="#888", lw=.8)
    ax.set_xlim(-0.5, hi); ax.set_ylim(-0.5, hi + .5)
    ax.set_xlabel("birth (scale r)"); ax.set_ylabel("death (scale r)"); ax.set_title(title, fontsize=9)
    ax.legend(fontsize=7, loc="lower right"); fig.tight_layout(); fig.savefig(fn); plt.close(fig)


def summarize_intervals(D):
    fin = D[np.isfinite(D[:, 1])]
    pers = fin[:, 1] - fin[:, 0] if len(fin) else np.array([])
    return dict(n=int(len(D)), n_infinite=int((~np.isfinite(D[:, 1])).sum()),
                max_persistence=float(pers.max()) if len(pers) else 0.0,
                birth_range=[float(fin[:, 0].min()), float(fin[:, 0].max())] if len(fin) else None,
                death_range=[float(fin[:, 1].min()), float(fin[:, 1].max())] if len(fin) else None,
                persistence_hist={int(k): int(v) for k, v in zip(*np.unique(pers, return_counts=True))} if len(pers) else {},
                top5=[[float(a), float(b)] for a, b in sorted(fin.tolist(), key=lambda t: t[0] - t[1])[:5]])


def analyse(name, g):
    t0 = time.time()
    R = {"population": name, "rows": int(len(g))}
    segs = sorted(g.segment.unique(), key=lambda s: int(s[1:]))
    params = g.groupby("segment")[["N_A", "K"]].first().loc[segs]
    R["segments"] = segs
    R["fibres"] = {s: dict(N=int(params.loc[s, "N_A"]), K=int(params.loc[s, "K"])) for s in segs}
    sets = [tuple(int(v) for v in r) for r in g[["x1", "x2", "x3", "x4", "x5", "x6"]].values]
    states = list(zip(sets, g.c.astype(int)))
    R["distinct_6sets"] = len(set(sets))
    R["distinct_states"] = len(set(zip(states, zip(g.N_A, g.K))))
    R["date_range"] = [g.date.min(), g.date.max()]
    # ---------- (1) system
    # fibres with identical (N, K) are the SAME space (S1 = S3 = 39/39, S6 = S8 = 45/45): count each once
    sizeD = sum(comb(N, 6) * K for N, K in {(f["N"], f["K"]) for f in R["fibres"].values()})
    R["distinct_fibres"] = sorted({(f["N"], f["K"]) for f in R["fibres"].values()})
    R["state_space_size"] = int(sizeD)
    R["coverage_states"] = R["distinct_states"] / sizeD
    # ---------- (2) single simplex identity
    ok = 0
    for (S, c), N in zip(states, g.N_A.astype(int)):
        s = [S[0] - 1] + [S[i] - S[i - 1] - 1 for i in range(1, 6)] + [N - S[5]]
        ok += (min(s) >= 0 and sum(s) == N - 6 and 1 <= c)
    R["states_in_simplex_fibre"] = int(ok)
    R["lattice_points_per_fibre"] = {s: comb(f["N"] - 6 + 6, 6) for s, f in R["fibres"].items()}
    knn = [s for s, f in R["fibres"].items() if f["N"] == f["K"]]
    if knn:
        gk = g[g.segment.isin(knn)]
        cin = sum(int(c) in S for S, c in zip(map(tuple, gk[["x1", "x2", "x3", "x4", "x5", "x6"]].values), gk.c))
        R["merged_identity_K_eq_N"] = dict(segments=knn, rows=int(len(gk)), rows_with_c_in_A=int(cin),
                                           marked_7subsets_space={s: 7 * comb(R["fibres"][s]["N"], 7) for s in knn})
    # ---------- (3) combinatorial completeness of the record complex
    V = sorted({v for S in sets for v in S}); nV = len(V)
    faces = fvector_and_faces(sets)
    f = [len(faces[k]) for k in range(6)]
    full = [comb(nV, k + 1) for k in range(6)]
    kstar = max([k for k in range(6) if f[k] == full[k]], default=-1)
    dist = sorted(set(sets))
    R["record_complex"] = dict(
        vertices=nV, vertex_range=[V[0], V[-1]], f_vector=f, full_simplex_f=full,
        skeleton_complete_up_to_dim=kstar, pure=True, dimension=5, facets=len(dist),
        strongly_connected_components=strong_components(dist),
        ridges_in_1_facet=int(sum(1 for r, m in Counter(r for S in dist for r in combinations(S, 5)).items() if m == 1)),
        ridges_in_ge3_facets=int(sum(1 for r, m in Counter(r for S in dist for r in combinations(S, 5)).items() if m >= 3)),
        coverage_k_faces=[f[k] / full[k] for k in range(6)],
        max_multiplicity_k_faces=[max(faces[k].values()) for k in range(6)])
    # ---------- (4) topological invariants
    B = betti(sets)
    chi = sum((-1) ** k * f[k] for k in range(6))
    R["homology"] = dict(betti_by_prime={str(p): b for p, b in B.items()}, euler_characteristic=chi,
                         euler_from_betti=sum((-1) ** k * b for k, b in enumerate(B[46337])),
                         same_betti_all_primes=all(B[p] == B[2] for p in PRIMES),
                         simply_connected_by_full_2_skeleton=kstar >= 2)
    b = B[46337]
    nz = [k for k in range(1, 6) if b[k] > 0]
    R["homology"]["homotopy_type"] = (
        f"wedge of {b[nz[0]]} spheres S^{nz[0]}" if (kstar >= 2 and len(nz) == 1 and nz[0] >= 2 and b[0] == 1 and R["homology"]["same_betti_all_primes"])
        else "not determined by these invariants")
    # ---------- (5) persistence
    Xu = np.unique(np.array(sets, float), axis=0)
    pers = {"metric": "||x-x'||_1 on sorted 6-vectors (graph metric of the box lattice L(6,N-6))", "points": int(len(Xu))}
    if len(Xu) >= 4:
        M = squareform(pdist(Xu, "cityblock"))
        from scipy.sparse.csgraph import minimum_spanning_tree
        h0max = float(minimum_spanning_tree(M).max())       # = largest finite H0 death (single linkage)
        cap = h0max + 6                                       # uniform rule for every population
        dv = M[np.triu_indices(len(Xu), 1)]
        EDGE_BUDGET = 1_500_000                               # compute budget (memory) for the H2 expansion
        cap_rule_applied = "max H0 death + 6"
        while (dv <= cap).sum() > EDGE_BUDGET:
            cap -= 1; cap_rule_applied = f"lowered to the largest integer scale with <= {EDGE_BUDGET:,} edges"
        r = ripser(M, maxdim=1, distance_matrix=True, thresh=cap)
        H0, H1 = r["dgms"]
        st = gudhi.RipsComplex(distance_matrix=M, max_edge_length=cap).create_simplex_tree(max_dimension=1)
        st.collapse_edges(nb_iterations=10); st.expansion(3)
        st.compute_persistence(homology_coeff_field=2, persistence_dim_max=False)
        H2 = st.persistence_intervals_in_dimension(2)
        H1g = st.persistence_intervals_in_dimension(1)
        pers.update(cap_for_H2=cap, H0=summarize_intervals(H0), H1=summarize_intervals(H1), H2=summarize_intervals(H2) if len(H2) else dict(n=0),
                    H1_cross_check_ripser_vs_gudhi=[int(len(H1)), int(len(H1g))], H0_max_death_mst=h0max, cap_applied=cap_rule_applied, edges_at_cap=int((dv <= cap).sum()),
                    cap_rule="cap = max finite H0 death (MST) + 6; intervals alive at the cap are reported as infinite (truncated)")
        plot_dgm([H0, H1, H2 if len(H2) else np.zeros((0, 2))], f"{name}: Vietoris-Rips, ||·||_1 (H2 capped at r={cap:g})",
                 os.path.join(OUT, "diagrams", f"{name}_rips.png"), cap=cap)
    else:
        pers["note"] = "fewer than 4 distinct points: Rips persistence is trivial"
    # (F2) record-time filtration
    stt = record_complex(sets)
    stt.compute_persistence(homology_coeff_field=2, persistence_dim_max=True)
    tdg = {}
    for k in range(5):
        I = stt.persistence_intervals_in_dimension(k)
        tdg[f"H{k}"] = summarize_intervals(I) if len(I) else dict(n=0)
    pers["time_filtration"] = tdg
    R["persistence"] = pers
    # ---------- (6) higher-order relations
    two_section_edges = f[1]
    tri_cliques = full[2] if f[1] == full[1] else None
    if tri_cliques is None:   # count triangles of the 2-section explicitly
        E = set(faces[1]); tri_cliques = sum(1 for a, b2, c in combinations(V, 3) if (a, b2) in E and (a, c) in E and (b2, c) in E)
    Kmax = max(fv["K"] for fv in R["fibres"].values())
    inc = Counter((v, int(c)) for S, c in states for v in S)
    R["higher_order"] = dict(
        hyperedges=len(sets), distinct_hyperedges=len(dist), uniformity=6,
        two_section_edges=two_section_edges, two_section_complete=f[1] == full[1],
        triangles_in_2_section=tri_cliques, triangles_inside_a_record=f[2],
        simplicial_closure_ratio=f[2] / tri_cliques if tri_cliques else None,
        k_subset_coverage={k + 1: round(f[k] / full[k], 6) for k in range(6)},
        k_subset_max_records={k + 1: max(faces[k].values()) for k in range(6)},
        number_Abc_incidences_observed=len(inc), number_Abc_incidences_possible=int(nV * Kmax),
        c_in_A_rows=int(sum(int(c) in S for S, c in states)))
    R["seconds"] = round(time.time() - t0, 1)
    print(f"{name}: {R['seconds']}s  betti={B[46337]} kstar={kstar} rips_pts={pers['points']}", file=sys.stderr)
    return R


results = {"source": SRC, "sha256": SHA, "populations": {}}
results["populations"]["A_full_4558"] = analyse("A_full_4558", df)
for s in [f"S{i}" for i in range(1, 11)]:
    results["populations"][s] = analyse(s, df[df.segment == s])
results["populations"]["S11"] = analyse("S11", df[df.segment == "S11"])
json.dump(results, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=str)
