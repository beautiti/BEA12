# -*- coding: utf-8 -*-
"""
System identity in space: X_t = (s_t, C_t, phi_t, h_t).
Deterministic computations only: no probability model, no shuffling.
Input: R1/data/jspreadsheet.xlsx (values, dates) + R1/data/stage2_colex_formal.csv (segment labels).
Output: printed log (run: python3 -I system_identity/identity.py > system_identity/identity_log.txt)
"""
import sys, os, json, itertools, datetime as dt
from math import comb, factorial, log
from fractions import Fraction
import numpy as np, pandas as pd, openpyxl
from scipy.spatial import ConvexHull, Delaunay
from scipy.optimize import linprog
import sympy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = {}
def P(*a): print(*a, flush=True)
def H(t): P("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)

# ---------------------------------------------------------------- 0. data
ws = openpyxl.load_workbook(os.path.join(ROOT, "R1/data/jspreadsheet.xlsx"), read_only=True).active
rows = list(ws.iter_rows(values_only=True))[1:]
def pdate(v): return v.date() if isinstance(v, dt.datetime) else dt.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = pd.DataFrame([(int(str(r[0]).strip()), pdate(r[1])) + tuple(int(str(x).strip()) for x in r[2:9]) for r in rows],
                   columns=["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"])
raw["date"] = pd.to_datetime(raw.date)
seg = pd.read_csv(os.path.join(ROOT, "R1/data/stage2_colex_formal.csv"))[["id", "segment", "N_A", "K"]]
m = raw.merge(seg, on="id", how="left")
assert m.segment.notna().all() and len(m) == 4558
m = m.sort_values("date").reset_index(drop=True)          # chronological
TUE = pd.Timestamp("2026-11-03")                           # a Tuesday -> phi = 0
assert TUE.day_name() == "Tuesday"
m["day"] = (m.date - TUE).dt.days                          # global day helix d_t (integer, anchored)
m["phi"] = m.day % 7
m["h"] = m.day.diff()
Xo = m[["Q", "W", "E", "R", "T", "y"]].values
s_all = np.column_stack([Xo[:, 0] - 1, np.diff(Xo, axis=1) - 1, 37 - Xo[:, 5]])   # s_0..s_6
assert (s_all.sum(1) == 31).all()

H("0. CENSUS OF ALL 4,558 ROWS UNDER THE STATED DEFINITIONS  s in 31Δ6 ∩ Z^7 (s_i >= 0),  C in {1..7}")
inS = (s_all >= 0).all(1); inC = m.Abc.between(1, 7).values
P("rows:", len(m), "| sum s = 31 on all rows (identity of the encoding):", bool((s_all.sum(1) == 31).all()))
P("s_i >= 0 for all i (point lies in 31Δ6):", int(inS.sum()), "| fails:", int((~inS).sum()), " (y > 37:", int((Xo[:, 5] > 37).sum()), ", some gap < 0 i.e. non-increasing row:", int((~(np.diff(Xo, axis=1) > 0).all(1)).sum()), ")")
P("C in {1..7}:", int(inC.sum()), "| fails:", int((~inC).sum()), "(max Abc =", int(m.Abc.max()), ")")
P("both (X_t in the stated space):", int((inS & inC).sum()))
ct = pd.DataFrame({"segment": m.segment, "in_space": inS & inC}).groupby("segment").in_space.agg(["size", "sum"])
ct["N_A"] = m.groupby("segment").N_A.first(); ct["K"] = m.groupby("segment").K.first()
ct["first"] = m.groupby("segment").date.min().dt.date; ct["last"] = m.groupby("segment").date.max().dt.date
P(ct.sort_values("first").to_string())
P("h over all 4,558 (predecessor = previous row):", {int(k): int(v) for k, v in m.h.value_counts().sort_index().items()})
key = [tuple(r) for r in np.column_stack([s_all, m.Abc])]
P("distinct (s,C) over 4,558:", len(set(key)))
dups = pd.Series(key).duplicated(keep=False)
P("duplicate rows:", m.loc[dups.values, ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc", "segment"]].to_string())
OUT["census"] = dict(n=4558, in_s=int(inS.sum()), in_C=int(inC.sum()), both=int((inS & inC).sum()))

# ---------------------------------------------------------------- the system on which all definitions hold exactly
S = m[m.segment == "S11"].copy().reset_index(drop=True)
iS = np.where(m.segment.values == "S11")[0]
s = s_all[iS]; C = S.Abc.values; phi = S.phi.values.astype(int); h = S.h.values.astype(int); d = S.day.values
n = len(S)
H("1. THE MEMBER AND THE SPACES  (the 1,749 rows on which every stated definition holds: segment S11, %s .. %s)" % (S.date.min().date(), S.date.max().date()))
P("h_1 of the first member is measured to the previous row of the file (%s):" % m.date[iS[0] - 1].date(), int(h[0]))
Hset = sorted(set(h.tolist()))
P("T = H = set of observed steps:", Hset, "| |H| =", len(Hset))
P("all s_t >= 0, sum 31:", bool((s >= 0).all() and (s.sum(1) == 31).all()), "| C in 1..7:", bool(set(C) <= set(range(1, 8))))
assert (s >= 0).all() and set(C) <= set(range(1, 8))
nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF
P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF)
P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX)
# base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t
P("base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all", n - 1, "internal steps:",
  bool(((d[1:] - d[:-1]) == h[1:]).all() and ((phi[:-1] + h[1:]) % 7 == phi[1:]).all()))
base = list(zip(phi, h))
bc = pd.Series(base).value_counts()
P("occupied base cells (phi,h):", len(bc), "of", nB)
P(pd.crosstab(pd.Series(phi, name="phi"), pd.Series(h, name="h")).to_string())
fib = set(map(tuple, np.column_stack([s, C])))
Xfull = set(map(tuple, np.column_stack([s, C, phi, h])))
P("distinct X_t:", len(Xfull), "| distinct (s_t,C_t):", len(fib), "| distinct s_t:", len(set(map(tuple, s))), "of", n)
P("fill ratio of X: %d / %d = %.3e ;  of F: %d / %d = %.3e" % (n, nX, n / nX, len(fib), nF, len(fib) / nF))
# trajectory graph on the distinct points
P("trajectory graph: %d vertices, %d edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness" % (n, n - 1))
OUT["spaces"] = dict(n=n, H=Hset, F=nF, B=nB, X=nX, occupied_base=len(bc))

# ---------------------------------------------------------------- 2. static cloud
H("2. THE STATIC CLOUD {p_i} (row index ignored): affine span, strata, hull, pairwise geometry")
Z10 = np.column_stack([s, C, phi, h]).astype(float)
def affrank(M): return int(np.linalg.matrix_rank(M - M[0]))
P("affine rank of the cloud in the 10 integer coordinates (s0..s6,C,phi,h):", affrank(Z10), "(max possible 9 because Σs = 31)")
P("affine rank of s alone:", affrank(s.astype(float)), "(max 6)")
oh = lambda v, vals: np.array([[1.0 if x == u else 0.0 for u in vals] for x in v])
Zs = np.column_stack([s, oh(C, range(1, 8)), oh(phi, range(7)), oh(h, Hset)])
P("affine rank in structure-preserving coordinates (s | one-hot C | one-hot phi | one-hot h):", affrank(Zs),
  "(max 6+6+6+%d = %d)" % (len(Hset) - 1, 18 + len(Hset) - 1))
P("NOTE: a value of 14 for the structure-preserving rank is not reproduced by any embedding defined here.")
# strata: zero pattern (face of the simplex) and layer = min_i s_i
z = (s == 0).sum(1)
P("\nStratum = number of zero coordinates k (point lies in the relative interior of a (6-k)-face).")
P("lattice count in 31Δ6 with exactly k zeros = C(7,k)·C(30, 6-k)")
rows_ = []
for k in range(0, 7):
    L = comb(7, k) * comb(30, 6 - k) if k < 7 else 0
    c_ = int((z == k).sum())
    rows_.append((k, c_, round(c_ / n, 4), L, round(L / comb(37, 6), 4)))
P(pd.DataFrame(rows_, columns=["k zeros", "cloud", "cloud frac", "lattice", "lattice frac"]).to_string(index=False))
mn = s.min(1)
P("layer = min_i s_i (L1-depth from the boundary): cloud", {int(a): int(b) for a, b in pd.Series(mn).value_counts().sort_index().items()})
P("lattice points with min_i s_i >= m is C(31-7m+6, 6):", {mm: comb(31 - 7 * mm + 6, 6) for mm in range(0, 5)})
P("max coordinate per point: cloud range", int(s.max(1).min()), "..", int(s.max(1).max()))
P("centroid of the cloud:", np.round(s.mean(0), 4).tolist(), "| barycenter 31/7 =", round(31 / 7, 4))
P("coordinate ranges:", [(int(s[:, i].min()), int(s[:, i].max())) for i in range(7)])
# convex hull in affine coordinates (drop s6)
A6c = s[:, :6].astype(float)
hull = ConvexHull(A6c)
vol_simplex = 31 ** 6 / factorial(6)
P("\nconvex hull of the s-cloud (affine coords s0..s5): vertices %d, facets %d, volume %.1f, volume of 31Δ6 = %.1f, ratio %.4f"
  % (len(hull.vertices), len(hull.simplices), hull.volume, vol_simplex, hull.volume / vol_simplex))
# lattice points of 31Δ6 inside the hull (exact enumeration of all 2,324,784 lattice points, facet test with tolerance)
eq = hull.equations
def lattice_points():
    for c in itertools.combinations(range(37), 6):  # x-vector minus 1
        yield c
X37 = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)
SL = np.column_stack([X37[:, 0] - 1, np.diff(X37, axis=1) - 1]).astype(float)   # s0..s5 for every lattice point
alive = np.arange(len(SL))
order = np.argsort(-(eq[:, 6]))  # arbitrary but fixed facet order
for i in range(0, len(eq), 256):
    E = eq[order[i:i + 256]]
    keep = np.ones(len(alive), bool)
    for j in range(0, len(alive), 200000):
        blk = SL[alive[j:j + 200000]]
        keep[j:j + 200000] = ((blk @ E[:, :6].T + E[:, 6]) <= 1e-9).all(1)
    alive = alive[keep]
