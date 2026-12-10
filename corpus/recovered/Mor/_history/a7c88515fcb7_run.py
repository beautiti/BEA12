"""Investigation 8: is the time coordinate t_n coupled to the state (x_n, C_n)?

Computes every quantity in sections 3a-3c on the S11 observation sequence, the
same quantities under the time-preserving permutation control Sigma_N (seeded)
and under the supplementary rotation control, and applies the decision rule of
section 4.  Writes outputs/results.json.  Any error stops the run.
"""
import json, os, sys, pathlib, hashlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import lib

T0 = time.time()
cfg = lib.load_cfg()
cfg_sha = hashlib.sha256(open("config.json", "rb").read()).hexdigest()
NA, K = cfg["space"]["N_A"], cfg["space"]["K"]
os.makedirs("outputs", exist_ok=True)

# ------------------------------------------------------------------ objects
X, C, t, ids, dates = lib.load_data(cfg)
N = len(t)
assert N == 1749 and np.all(np.diff(t) > 0)
m, j = lib.Phi_Psi(X, C, NA, cfg["space"]["Psi_tie_rule"])
f = lib.fiber_size(m, NA, K)
phi = t % cfg["time"]["phi_modulus"]
h = np.diff(t)                                   # h[n] = h_{n+1} = t_{n+1} - t_n
def hclass(hv):
    out = np.full(len(hv), -1)
    for ci, cl in enumerate(cfg["time"]["h_classes"]):
        lo, hi = (cl[0], cl[0]) if len(cl) == 1 else cl
        out[(hv >= lo) & (hv <= hi)] = ci
    assert np.all(out >= 0)
    return out
hc = hclass(h)
HC_LABEL = ["h=%d" % c[0] if len(c) == 1 else "h>=%d" % c[0] for c in cfg["time"]["h_classes"]]

AQ, bQ = lib.Q_H()
P = lib.load_P128(cfg)
cr_name = cfg["contraction_ratio"]

# fixed (time-only) pair index sets for lag curves
kmax, dtmax, minp = cfg["lags"]["k_max"], cfg["lags"]["dt_max_days"], cfg["lags"]["min_pairs_per_bin"]
pk = [(np.arange(N - k), np.arange(k, N)) for k in range(1, kmax + 1)]
I, J = np.triu_indices(N, 1)
sel = (t[J] - t[I]) <= dtmax
I, J = I[sel], J[sel]
DT = t[J] - t[I]
dt_vals, dt_cnt = np.unique(DT, return_counts=True)
dt_keep = dt_vals[dt_cnt >= minp]
dt_bin = np.searchsorted(dt_keep, DT); dt_ok = (dt_bin < len(dt_keep)) & (dt_keep[np.minimum(dt_bin, len(dt_keep) - 1)] == DT)
# step-pair sets (v_n, v_n') with n' <= N-2
selv = J <= N - 2
Iv, Jv, DTv = I[selv], J[selv], DT[selv]
dtv_vals, dtv_cnt = np.unique(DTv, return_counts=True)
dtv_keep = dtv_vals[dtv_cnt >= minp]
dtv_bin = np.searchsorted(dtv_keep, DTv); dtv_ok = (dtv_bin < len(dtv_keep)) & (dtv_keep[np.minimum(dtv_bin, len(dtv_keep) - 1)] == DTv)

if "V" in P and "E" in P and P["rule"] == "nearest_vertex_L1":
    GD = lib.graph_apsp(len(P["V"]), P["E"])

# ------------------------------------------------------------------ per-state derived arrays (permuted together)
nF = (m == 0).sum(1)                              # |F(m)| on Q (8 facets m_i >= 0)
zp = ((m == 0) * (1 << np.arange(8))).sum(1)      # facet pattern
inner = (m[:, 1:7] == 0).any(1).astype(int)       # C in x
bnd = (nF >= 1).astype(int)
STATE = dict(m=m, j=j, f=f, nF=nF, zp=zp, inner=inner, bnd=bnd, X=X, C=C)
if "A" in P:
    T128, dim128 = lib.face_dim(m, P["A"], P["b"])
    STATE["nF128"] = T128.sum(1); STATE["dim128"] = dim128
if "V" in P and P["rule"] == "nearest_vertex_L1":
    STATE["vtx"] = np.argmin(np.abs(m[:, None, :] - P["V"][None]).sum(2), axis=1)

