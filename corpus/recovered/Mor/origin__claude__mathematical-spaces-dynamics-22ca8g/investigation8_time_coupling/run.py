"""Investigation 8 v2 — confirmatory analysis (pre-specified in config.json / SPEC.md).

Stages
  1. objects: m, j, f, P_128 incidence, face dims, carrier faces, skeleton distances, rho
  2. statistics (families PHI, H, TRANS) on the observed order
  3. Sigma_N: B seeded time-preserving permutations of the state index  (+ rotations, supplementary)
  4. PHI_HULL family: conv(E_phi) relative to P_128, on the first B_hull permutations
  5. Westfall-Young step-down minP per family, Bonferroni across families, decision rule
  6. positive controls (planted couplings) -> family-level power and MDE
  7. sensitivity: tie rule 'after', first half, second half
  8. descriptive tables
Writes outputs/results.json.  Any error stops the run.
"""
import json, os, sys, pathlib, hashlib, time, subprocess, platform
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import scipy
from scipy.spatial import ConvexHull
from scipy.stats import beta as _beta
from multiprocessing import Pool
import lib

T0 = time.time()
cfg = lib.load_cfg()
SMOKE = os.environ.get("INV8_SMOKE") == "1"   # pipeline check only; never used for results
if SMOKE:
    cfg["controls"]["Sigma_N_B"] = 60; cfg["controls"]["Sigma_N_B_hull"] = 4
    cfg["power"]["reps"] = 2; cfg["sensitivity"]["B"] = 20
NA, K = cfg["space"]["N_A"], cfg["space"]["K"]
os.makedirs("outputs", exist_ok=True)
def log(*a): print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)

# =================================================================== 1. objects
D = lib.load_data(cfg)
X0, C0, t = D["X"], D["C"], D["t"]
N = len(t); assert N == cfg["data"]["N_expected"]
P = lib.load_P(cfg)
V, A, b = P["V"], P["A"], P["b"]
GV = lib.graph_apsp(len(V), P["E"])
VOLP = 33693524850  # 7!·Vol(P) in (m_0..m_6) coordinates, from p128/certificate.json
assert json.load(open("p128/certificate.json"))["sum_normalized_volume_7!Vol"] == VOLP
hg = cfg["time"]["h_groups_for_tests"]


def build(X, C, tt, tie="before"):
    """All per-state objects and fixed time objects for one data set."""
    n = len(tt)
    m, j = lib.Phi_Psi(X, C, NA, tie)
    f = lib.fiber_size(m, NA, K)
    T = lib.tight(m, A, b)
    nF = T.sum(1); dimP = lib.face_dim(T, A)
    top, lam, car = lib.locate(m, V, P["T"])
    cmask = np.zeros((n, len(V)), bool)
    for i, cset in enumerate(car): cmask[i, list(cset)] = True
    dmin = np.where(cmask[:, None, :], GV[None, :, :].transpose(0, 2, 1), 10 ** 9).min(2)  # (n,79): dist from carrier(i) to v
    Dg = np.empty((n, n), dtype=np.int64)
    for k in range(n): Dg[:, k] = dmin[:, cmask[k]].min(1)
    phi = tt % cfg["time"]["phi_modulus"]; h = np.diff(tt)
    hc = np.full(len(h), -1)
    for ci, cl in enumerate(hg):
        lo, hi = (cl[0], cl[0]) if len(cl) == 1 else cl
        hc[(h >= lo) & (h <= hi)] = ci
    assert np.all(hc >= 0)
    # lag pair sets (time only)
    kmax, dtmax, minp = cfg["lags"]["k_max"], cfg["lags"]["dt_max_days"], cfg["lags"]["min_pairs_per_bin"]
    I, J = np.triu_indices(n, 1); s = (tt[J] - tt[I]) <= dtmax; I, J = I[s], J[s]; DT = tt[J] - tt[I]
    vals, cnt = np.unique(DT, return_counts=True); keep = vals[cnt >= minp]
    bi = np.searchsorted(keep, DT); okb = (bi < len(keep)) & (keep[np.minimum(bi, len(keep) - 1)] == DT)
    sv = J <= n - 2; Iv, Jv, DTv = I[sv], J[sv], DT[sv]
    valsv, cntv = np.unique(DTv, return_counts=True); keepv = valsv[cntv >= minp]
    biv = np.searchsorted(keepv, DTv); okv = (biv < len(keepv)) & (keepv[np.minimum(biv, len(keepv) - 1)] == DTv)
    return dict(n=n, m=m, j=j, f=f, T=T, nF=nF, dimP=dimP, top=top, car=car, Dg=Dg, cdim=np.array([len(c) - 1 for c in car]),
                bnd=(nF >= 1).astype(int), inner=(m[:, 1:7] == 0).any(1).astype(int),
                u=np.concatenate([X, C[:, None]], 1), X=X, C=C, t=tt, phi=phi, h=h, hc=hc,
                kmax=kmax, I=I[okb], J=J[okb], dtb=bi[okb], ndt=len(keep), dtkeep=keep,
                Iv=Iv[okv], Jv=Jv[okv], dtbv=biv[okv], ndtv=len(keepv), dtkeepv=keepv)