inside = np.zeros(len(SL), bool); inside[alive] = True
P("lattice points of 31Δ6 inside conv(cloud): %d of %d (%.4f)" % (inside.sum(), len(SL), inside.mean()))
OUT["hull"] = dict(vertices=len(hull.vertices), facets=len(hull.simplices), vol_ratio=hull.volume / vol_simplex, lattice_inside=int(inside.sum()))
# pairwise L1 distances (lattice metric of A6: L1/2 = minimal number of unit moves e_i - e_j)
D = np.abs(s[:, None, :] - s[None, :, :]).sum(2)
iu = np.triu_indices(n, 1); dv = D[iu]
P("\npairwise L1 distance over %d pairs: min %d, max %d, mean %.3f, median %d" % (len(dv), dv.min(), dv.max(), dv.mean(), np.median(dv)))
P("distance histogram (L1, all pairs):", {int(a): int(b) for a, b in pd.Series(dv).value_counts().sort_index().items() if a <= 12}, "...")
np.fill_diagonal(D, 10 ** 6); nn = D.min(1)
P("nearest-neighbour L1 distance per point:", {int(a): int(b) for a, b in pd.Series(nn).value_counts().sort_index().items()})
same = (C[:, None] == C[None, :])[iu]
P("pairs at L1 = 2 (adjacent lattice points): %d, of which same C: %d" % ((dv == 2).sum(), ((dv == 2) & same).sum()))
P("mean L1 between points with same C: %.3f ; different C: %.3f" % (dv[same].mean(), dv[~same].mean()))
P("C counts:", {int(a): int(b) for a, b in pd.Series(C).value_counts().sort_index().items()})
P("mean s by C:"); P(pd.DataFrame(s, columns=["s%d" % i for i in range(7)]).groupby(C).mean().round(3).to_string())
# merge relation (s, C) -> label position in the 36Δ7 lift: pos(C) = 1 + #{k: x_k < C}
pos = 1 + (Xo[iS] < C[:, None]).sum(1); coin = (Xo[iS] == C[:, None]).any(1)
P("pos(C) distribution:", {int(a): int(b) for a, b in pd.Series(pos).value_counts().sort_index().items()}, "| C ∈ {Q..y} (coincidence):", int(coin.sum()))

