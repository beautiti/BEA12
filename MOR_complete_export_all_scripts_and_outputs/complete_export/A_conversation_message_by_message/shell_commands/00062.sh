# 
# timestamp: 2026-11-13T19:42:03.310Z
cat > /home/user/Mor/investigation3/i3_space.py <<'EOF'
#!/usr/bin/env python3
"""Step 5: does the time order carry information IN THE STRUCTURES OF THE SPACE?  One battery for every row of the map:
 A1 numbers (all gaps)        A2 pairs / triples (designs)      B  Johnson scheme (intersection classes, all gaps)
 C1 lattice rank (level)      C2 comparability in the order     C3 order preservation (isotone / antitone transitions)
 C4 meet / join               C5 records and maximal fronts     C6 lattice distance (all gaps)
 D  gap composition S         E  the symmetry mu                F  product (x, Abc)
 G  recurrence                H  cyclic structure of 1..37 (hypothesis class, not a proven structure)
Null: records (x, Abc) permuted over the time positions; dates stay at the positions.  Every statistic is standardised by its
permutation mean and sd.  Corrections: Westfall-Young maxT over all statistics; omnibus (sum of z^2) per family + Holm over families.
Usage: python3 -I i3_space.py <dir with s11.json> <B> <out json name>"""
import sys, os, json, time, datetime, itertools
from math import comb
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
od, B, outname = sys.argv[1], int(sys.argv[2]), sys.argv[3]
SEED = 20261115; ALPHA = Fr(5, 100)
s = json.load(open(os.path.join(od, "s11.json"))); X = np.array(s["x"], dtype=np.int64); A = np.array(s["Abc"], dtype=np.int64); n = len(X)
dates = [datetime.date.fromisoformat(d) for d in s["date"]]
out = {}
def put(k, v): out[k] = v; sv = str(v); print(f"{k} = {sv if len(sv) < 400 else sv[:400] + ' ...'}", flush=True)
BANDS = [(1, 1), (2, 2), (3, 5), (6, 10), (11, 20), (21, 50), (51, 100), (101, 200), (201, 500), (501, n - 1)]
KS = list(range(1, 11)) + [20, 50, 100, 200, 500]; NBLOCK = 8; CHECK = list(range(25, n + 1, 25))
# ---------------- record-level objects ----------------
rk = (X - np.arange(1, 7)).sum(1)                                       # lattice rank r(x)
S = np.array([gaps_S(x) for x in X.tolist()], dtype=np.int64)
P = np.zeros((n, 37)); P[np.arange(n)[:, None], X - 1] = 1
AB = np.zeros((n, 7)); AB[np.arange(n), A - 1] = 1
MU = np.array([mu(x) for x in X.tolist()], dtype=np.int64)
K = (P @ P.T).astype(np.int64)                                         # |x_s ∩ x_t|
L1x = np.abs(X[:, None, :] - X[None, :, :]).sum(2); L1S = np.abs(S[:, None, :] - S[None, :, :]).sum(2)
EQA = (A[:, None] == A[None, :]).astype(np.int64)
LE = (X[:, None, :] <= X[None, :, :]).all(2)                           # LE[s,t]: x_s <= x_t
CM = LE.astype(np.int64) - LE.T.astype(np.int64); np.fill_diagonal(CM, 0)   # +1: x_s below x_t, -1: above, 0: incomparable
MEET = np.minimum(X[:, None, :], X[None, :, :]); JOIN = np.maximum(X[:, None, :], X[None, :, :])
RMEET = (MEET - np.arange(1, 7)).sum(2); RJOIN = (JOIN - np.arange(1, 7)).sum(2); DR = np.abs(rk[:, None] - rk[None, :])
PMU = np.zeros((n, 37)); PMU[np.arange(n)[:, None], MU - 1] = 1
MU_J = 6 - (PMU @ P.T).astype(np.int64); MU_L1x = np.abs(MU[:, None, :] - X[None, :, :]).sum(2)
SMU = np.array([gaps_S(x) for x in MU.tolist()], dtype=np.int64); MU_L1S = np.abs(SMU[:, None, :] - S[None, :, :]).sum(2)
# H: max overlap after an affine map v -> a*v + b (mod 37) on the numbers (values 1..37 identified with 0..36)
def max_overlap(maps):
    best = np.zeros((n, n), dtype=np.int64); Pf = P.astype(np.float32)
    for a_, b_ in maps:
        img = (a_ * (X - 1) + b_) % 37; Pi = np.zeros((n, 37), dtype=np.float32); Pi[np.arange(n)[:, None], img] = 1
        np.maximum(best, (Pi @ Pf.T).astype(np.int64), out=best)
    return best