OBJ = build(X0, C0, t)
log("objects built")

# =================================================================== 2. statistics
FAM, TAIL = {}, {}
def R(name, fam, tail="upper"): FAM[name] = fam; TAIL[name] = tail


def stats(O, p):
    S = lambda k: O[k][p]
    m = S("m"); j = S("j"); f = S("f"); nF = S("nF"); dimP = S("dimP"); bnd = S("bnd"); inner = S("inner")
    T = O["T"][p]; u = O["u"][p]
    phi, hc, h = O["phi"], O["hc"], O["h"]; ph = phi[:-1]
    v = np.diff(m, axis=0); du = np.diff(u, axis=0)
    L1 = np.abs(v).sum(1); L2sq = (v * v).sum(1); L2 = np.sqrt(L2sq); Li = np.abs(v).max(1)
    rho = L2 / np.sqrt((du * du).sum(1)); rho1 = L1 / np.abs(du).sum(1)
    gd = O["Dg"][p[:-1], p[1:]]
    jj = lib.codes(j[:-1], j[1:])
    o = {}
    # ---------------- PHI
    o["PHI: MI(|F(m_n)|; phi_n)"] = lib.MI(nF, phi)
    o["PHI: MI(dim face_P(m_n); phi_n)"] = lib.MI(dimP, phi)
    o["PHI: sum_facets MI(tight_f(m_n); phi_n)"] = float(sum(lib.MI(T[:, k], phi) for k in range(T.shape[1]) if 0 < T[:, k].sum() < len(T)))
    mu = m.mean(0); Sig = np.cov(m.T, bias=True); SS = SD = 0.0
    for q in np.unique(phi):
        w = phi == q; Mq = m[w]
        SS += w.sum() * ((Mq.mean(0) - mu) ** 2).sum()
        if w.sum() > 1: SD += w.sum() * np.linalg.norm(np.cov(Mq.T, bias=True) - Sig)
    o["PHI: barycenter between-SS"] = SS
    o["PHI: scatter deviation sum n_phi*||S_phi - S||_F"] = SD
    o["PHI: MI(boundary_n; phi_n)"] = lib.MI(bnd, phi)
    o["PHI: MI(inner boundary_n; phi_n)"] = lib.MI(inner, phi)
    o["PHI: MI(j_n; phi_n)"] = lib.MI(j, phi)
    o["PHI: CMI(j_n+1; phi_n | j_n)"] = lib.CMI(j[1:], ph, j[:-1])
    o["PHI: MI(f_n; phi_n)"] = lib.MI(f, phi)
    o["PHI: CMI(f_n+1; phi_n | f_n)"] = lib.CMI(f[1:], ph, f[:-1])
    o["PHI: eta2(||v||_1; phi_n)"] = lib.eta2(L1, ph)
    o["PHI: CMI(||v||_1; phi_n | h)"] = lib.CMI(L1, ph, hc)
    o["PHI: eta2(skeleton dist; phi_n)"] = lib.eta2(gd, ph)
    o["PHI: eta2(rho; phi_n)"] = lib.eta2(rho, ph)
    o["PHI: CMI((j_n,j_n+1); phi_n | h)"] = lib.CMI(jj, ph, hc)
    # ---------------- H
    o["H: MI(|F(m_n+1)|; h_n+1)"] = lib.MI(nF[1:], hc)
    o["H: MI(dim face_P(m_n+1); h_n+1)"] = lib.MI(dimP[1:], hc)
    o["H: MI((bnd_n,bnd_n+1); h)"] = lib.MI(lib.codes(bnd[:-1], bnd[1:]), hc)
    o["H: MI((inner_n,inner_n+1); h)"] = lib.MI(lib.codes(inner[:-1], inner[1:]), hc)
    o["H: eta2(||v||_1; h)"] = lib.eta2(L1, hc)
    o["H: eta2(||v||_2; h)"] = lib.eta2(L2, hc)
    o["H: eta2(||v||_inf; h)"] = lib.eta2(Li, hc)
    o["H: MI(||v||_1; h)"] = lib.MI(L1, hc)
    o["H: MI(||v||_2^2; h)"] = lib.MI(L2sq, hc)
    o["H: MI(||v||_inf; h)"] = lib.MI(Li, hc)
    o["H: mean||v||_1(h=4) - mean||v||_1(h=3)"] = L1[h == 4].mean() - L1[h == 3].mean()
    o["H: mean||v||_1(h>=7) - mean||v||_1(h in {3,4})"] = L1[h >= 7].mean() - L1[(h == 3) | (h == 4)].mean()
    o["H: CMI(||v||_1; h | phi_n)"] = lib.CMI(L1, hc, ph)
    o["H: CMI(j_n+1; h | j_n)"] = lib.CMI(j[1:], hc, j[:-1])
    o["H: CMI((j_n,j_n+1); h | phi_n)"] = lib.CMI(jj, hc, ph)
    o["H: CMI(f_n+1; h | f_n)"] = lib.CMI(f[1:], hc, f[:-1])
    o["H: eta2(skeleton dist; h)"] = lib.eta2(gd, hc)
    o["H: MI(skeleton dist; h)"] = lib.MI(gd, hc)
    o["H: eta2(rho; h)"] = lib.eta2(rho, hc)
    o["H: eta2(rho1; h)"] = lib.eta2(rho1, hc)
    # ---------------- TRANS (order of states, no time)
    o["TRANS: MI(j_n+1; j_n)"] = lib.MI(j[1:], j[:-1])
    o["TRANS: MI(f_n+1; f_n)"] = lib.MI(f[1:], f[:-1])
    o["TRANS: MI(|F|_n+1; |F|_n)"] = lib.MI(nF[1:], nF[:-1])
    o["TRANS: MI(bnd_n+1; bnd_n)"] = lib.MI(bnd[1:], bnd[:-1])
    o["TRANS: MI(inner_n+1; inner_n)"] = lib.MI(inner[1:], inner[:-1])
    cd = O["cdim"][p]
    o["TRANS: MI(carrier dim_n+1; carrier dim_n)"] = lib.MI(cd[1:], cd[:-1])
    o["TRANS: eta2(||v||_1; (j_n,j_n+1))"] = lib.eta2(L1, jj)
    o["TRANS: eta2(rho; (j_n,j_n+1))"] = lib.eta2(rho, jj)
    o["TRANS: mean skeleton dist"] = float(gd.mean())
    o["TRANS: mean ||v||_1"] = float(L1.mean())
    nv = L2
    o["TRANS: mean cos(v_n, v_n+1)"] = float(np.mean((v[:-1] * v[1:]).sum(1) / (nv[:-1] * nv[1:])))
    # ---------------- lag curves (aggregated into chi2 statistics after the null is known)
    cur = {}
    cur["D1(k)"] = np.array([np.abs(m[k:] - m[:-k]).sum(1).mean() for k in range(1, O["kmax"] + 1)])
    d1 = np.abs(m[O["J"]] - m[O["I"]]).sum(1)
    cur["D1(dt)"] = np.bincount(O["dtb"], d1, O["ndt"]) / np.bincount(O["dtb"], minlength=O["ndt"])
    cur["cos(k)"] = np.array([np.mean((v[:-k] * v[k:]).sum(1) / (nv[:-k] * nv[k:])) for k in range(1, O["kmax"] + 1)])
    cv = (v[O["Iv"]] * v[O["Jv"]]).sum(1) / (nv[O["Iv"]] * nv[O["Jv"]])
    cur["cos(dt)"] = np.bincount(O["dtbv"], cv, O["ndtv"]) / np.bincount(O["dtbv"], minlength=O["ndtv"])
    return o, cur


