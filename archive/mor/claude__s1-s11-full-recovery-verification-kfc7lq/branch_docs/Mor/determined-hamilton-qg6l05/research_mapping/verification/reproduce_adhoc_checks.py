#!/usr/bin/env python3
"""Reproduces three computations that are cited in the documents but were first run as one-off scripts:
 (1) torsion screen: Betti numbers of every record complex over F_p for ALL primes p < 200 and p = 46337
     (cited in topology/TOPOLOGY_REPORT.md, item 4 of every population)
 (2) composition of SYS (all QWERTY <= 37 and Abc <= 7) by segment
     (cited in s11_identity/IDENTITY_AND_CHARTS.md, recommendation 1)
 (3) exhaustive check that the strict 7-set chart (N-7)Delta_7 embeds in (N-1)Delta_7 as the translate
     (0,1,1,1,1,1,1,0) + (N-7)Delta_7 = {m in (N-1)Delta_7 : m_1..m_6 >= 1}, on N = 12
Output: verification/adhoc_checks.json
"""
import io, itertools, json, os, subprocess
import numpy as np, pandas as pd, gudhi, sympy
ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
d = pd.read_csv(io.BytesIO(subprocess.check_output(["git", "-C", ROOT, "show", "e1c38e0b6ec72900d491e107591d17620fdfe486:R1/data/stage2_colex_formal.csv"])))
X = np.sort(d[["Q", "W", "E", "R", "T", "y"]].values, 1)
out = {}
primes = list(sympy.primerange(2, 200)) + [46337]
tor = {}
for pop in ["S11"] + [f"S{i}" for i in range(1, 11)] + ["A_full_4558"]:
    mask = np.ones(len(d), bool) if pop.startswith("A") else (d.segment == pop).values
    st = gudhi.SimplexTree()
    for S in X[mask]:
        st.insert([int(v) for v in S], 0.0)
    bs = {}
    for p in primes:
        st.compute_persistence(homology_coeff_field=p, persistence_dim_max=True)
        bs[p] = (st.betti_numbers() + [0] * 6)[:6]
    tor[pop] = dict(betti=bs[2], identical_over_all_primes=len({tuple(b) for b in bs.values()}) == 1, n_primes=len(primes))
    print(pop, tor[pop])
out["torsion_screen_primes_lt_200_and_46337"] = tor
sysm = (X.max(1) <= 37) & (d.Abc.values <= 7)
comp = pd.DataFrame({"in_SYS": d[sysm].groupby("segment").size(), "rows": d.groupby("segment").size()}).fillna(0).astype(int)
comp = comp.loc[[f"S{i}" for i in range(1, 12)]]
out["SYS_composition"] = dict(total=int(sysm.sum()), from_S1_S10=int(comp.in_SYS.drop("S11").sum()), by_segment=comp.to_dict("index"))
print(comp.T.to_string(), "total", int(sysm.sum()))
N = 12; off = np.array([0, 1, 1, 1, 1, 1, 1, 0])
m_of = lambda y: [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [N - y[6]]
sets = sorted(tuple(m_of(y)) for y in itertools.combinations(range(1, N + 1), 7))
inner = sorted(tuple(m_of(y)) for y in itertools.combinations_with_replacement(range(1, N + 1), 7) if min(m_of(y)[1:7]) >= 1)
out["embedding_check_N12"] = dict(seven_sets=len(sets), inner_points=len(inner), equal=sets == inner,
                                  shifted_into_small_simplex=all(min(np.array(m) - off) >= 0 and sum(np.array(m) - off) == N - 7 for m in sets))
print(out["embedding_check_N12"])
json.dump(out, open(os.path.join(ROOT, "research_mapping", "verification", "adhoc_checks.json"), "w"), indent=1, default=str)