TAIL = {}
FAMILY = {}
def reg(name, fam, tail="upper"):
    TAIL[name] = tail; FAMILY[name] = fam


def stats(p):
    """p: state order (index array).  Times (phi, h, hc) are fixed."""
    S = {k: v[p] for k, v in STATE.items()}
    M = S["m"]; v = np.diff(M, axis=0)
    L1 = np.abs(v).sum(1); L2sq = (v * v).sum(1); Li = np.abs(v).max(1)
    L2 = np.sqrt(L2sq)
    ph_n = phi[:-1]
    o = {}
    # --- 3a: facets / faces / boundary, single state vs phi; state n vs h_{n+1}
    o["phi:MI(|F|;phi)"] = lib.MI(S["nF"], phi)
    o["phi:MI(facet pattern;phi)"] = lib.MI(S["zp"], phi)
    o["phi:MI(boundary;phi)"] = lib.MI(S["bnd"], phi)
    o["phi:MI(inner boundary C in x;phi)"] = lib.MI(S["inner"], phi)
    o["h:MI(|F_n|;h_n+1)"] = lib.MI(S["nF"][:-1], hc)
    o["h:MI((bnd_n,bnd_n+1);h)"] = lib.MI(lib._codes(S["bnd"][:-1], S["bnd"][1:]), hc)
    o["h:MI((inner_n,inner_n+1);h)"] = lib.MI(lib._codes(S["inner"][:-1], S["inner"][1:]), hc)
    mu = M.mean(0); SS = 0.0; SD = 0.0
    Sig = np.cov(M.T, bias=True)
    for q in np.unique(phi):
        w = phi == q; Mq = M[w]
        SS += w.sum() * ((Mq.mean(0) - mu) ** 2).sum()
        if w.sum() > 1:
            SD += w.sum() * np.linalg.norm(np.cov(Mq.T, bias=True) - Sig)
    o["phi:barycenter between-SS"] = SS
    o["phi:scatter deviation sum n_phi*||S_phi-S||_F"] = SD
    # --- 3b: step norms vs h and phi
    o["h:eta2(L1;h)"] = lib.eta2(L1, hc)
    o["h:eta2(L2;h)"] = lib.eta2(L2, hc)
    o["h:eta2(Linf;h)"] = lib.eta2(Li, hc)
    o["h:MI(L1;h)"] = lib.MI(L1, hc)
    o["h:MI(L2^2;h)"] = lib.MI(L2sq, hc)
    o["h:MI(Linf;h)"] = lib.MI(Li, hc)
    o["h:|mean L1(h=3) - mean L1(h=4)|"] = abs(L1[h == 3].mean() - L1[h == 4].mean())
    o["h:|mean L1(h>=7) - mean L1(all)|"] = abs(L1[h >= 7].mean() - L1.mean())
    o["phi:eta2(L1;phi_n)"] = lib.eta2(L1, ph_n)
    o["phi|h:CMI(L1;phi_n|h)"] = lib.CMI(L1, ph_n, hc)
    o["h|phi:CMI(L1;h|phi_n)"] = lib.CMI(L1, hc, ph_n)
    # --- 3c: PL cells j, fibers f
    o["phi:MI(j;phi)"] = lib.MI(S["j"], phi)
    o["phi:MI(f;phi)"] = lib.MI(S["f"], phi)
    o["h:CMI(j_n+1;h|j_n)"] = lib.CMI(S["j"][1:], hc, S["j"][:-1])
    o["phi:CMI(j_n+1;phi_n|j_n)"] = lib.CMI(S["j"][1:], ph_n, S["j"][:-1])
    o["h|phi:CMI((j_n,j_n+1);h|phi_n)"] = lib.CMI(lib._codes(S["j"][:-1], S["j"][1:]), hc, ph_n)
    o["phi|h:CMI((j_n,j_n+1);phi_n|h)"] = lib.CMI(lib._codes(S["j"][:-1], S["j"][1:]), ph_n, hc)
    o["h:CMI(f_n+1;h|f_n)"] = lib.CMI(S["f"][1:], hc, S["f"][:-1])
    o["phi:CMI(f_n+1;phi_n|f_n)"] = lib.CMI(S["f"][1:], ph_n, S["f"][:-1])
    # --- transition (order) dependence
    o["trans:MI(j_n+1;j_n)"] = lib.MI(S["j"][1:], S["j"][:-1])
    o["trans:MI(f_n+1;f_n)"] = lib.MI(S["f"][1:], S["f"][:-1])
    o["trans:MI(|F_n+1|;|F_n|)"] = lib.MI(S["nF"][1:], S["nF"][:-1])
    o["trans:MI(bnd_n+1;bnd_n)"] = lib.MI(S["bnd"][1:], S["bnd"][:-1])
    o["trans:MI(inner_n+1;inner_n)"] = lib.MI(S["inner"][1:], S["inner"][:-1])
    o["trans:eta2(L1;(j_n,j_n+1))"] = lib.eta2(L1, lib._codes(S["j"][:-1], S["j"][1:]))
    nv = np.sqrt(L2sq)
    cos1 = (v[:-1] * v[1:]).sum(1) / (nv[:-1] * nv[1:])
    o["trans:mean cos(v_n,v_n+1)"] = float(np.nanmean(cos1))
    # --- P128 hooks
    if "nF128" in S:
        o["phi:MI(|F128|;phi)"] = lib.MI(S["nF128"], phi)
        o["phi:MI(dim128;phi)"] = lib.MI(S["dim128"], phi)
        o["h:MI(|F128_n|;h)"] = lib.MI(S["nF128"][:-1], hc)
    if "vtx" in S and "E" in P:
        gd = GD[S["vtx"][:-1], S["vtx"][1:]]
        o["h:eta2(graph dist;h)"] = lib.eta2(gd, hc)
        o["phi:eta2(graph dist;phi_n)"] = lib.eta2(gd, ph_n)
        o["trans:MI(vtx_n+1;vtx_n)"] = lib.MI(S["vtx"][1:], S["vtx"][:-1])
    if cr_name:
        r = lib.CONTRACTION_REGISTRY[cr_name](S["X"], S["C"], M)
        ok = ~np.isnan(r)
        o["h:eta2(contraction;h)"] = lib.eta2(r[ok], hc[ok])
        o["trans:eta2(contraction;(j_n,j_n+1))"] = lib.eta2(r[ok], lib._codes(S["j"][:-1], S["j"][1:])[ok])
    # --- lag curves
    curves = {}
    curves["D1(k)"] = np.array([np.abs(M[b] - M[a]).sum(1).mean() for a, b in pk])
    d1 = np.abs(M[J] - M[I]).sum(1)
    curves["D1(dt)"] = np.bincount(dt_bin[dt_ok], d1[dt_ok], len(dt_keep)) / np.bincount(dt_bin[dt_ok], minlength=len(dt_keep))
    cosk = []
    for k in range(1, kmax + 1):
        a = np.arange(N - 1 - k); b = a + k
        cosk.append(np.nanmean((v[a] * v[b]).sum(1) / (nv[a] * nv[b])))
    curves["cos(k)"] = np.array(cosk)
    cv = (v[Iv] * v[Jv]).sum(1) / (nv[Iv] * nv[Jv])
    okc = dtv_ok & ~np.isnan(cv)
    curves["cos(dt)"] = np.bincount(dtv_bin[okc], cv[okc], len(dtv_keep)) / np.bincount(dtv_bin[okc], minlength=len(dtv_keep))
    return o, curves