o0, c0 = stats(OBJ, np.arange(N))
TWO_SIDED = {"H: mean||v||_1(h=4) - mean||v||_1(h=3)", "H: mean||v||_1(h>=7) - mean||v||_1(h in {3,4})",
             "TRANS: mean skeleton dist", "TRANS: mean ||v||_1", "TRANS: mean cos(v_n, v_n+1)"}
assert TWO_SIDED <= set(o0)
for k in o0:
    R(k, k.split(":")[0], "two" if k in TWO_SIDED else "upper")
for k in ["TRANS: chi2 D1(k)", "TRANS: chi2 cos(k)"]: R(k, "TRANS")
for k in ["H: chi2 D1(dt)", "H: chi2 cos(dt)"]: R(k, "H")
CURVE_KEY = {"D1(k)": "TRANS: chi2 D1(k)", "cos(k)": "TRANS: chi2 cos(k)", "D1(dt)": "H: chi2 D1(dt)", "cos(dt)": "H: chi2 cos(dt)"}

# =================================================================== 3. Sigma_N and rotations
B = cfg["controls"]["Sigma_N_B"]; Bh = cfg["controls"]["Sigma_N_B_hull"]
rng = np.random.default_rng(cfg["controls"]["seed"])
PERMS = np.stack([rng.permutation(N) for _ in range(B)])
perm_sha = hashlib.sha256(PERMS.astype(np.int32).tobytes()).hexdigest()


def _w_main(idx):
    return [stats(OBJ, PERMS[i]) for i in idx]