H_AGL = max_overlap([(a_, b_) for a_ in range(1, 37) for b_ in range(37)])
H_TR = max_overlap([(1, b_) for b_ in range(37)]); H_DIL = max_overlap([(a_, 0) for a_ in range(1, 37)])
# recurrence thresholds: pairs at distance <= eps (eps fixed from the data: permutation invariant)
iu = np.triu_indices(n, 1)
EPS = {"d_J": 2, "d_L1x": int(np.quantile(L1x[iu], 0.01)), "d_L1S": int(np.quantile(L1S[iu], 0.01))}
REC = {m: (M <= EPS[m]).astype(np.int64) for m, M in [("d_J", 6 - K), ("d_L1x", L1x), ("d_L1S", L1S)]}
MATS = {"K": K, "L1x": L1x, "L1S": L1S, "EQA": EQA, "CM": CM, "ACM": np.abs(CM), "RMEET": RMEET, "RJOIN": RJOIN, "DR": DR,
        "MU_J": MU_J, "MU_L1x": MU_L1x, "MU_L1S": MU_L1S, "H_AGL": H_AGL, "H_TR": H_TR, "H_DIL": H_DIL,
        "REC_J": REC["d_J"], "REC_L1x": REC["d_L1x"], "REC_L1S": REC["d_L1S"], "PAIRS": K * (K - 1) // 2, "TRIPLES": K * (K - 1) * (K - 2) // 6}
FLAT = {k: v.ravel().astype(np.float64) for k, v in MATS.items()}
I_, J_ = iu; GAP = J_ - I_
def gap_sums(vals): return np.bincount(GAP, weights=vals, minlength=n)[1:]          # index g-1 -> gap g
def bands(v): return np.array([v[a - 1:b].sum() for a, b in BANDS])
# design items: pairs and triples of numbers in each record
pair_ids = np.array([[a * 38 + b for a, b in itertools.combinations(x, 2)] for x in X.tolist()]); trip_ids = np.array([[a * 1444 + b * 38 + c for a, b, c in itertools.combinations(x, 3)] for x in X.tolist()])
def items(ids):
    u, inv = np.unique(ids.ravel(), return_inverse=True); rec = np.repeat(np.arange(n), ids.shape[1]); return inv, rec, len(u)
ITEMS = {"num": items(X), "pair": items(pair_ids), "trip": items(trip_ids)}
RBANDS = [(1, 1), (2, 2), (3, 5), (6, 10), (11, 20), (21, 50), (51, 100), (101, 200), (201, 500), (501, n)]
# calendar
wd = np.array([d.weekday() for d in dates]); WD = sorted(set(wd.tolist())); W = (wd[:, None] == np.array(WD)[None, :]).astype(float)
gp = np.array([0] + [(b - a).days for a, b in zip(dates, dates[1:])]); gcat = np.where(gp >= 5, 3, np.clip(gp - 2, 0, 2))
G = (gcat[:, None] == np.arange(4)[None, :]).astype(float); G[0] = 0
blk = np.zeros(n, dtype=np.int64)
for b_, idx in enumerate(np.array_split(np.arange(n), NBLOCK)): blk[idx] = b_
BL = (blk[:, None] == np.arange(NBLOCK)[None, :]).astype(float); TP = np.arange(n, dtype=float)
q1, q2, q3 = np.quantile(rk, [0.25, 0.5, 0.75])
NFFT = 4096
def xcorr(U, V):
    """C[g-1, u, v] = sum_t U[t,u] V[t+g,v], g = 1..n-1"""
    FU = np.fft.rfft(U, NFFT, axis=0); FV = np.fft.rfft(V, NFFT, axis=0)
    c = np.fft.irfft(np.conj(FU)[:, :, None] * FV[:, None, :], NFFT, axis=0)
    return np.rint(c[1:n]) if U.dtype.kind == "f" and np.all(np.mod(U, 1) == 0) else c[1:n]
GG = np.arange(1, n)
def agg(U, V, indicator):
    C = xcorr(U, V); su = U.sum(0); sv = V.sum(0); same = U.T @ V
    E = (n - GG)[:, None, None] * ((su[:, None] * sv[None, :] - same) / (n * (n - 1)))[None]
    if indicator: return (((C - E) ** 2) / np.maximum(E, 1e-12)).sum((1, 2))
    return ((C - E) ** 2).sum((1, 2)) / (n - GG)
SER = {"rank": rk[:, None].astype(float), "S": S.astype(float), "X": X.astype(float)}
names = []                                                             # (family, row, size)
def stats(p):
    v = []; pos = np.empty(n, dtype=np.int64); pos[p] = np.arange(n)
    idx = p[I_] * n + p[J_]
    gs = {k: gap_sums(FLAT[k][idx]) for k in FLAT}
    Kv = MATS["K"].ravel()[idx]; jc = np.bincount(GAP * 7 + Kv, minlength=n * 7).reshape(n, 7)[1:]
    Pp, Ap = P[p], AB[p]; Rp = rk[p].astype(float); Sp = S[p].astype(float); Xp = X[p].astype(float)
    # A1
    a1 = agg(Pp, Pp, True); v += [("A1_numbers_all_gaps", "A1", a1), ("A1_numbers_bands", "A1", bands(a1))]
    # A2
    for k_, lab in [("PAIRS", "pairs"), ("TRIPLES", "triples")]:
        v += [(f"A2_{lab}_shared_by_gap", "A2", gs[k_]), (f"A2_{lab}_shared_bands", "A2", bands(gs[k_]))]
    for it, (inv, rec, m_) in ITEMS.items():
        tpos = pos[rec]
        if it != "num":
            first = np.full(m_, n); np.minimum.at(first, inv, tpos); cov = np.cumsum(np.bincount(first, minlength=n + 1)[:n])
            v += [(f"A2_coverage_{it}", "A2", cov[np.array(CHECK) - 1].astype(float))]
        o = np.lexsort((tpos, inv)); si, st = inv[o], tpos[o]; same = si[1:] == si[:-1]; rg = (st[1:] - st[:-1])[same]
        h = np.bincount(rg, minlength=n + 1); v += [(f"A2_return_time_{it}", "A2", np.array([h[a:b + 1].sum() for a, b in RBANDS], dtype=float))]
    # B
    v += [("B_johnson_class_by_gap", "B", jc.ravel().astype(float)), ("B_johnson_class_bands", "B", np.concatenate([[jc[a - 1:b, c].sum() for a, b in BANDS] for c in range(7)]).astype(float)),
          ("B_intersection_by_gap", "B", gs["K"])]
    # C1
    rac = xcorr(Rp, Rp)[:, 0, 0]
    v += [("C1_rank_autocov_by_gap", "C1", rac), ("C1_rank_autocov_bands", "C1", bands(rac)), ("C1_rank_variogram_by_gap", "C1", gs["DR"]),
          ("C1_rank_variogram_bands", "C1", bands(gs["DR"])), ("C1_rank_blocks", "C1", BL.T @ Rp), ("C1_rank_trend", "C1", np.array([TP @ Rp])),
          ("C1_rank_quantile_blocks", "C1", np.concatenate([BL.T @ (Rp <= q) for q in (q1, q2, q3)])), ("C1_rank_calendar", "C1", np.concatenate([W.T @ Rp, G.T @ Rp]))]
    # C2
    v += [("C2_comparable_by_gap", "C2", gs["ACM"]), ("C2_comparable_bands", "C2", bands(gs["ACM"])), ("C2_net_up_by_gap", "C2", gs["CM"]), ("C2_net_up_bands", "C2", bands(gs["CM"]))]
    # C3: sum over pairs (i,j) of CM(i,j) * CM(i+k,j+k)
    Cp = MATS["CM"][np.ix_(p, p)].astype(np.float32)
    v += [("C3_order_preservation_k", "C3", np.array([float((Cp[:-k, :-k] * Cp[k:, k:]).sum()) / 2 for k in KS]))]
    # C4
    for k_, lab in [("RMEET", "meet"), ("RJOIN", "join")]: v += [(f"C4_{lab}_rank_by_gap", "C4", gs[k_]), (f"C4_{lab}_rank_bands", "C4", bands(gs[k_]))]
    # C5: LEp[i,j] = x_(p_i) <= x_(p_j)
    LEp = LE[np.ix_(p, p)]; low = np.tri(n, k=-1, dtype=bool); up_ = low.T
    rec_stats = []; fronts = []
    for M_ in (LEp, LEp.T):                                    # maxima, then minima (order reversed)
        earlier_above = (M_ & low).any(1)                      # some earlier record above (resp. below) it
        strong = ((M_.T & low).sum(1) == np.arange(n))         # every earlier record below (resp. above) it
        weak_new = ~earlier_above
        rec_stats += [BL.T @ weak_new[1:].tolist().__class__(np.r_[False, weak_new[1:]]).astype(float) if False else BL.T @ np.r_[0, weak_new[1:]].astype(float),
                      BL.T @ np.r_[0, strong[1:]].astype(float)]
        later = M_ & up_; has = later.any(1); first_later = np.where(has, later.argmax(1), n)
        d = np.zeros(n + 1); ok_ = ~earlier_above
        np.add.at(d, np.arange(n)[ok_], 1); np.add.at(d, first_later[ok_], -1); fr = np.cumsum(d)[:n]
        fronts.append(fr[np.array(CHECK) - 1])
    v += [("C5_records_blocks", "C5", np.concatenate(rec_stats)), ("C5_front_max", "C5", fronts[0]), ("C5_front_min", "C5", fronts[1])]
    # C6
    v += [("C6_lattice_distance_by_gap", "C6", gs["L1x"]), ("C6_lattice_distance_bands", "C6", bands(gs["L1x"]))]
    # D
    sac = xcorr(Sp, Sp); sac_d = np.stack([sac[:, i, i] for i in range(7)], 1)
    v += [("D_S_distance_by_gap", "D", gs["L1S"]), ("D_S_distance_bands", "D", bands(gs["L1S"])), ("D_S_autocov_by_gap", "D", sac_d.ravel()),
          ("D_S_cross_all_gaps", "D", agg(Sp, Sp, False)), ("D_X_cross_all_gaps", "D", agg(Xp, Xp, False)),
          ("D_S_calendar", "D", np.concatenate([(W.T @ Sp).ravel(), (G.T @ Sp).ravel(), (BL.T @ Sp).ravel()]))]
    # E
    for k_ in ["MU_J", "MU_L1x", "MU_L1S"]: v += [(f"E_{k_}_by_gap", "E", gs[k_]), (f"E_{k_}_bands", "E", bands(gs[k_]))]
    # F
    v += [("F_abc_equal_by_gap", "F", gs["EQA"]), ("F_abc_equal_bands", "F", bands(gs["EQA"])), ("F_AA_all_gaps", "F", agg(Ap, Ap, True)),
          ("F_PA_all_gaps", "F", agg(Pp, Ap, True)), ("F_AP_all_gaps", "F", agg(Ap, Pp, True))]
    # G
    nn_d = []; nn_l = []
    for k_ in ["K", "L1x", "L1S"]:
        Dp = MATS[k_][np.ix_(p, p)].astype(float)
        if k_ == "K": Dp = 6 - Dp
        Dp[~low] = np.inf; md = Dp[1:].min(1); lag = np.arange(1, n) - Dp[1:].argmin(1)
        nn_d.append(BL[1:].T @ md); h = np.bincount(lag, minlength=n + 1); nn_l.append(np.array([h[a:b + 1].sum() for a, b in RBANDS], dtype=float))
    v += [("G_nearest_earlier_distance_blocks", "G", np.concatenate(nn_d)), ("G_nearest_earlier_lag_bands", "G", np.concatenate(nn_l))]
    for k_ in ["REC_J", "REC_L1x", "REC_L1S"]: v += [(f"G_{k_}_by_gap", "G", gs[k_]), (f"G_{k_}_bands", "G", bands(gs[k_]))]
    # H
    for k_ in ["H_AGL", "H_TR", "H_DIL"]: v += [(f"H_{k_}_by_gap", "H", gs[k_]), (f"H_{k_}_bands", "H", bands(gs[k_]))]
    return v
t0 = time.time(); first = stats(np.arange(n)); put("W0_seconds_per_permutation_estimate", round(time.time() - t0, 3))
FAM = [f for f, _, _ in first]; ROW = {f: r for f, r, _ in first}; SZ = [len(a) for _, _, a in first]; bounds = np.cumsum([0] + SZ)
obs = np.concatenate([a for _, _, a in first]); NS = len(obs)
put("W0_prereg", dict(permutations=B, seed=SEED, alpha=fstr(ALPHA), gap_bands=[list(b) for b in BANDS], order_preservation_k=KS, blocks=NBLOCK,
    front_checkpoints_every=25, recurrence_eps=EPS, null="records permuted over time positions; dates fixed",
    corrections="Westfall-Young maxT over all statistics; omnibus (sum z^2) per family + Holm over families"))
put("W1_families", len(FAM)); put("W1_statistics_total", int(NS)); put("W1_rows", sorted(set(ROW.values())))
PERM = np.empty((B, NS), dtype=np.float32); rng = np.random.default_rng(SEED); t0 = time.time()
for b in range(B):
    PERM[b] = np.concatenate([a for _, _, a in stats(rng.permutation(n))])
    if (b + 1) % 100 == 0: print(f"  permutations done: {b + 1} ({time.time() - t0:.0f}s)", flush=True)
mu_ = PERM.mean(0, dtype=np.float64); sd = PERM.std(0, ddof=1, dtype=np.float64)
ok = sd > 1e-9 * np.maximum(1, np.abs(mu_)); put("W1_statistics_with_zero_permutation_variance_excluded", int((~ok).sum()))
zobs = np.where(ok, (obs - mu_) / np.where(ok, sd, 1), 0.0)
maxperm = np.zeros(B); QP = np.zeros((B, len(FAM)))
for b0 in range(0, B, 100):
    Zb = np.where(ok, (PERM[b0:b0 + 100].astype(np.float64) - mu_) / np.where(ok, sd, 1), 0.0)
    maxperm[b0:b0 + 100] = np.abs(Zb).max(1); Z2 = Zb ** 2
    for i in range(len(FAM)): QP[b0:b0 + 100, i] = Z2[:, bounds[i]:bounds[i + 1]].sum(1)
srt = np.sort(maxperm)
adj = (1 + (B - np.searchsorted(srt, np.abs(zobs) - 1e-9, side="left"))) / (B + 1)
fam = {}
for i, f in enumerate(FAM):
    a, b_ = bounds[i], bounds[i + 1]; q = float((zobs[a:b_] ** 2).sum()); ext = int((QP[:, i] >= q - 1e-9).sum()); j = a + int(np.argmax(np.abs(zobs[a:b_])))
    madj = int(round(adj[a:b_].min() * (B + 1)))
    fam[f] = dict(row=ROW[f], statistics=int(b_ - a), omnibus_p_exact=fstr(Fr(ext + 1, B + 1)), omnibus_p_6dp=dec(Fr(ext + 1, B + 1)),
                  max_abs_z_3dp=dec(Fr(abs(float(zobs[j]))).limit_denominator(10 ** 9), 3), min_maxT_adjusted_p_exact=fstr(Fr(madj, B + 1)), min_maxT_adjusted_p_6dp=dec(Fr(madj, B + 1)))
order = sorted(fam, key=lambda f: (Fr(fam[f]["omnibus_p_exact"]), f)); m_ = len(order); stop = False
for r_, f in enumerate(order):
    thr = ALPHA / (m_ - r_); fam[f]["holm_threshold_exact"] = fstr(thr)
    if not stop and Fr(fam[f]["omnibus_p_exact"]) <= thr: fam[f]["holm_reject"] = True
    else: stop = True; fam[f]["holm_reject"] = False
    fam[f]["maxT_reject_any"] = Fr(fam[f]["min_maxT_adjusted_p_exact"]) <= ALPHA
put("W2_family_results", fam)
rows = {}
for r_ in sorted(set(ROW.values())):
    fs = [f for f in FAM if ROW[f] == r_]
    rows[r_] = dict(families=len(fs), statistics=int(sum(fam[f]["statistics"] for f in fs)), families_rejected_holm=[f for f in fs if fam[f]["holm_reject"]],
                    families_with_maxT_rejection=[f for f in fs if fam[f]["maxT_reject_any"]],
                    min_omnibus_p_6dp=dec(min(Fr(fam[f]["omnibus_p_exact"]) for f in fs)), min_maxT_adjusted_p_6dp=dec(min(Fr(fam[f]["min_maxT_adjusted_p_exact"]) for f in fs)))
put("W3_rows", rows)
put("W3_min_attainable_p_exact", fstr(Fr(1, B + 1))); put("W3_min_p_below_first_holm_threshold", Fr(1, B + 1) <= ALPHA / m_)
put("W3_families_rejected_holm", [f for f in order if fam[f]["holm_reject"]]); put("W3_families_with_maxT_rejection", [f for f in FAM if fam[f]["maxT_reject_any"]])
put("W3_statistics_rejected_maxT", int((adj <= float(ALPHA)).sum()))
save(os.path.join(od, outname), out)
EOF
cd /home/user/Mor/investigation3 && timeout 900 python3 -I i3_space.py results 3 space_test.json 2>&1 | grep -E "W0_sec|W1_|Error|Trace|line" | head
