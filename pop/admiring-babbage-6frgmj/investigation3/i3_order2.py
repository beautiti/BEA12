#!/usr/bin/env python3
"""Step 4 (U2, full): does the time order carry information? No restriction to one step, to metric dependence, or to a
stationary whole. One permutation null for everything: the records (x, Abc) are permuted over the time positions;
dates, weekdays, gaps and positions stay attached to the positions.
Families (pre-registered):
  lag families, k = 1..10:  PP (number i at t, number j at t+k), AA (Abc), PA, AP (number <-> Abc), SS (gap values), XX (sorted
                            values), MD (mean distance at lag k for the 4 metrics of investigation 3)
  time families:            PW, AW (numbers / Abc vs weekday), PG, AG (vs gap in days since previous record),
                            PB, AB, SB, XB (vs 8 consecutive time blocks: regime/stationarity), PT, AT, ST, XT (linear trend in position)
Every statistic is standardised by its permutation mean and sd (z). Two corrections:
  (1) Westfall-Young single-step maxT over ALL statistics (strong family-wise error control);
  (2) one omnibus per family (sum of z^2), Holm over families.
Usage: python3 -I i3_order2.py <dir with s11.json> <B> <out json name>"""
import sys, os, json, time, datetime
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
od, B, outname = sys.argv[1], int(sys.argv[2]), sys.argv[3]
SEED = 20261114; ALPHA = Fr(5, 100); LAGS = list(range(1, 11)); NBLOCK = 8
s = json.load(open(os.path.join(od, "s11.json"))); X = np.array(s["x"], dtype=np.int64); A = np.array(s["Abc"], dtype=np.int64); n = len(X)
dates = [datetime.date.fromisoformat(d) for d in s["date"]]
out = {}
def put(k, v): out[k] = v; sv = str(v); print(f"{k} = {sv if len(sv) < 400 else sv[:400] + ' ...'}", flush=True)
# ----- record features (permuted together) -----
P = np.zeros((n, 37), dtype=np.float64); P[np.arange(n)[:, None], X - 1] = 1
AB = np.zeros((n, 7), dtype=np.float64); AB[np.arange(n), A - 1] = 1
SV = np.array([gaps_S(x) for x in X.tolist()], dtype=np.float64); XV = X.astype(np.float64)
MI = matrices(X.tolist(), A.tolist()); MNAMES = list(MI)
# ----- position features (fixed) -----
wd = np.array([d.weekday() for d in dates]); WD = sorted(set(wd.tolist())); W = (wd[:, None] == np.array(WD)[None, :]).astype(np.float64)
gap = np.array([0] + [(b - a).days for a, b in zip(dates, dates[1:])]); GC = ["2", "3", "4", ">=5"]
gcat = np.where(gap >= 5, 3, np.clip(gap - 2, 0, 2)); G = (gcat[:, None] == np.arange(4)[None, :]).astype(np.float64); G[0] = 0   # record 0 has no gap
blk = np.zeros(n, dtype=np.int64)
for b_, idx in enumerate(np.array_split(np.arange(n), NBLOCK)): blk[idx] = b_
BL = (blk[:, None] == np.arange(NBLOCK)[None, :]).astype(np.float64); TP = np.arange(n, dtype=np.float64)[:, None]
put("V0_prereg", dict(permutations=B, seed=SEED, alpha=fstr(ALPHA), lags=LAGS, blocks=NBLOCK, weekdays_present=WD, gap_categories=GC,
    null="records permuted over time positions; dates/weekdays/gaps/positions fixed", corrections="Westfall-Young maxT over all statistics; omnibus per family + Holm"))
put("V0_weekday_counts", {str(d): int((wd == d).sum()) for d in WD}); put("V0_gap_category_counts", {c: int(G[:, i].sum()) for i, c in enumerate(GC)})
fam_names = []; fam_sizes = []
def stats(p):
    Pp, Ap, Sp, Xp = P[p], AB[p], SV[p], XV[p]; v = []
    for k in LAGS:
        v += [(Pp[:-k].T @ Pp[k:]).ravel(), (Ap[:-k].T @ Ap[k:]).ravel(), (Pp[:-k].T @ Ap[k:]).ravel(), (Ap[:-k].T @ Pp[k:]).ravel(),
              (Sp[:-k].T @ Sp[k:]).ravel(), (Xp[:-k].T @ Xp[k:]).ravel(), np.array([MI[m][p[:-k], p[k:]].sum() for m in MNAMES], dtype=np.float64)]
    v += [(Pp.T @ W).ravel(), (Ap.T @ W).ravel(), (Pp.T @ G).ravel(), (Ap.T @ G).ravel(),
          (Pp.T @ BL).ravel(), (Ap.T @ BL).ravel(), (Sp.T @ BL).ravel(), (Xp.T @ BL).ravel(),
          (Pp.T @ TP).ravel(), (Ap.T @ TP).ravel(), (Sp.T @ TP).ravel(), (Xp.T @ TP).ravel()]
    return v