def _w_rot(rs):
    return [stats(OBJ, np.roll(np.arange(N), -r)) for r in rs]


def pmap(fn, items, nw=cfg["controls"]["workers"]):
    chunks = np.array_split(np.asarray(items), nw * 8)
    with Pool(nw) as pool:
        out = pool.map(fn, [c for c in chunks if len(c)])
    return [x for ch in out for x in ch]


res_null = pmap(_w_main, np.arange(B)); log("Sigma_N main done")
res_rot = pmap(_w_rot, np.arange(1, N)); log("rotations done")
names = list(o0) + list(CURVE_KEY.values())


def assemble(obs_o, obs_c, rows):
    Tm = np.array([[r[0][k] for k in o0] for r in rows])
    curves = {c: np.array([r[1][c] for r in rows]) for c in obs_c}
    cols = []; extra = {}; ms = {}
    for c, key in CURVE_KEY.items():
        Aq = curves[c]; mu = Aq.mean(0); sd = Aq.std(0, ddof=1); sd[sd == 0] = np.nan; ms[c] = (mu, sd)
        z = lambda x: float(np.nansum(((x - mu) / sd) ** 2))
        cols.append((z(obs_c[c]), np.array([z(a) for a in Aq])))
        extra[c] = dict(null_mean=np.nan_to_num(mu).tolist(), q005=np.quantile(Aq, .005, 0).tolist(),
                        q995=np.quantile(Aq, .995, 0).tolist(),
                        n_outside_99=int(((obs_c[c] < np.quantile(Aq, .005, 0)) | (obs_c[c] > np.quantile(Aq, .995, 0))).sum()))
    obs = np.array([obs_o[k] for k in o0] + [c[0] for c in cols])
    null = np.concatenate([Tm, np.stack([c[1] for c in cols], 1)], 1)
    return obs, null, extra, ms


obs, null, curve_extra, CURVE_MS = assemble(o0, c0, res_null)
assert np.all(np.isfinite(obs)) and np.all(np.isfinite(null)), "non-finite statistic in the main analysis"
obs_r, null_r, curve_extra_r, _ = assemble(o0, c0, res_rot)

# =================================================================== 4. PHI_HULL
def hull_stats(O, p):
    m = O["m"][p]; phi = O["phi"]; out = {}
    for q in range(7):
        Mq = m[phi == q]
        if len(Mq) == 0: continue
        T = lib.tight(Mq, A, b)
        out[f"PHI_HULL: #P-facets touched by E_phi (phi={q})"] = int(T.any(0).sum())
        if len(Mq) >= 9 and np.linalg.matrix_rank((Mq[:, :7] - Mq[0, :7]).astype(float)) == 7:
            try:
                hh = ConvexHull(Mq[:, :7].astype(float))
                out[f"PHI_HULL: vol(conv E_phi)/vol(P) (phi={q})"] = hh.volume * 5040 / VOLP
                out[f"PHI_HULL: #vertices conv(E_phi) (phi={q})"] = len(hh.vertices)
            except Exception:
                out[f"PHI_HULL: vol(conv E_phi)/vol(P) (phi={q})"] = 0.0
                out[f"PHI_HULL: #vertices conv(E_phi) (phi={q})"] = 0
        else:
            out[f"PHI_HULL: vol(conv E_phi)/vol(P) (phi={q})"] = 0.0
            out[f"PHI_HULL: #vertices conv(E_phi) (phi={q})"] = 0
    return out


ho = hull_stats(OBJ, np.arange(N))
def _w_hull(idx): return [hull_stats(OBJ, PERMS[i]) for i in idx]
res_h = pmap(_w_hull, np.arange(Bh)); log("PHI_HULL done")
hnames = list(ho)
for k in hnames: R(k, "PHI_HULL", "two")
obs_h = np.array([ho[k] for k in hnames]); null_h = np.array([[r.get(k, 0) for k in hnames] for r in res_h])

# =================================================================== 5. inference
def orient(obs_v, null_m, tails):
    """returns (obs', null') where larger = more extreme."""
    med = np.median(null_m, 0)
    two = np.array([tl == "two" for tl in tails])
    o = np.where(two, np.abs(obs_v - med), obs_v)
    nm = np.where(two[None, :], np.abs(null_m - med[None, :]), null_m)
    return o, nm


def raw_p(o, nm):
    return (1 + (nm >= o[None, :] - 1e-12 * np.maximum(1, np.abs(o[None, :]))).sum(0)) / (1 + len(nm))