for nm in ["phi:MI(|F|;phi)", "phi:MI(facet pattern;phi)", "phi:MI(boundary;phi)", "phi:MI(inner boundary C in x;phi)",
           "phi:barycenter between-SS", "phi:scatter deviation sum n_phi*||S_phi-S||_F", "phi:eta2(L1;phi_n)",
           "phi|h:CMI(L1;phi_n|h)", "phi:MI(j;phi)", "phi:MI(f;phi)", "phi:CMI(j_n+1;phi_n|j_n)",
           "phi|h:CMI((j_n,j_n+1);phi_n|h)", "phi:CMI(f_n+1;phi_n|f_n)", "phi:MI(|F128|;phi)", "phi:MI(dim128;phi)",
           "phi:eta2(graph dist;phi_n)"]:
    reg(nm, "phi")
for nm in ["h:MI(|F_n|;h_n+1)", "h:MI((bnd_n,bnd_n+1);h)", "h:MI((inner_n,inner_n+1);h)", "h:eta2(L1;h)", "h:eta2(L2;h)",
           "h:eta2(Linf;h)", "h:MI(L1;h)", "h:MI(L2^2;h)", "h:MI(Linf;h)", "h:|mean L1(h=3) - mean L1(h=4)|",
           "h:|mean L1(h>=7) - mean L1(all)|", "h|phi:CMI(L1;h|phi_n)", "h:CMI(j_n+1;h|j_n)",
           "h|phi:CMI((j_n,j_n+1);h|phi_n)", "h:CMI(f_n+1;h|f_n)", "h:MI(|F128_n|;h)", "h:eta2(graph dist;h)",
           "h:eta2(contraction;h)"]:
    reg(nm, "h")
