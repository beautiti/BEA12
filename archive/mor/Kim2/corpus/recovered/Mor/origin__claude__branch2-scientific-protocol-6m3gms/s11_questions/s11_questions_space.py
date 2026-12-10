"""S11 only. Everything is computed in the space D = {s in Z>=0^7 : sum s = 31} x {1..7} and on dates (Rata Die).
No enumeration index (no z, no colex/lex rank) is used anywhere.
Usage: python3 -I s11_questions_space.py <raw.xlsx>"""
import sys, hashlib, itertools, math, json, warnings, collections
from math import comb, log2
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
O = {}
raw = sys.argv[1]; O["raw_sha256"] = hashlib.sha256(open(raw, "rb").read()).hexdigest()
df = pd.read_excel(raw); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
ok = (d.Abc <= 7).to_numpy(); i = len(d) - 1
while i >= 0 and ok[i]: i -= 1
s11 = d.iloc[i + 1:].reset_index(drop=True)
X = s11[list("QWERTy")].to_numpy(np.int64); C = s11.Abc.to_numpy(np.int64); n = len(s11)
DAY = np.array([t.toordinal() for t in s11.date.dt.date]); assert (np.diff(DAY) > 0).all()
def slack(A): return np.column_stack([A[:, 0] - 1] + [A[:, k+1] - A[:, k] - 1 for k in range(5)] + [37 - A[:, 5]])
def gaps(A):  return np.column_stack([A[:, 0] - 1] + [A[:, k+1] - A[:, k] for k in range(5)] + [37 - A[:, 5]])
S = slack(X)
O["S11"] = dict(n=n, first=str(s11.date.min().date()), last=str(s11.date.max().date()),
                every_state_in_D=bool((S >= 0).all() and (S.sum(1) == 31).all() and ((C >= 1) & (C <= 7)).all()))
DL = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64); SD = slack(DL)
O["D"] = dict(simplex_lattice_points=len(SD), equals_C37_6=len(SD) == comb(37, 6), D_size=7 * len(SD))
# ---------- (1) closure, in the space ----------
# projection pi: D -> simplex, (s,c) -> s. Each fiber pi^{-1}(s) = {s} x {1..7} has exactly 7 points.
states = list(zip(map(tuple, S), C)); dist_s = len(set(map(tuple, S)))
DAYS = {dd: j for j, dd in enumerate(DAY)}
pairs = sum(1 for a in range(n) for b in range(a + 1, n))          # date pairs (d, d') with d < d'
O["Q1_closure"] = dict(
    coordinate_closure=dict(fiber_size_over_each_simplex_point=7,
        H_state_given_s_bits=round(log2(7), 6), H_state_given_s_and_c_bits=0.0,
        statement="D = simplex x {1..7} is a product; s alone leaves a fiber of 7 states (log2 7 bits); (s,c) fixes the state: H = 0"),
    dynamical_closure=dict(distinct_s_in_S11=dist_s, distinct_states_in_S11=len(set(states)), date_pairs=pairs,
        date_pairs_whose_source_state_repeats=0 if len(set(states)) == n else None,
        statement="the claim s(d+h) = F_h(s(d)) needs two dates with the same state to be contradicted; S11 has none, on s alone or on (s,c)"))
# ---------- (2) symmetry group ----------
setS = set(map(tuple, S)); best = (0, None)
for p in itertools.permutations(range(7)):
    if p == tuple(range(7)): continue
    k = sum(1 for r in S[:, list(p)] if tuple(r) in setS)
    if k > best[0]: best = (k, p)
O["Q2_symmetry"] = dict(
    simplex_point_set=dict(group="S7 acting by permuting the 7 coordinates of s", order=5040),
    simplex_lattice_order=dict(automorphisms="{id}", anti_automorphism="mu: s -> (s6,...,s0)",
        mu_on_all_simplex_points_is_reversal=bool((slack(38 - DL[:, ::-1]) == SD[:, ::-1]).all())),
    D_product_order="Z2 = {id, (mu, c -> 8-c)}",
    S11_set=dict(max_states_kept_by_a_nonidentity_S7_permutation=best[0], that_permutation=list(best[1]),
                 kept_by_mu=sum(1 for r in S[:, ::-1] if tuple(r) in setS)))