def wy_minp(o, nm):
    """Westfall-Young step-down minP. Returns adjusted p (same order as columns)."""
    Bn = len(nm)
    # p-values of every null row relative to the null distribution (rank based)
    pnull = np.empty_like(nm, dtype=float)
    for s in range(nm.shape[1]):
        col = nm[:, s]; srt = np.sort(col)
        pnull[:, s] = (1 + (Bn - np.searchsorted(srt, col, side="left"))) / (1 + Bn)
    po = raw_p(o, nm)
    idx = np.argsort(po); adj = np.empty(len(po)); run = 0.0
    qmin = np.full(Bn, np.inf)
    # step-down: process from least to most significant to build successive minima
    succ = {}
    for k in range(len(idx) - 1, -1, -1):
        qmin = np.minimum(qmin, pnull[:, idx[k]]); succ[k] = qmin.copy()
    for k in range(len(idx)):
        a = (1 + (succ[k] <= po[idx[k]] + 1e-15).sum()) / (1 + Bn)
        run = max(run, a); adj[idx[k]] = min(1.0, run)
    return po, adj, pnull


def cp(k, n, conf=0.99):
    a = (1 - conf) / 2
    lo = 0.0 if k == 0 else _beta.ppf(a, k, n - k + 1); hi = 1.0 if k == n else _beta.ppf(1 - a, k + 1, n - k)
    return [float(lo), float(hi)]


alpha = cfg["inference"]["alpha_global"]; alpha_f = alpha / len(cfg["inference"]["families"])
STAT = {}
family_cols = {}
for fam in ["PHI", "H", "TRANS"]:
    cols = [i for i, k in enumerate(names) if FAM[k] == fam]; family_cols[fam] = cols
    o, nm = orient(obs[cols], null[:, cols], [TAIL[names[i]] for i in cols])
    po, adj, _ = wy_minp(o, nm)
    ro, rnm = orient(obs_r[cols], null_r[:, cols], [TAIL[names[i]] for i in cols])
    pr = raw_p(ro, rnm)
    prh = np.minimum(1, np.maximum.accumulate((len(pr) - np.arange(len(pr))) * np.sort(pr)))  # Holm
    prh_full = np.empty(len(pr)); prh_full[np.argsort(pr)] = prh
    for c, i in enumerate(cols):
        k = names[i]; nv = null[:, i]
        kk = int((nm[:, c] >= o[c] - 1e-12 * max(1, abs(o[c]))).sum())
        STAT[k] = dict(family=fam, tail=TAIL[k], observed=float(obs[i]),
                       null=dict(mean=float(nv.mean()), sd=float(nv.std(ddof=1)), q005=float(np.quantile(nv, .005)),
                                 median=float(np.median(nv)), q995=float(np.quantile(nv, .995)), min=float(nv.min()), max=float(nv.max())),
                       z=float((obs[i] - nv.mean()) / nv.std(ddof=1)) if nv.std() > 0 else 0.0,
                       excess=float(obs[i] - np.median(nv)),
                       p_raw=float(po[c]), p_raw_CP99=cp(kk, B), p_WY=float(adj[c]),
                       rotation=dict(p_raw=float(pr[c]), p_holm=float(prh_full[c]),
                                     invariant_by_construction=(fam == "TRANS")))
o, nm = orient(obs_h, null_h, [TAIL[k] for k in hnames]); po, adj, _ = wy_minp(o, nm)
for c, k in enumerate(hnames):
    nv = null_h[:, c]
    STAT[k] = dict(family="PHI_HULL", tail="two", observed=float(obs_h[c]),
                   null=dict(mean=float(nv.mean()), sd=float(nv.std(ddof=1)), q005=float(np.quantile(nv, .005)),
                             median=float(np.median(nv)), q995=float(np.quantile(nv, .995)), min=float(nv.min()), max=float(nv.max())),
                   z=float((obs_h[c] - nv.mean()) / nv.std(ddof=1)) if nv.std() > 0 else 0.0,
                   excess=float(obs_h[c] - np.median(nv)), p_raw=float(po[c]), p_WY=float(adj[c]), rotation=None)
FAMRES = {}
for fam in cfg["inference"]["families"]:
    ks = [k for k in STAT if STAT[k]["family"] == fam]
    mn = min(STAT[k]["p_WY"] for k in ks)
    FAMRES[fam] = dict(n_stats=len(ks), min_p_WY=mn, alpha_family=alpha_f, deviates=bool(mn <= alpha_f),
                       deviating=[k for k in ks if STAT[k]["p_WY"] <= alpha_f])
verdict = "A" if not any(FAMRES[f]["deviates"] for f in FAMRES) else "not A: " + ", ".join(f for f in FAMRES if FAMRES[f]["deviates"])
log("inference done:", verdict)

# =================================================================== 6. positive controls (power)
pw = cfg["power"]
fam_null = {}
for fam in ["PHI", "H", "TRANS"]:
    cols = family_cols[fam]
    o, nm = orient(obs[cols], null[:, cols], [TAIL[names[i]] for i in cols])
    _, _, pnull = wy_minp(o, nm)
    fam_null[fam] = (cols, np.median(null[:, cols], 0), np.sort(nm, 0), pnull.min(1))