for nm in ["trans:MI(j_n+1;j_n)", "trans:MI(f_n+1;f_n)", "trans:MI(|F_n+1|;|F_n|)", "trans:MI(bnd_n+1;bnd_n)",
           "trans:MI(inner_n+1;inner_n)", "trans:eta2(L1;(j_n,j_n+1))", "trans:MI(vtx_n+1;vtx_n)",
           "trans:eta2(contraction;(j_n,j_n+1))"]:
    reg(nm, "trans")
reg("trans:mean cos(v_n,v_n+1)", "trans", "two")
for nm, fam in [("lag:chi2 D1(dt)", "h"), ("lag:chi2 cos(dt)", "h"), ("lag:chi2 D1(k)", "trans"), ("lag:chi2 cos(k)", "trans")]:
    reg(nm, fam)

# ------------------------------------------------------------------ observed + controls
ident = np.arange(N)
obs, obs_c = stats(ident)
B = cfg["controls"]["Sigma_N_permutations"]
rng = np.random.default_rng(cfg["controls"]["seed"])
perm_hash = hashlib.sha256()
null = {k: [] for k in obs}; null_c = {k: [] for k in obs_c}
for b in range(B):
    p = rng.permutation(N); perm_hash.update(p.astype(np.int32).tobytes())
    o, c = stats(p)
    for k in o: null[k].append(o[k])
    for k in c: null_c[k].append(c[k])
rot = {k: [] for k in obs}; rot_c = {k: [] for k in obs_c}
for r in range(1, N):
    o, c = stats(np.roll(ident, -r))
    for k in o: rot[k].append(o[k])
    for k in c: rot_c[k].append(c[k])
print(f"controls done in {time.time() - T0:.0f}s", flush=True)


def chi2_curves(obs_curve, nullcurves):
    A = np.array(nullcurves); mu = A.mean(0); sd = A.std(0, ddof=1); sd[sd == 0] = np.nan
    z = lambda x: np.nansum(((x - mu) / sd) ** 2)
    lo, hi = np.quantile(A, 0.005, axis=0), np.quantile(A, 0.995, axis=0)
    return z(obs_curve), [z(a) for a in A], mu, sd, lo, hi


curve_out = {}
for ctrl, NC, store in [("Sigma_N", null_c, null), ("rotation", rot_c, rot)]:
    for cname in obs_c:
        zo, zn, mu, sd, lo, hi = chi2_curves(obs_c[cname], NC[cname])
        key = "lag:chi2 " + cname
        if ctrl == "Sigma_N":
            obs[key] = zo
        store[key] = zn
        curve_out.setdefault(cname, {})[ctrl] = dict(null_mean=mu.tolist(), null_sd=np.nan_to_num(sd).tolist(),
            q005=lo.tolist(), q995=hi.tolist(), n_outside_99=int(((obs_c[cname] < lo) | (obs_c[cname] > hi)).sum()))
    # rotation chi2 needs its own observed value relative to rotation null
for cname in obs_c:
    zo, *_ = chi2_curves(obs_c[cname], rot_c[cname])
    curve_out[cname]["rotation_obs_chi2"] = zo


def pval(o, arr, tail):
    a = np.asarray(arr, float); n = len(a)
    up = (1 + np.sum(a >= o - 1e-12 * max(1, abs(o)))) / (1 + n)
    if tail == "upper":
        return float(up)
    lo = (1 + np.sum(a <= o + 1e-12 * max(1, abs(o)))) / (1 + n)
    return float(min(1.0, 2 * min(up, lo)))


def holm(pd):
    ks = sorted(pd, key=lambda k: pd[k]); n = len(ks); out = {}; run = 0
    for i, k in enumerate(ks):
        run = max(run, min(1.0, (n - i) * pd[k])); out[k] = run
    return out