# ---------------------------------------------------------------- 3. regimes from the base
H("3. REGIME PARTITION OF THE BASE B = Z/7 x H  (a rule on (phi_t,h_t) only; one system, three cells of B)")
def regime(p, hh):
    if (p, hh) in ((0, 3), (4, 4)): return 1     # core pulse: Sat->Tue (h=3), Tue->Sat (h=4)
    if hh == 2: return 2                          # compression (3-event weeks)
    return 3                                      # shift / skip: h>=5, or h in {3,4} off the Tue/Sat phases
r = np.array([regime(p, hh) for p, hh in base])
P("R1 = {(0,3),(4,4)} ; R2 = {(phi,2)} ; R3 = all other occupied cells")
P("cells:", {k: sorted(set((int(a), int(b)) for (a, b), rr in zip(base, r) if rr == k)) for k in (1, 2, 3)})
P("members per regime:", {k: int((r == k).sum()) for k in (1, 2, 3)})
wk = (d // 7); wcount = pd.Series(wk).map(pd.Series(wk).value_counts()).values
P("cross-check with the calendar week (events per Tue-anchored week) — regime x events-in-week:")
P(pd.crosstab(pd.Series(r, name="regime"), pd.Series(wcount, name="events in week")).to_string())
allw = np.arange(wk.min(), wk.max() + 1); wc = pd.Series(wk).value_counts().reindex(allw, fill_value=0)
P("weeks by number of events:", {int(a): int(b) for a, b in wc.value_counts().sort_index().items()})
pat = pd.Series(phi).groupby(wk).apply(lambda v: tuple(sorted(v.tolist())))
P("weekly phase compositions:", {str(k): int(v) for k, v in pat.value_counts().items()})
# geometric decomposition of the static cloud by regime: mutual containment of sub-clouds
P("\nsub-cloud of each regime in 31Δ6: hull, and fraction of other regimes' points inside it")
hulls = {}
for k in (1, 2, 3):
    pts = A6c[r == k]; hk = ConvexHull(pts); hulls[k] = Delaunay(pts)
    P("  R%d: n=%d vertices=%d volume ratio to 31Δ6=%.4f centroid=%s" % (k, len(pts), len(hk.vertices), hk.volume / vol_simplex, np.round(s[r == k].mean(0), 3).tolist()))
for a in (1, 2, 3):
    P("  points of R%d inside conv(R1), conv(R2), conv(R3):" % a,
      [round(float((hulls[b].find_simplex(A6c[r == a]) >= 0).mean()), 4) for b in (1, 2, 3)])
P("strata (k zeros) by regime:"); P(pd.crosstab(pd.Series(r, name="regime"), pd.Series(z, name="k zeros")).to_string())
P("C by regime:"); P(pd.crosstab(pd.Series(r, name="regime"), pd.Series(C, name="C")).to_string())

# ---------------------------------------------------------------- 4. algebraic proof attempt
H("4. ALGEBRAIC LAYER: step vectors δs_t = s_t − s_{t−1} in A6 = {v in Z^7 : Σv = 0}, regime of the step = regime of the arrival point")
ds = s[1:] - s[:-1]; rr = r[1:]; Cp = C[:-1]; Cn = C[1:]
assert (ds.sum(1) == 0).all()
P("steps:", len(ds), "| per regime:", {k: int((rr == k).sum()) for k in (1, 2, 3)})
perm = np.array([sorted(a) == sorted(b) for a, b in zip(s[:-1], s[1:])])
P("(a) S7 action: s_t is a coordinate permutation of s_{t-1}:", int(perm.sum()), "of", len(ds),
  "| per regime:", {k: int(perm[rr == k].sum()) for k in (1, 2, 3)})
for g in (1, 2, 3):   # cyclic shifts (Z/7 ⊂ S7) and reversal (the dihedral part)
    pass
cyc = np.array([any((np.roll(a, k) == b).all() for k in range(1, 7)) for a, b in zip(s[:-1], s[1:])])
rev = np.array([(a[::-1] == b).all() for a, b in zip(s[:-1], s[1:])])
P("    cyclic shift (Z/7 ⊂ S7):", int(cyc.sum()), "| reversal:", int(rev.sum()))
dsu = pd.Series(list(map(tuple, ds)))
P("(b) distinct step vectors:", dsu.nunique(), "of", len(ds), "| max multiplicity of a step vector:", int(dsu.value_counts().max()))
def det_table(keys, label):
    df = pd.DataFrame({"k": keys, "v": list(map(tuple, ds))})
    g = df.groupby("k").v.agg(["size", "nunique"])
    det = int((g["nunique"] == 1).sum()); P("(c) %s: groups %d, groups where δs is single-valued %d, total conflict-free steps %d of %d; max distinct δs within a group %d"
      % (label, len(g), det, int(g.loc[g["nunique"] == 1, "size"].sum()), len(ds), int(g["nunique"].max())))
    return g
det_table(list(zip(rr, Cp)), "δs as function of (r, C_{t-1})")
det_table(list(zip(rr, Cp, Cn)), "δs as function of (r, C_{t-1}, C_t)")
det_table(list(zip(rr, Cp, Cn, phi[1:], h[1:])), "δs as function of (r, C_{t-1}, C_t, phi_t, h_t)")
# lattice generated by steps: Smith normal form on the A6 basis (coords 0..5)
def snf_index(V):
    Mx = sympy.Matrix(V[:, :6].tolist())
    from sympy.matrices.normalforms import smith_normal_form
    # use a row-reduced basis to keep it small: take Hermite-like reduction via greedy independent rows + all rows gcd
    Sm = smith_normal_form(Mx[:min(len(V), 400), :], domain=sympy.ZZ)
    diag = [abs(Sm[i, i]) for i in range(min(Sm.shape)) if Sm[i, i] != 0]
    return diag
for k in (0, 1, 2, 3):
    V = ds if k == 0 else ds[rr == k]
    dg = snf_index(V)
    P("(d) lattice generated by δs %s: rank %d, Smith invariants %s -> index in A6 = %s"
      % ("(all regimes)" if k == 0 else "(R%d, first ≤400 steps)" % k, len(dg), dg, (np.prod(dg) if len(dg) == 6 else "infinite (rank < 6)")))
# support size of steps (how many coordinates move) and L1
supp = (ds != 0).sum(1); L1 = np.abs(ds).sum(1)
P("(e) number of coordinates changed per step, by regime:"); P(pd.crosstab(pd.Series(rr, name="regime"), pd.Series(supp, name="#coords moved")).to_string())
P("    L1 length of step (= 2 x number of unit moves e_i-e_j): mean by regime", {k: round(float(L1[rr == k].mean()), 3) for k in (1, 2, 3)}, "min/max", int(L1.min()), int(L1.max()))
P("    steps with exactly one unit move (L1 = 2):", int((L1 == 2).sum()), "| zero steps:", int((L1 == 0).sum()))
P("    mean δs by regime (drift):"); P(pd.DataFrame(ds, columns=["d%d" % i for i in range(7)]).groupby(rr).mean().round(3).to_string())

# ---------------------------------------------------------------- 5. geometric layer: step polytopes
H("5. GEOMETRIC LAYER: step polytopes conv{δs_t : r_t = k} ⊂ A6 ⊗ R")
SP = {}
for k in (0, 1, 2, 3):
    V = (ds if k == 0 else ds[rr == k])[:, :6].astype(float)
    hk = ConvexHull(V); SP[k] = Delaunay(V)
    # origin interior? LP: find lambda>=0, sum=1, V^T lambda = 0 with slack -> check via find_simplex
    org = SP[k].find_simplex(np.zeros((1, 6)))[0] >= 0
    P("  %s: n=%d affine dim=%d vertices=%d facets=%d volume=%.1f origin inside=%s max L1=%d"
      % ("ALL" if k == 0 else "R%d" % k, len(V), affrank(V), len(hk.vertices), len(hk.simplices), hk.volume, org, int(np.abs(np.column_stack([V, -V.sum(1)])).sum(1).max())))
for a in (1, 2, 3):
    P("  steps of R%d inside step polytope of R1, R2, R3:" % a, [round(float((SP[b].find_simplex(ds[rr == a][:, :6].astype(float)) >= 0).mean()), 4) for b in (1, 2, 3)])
# step polytope vs depth: does the step reach the boundary?
dep0 = s[:-1].min(1); dep1 = s[1:].min(1)
P("  depth transition min(s_{t-1}) -> min(s_t) (counts):"); P(pd.crosstab(pd.Series(dep0, name="depth t-1"), pd.Series(dep1, name="depth t")).to_string())
# reference: the lattice step set of 31Δ6 is all of A6 ∩ {|v| feasible}; compare max feasible L1 = 62
P("  reference: in 31Δ6 a step can have L1 up to 62 (vertex to vertex). Observed max:", int(L1.max()))

# ---------------------------------------------------------------- 6. combinatorial layer: symbolic dynamics of the base
H("6. COMBINATORIAL LAYER: the regime word and the base word as a subshift")
w = "".join(map(str, r))
def blocks(word, k):
    return pd.Series([word[i:i + k] for i in range(len(word) - k + 1)]).value_counts()
alph = sorted(set(w))
P("regime word length", len(w), "alphabet", alph)
allowed = {}
for k in range(1, 8):
    b = blocks(w, k); allowed[k] = set(b.index)
    P("  k=%d: distinct %d-blocks %d of %d possible" % (k, k, len(b), len(alph) ** k), dict(b.head(12)) if k <= 3 else "")
# minimal forbidden words: u of length k not in language, but both u[1:] and u[:-1] are
mfw = []
for k in range(2, 8):
    for u in map("".join, itertools.product(alph, repeat=k)):
        if u not in allowed[k] and u[1:] in allowed[k - 1] and u[:-1] in allowed[k - 1]:
            mfw.append(u)
P("minimal forbidden words (length ≤ 7):", len(mfw), mfw[:60])
def sft_entropy(word, k):
    # higher-block presentation: vertices = allowed k-blocks, edge u->v if u[1:]==v[:-1] and u+v[-1] allowed (k+1)-block
    V = sorted(allowed[k]); idx = {v: i for i, v in enumerate(V)}
    A = np.zeros((len(V), len(V)), int)
    for u in V:
        for v in V:
            if u[1:] == v[:-1] and (u + v[-1]) in allowed[k + 1]: A[idx[u], idx[v]] = 1
    lam = max(abs(np.linalg.eigvals(A))) if len(V) else 0
    return A, lam
for k in range(1, 6):
    A, lam = sft_entropy(w, k)
    zt = sympy.factor(sympy.Matrix(A).charpoly(sympy.Symbol("x")).as_expr()) if k <= 2 else None
    P("  SFT of order %d (vertices = allowed %d-blocks, %d vertices): spectral radius λ = %.6f, entropy log λ = %.6f nats (%.6f bits)%s"
      % (k + 1, k, A.shape[0], lam, log(lam), log(lam, 2), "" if zt is None else ", char.poly " + str(zt)))
    if k == 1:
        zz = sympy.Symbol("z")
        zeta = sympy.simplify(1 / (sympy.eye(A.shape[0]) - zz * sympy.Matrix(A)).det())
        P("    zeta function ζ(z) = 1/det(I - zA) =", zeta, "| A =", A.tolist())
        P("    periodic points p_n = tr(A^n), n=1..8:", [int(np.trace(np.linalg.matrix_power(A, q))) for q in range(1, 9)])
# block-complexity growth of the observed word (the language actually realised)
P("  complexity p_w(k) = #distinct k-blocks of the observed word, k=1..12:", [len(set(w[i:i + k] for i in range(len(w) - k + 1))) for k in range(1, 13)])
# base word on occupied base cells
cells = sorted(set(base)); cid = {c: i for i, c in enumerate(cells)}
Ab = np.zeros((len(cells), len(cells)), int)
for a, b in zip(base[:-1], base[1:]): Ab[cid[a], cid[b]] += 1
P("\nbase transition graph on occupied cells (phi,h): %d vertices, %d directed edges used" % (len(cells), int((Ab > 0).sum())))
for i, c in enumerate(cells):
    P("   ", c, "->", {cells[j]: int(Ab[i, j]) for j in np.nonzero(Ab[i])[0]})
lamb = max(abs(np.linalg.eigvals((Ab > 0).astype(float))))
P("  edge-shift entropy of the base graph (0/1 adjacency): λ = %.6f, log λ = %.6f nats" % (lamb, log(lamb)))
# GLMY path homology (over Q) of a digraph, dims of H0, H1, H2
def path_homology(nodes, edges, top=2):
    E = set(edges); N = list(nodes)
    def allowed_paths(k):
        if k == 0: return [(v,) for v in N]
        out = []
        prev = allowed_paths(k - 1)
        for p in prev:
            for (a, b) in E:
                if a == p[-1]: out.append(p + (b,))
        return out
    Ap = {k: allowed_paths(k) for k in range(0, top + 2)}
    def bd(p):  # boundary in regular-path space (paths with consecutive repeats are zero)
        res = {}
        for i in range(len(p)):
            q = p[:i] + p[i + 1:]
            if any(q[j] == q[j + 1] for j in range(len(q) - 1)): continue
            res[q] = res.get(q, 0) + (-1) ** i
        return res
    # Omega_k = {x in span A_k : bd x in span A_{k-1}}
    Om = {}
    for k in range(0, top + 2):
        Ak = Ap[k]
        if k == 0: Om[0] = sympy.eye(len(Ak)); continue
        Aset = set(Ap[k - 1])
        nonallowed = {}
        for j, p in enumerate(Ak):
            for q, c in bd(p).items():
                if q not in Aset: nonallowed.setdefault(q, {})[j] = c
        rows_na = list(nonallowed)
        Mx = sympy.zeros(len(rows_na), len(Ak))
        for i_, q in enumerate(rows_na):
            for j, c in nonallowed[q].items(): Mx[i_, j] = c
        ns = Mx.nullspace() if len(rows_na) else [sympy.eye(len(Ak))[:, j] for j in range(len(Ak))]
        Om[k] = sympy.Matrix.hstack(*ns) if ns else sympy.zeros(len(Ak), 0)
    def bmat(k):  # boundary A_k -> A_{k-1} restricted to Omega_k, expressed in A_{k-1} coords
        idx = {p: i for i, p in enumerate(Ap[k - 1])}
        B = sympy.zeros(len(Ap[k - 1]), len(Ap[k]))
        for j, p in enumerate(Ap[k]):
            for q, c in bd(p).items():
                if q in idx: B[idx[q], j] += c
        return B * Om[k]
    dims = []
    ranks = {k: (bmat(k).rank() if Om[k].shape[1] else 0) for k in range(1, top + 2)}
    for k in range(0, top + 1):
        dimOm = Om[k].shape[1]
        dims.append(dimOm - (ranks[k] if k >= 1 else 0) - ranks[k + 1])
    return dims, {k: Om[k].shape[1] for k in Om}
er = sorted(set((int(a), int(b)) for a, b in zip(r[:-1], r[1:]) if a != b))
dims, om = path_homology([1, 2, 3], er)
P("\nregime digraph (loops dropped for path homology): edges", er)
P("  GLMY path homology over Q: dim H0, H1, H2 =", dims, "| dim Ω_k =", om)
eb = sorted(set((cid[a], cid[b]) for a, b in zip(base[:-1], base[1:]) if a != b))
dimsb, omb = path_homology(list(range(len(cells))), eb, top=1)
P("base digraph on %d occupied cells, %d edges: GLMY dim H0, H1 =" % (len(cells), len(eb)), dimsb, "| dim Ω_k =", omb)
P("  (undirected cycle rank of the base digraph = E - V + components =", len(eb) - len(cells) + 1, ")")
# weekly macro-composition word
wkpat = pat.reindex(allw).apply(lambda v: v if isinstance(v, tuple) else ())
wcode = {p: i for i, p in enumerate(sorted(set(wkpat), key=lambda t: (len(t), t)))}
P("\nweekly macro-word over %d weeks; alphabet of weekly compositions (phase sets): %d symbols" % (len(wkpat), len(wcode)))
ww = [wcode[p] for p in wkpat]
for k in (1, 2, 3, 4):
    P("  distinct weekly %d-blocks: %d" % (k, len(set(tuple(ww[i:i + k]) for i in range(len(ww) - k + 1)))))

json.dump(OUT, open(os.path.join(ROOT, "system_identity/identity_summary.json"), "w"), indent=1, default=int)
P("\nDONE")

# ---------------------------------------------------------------- 7. which absences are theorems of the base law
H("7. FORBIDDEN REGIME WORDS: forced by the base law φ_t ≡ φ_{t-1}+h_t (mod 7), or only absent from this realisation?")
P("note on 4(c): all 1,748 step vectors are distinct, so every group of size ≥ 2 is multi-valued; single-valued groups are exactly singletons.")
for label, keys in [("(r,C_{t-1})", list(zip(rr, Cp))), ("(r,C_{t-1},C_t)", list(zip(rr, Cp, Cn))), ("(r,C_{t-1},C_t,phi_t,h_t)", list(zip(rr, Cp, Cn, phi[1:], h[1:])))]:
    g = pd.Series(keys).value_counts()
    P("   %s: groups of size >= 2: %d, of which single-valued: 0 ; singletons: %d" % (label, int((g >= 2).sum()), int((g == 1).sum())))
def realizable(word, cellset):
    # exists a cell sequence c_1..c_k in cellset with regime(c_i)=word[i] and phi_{i+1} = phi_i + h_{i+1} mod 7
    cur = {c for c in cellset if regime(*c) == int(word[0])}
    for ch in word[1:]:
        ph = {c[0] for c in cur}
        cur = {c for c in cellset if regime(*c) == int(ch) and (c[0] - c[1]) % 7 in ph}
        if not cur: return False
    return True
Bfull = [(p_, hh) for p_ in range(7) for hh in Hset]
Bocc = cells
mf_full = [u for u in mfw if not realizable(u, Bfull)]
mf_occ = [u for u in mfw if not realizable(u, Bocc)]
P("minimal forbidden words (≤7) that are IMPOSSIBLE in the full base Z/7 x H under the base law:", mf_full)
P("minimal forbidden words (≤7) that are IMPOSSIBLE on the 22 occupied cells under the base law:", len(mf_occ), mf_occ[:40])
P("the remaining", len(mfw) - len(mf_occ), "minimal forbidden words are realisable by the base law and are absent from this realisation only")
# same question for base-cell 2-blocks: which transitions between occupied cells are allowed by the law, and which are used
lawpairs = [(a, b) for a in Bocc for b in Bocc if (a[0] + b[1]) % 7 == b[0]]
used = set(zip(base[:-1], base[1:]))
P("base-cell pairs (a,b) on occupied cells allowed by the law: %d ; used: %d ; allowed but unused: %d ; used but not allowed: %d"
  % (len(lawpairs), len(used), len(set(lawpairs) - used), len(used - set(lawpairs))))
P("allowed-but-unused pairs:", sorted((tuple(map(int, a)), tuple(map(int, b))) for a, b in set(lawpairs) - used))
P("\nDONE-7")