def family_p(vec, fam):
    """single-step minP family-level p for a statistics vector (planted data), against the real Sigma_N null."""
    cols, med, srt, qmin = fam_null[fam]
    tails = [TAIL[names[i]] for i in cols]
    x = np.array([abs(vec[i] - med[c]) if tails[c] == "two" else vec[i] for c, i in enumerate(cols)])
    Bn = len(srt)
    ps = np.array([(1 + (Bn - np.searchsorted(srt[:, c], x[c] - 1e-12 * max(1, abs(x[c])), side="left"))) / (1 + Bn) for c in range(len(cols))])
    return (1 + (qmin <= ps.min() + 1e-15).sum()) / (1 + Bn)


def full_vec(O, p, nullc=None):
    so, sc = stats(O, p)
    vec = [so[k] for k in o0]
    for c, key in CURVE_KEY.items():
        mu, sd = CURVE_MS[c]
        vec.append(float(np.nansum(((sc[c] - mu) / sd) ** 2)))
    return np.array(vec)


SCORE = {"nF": OBJ["nF"], "j": OBJ["j"]}
def plant(kind, lam, seed):
    r = np.random.default_rng(seed); p = np.arange(N)
    phi, h = OBJ["phi"], OBJ["h"]
    if kind.startswith("PHI"):
        sc = SCORE["nF" if kind == "PHI_facets" else "j"]
        pos = np.sort(r.choice(N, int(round(lam * N)), replace=False))
        st = p[pos]
        st = st[np.lexsort((r.random(len(st)), -sc[st]))]                     # states by score desc (random ties)
        prio = np.where(phi[pos] == 2, 0, np.where(phi[pos] == 5, 2, 1))
        pos_sorted = pos[np.lexsort((r.random(len(pos)), prio))]
        p[pos_sorted] = st
        return p
    sel = np.where(h == 4)[0] if kind == "H_steps" else np.arange(N - 1)
    sel = np.sort(r.choice(sel, int(round(lam * len(sel))), replace=False))
    used = set()
    for n_ in sel:
        cand = r.choice(N, 40, replace=False)
        cand = [q for q in cand if abs(q - n_) > 2 and q not in used]
        if not cand: continue
        a = OBJ["m"][p[n_]]
        if kind == "H_steps":
            q = max(cand, key=lambda q: np.abs(OBJ["m"][p[q]] - a).sum())
        elif kind == "TRANS_cells":
            same = [q for q in cand if OBJ["j"][p[q]] == OBJ["j"][p[n_]]]
            if not same: continue
            q = same[0]
        else:  # TRANS_near: geometric proximity (an autonomous step operator in V_0)
            q = min(cand, key=lambda q: np.abs(OBJ["m"][p[q]] - a).sum())
        p[n_ + 1], p[q] = p[q], p[n_ + 1]; used.add(n_ + 1)
    return p


PLANTS = [("PHI_facets", "PHI"), ("PHI_cells", "PHI"), ("H_steps", "H"), ("TRANS_cells", "TRANS"), ("TRANS_near", "TRANS")]
jobs = [(kind, fam, lam, pw["seed"] * 100000 + ki * 10000 + li * 1000 + rep)
        for ki, (kind, fam) in enumerate(PLANTS) for li, lam in enumerate(pw["lambdas"]) for rep in range(pw["reps"])]
def _w_power(js):
    out = []
    for kind, fam, lam, sd in js:
        p = plant(kind, float(lam), int(sd))
        assert sorted(p.tolist()) == list(range(N))
        vec = full_vec(OBJ, p)
        out.append((kind, fam, float(lam), {F: family_p(vec, F) for F in ["PHI", "H", "TRANS"]}))
    return out
chunks = [jobs[i::cfg["controls"]["workers"] * 8] for i in range(cfg["controls"]["workers"] * 8)]
with Pool(cfg["controls"]["workers"]) as pool:
    pres = [x for ch in pool.map(_w_power, chunks) for x in ch]
POWER = {}
for kind, fam in PLANTS:
    POWER[kind] = dict(target_family=fam, lambdas=pw["lambdas"], power={}, cross_family_rejection={})
    for lam in pw["lambdas"]:
        rows = [r for r in pres if r[0] == kind and r[2] == lam]
        POWER[kind]["power"][str(lam)] = float(np.mean([r[3][fam] <= alpha_f for r in rows]))
        POWER[kind]["cross_family_rejection"][str(lam)] = {F: float(np.mean([r[3][F] <= alpha_f for r in rows])) for F in ["PHI", "H", "TRANS"]}
    hit = [lam for lam in pw["lambdas"] if POWER[kind]["power"][str(lam)] >= 0.8]
    POWER[kind]["MDE_lambda_power80"] = hit[0] if hit else None