ROT_INVARIANT = {k for k in obs if k.startswith("trans:") or k in ("lag:chi2 D1(k)", "lag:chi2 cos(k)")}
res = {}
pS = {}; pR = {}
for k in obs:
    if k not in TAIL:
        raise SystemExit(f"unregistered statistic {k}")
    a = np.asarray(null[k], float)
    pS[k] = pval(obs[k], a, TAIL[k])
    ro = curve_out[k.split(" ", 1)[1]]["rotation_obs_chi2"] if k.startswith("lag:") else obs[k]
    pR[k] = pval(ro, rot[k], TAIL[k])
    res[k] = dict(family=FAMILY[k], tail=TAIL[k], observed=float(obs[k]),
                  SigmaN=dict(min=float(a.min()), q005=float(np.quantile(a, .005)), median=float(np.median(a)),
                              q995=float(np.quantile(a, .995)), max=float(a.max()), p=pS[k]),
                  rotation=dict(min=float(np.min(rot[k])), median=float(np.median(rot[k])), max=float(np.max(rot[k])),
                                p=pR[k], invariant_by_construction=k in ROT_INVARIANT))
hS = holm(pS)
hR = holm({k: v for k, v in pR.items() if k not in ROT_INVARIANT})
alpha = cfg["decision"]["alpha"]
for k in res:
    res[k]["SigmaN"]["p_holm"] = hS[k]; res[k]["SigmaN"]["deviates"] = bool(hS[k] <= alpha)
    res[k]["SigmaN"]["outside_range"] = bool(obs[k] > res[k]["SigmaN"]["max"] or obs[k] < res[k]["SigmaN"]["min"])
    if k in hR:
        res[k]["rotation"]["p_holm"] = hR[k]; res[k]["rotation"]["deviates"] = bool(hR[k] <= alpha)

dev = {fam: sorted(k for k in res if res[k]["family"] == fam and res[k]["SigmaN"]["deviates"]) for fam in ("phi", "h", "trans")}
devR = {fam: sorted(k for k in res if res[k]["family"] == fam and res[k]["rotation"].get("deviates")) for fam in ("phi", "h")}
if not dev["phi"] and not dev["h"]:
    verdict = "A"
else:
    verdict = "B/C"

# ------------------------------------------------------------------ descriptive tables (observed only)
def table(a, g, ga=None, gb=None):
    ga = sorted(set(np.asarray(a).tolist())) if ga is None else ga
    gb = sorted(set(np.asarray(g).tolist())) if gb is None else gb
    return dict(rows=ga, cols=gb, counts=[[int(np.sum((a == x) & (g == y))) for y in gb] for x in ga])

v = np.diff(m, axis=0); L1 = np.abs(v).sum(1); L2sq = (v * v).sum(1); Li = np.abs(v).max(1)
desc = {}
desc["phi_x_h"] = table(phi[:-1], h)
desc["phi_counts"] = {int(q): int((phi == q).sum()) for q in np.unique(phi)}
desc["h_counts"] = {int(q): int((h == q).sum()) for q in np.unique(h)}
desc["nF_by_phi"] = table(nF, phi); desc["dimQ_by_phi"] = table(7 - nF, phi)
desc["nF_n_by_hclass"] = table(nF[:-1], hc, gb=list(range(len(HC_LABEL))))
desc["facet_zero_counts_by_coord_and_phi"] = {int(q): (m[phi == q] == 0).sum(0).tolist() for q in np.unique(phi)}
desc["boundary_interior_inner"] = dict(interior=int((nF == 0).sum()), boundary=int((nF >= 1).sum()), inner=int(inner.sum()))
desc["bnd_transitions"] = {f"{a}{b}": int(np.sum((bnd[:-1] == a) & (bnd[1:] == b))) for a in (0, 1) for b in (0, 1)}
desc["inner_transitions"] = {f"{a}{b}": int(np.sum((inner[:-1] == a) & (inner[1:] == b))) for a in (0, 1) for b in (0, 1)}
desc["bnd_transitions_by_hclass"] = {HC_LABEL[c]: {f"{a}{b}": int(np.sum((bnd[:-1] == a) & (bnd[1:] == b) & (hc == c))) for a in (0, 1) for b in (0, 1)} for c in range(len(HC_LABEL))}
bary = {}
for q in np.unique(phi):
    Mq = m[phi == q].astype(float); mu = Mq.mean(0)
    Sq = np.cov(Mq.T, bias=True) if len(Mq) > 1 else np.zeros((8, 8))
    ev = np.linalg.eigvalsh(Sq)[::-1]
    bary[int(q)] = dict(n=int(len(Mq)), barycenter=mu.tolist(), scatter_trace=float(np.trace(Sq)),
                        scatter_eigenvalues=ev.tolist(), affine_dim=int(np.linalg.matrix_rank(Mq - mu)) if len(Mq) > 1 else 0,
                        zero_facets_in_conv=[int(i) for i in range(8) if np.all(Mq[:, i] == 0)])