# ---------- (3) coding invariance: conventions = choice of coordinates and orientation ----------
Xm = 38 - X[:, ::-1]; Sm = slack(Xm); Cm = 8 - C                      # orientation convention mu
h = 7; P = np.array([(DAYS[dd], DAYS[dd + h]) for dd in DAY if dd + h in DAYS]); a, b = P[:, 0], P[:, 1]
rank = lambda A: (A - np.arange(1, 7)).sum(1)                         # lattice rank (height in the lattice), 0..186
ov = lambda A: np.array([len(set(A[i]) & set(A[j])) for i, j in P])
q = {}
q["|x(d) cap x(d+7)| (mean)"] = (float(ov(X).mean()), float(ov(Xm).mean()))
q["|lattice rank(d+7) - rank(d)| (mean)"] = (float(np.abs(rank(X)[b] - rank(X)[a]).mean()), float(np.abs(rank(Xm)[b] - rank(Xm)[a]).mean()))
q["multiset of slack values {s_i} equal at d and d+7 (count)"] = (int(sum(sorted(S[i]) == sorted(S[j]) for i, j in P)), int(sum(sorted(Sm[i]) == sorted(Sm[j]) for i, j in P)))
q["c(d) = c(d+7) (count)"] = (int((C[a] == C[b]).sum()), int((Cm[a] == Cm[b]).sum()))
q["distinct states"] = (len(set(states)), len(set(zip(map(tuple, Sm), Cm))))
q["mean first coordinate Q"] = (float(X[:, 0].mean()), float(Xm[:, 0].mean()))
q["mean lattice rank"] = (float(rank(X).mean()), float(rank(Xm).mean()))
q["mean c"] = (float(C.mean()), float(Cm.mean()))
q["mean s0 (first slack coordinate)"] = (float(S[:, 0].mean()), float(Sm[:, 0].mean()))
O["Q3_coding_invariance"] = dict(convention="orientation mu: v -> 38 - v on x (reverses s), c -> 8 - c",
    day_difference_for_pair_quantities=h, date_pairs=len(P),
    values_original_vs_mu={k: dict(original=v[0], after_mu=v[1], invariant=bool(abs(v[0] - v[1]) < 1e-12)) for k, v in q.items()})
# ---------- (4) identities vs conservation laws ----------
GD = gaps(DL)
O_id = {"sum s = 31": bool((SD.sum(1) == 31).all()), "sum g = 36": bool((GD.sum(1) == 36).all()), "|x| = 6": True,
        "y - Q = g1+...+g5": bool(((DL[:, 5] - DL[:, 0]) == GD[:, 1:6].sum(1)).all()),
        "1^T (g(d') - g(d)) = 0 for any two states": bool((GD.sum(1) == 36).all())}
E = np.ones((n, 1), dtype=np.int64)
for k in range(6):
    v = X[:, k:k+1] % 37; E = np.concatenate([E, np.zeros((n, 1), dtype=np.int64)], 1); E[:, 1:] = (E[:, 1:] - v * E[:, :-1]) % 37
E = E[:, 1:]
fam = {}
for m in range(2, 38):
    fam[f"lattice rank mod {m}"] = (rank(X) % m, m); fam[f"sum x mod {m}"] = (X.sum(1) % m, m)
    for al in range(1, m): fam[f"(sum x + {al}*c) mod {m}"] = ((X.sum(1) + al * C) % m, m)
    for j in range(7): fam[f"s{j} mod {m}"] = (S[:, j] % m, m)
for m in range(2, 8): fam[f"c mod {m}"] = (C % m, m)
for k in range(6): fam[f"e{k+1} of prod(z - v) over F37"] = (E[:, k], 37)
t = DAY - DAY[0]; rows = []
for name, (v, m) in fam.items():
    strict = n - collections.Counter(v.tolist()).most_common(1)[0][1]
    drift = min((n - collections.Counter(((v - kap * t) % m).tolist()).most_common(1)[0][1], kap) for kap in range(m))
    rows.append([name, m, strict, drift[0], drift[1]])
O["Q4"] = dict(spatial_identities_hold_on_every_point_of_D=O_id, candidates=len(rows),
    exact_conservation_laws_found=[r[0] for r in rows if r[2] == 0 or r[3] == 0],
    closest=sorted(rows, key=lambda r: min(r[2], r[3]))[:5],
    columns="[phi, modulus, exceptions (constant on all dates), exceptions (phi0 + kappa*day), best kappa]")
# ---------- (5) operator ----------
O["Q5"] = dict(max_distinct_states_on_one_orbit={"S7 on s, with S7 or AGL(1,7) on c": 84,
               "linear 0/1 column-stochastic on s, same on c": 89, "AGL(1,37) on the elements of x, same on c": 444},
               source="facts_symmetry_operators_output.txt", distinct_states_S11=len(set(states)))
json.dump(O, open("s11_questions_space_output.json", "w"), indent=1, ensure_ascii=False, default=str)
print(json.dumps(O, indent=1, ensure_ascii=False, default=str))
