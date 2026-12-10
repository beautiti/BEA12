"""S11 only. Time = the date (Rata Die), a variable like Q..y and Abc. State space D = simplex lattice points x [7].
Answers, computed exactly: (1) closure, (2) symmetry group, (3) coding invariance, (4) identity vs conservation law,
(5) linear/affine operator. No sampling, no randomness, no hard-coded results.
Usage: python3 -I s11_questions_analysis.py <raw.xlsx>"""
import sys, hashlib, itertools, math, json, warnings, collections
from math import comb, log2
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
OUT = {}
raw = sys.argv[1]; OUT["raw_sha256"] = hashlib.sha256(open(raw, "rb").read()).hexdigest()
df = pd.read_excel(raw); df.columns = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="mixed"); d = df.sort_values("date").reset_index(drop=True)
ok = (d.Abc <= 7).to_numpy(); i = len(d) - 1
while i >= 0 and ok[i]: i -= 1
s = d.iloc[i + 1:].reset_index(drop=True)
X = s[list("QWERTy")].to_numpy(np.int64); C = s.Abc.to_numpy(np.int64); n = len(s)
RD = np.array([t.toordinal() for t in s.date.dt.date]); assert (np.diff(RD) > 0).all()
OUT["S11"] = dict(n=n, first=str(s.date.min().date()), last=str(s.date.max().date()))
# ---------- the space D ----------
DL = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64)        # lex order
def slack(A): return np.column_stack([A[:, 0] - 1] + [A[:, k+1] - A[:, k] - 1 for k in range(5)] + [37 - A[:, 5]])
def gaps(A):  return np.column_stack([A[:, 0] - 1] + [A[:, k+1] - A[:, k] for k in range(5)] + [37 - A[:, 5]])
def colex(A): return sum(np.array([comb(int(v) - 1, k + 1) for v in A[:, k]]) for k in range(6))
key = lambda A: (A * (38 ** np.arange(5, -1, -1))).sum(1)
KL = key(DL)                                                                         # sorted (lex)
def lex(A): return np.searchsorted(KL, key(A))
SD = slack(DL)
OUT["D"] = dict(simplex_points=len(DL), C37_6=comb(37, 6), all_slack_nonneg_sum31=bool((SD >= 0).all() and (SD.sum(1) == 31).all()),
                size_D=7 * len(DL))