desc["E_phi"] = bary
desc["norms_by_hclass"] = {}
for c, lab in enumerate(HC_LABEL):
    w = hc == c
    if w.sum() == 0: continue
    desc["norms_by_hclass"][lab] = dict(n=int(w.sum()),
        L1=dict(zip(*[x.tolist() for x in np.unique(L1[w], return_counts=True)])),
        L2sq=dict(zip(*[x.tolist() for x in np.unique(L2sq[w], return_counts=True)])),
        Linf=dict(zip(*[x.tolist() for x in np.unique(Li[w], return_counts=True)])),
        mean_L1=float(L1[w].mean()), mean_L2=float(np.sqrt(L2sq[w]).mean()), mean_Linf=float(Li[w].mean()),
        median_L1=float(np.median(L1[w])))
desc["j_counts"] = {int(a): int((j == a).sum()) for a in range(7)}
desc["j_by_phi"] = table(j, phi, ga=list(range(7)))
desc["j_transition_by_hclass"] = {HC_LABEL[c]: [[int(np.sum((j[:-1] == a) & (j[1:] == b) & (hc == c))) for b in range(7)] for a in range(7)] for c in range(len(HC_LABEL))}
desc["f_counts"] = {int(a): int((f == a).sum()) for a in np.unique(f)}
desc["f_next_given_f"] = table(f[1:], f[:-1])
desc["f_next_given_f_by_phi"] = {int(q): table(f[1:][phi[:-1] == q], f[:-1][phi[:-1] == q]) for q in np.unique(phi)}
desc["f1_by_inner"] = {"C_in_x": dict(n=int(inner.sum()), f1=int(((f == 1) & (inner == 1)).sum())),
                       "C_not_in_x": dict(n=int((1 - inner).sum()), f1=int(((f == 1) & (inner == 0)).sum()))}
desc["curves_observed"] = {k: np.nan_to_num(v).tolist() for k, v in obs_c.items()}
desc["curve_axes"] = {"D1(k)": list(range(1, kmax + 1)), "cos(k)": list(range(1, kmax + 1)),
                      "D1(dt)": dt_keep.tolist(), "cos(dt)": dtv_keep.tolist(),
                      "D1(dt)_pairs": [int(x) for x in np.bincount(dt_bin[dt_ok], minlength=len(dt_keep))]}
desc["curves_controls"] = curve_out
desc["graph_distance_on_Lambda_note"] = "On the lattice graph of Lambda ∩ Q with moves e_i - e_k, the distance equals ||v||_1 / 2 (exact)."

not_conf = []
if "A" not in P: not_conf.append("P128 H-representation (128 inequalities): facet incidence, face dimension, conv(E_phi) relative to P128")
if not ("V" in P and "E" in P and P["rule"]): not_conf.append("P128 skeleton (79 vertices / 465 edges) + state-to-vertex rule: graph distance")
if "S" not in P: not_conf.append("P128 triangulation (2,915 simplices)")
if not cr_name: not_conf.append("contraction ratio of Phi: formula not specified")

out = dict(config_sha256=cfg_sha, N=N, t_first=int(t[0]), t_last=int(t[-1]), date_first=dates[0], date_last=dates[-1],
           B=B, seed=cfg["controls"]["seed"], permutations_sha256=perm_hash.hexdigest(), n_rotations=N - 1,
           statistics=res, deviating_SigmaN=dev, deviating_rotation=devR, verdict=verdict,
           NOT_CONFIGURED=not_conf, descriptive=desc, runtime_s=time.time() - T0)
json.dump(out, open("outputs/results.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
print("verdict:", verdict); print("deviating (Sigma_N, Holm):", dev); print("deviating (rotation, Holm):", devR)
print("NOT_CONFIGURED:", not_conf)