log("power done")

# =================================================================== 7. sensitivity
def run_variant(name):
    if name == "tie_rule_after":
        O = build(X0, C0, t, tie="after")
    else:
        half = N // 2; sl = slice(0, half) if name == "first_half" else slice(half, N)
        O = build(X0[sl], C0[sl], t[sl])
    r = np.random.default_rng(cfg["controls"]["seed"] + 1)
    Bs = cfg["sensitivity"]["B"]; n = O["n"]
    oo, cc = stats(O, np.arange(n))
    rows = [stats(O, r.permutation(n)) for _ in range(Bs)]
    out = {}
    undefined = sorted(k for k in o0 if not np.isfinite(oo[k]))   # e.g. no h>=7 interval in the subset
    out["_undefined_statistics"] = undefined
    for fam in ["PHI", "H", "TRANS"]:
        ks = [k for k in o0 if FAM[k] == fam and k not in undefined]
        ov = np.array([oo[k] for k in ks]); nm_ = np.array([[rw[0][k] for k in ks] for rw in rows])
        assert np.all(np.isfinite(nm_)), "non-finite null value"
        o_, n_ = orient(ov, nm_, [TAIL[k] for k in ks]); po_, adj_, _ = wy_minp(o_, n_)
        out[fam] = dict(min_p_WY=float(adj_.min()), deviates=bool(adj_.min() <= alpha_f),
                        smallest=[(ks[i], float(po_[i]), float(adj_[i])) for i in np.argsort(po_)[:3]])
    return name, out
with Pool(3) as pool:
    SENS = dict(pool.map(run_variant, cfg["sensitivity"]["variants"]))
log("sensitivity done")

# =================================================================== 8. descriptive
O = OBJ; m, j, f, phi, h = O["m"], O["j"], O["f"], O["phi"], O["h"]
v = np.diff(m, axis=0); L1 = np.abs(v).sum(1); L2sq = (v * v).sum(1); Li = np.abs(v).max(1)
du = np.diff(O["u"], axis=0); rho = np.sqrt(L2sq) / np.sqrt((du * du).sum(1)); gd = O["Dg"][np.arange(N - 1), np.arange(1, N)]
def ctab(a, g):
    ra = sorted(set(np.asarray(a).tolist())); cg = sorted(set(np.asarray(g).tolist()))
    return dict(rows=ra, cols=cg, counts=[[int(np.sum((a == x) & (g == y))) for y in cg] for x in ra])
def dist(a): return {str(k): int(c) for k, c in zip(*np.unique(a, return_counts=True))}
desc = {}
desc["phi_counts"] = dist(phi); desc["h_counts"] = dist(h); desc["phi_x_h"] = ctab(phi[:-1], h)
desc["nF_by_phi"] = ctab(O["nF"], phi); desc["dimP_by_phi"] = ctab(O["dimP"], phi)
desc["nF_next_by_h"] = ctab(O["nF"][1:], h); desc["dimP_next_by_h"] = ctab(O["dimP"][1:], h)
desc["facet_tight_frequency"] = O["T"].sum(0).tolist()
desc["facet_tight_frequency_by_phi"] = {str(q): O["T"][phi == q].sum(0).tolist() for q in np.unique(phi)}
desc["boundary"] = dict(interior=int((O["nF"] == 0).sum()), boundary=int((O["nF"] >= 1).sum()), inner=int(O["inner"].sum()),
                        inner_and_boundary=int(((O["inner"] == 1) & (O["nF"] >= 1)).sum()))
for nm_, s in [("bnd", O["bnd"]), ("inner", O["inner"])]:
    desc[f"{nm_}_transitions"] = {f"{a}{c}": int(np.sum((s[:-1] == a) & (s[1:] == c))) for a in (0, 1) for c in (0, 1)}
    desc[f"{nm_}_transitions_by_h"] = {str(hv): {f"{a}{c}": int(np.sum((s[:-1] == a) & (s[1:] == c) & (h == hv))) for a in (0, 1) for c in (0, 1)} for hv in np.unique(h)}
    runs = np.diff(np.flatnonzero(np.diff(np.r_[-1, s, -1]) != 0)); desc[f"{nm_}_max_run"] = int(runs.max())
E = {}
for q in np.unique(phi):
    Mq = m[phi == q]; mu = Mq.mean(0); Sq = np.cov(Mq.T, bias=True) if len(Mq) > 1 else np.zeros((8, 8))
    E[str(q)] = dict(n=int(len(Mq)), barycenter=mu.tolist(), scatter=Sq.tolist(), eig=np.linalg.eigvalsh(Sq)[::-1].tolist(),
                     affine_dim=int(np.linalg.matrix_rank((Mq - Mq[0]).astype(float))) if len(Mq) > 1 else 0,
                     P_vertices_in_E=int(sum(any((V[i] == x).all() for x in Mq) for i in range(len(V)))),
                     **{k.split(": ")[1].split(" (")[0]: ho[k] for k in ho if k.endswith(f"(phi={q})")})