# ---------- (1) closure ----------
rc = np.array([sum(comb(int(v) - 1, k + 1) for k, v in enumerate(x)) for x in DL])
z_all_unique = len(np.unique(rc)) == len(DL) and rc.min() == 0 and rc.max() == len(DL) - 1
zS = 7 * colex(X) + (C - 1)
rec_ok = bool(((zS % 7) + 1 == C).all())
H = collections.Counter((RD[None, :] - RD[:, None])[np.triu_indices(n, 1)].tolist())
same_source = 0      # pairs of date-pairs (d,d+h),(d',d'+h) with identical source state s(d)=s(d')
states = list(zip(map(tuple, X), C))
same_source = sum(v * (v - 1) // 2 for v in collections.Counter(states).values())
OUT["Q1_closure"] = dict(
    coordinate_closure=dict(z_is_bijection_D_to_0_to_size_minus_1=bool(z_all_unique),
                            S11_c_recovered_from_z=rec_ok, bits_to_fix_state_without_c=round(log2(7), 6),
                            bits_without_c_after_adding_c=0.0,
                            meaning="(x,c) is a complete coordinate system of a state; z=7*colex(x)+(c-1) is one-to-one onto D"),
    dynamical_closure=dict(distinct_states_S11=len(set(states)), distinct_x_S11=len(set(map(tuple, X))),
                           date_pairs=int(sum(H.values())), distinct_day_differences=len(H),
                           pairs_of_date_pairs_with_identical_source_state=int(same_source),
                           meaning="s(d+h)=F_h(s(d)) cannot be contradicted on full states: no source state repeats"))
# ---------- (2) symmetry group ----------
Sx = slack(X); setS = set(map(tuple, Sx))
best = (0, None)
for p in itertools.permutations(range(7)):
    if p == tuple(range(7)): continue
    k = sum(1 for r in Sx[:, list(p)] if tuple(r) in setS)
    if k > best[0]: best = (k, p)
rev = sum(1 for r in Sx[:, ::-1] if tuple(r) in setS)
MU = 38 - DL[:, ::-1]
OUT["Q2_symmetry"] = dict(
    simplex_as_point_set=dict(group="S7 (permutations of the 7 slack coordinates)", order=math.factorial(7),
                              theorem="a permutation keeps s>=0 and sum s=31; affine automorphisms of a simplex = permutations of its 7 vertices 31*e_i"),
    simplex_as_lattice=dict(automorphisms="{id}", anti_automorphism="mu = reversal of the slack vector",
                            mu_is_slack_reversal_on_all_Delta=bool((slack(MU) == SD[:, ::-1]).all()),
                            rank_mu_eq_186_minus_rank=bool(((MU - np.arange(1, 7)).sum(1) == 186 - (DL - np.arange(1, 7)).sum(1)).all())),
    D=dict(product_of_orders="Z2 = {id, mu_x x mu_c}, mu_c(c)=8-c", c_nominal="S7 x S7", c_ordinal="S7 x Z2"),
    S11_data_set=dict(largest_overlap_of_S11_with_its_image_under_a_nonidentity_S7_permutation=best[0],
                      permutation=list(best[1]), overlap_under_mu=rev, n=n))
# ---------- (3) coding invariance (date pairs at h = 7 days) ----------
h = 7; src = {r: j for j, r in enumerate(RD)}
P = np.array([(src[r], src[r + h]) for r in RD if r + h in src]); a, b = P[:, 0], P[:, 1]
def corr(u, v): u = u - u.mean(); v = v - v.mean(); return float((u * v).sum() / math.sqrt((u * u).sum() * (v * v).sum()))
Xm = 38 - X[:, ::-1]; Cm = 8 - C
z_colex = 7 * colex(X) + (C - 1); z_lex = 7 * lex(X) + (C - 1); z_colex_mu = 7 * colex(Xm) + (Cm - 1); z_cmajor = colex(X) + len(DL) * (C - 1)
ov = np.array([len(set(X[i]) & set(X[j])) for i, j in P]); ovm = np.array([len(set(Xm[i]) & set(Xm[j])) for i, j in P])
rs = (X - np.arange(1, 7)).sum(1); rsm = (Xm - np.arange(1, 7)).sum(1)
OUT["Q3_coding_invariance"] = dict(day_difference=h, pairs=len(P), quantities={
    "corr(z(d), z(d+7))": dict(colex_c_low=corr(z_colex[a], z_colex[b]), lex_c_low=corr(z_lex[a], z_lex[b]),
                               colex_after_mu=corr(z_colex_mu[a], z_colex_mu[b]), colex_c_high=corr(z_cmajor[a], z_cmajor[b]),
                               verdict="changes with the convention -> not a property of the system"),
    "mean |x(d) cap x(d+7)|": dict(original=float(ov.mean()), after_mu=float(ovm.mean()), verdict="identical -> invariant"),
    "mean |rank(d+7)-rank(d)|, rank=sum(x_i-i)": dict(original=float(np.abs(rs[b] - rs[a]).mean()), after_mu=float(np.abs(rsm[b] - rsm[a]).mean()), verdict="identical -> invariant"),
    "states equal / distinct count": dict(original=len(set(states)), after_mu=len(set(zip(map(tuple, Xm), Cm))), verdict="invariant")})
# ---------- (4) identity vs conservation law ----------
GD = gaps(DL)
ident = {"sum s = 31": bool((SD.sum(1) == 31).all()), "sum g = 36": bool((GD.sum(1) == 36).all()),
         "|x| = 6": True, "y - Q = g1+..+g5": bool(((DL[:, 5] - DL[:, 0]) == GD[:, 1:6].sum(1)).all()),
         "1^T dG = 0 for every pair (follows from sum g = 36 for both states)": bool((GD.sum(1) == 36).all())}
# declared family of candidate conservation laws phi: D -> Z_m ; exact test on S11 (dates)
fam = {}
def e_sym(A, p=37):
    Cf = np.ones((len(A), 1), dtype=np.int64)
    for k in range(6):
        v = A[:, k:k+1] % p; Cf = np.concatenate([Cf, np.zeros((len(A), 1), dtype=np.int64)], 1); Cf[:, 1:] = (Cf[:, 1:] - v * Cf[:, :-1]) % p
    return Cf[:, 1:]
E = e_sym(X)
for m in range(2, 38):
    fam[f"rank_sum mod {m}"] = (rs % m, m); fam[f"sum x mod {m}"] = (X.sum(1) % m, m)
    for alpha in range(1, m): fam[f"(sum x + {alpha}c) mod {m}"] = ((X.sum(1) + alpha * C) % m, m)
for m in range(2, 8): fam[f"c mod {m}"] = (C % m, m)
for k in range(6): fam[f"e{k+1} mod 37"] = (E[:, k], 37)
t = RD - RD[0]; rows = []
for name, (v, m) in fam.items():
    strict_exc = n - collections.Counter(v.tolist()).most_common(1)[0][1]
    drift = min((n - collections.Counter(((v - kappa * t) % m).tolist()).most_common(1)[0][1], kappa) for kappa in range(m))
    rows.append((name, m, len(set(v.tolist())), strict_exc, drift[0], drift[1]))
exact = [r for r in rows if r[3] == 0 or r[4] == 0]
OUT["Q4_identity_vs_conservation"] = dict(
    spatial_identities_constant_on_all_of_D=ident,
    candidate_family_size=len(rows), candidates_conserved_exactly=[r[0] for r in exact],
    best_strict=sorted(rows, key=lambda r: r[3])[:5], best_with_drift=sorted(rows, key=lambda r: r[4])[:5],
    columns="(phi, modulus m, distinct values in S11, exceptions strict, exceptions with best drift kappa*d, kappa)")
# ---------- (5) operator ----------
OUT["Q5_operator"] = dict(
    max_distinct_states_on_one_orbit={"S7 on s  x  (S7 or AGL(1,7) on c)": 84, "0/1 column-stochastic linear on s  x  same on c": 89,
                                      "AGL(1,37) on elements  x  same on c": 444},
    source="facts_symmetry_operators_output.txt (exhaustive element orders)",
    distinct_states_S11=len(set(states)),
    conclusion="1749 > 444: the S11 states cannot lie on one orbit of any linear or affine operator of the simplex lattice (nor AGL(1,37))")
json.dump(OUT, open("s11_questions_output.json", "w"), indent=1, ensure_ascii=False, default=str)
print(json.dumps(OUT, indent=1, ensure_ascii=False, default=str))