for k in LAGS: fam_names += [f"PP_lag{k}", f"AA_lag{k}", f"PA_lag{k}", f"AP_lag{k}", f"SS_lag{k}", f"XX_lag{k}", f"MD_lag{k}"]
fam_names += ["PW", "AW", "PG", "AG", "PB", "AB", "SB", "XB", "PT", "AT", "ST", "XT"]
obs_parts = stats(np.arange(n)); fam_sizes = [len(a) for a in obs_parts]; obs = np.concatenate(obs_parts)
bounds = np.cumsum([0] + fam_sizes); NS = len(obs)
put("V1_families", len(fam_names)); put("V1_statistics_total", int(NS))
# two passes over the SAME permutations (same seed): pass 1 -> permutation mean and sd of every statistic;
# pass 2 -> per permutation: max |z| over all statistics (maxT) and the omnibus sum of z^2 of every family
t0 = time.time(); S1 = np.zeros(NS); S2 = np.zeros(NS); rng = np.random.default_rng(SEED)
for b in range(B):
    v = np.concatenate(stats(rng.permutation(n))); S1 += v; S2 += v * v
    if (b + 1) % 2000 == 0: print(f"  pass 1: {b + 1} ({time.time() - t0:.0f}s)", flush=True)
mu = S1 / B; sd = np.sqrt(np.maximum(S2 - B * mu * mu, 0) / (B - 1))
ok = sd > 1e-9 * np.maximum(1, np.abs(mu)); put("V1_statistics_with_zero_permutation_variance_excluded", int((~ok).sum()))
zobs = np.zeros(NS); zobs[ok] = (obs[ok] - mu[ok]) / sd[ok]
maxperm = np.empty(B); QP = np.empty((B, len(fam_names))); rng = np.random.default_rng(SEED)
for b in range(B):
    v = np.concatenate(stats(rng.permutation(n))); z = np.zeros(NS); z[ok] = (v[ok] - mu[ok]) / sd[ok]
    maxperm[b] = np.abs(z).max(); z2 = z * z
    QP[b] = [z2[bounds[i]:bounds[i + 1]].sum() for i in range(len(fam_names))]
    if (b + 1) % 2000 == 0: print(f"  pass 2: {b + 1} ({time.time() - t0:.0f}s)", flush=True)
# (1) Westfall-Young maxT
adj = np.array([(1 + int((maxperm >= abs(z) - 1e-9).sum())) / (B + 1) for z in zobs])
# (2) omnibus per family + Holm
fam = {}
for i, nm in enumerate(fam_names):
    a, b_ = bounds[i], bounds[i + 1]; okf = ok[a:b_]
    q_obs = float((zobs[a:b_] ** 2).sum()); q_perm = QP[:, i]
    ext = int((q_perm >= q_obs - 1e-9).sum())
    j = a + int(np.argmax(np.abs(zobs[a:b_])))
    fam[nm] = dict(statistics=int(b_ - a), omnibus_p_exact=fstr(Fr(ext + 1, B + 1)), omnibus_p_6dp=dec(Fr(ext + 1, B + 1)),
                   max_abs_z_3dp=dec(Fr(abs(float(zobs[j]))).limit_denominator(10 ** 9), 3), min_maxT_adjusted_p_6dp=dec(Fr(float(adj[a:b_].min())).limit_denominator(10 ** 9)),
                   min_maxT_adjusted_p_exact=fstr(Fr(int(round(adj[a:b_].min() * (B + 1))), B + 1)))
order = sorted(fam, key=lambda f: (Fr(fam[f]["omnibus_p_exact"]), f)); m_ = len(order); stop = False
for r, f in enumerate(order):
    thr = ALPHA / (m_ - r); fam[f]["holm_threshold_exact"] = fstr(thr)
    if not stop and Fr(fam[f]["omnibus_p_exact"]) <= thr: fam[f]["holm_reject"] = True
    else: stop = True; fam[f]["holm_reject"] = False
    fam[f]["maxT_reject_any"] = Fr(fam[f]["min_maxT_adjusted_p_exact"]) <= ALPHA
put("V2_family_results", fam)
put("V2_min_attainable_p_exact", fstr(Fr(1, B + 1))); put("V2_min_p_below_first_holm_threshold", Fr(1, B + 1) <= ALPHA / m_)
put("V2_families_rejected_holm", [f for f in order if fam[f]["holm_reject"]])
put("V2_families_with_maxT_rejection", sorted([f for f in fam if fam[f]["maxT_reject_any"]], key=fam_names.index))
put("V2_statistics_rejected_maxT", int((adj <= float(ALPHA)).sum()))
put("V2_global_min_maxT_adjusted_p_exact", fstr(Fr(int(round(adj.min() * (B + 1))), B + 1)))
save(os.path.join(od, outname), out)