desc["E_phi"] = E
desc["norms_by_exact_h"] = {str(hv): dict(n=int((h == hv).sum()), L1=dist(L1[h == hv]), L2sq=dist(L2sq[h == hv]), Linf=dist(Li[h == hv]),
                            mean_L1=float(L1[h == hv].mean()), mean_L2=float(np.sqrt(L2sq[h == hv]).mean()), mean_Linf=float(Li[h == hv].mean()))
                            for hv in np.unique(h)}
desc["norms_h_ge7"] = dict(n=int((h >= 7).sum()), L1=L1[h >= 7].tolist(), L2sq=L2sq[h >= 7].tolist(), Linf=Li[h >= 7].tolist())
desc["skeleton_dist_by_h"] = {str(hv): dist(gd[h == hv]) for hv in np.unique(h)}
desc["skeleton_dist"] = dist(gd); desc["carrier_dim"] = dist(np.array([len(c) - 1 for c in O["car"]]))
desc["j_counts"] = dist(j); desc["j_by_phi"] = ctab(j, phi)
desc["j_transitions_by_exact_h"] = {str(hv): [[int(np.sum((j[:-1] == a) & (j[1:] == c) & (h == hv))) for c in range(7)] for a in range(7)] for hv in np.unique(h)}
desc["rho_by_h"] = {str(hv): dict(n=int((h == hv).sum()), mean=float(rho[h == hv].mean()), median=float(np.median(rho[h == hv])),
                    min=float(rho[h == hv].min()), max=float(rho[h == hv].max())) for hv in np.unique(h)}
desc["rho_by_jj"] = {f"{a}->{c}": dict(n=int(w.sum()), mean=float(rho[w].mean())) for a in range(7) for c in range(7)
                     for w in [(j[:-1] == a) & (j[1:] == c)] if w.sum() > 0}
desc["cell_singular_values"] = {str(c): np.linalg.svd(lib.cell_matrix(c).astype(float), compute_uv=False).tolist() for c in range(7)}
desc["f_counts"] = dist(f); desc["f_next_given_f"] = ctab(f[1:], f[:-1])
desc["f_next_given_f_by_phi"] = {str(q): ctab(f[1:][phi[:-1] == q], f[:-1][phi[:-1] == q]) for q in np.unique(phi)}
desc["f1_by_inner"] = {"C_in_x": [int(((f == 1) & (O["inner"] == 1)).sum()), int(O["inner"].sum())],
                       "C_not_in_x": [int(((f == 1) & (O["inner"] == 0)).sum()), int((O["inner"] == 0).sum())]}
desc["curves_observed"] = {k: np.nan_to_num(c).tolist() for k, c in c0.items()}
desc["curve_axes"] = {"D1(k)": list(range(1, O["kmax"] + 1)), "cos(k)": list(range(1, O["kmax"] + 1)),
                      "D1(dt)": O["dtkeep"].tolist(), "cos(dt)": O["dtkeepv"].tolist()}
desc["curves_SigmaN"] = curve_extra; desc["curves_rotation"] = curve_extra_r
desc["cramers_v"] = {"j_vs_phi": lib.cramers_v(j, phi), "nF_vs_phi": lib.cramers_v(O["nF"], phi),
                     "jj_vs_h": lib.cramers_v(lib.codes(j[:-1], j[1:]), O["hc"]), "phi_vs_h": lib.cramers_v(phi[:-1], O["hc"])}

def git_head():
    try: return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except Exception: return None
out = dict(meta=dict(config_sha256=hashlib.sha256(open("config.json", "rb").read()).hexdigest(),
                     spec_sha256=hashlib.sha256(open("SPEC.md", "rb").read()).hexdigest(),
                     data_csv_sha256=D["csv_sha256"], git_head_at_run=git_head(), python=platform.python_version(),
                     numpy=np.__version__, scipy=scipy.__version__, N=N, date_first=D["dates"][0], date_last=D["dates"][-1],
                     B=B, B_hull=Bh, seed=cfg["controls"]["seed"], permutations_sha256=perm_sha, n_rotations=N - 1,
                     alpha_global=alpha, alpha_family=alpha_f, runtime_s=time.time() - T0),
           statistics=STAT, families=FAMRES, verdict=verdict, power=POWER, sensitivity=SENS, descriptive=desc)
json.dump(out, open("outputs/results_SMOKE.json" if SMOKE else "outputs/results.json", "w"), indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
log("VERDICT:", verdict); log(json.dumps(FAMRES, indent=1))
