"""Investigation 8 v3 — purely geometric / algebraic / combinatorial quantities.
No probability, no p-values, no information measures.  See SPEC_v3.md."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import numpy as np
from scipy.spatial import ConvexHull
import lib

NA, K = 37, 7


def build(X, C, t, P, GV, cfg):
    n = len(t)
    m, j = lib.Phi_Psi(X, C, NA, "before")
    f = lib.fiber_size(m, NA, K)
    V, A, b = P["V"], P["A"], P["b"]
    T = lib.tight(m, A, b)
    d = lib.face_dim(T, A)
    # minimal face of P: vertices tight on every facet in T(m)
    VT = lib.tight(V, A, b)                                   # (79,128)
    face = np.array([np.all(VT[:, T[i]], axis=1) for i in range(n)])  # (n,79); all-True if interior
    _, _, car = lib.locate(m, V, P["T"])
    cmask = np.zeros((n, len(V)), bool)
    for i, c in enumerate(car): cmask[i, list(c)] = True

    def setdist(Mk):
        dmin = np.where(Mk[:, None, :], GV.T[None, :, :], 10 ** 9).min(2)
        Dm = np.empty((n, n), dtype=np.int64)
        for k in range(n): Dm[:, k] = dmin[:, Mk[k]].min(1)
        return Dm
    phi = t % 7; h = np.diff(t)
    hcls = np.where(h >= 7, 7, h)                             # exact h, pooled >=7
    inner = (m[:, 1:7] == 0).any(1).astype(np.int64); bnd = (T.sum(1) >= 1).astype(np.int64)
    kmax, dtmax, minp = cfg["lags"]["k_max"], cfg["lags"]["dt_max_days"], cfg["lags"]["min_pairs_per_bin"]
    I, J = np.triu_indices(n, 1); s = (t[J] - t[I]) <= dtmax; I, J = I[s], J[s]; DT = t[J] - t[I]
    vals, cnt = np.unique(DT, return_counts=True); keep = vals[cnt >= minp]
    okp = np.isin(DT, keep); I, J, DT = I[okp], J[okp], DT[okp]; bi = np.searchsorted(keep, DT)
    sv = J <= n - 2; Iv, Jv, DTv = I[sv], J[sv], DT[sv]
    valsv, cntv = np.unique(DTv, return_counts=True); keepv = valsv[cntv >= minp]
    okv = np.isin(DTv, keepv); Iv, Jv, DTv = Iv[okv], Jv[okv], DTv[okv]; biv = np.searchsorted(keepv, DTv)
    return dict(n=n, m=m, j=j, f=f, T=T, nF=T.sum(1), d=d, face=face, inner=inner, bnd=bnd,
                Dp=setdist(face), Dt=setdist(cmask), u=np.concatenate([X, C[:, None]], 1),
                phi=phi, h=h, hcls=hcls, kmax=min(kmax, n - 2),
                I=I, J=J, bi=bi, ndt=len(keep), dtkeep=keep, Iv=Iv, Jv=Jv, biv=biv, ndtv=len(keepv), dtkeepv=keepv,
                cT=T.sum(0), cj=np.bincount(j, minlength=7), N=n, S=m.sum(0), SS=int((m * m).sum()),
                V=V, A=A, b=b)


def runs(s):
    ch = np.flatnonzero(np.diff(s) != 0)
    lens = np.diff(np.r_[-1, ch, len(s) - 1])
    return len(lens), int(lens.max())


def quantities(O, p, hull=True):
    """returns dict name -> (component, value).  Values are ints (exact numerators, fixed denominators) or floats
    (only for quantities containing a square root)."""
    q = {}
    def put(comp, name, val): q[f"{comp}: {name}"] = (comp, val)
    m = O["m"][p]; j = O["j"][p]; f = O["f"][p]; T = O["T"][p]; nF = O["nF"][p]; d = O["d"][p]
    inner = O["inner"][p]; bnd = O["bnd"][p]; u = O["u"][p]
    phi, h, hc, N = O["phi"], O["h"], O["hcls"], O["N"]
    v = np.diff(m, axis=0); du = np.diff(u, axis=0)
    L1 = np.abs(v).sum(1); L2sq = (v * v).sum(1); Li = np.abs(v).max(1)
    nv = np.sqrt(L2sq); rho = nv / np.sqrt((du * du).sum(1))
    dP = O["Dp"][p[:-1], p[1:]]; dT = O["Dt"][p[:-1], p[1:]]
    # ---------------- PHI (per state, grouped by phi)
    for g in range(7):
        w = phi == g; ng = int(w.sum())
        if ng == 0: continue
        Mg = m[w]
        put("PHI", f"phi={g} sum|T|", int(nF[w].sum()))
        put("PHI", f"phi={g} sum d", int(d[w].sum()))
        put("PHI", f"phi={g} #interior", int((nF[w] == 0).sum()))
        put("PHI", f"phi={g} #facets touched", int(T[w].any(0).sum()))
        put("PHI", f"phi={g} L1(facet freq, overall)*2*N*n", int(np.abs(T[w].sum(0) * N - O["cT"] * ng).sum()))
        put("PHI", f"phi={g} ||bary_phi-bary||^2*(N*n)^2", int(((Mg.sum(0) * N - O["S"] * ng) ** 2).sum()))
        put("PHI", f"phi={g} trace inertia*n^2", int(ng * (Mg * Mg).sum() - (Mg.sum(0) ** 2).sum()))
        put("PHI", f"phi={g} #(C in x)", int(inner[w].sum()))
        put("PHI", f"phi={g} L1(j freq, overall)*2*N*n", int(np.abs(np.bincount(j[w], minlength=7) * N - O["cj"] * ng).sum()))
        put("PHI", f"phi={g} #(f=1, C not in x)", int(((f[w] == 1) & (inner[w] == 0)).sum()))
        if hull:
            V = O["V"]
            put("PHI_HULL", f"phi={g} #P-vertices in E_phi", int((np.abs(V[:, None, :] - Mg[None]).sum(2) == 0).any(1).sum()))
            put("PHI_HULL", f"phi={g} Hausdorff_L1(V_P, E_phi)", int(np.abs(V[:, None, :] - Mg[None]).sum(2).min(1).max()))
            nvt, vol = 0, 0
            if ng >= 8 and np.linalg.matrix_rank((Mg[:, :7] - Mg[0, :7]).astype(float)) == 7:
                X7 = Mg[:, :7].astype(float); hh = ConvexHull(X7, qhull_options="Qt")
                nvt = len(hh.vertices); apex = X7[hh.vertices[0]]
                dets = np.linalg.det(X7[hh.simplices] - apex[None, None, :])
                vol = int(np.rint(np.abs(dets)).sum())
                assert abs(vol - hh.volume * 5040) <= 1e-6 * max(1, vol) + 1, "hull volume mismatch"
            put("PHI_HULL", f"phi={g} #vertices conv(E_phi)", nvt)
            put("PHI_HULL", f"phi={g} 7!vol conv(E_phi)", vol)
    # ---------------- step quantities by a grouping
    def step_block(comp, label, w):
        if w.sum() == 0: return
        put(comp, f"{label} sum||v||_1", int(L1[w].sum())); put(comp, f"{label} sum||v||_2^2", int(L2sq[w].sum()))
        put(comp, f"{label} sum||v||_inf", int(Li[w].sum()))
        put(comp, f"{label} min||v||_1", int(L1[w].min())); put(comp, f"{label} max||v||_1", int(L1[w].max()))
        put(comp, f"{label} sum|T(m_n+1)|", int(nF[1:][w].sum())); put(comp, f"{label} sum d(m_n+1)", int(d[1:][w].sum()))
        for a in (0, 1):
            for c in (0, 1):
                put(comp, f"{label} bnd {a}{c}", int(((bnd[:-1] == a) & (bnd[1:] == c) & w).sum()))
                put(comp, f"{label} inner {a}{c}", int(((inner[:-1] == a) & (inner[1:] == c) & w).sum()))
        put(comp, f"{label} #(j_n+1=j_n)", int(((j[:-1] == j[1:]) & w).sum()))
        put(comp, f"{label} #cells j-transition", int(len(np.unique(j[:-1][w] * 7 + j[1:][w]))))
        put(comp, f"{label} #(f_n+1=f_n)", int(((f[:-1] == f[1:]) & w).sum()))
        put(comp, f"{label} sum d_P", int(dP[w].sum())); put(comp, f"{label} sum d_T", int(dT[w].sum()))
        put(comp, f"{label} sum rho", float(rho[w].sum()))
    for hv in sorted(set(hc.tolist())):
        step_block("H", f"h={'>=7' if hv == 7 else hv}", hc == hv)
    # direct comparisons (exact: a/na - b/nb as integer numerator over fixed na*nb)
    for nm, arr in [("||v||_1", L1), ("||v||_2^2", L2sq), ("||v||_inf", Li)]:
        a, b_ = h == 4, h == 3
        put("H", f"[mean{nm}(h=4)-mean(h=3)]*n4*n3", int(arr[a].sum() * b_.sum() - arr[b_].sum() * a.sum()))
        a, b_ = h >= 7, (h == 3) | (h == 4)
        if a.sum():
            put("H", f"[mean{nm}(h>=7)-mean(h in 3,4)]*n*n", int(arr[a].sum() * b_.sum() - arr[b_].sum() * a.sum()))
    # strata from the phi x h table
    for g in (0, 3, 5): step_block("PHI_IN_H2", f"h=2,phi={g}", (h == 2) & (phi[:-1] == g))
    for hv in (2, 4): step_block("H_IN_PHI5", f"phi=5,h={hv}", (phi[:-1] == 5) & (h == hv))
    # ---------------- TRANS (no time)
    for nm, s_ in [("bnd", bnd), ("inner", inner)]:
        r, mx = runs(s_)
        put("TRANS", f"{nm} #runs", r); put("TRANS", f"{nm} max run", mx)
        put("TRANS", f"{nm} N11", int(((s_[:-1] == 1) & (s_[1:] == 1)).sum()))
    put("TRANS", "#(j_n+1=j_n)", int((j[:-1] == j[1:]).sum()))
    put("TRANS", "#cells j-transition", int(len(np.unique(j[:-1] * 7 + j[1:]))))
    put("TRANS", "#(f_n+1=f_n)", int((f[:-1] == f[1:]).sum()))
    put("TRANS", "sum cos(v_n,v_n+1)", float(((v[:-1] * v[1:]).sum(1) / (nv[:-1] * nv[1:])).sum()))
    put("TRANS", "sum d_P", int(dP.sum())); put("TRANS", "sum d_T", int(dT.sum()))
    put("TRANS", "sum||v||_1", int(L1.sum()))
    # ---------------- THETA support lists
    hcl = np.searchsorted([2, 3, 4, 5, 7], hc)
    kap = ((phi[:-1] * 8 + hcl) * 7 + j[:-1]) * 8 + d[:-1]
    nxt = j[1:] * 8 + d[1:]
    put("THETA", "sum_kappa |Sup(kappa)|  kappa=(phi,h,j,d)", int(len(np.unique(kap * 64 + nxt))))
    put("THETA", "#contexts kappa", int(len(np.unique(kap))))
    kap2 = j[:-1] * 8 + d[:-1]
    put("TRANS", "sum_kappa' |Sup(kappa')|  kappa'=(j,d)", int(len(np.unique(kap2 * 64 + nxt))))
    # ---------------- curves
    curves = {}
    curves["H: D1(dt)*npairs"] = np.bincount(O["bi"], np.abs(m[O["J"]] - m[O["I"]]).sum(1), O["ndt"]).astype(np.int64)
    cv = (v[O["Iv"]] * v[O["Jv"]]).sum(1) / (nv[O["Iv"]] * nv[O["Jv"]])
    curves["H: sum cos(dt)"] = np.bincount(O["biv"], cv, O["ndtv"])
    curves["TRANS: D1(k)*npairs"] = np.array([int(np.abs(m[k:] - m[:-k]).sum()) for k in range(1, O["kmax"] + 1)])
    curves["TRANS: sum cos(k)"] = np.array([((v[:-k] * v[k:]).sum(1) / (nv[:-k] * nv[k:])).sum() for k in range(1, O["kmax"] + 1)])
    return q, curves
