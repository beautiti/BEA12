# time_layer_S11.py - implementation of the owner's specification "the time component of the system", sections 1, 2A-2D, 3,
# item by item, without substitutions. Regime S11 only (N = 1,749). Output lines are labelled with the section of the spec.
#
# Section 1 (objects):  O = {(t_n, x_n, C_n)}, t_n = day number (proleptic Gregorian ordinal), h_{n+1} = t_{n+1} - t_n,
#   phi_n = t_n mod 7. State S_n = m_n = Phi(x_n, C_n) in S ⊂ Q = 36*Delta_7 ; j_n from Psi. P_128 = conv(S) (certificate).
# Reference set Sigma_N (section 3): permutations of the STATE index n with the date axis {t_n} fixed, so (phi_n, h_{n+1})
#   stay in place and the states move. B = 10,000 permutations (RQA: 200, cost), seed 20261121.
# "Within the empirical concentration bounds of Sigma_N" := observed value inside the central 95% interval of the
#   permutation distribution. Two-sided permutation p-values are also reported, and Benjamini-Hochberg q-values over
#   all reported quantities (the owner's methodology, section 5, requires multiple-testing correction).
# Exactness: facet incidence, face dimensions, triangulation membership, skeleton distances, contraction ratios,
#   barycentres and inertia are exact (integers / Fractions). Information quantities and p-values are statistics (float).
# Where the specification leaves a parameter open, the value used is printed on a line starting with "PARAMETER".
# Where a specified quantity is not identifiable on these data, it is still computed exactly as specified and the
#   reason is printed on a line starting with "NON-IDENTIFIABLE"; supplementary quantities are labelled "SUPPLEMENTARY"
#   and never replace a specified one.
# Run (repository root):  python3 -I simplex_identity/time_layer_S11.py
import json, datetime, itertools, collections, math, sys, time, warnings, shutil, subprocess, tempfile, os, re
from fractions import Fraction as Fr
import numpy as np, openpyxl
warnings.filterwarnings("ignore")
T0 = time.time(); SEED = 20261121; RNG = np.random.default_rng(SEED); B = 10000; B_RQA = 200
def log(*a): print(*a); sys.stdout.flush()

# =============================== Section 1: the objects ===============================
def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = [r for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5)); O = recs[i0:]
N = len(O); assert N == 1749
t = np.array([d.toordinal() for d, _, _ in O], dtype=np.int64); assert (np.diff(t) > 0).all()
phi = t % 7
H1 = np.diff(t)                         # H1[n] = h_{n+1} = t_{n+1} - t_n, attached to the transition n -> n+1 (n = 0..N-2)
Hprev = np.concatenate([[-1], H1])      # h_n = t_n - t_{n-1} for n >= 1 (gap preceding state n); -1 marks n = 0
X = np.array([x for _, x, _ in O], dtype=np.int64); Cv = np.array([c for _, _, c in O], dtype=np.int64)
Y = np.sort(np.hstack([X, Cv[:, None]]), axis=1)
M = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:7]]); assert (M.sum(1) == 36).all()
J = (X < Cv[:, None]).sum(1); INX = (X == Cv[:, None]).any(1)
F = np.where(INX, 1, (Y <= 7).sum(1))
log("[1] O: N = %d, t_0 = %s, t_{N-1} = %s ; all states m_n distinct: %s" % (N, O[0][0], O[-1][0], len({tuple(r) for r in M.tolist()}) == N))
log("[1] phi_n = t_n mod 7, mapping to weekdays %s ; counts %s" % ({int(p): datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in sorted({int(a): int(b) for a, b in zip(phi, t)}.items())}, dict(sorted(collections.Counter(phi.tolist()).items()))))
log("[1] h_{n+1} values and counts: %s" % dict(sorted(collections.Counter(H1.tolist()).items())))
log("[1] fibre sizes f_n: %s" % dict(sorted(collections.Counter(F.tolist()).items())))

cert = json.load(open("simplex_identity/certificates/convS_certificate.json"))
V = [tuple(v) for v in cert["vertices"]]; Hs = [(tuple(x["a"]), x["b"]) for x in cert["inequalities_a_dot_m_le_b"]]
A = np.array([a for a, b in Hs], dtype=np.int64); bvec = np.array([b for a, b in Hs], dtype=np.int64)
assert ((M @ A.T) <= bvec).all()
INC = (M @ A.T) == bvec                                                   # exact facet incidence, N x 128
def irank(rows_):
    Mx = [list(r) for r in rows_]
    if not Mx: return 0
    rk, prev, nc = 0, 1, len(Mx[0])
    for c in range(nc):
        p = next((i for i in range(rk, len(Mx)) if Mx[i][c] != 0), None)
        if p is None: continue
        Mx[rk], Mx[p] = Mx[p], Mx[rk]
        for i in range(rk + 1, len(Mx)): Mx[i] = [(Mx[rk][c] * Mx[i][j] - Mx[i][c] * Mx[rk][j]) // prev for j in range(nc)]
        prev = Mx[rk][c]; rk += 1
    return rk
A7 = [[a[k] - a[7] for k in range(7)] for a, b in Hs]
NF = INC.sum(1)
DIM = np.array([7 - irank([A7[i] for i in np.nonzero(INC[n])[0]]) for n in range(N)])
pat_ids = {}; PAT = np.array([pat_ids.setdefault(tuple(np.nonzero(INC[n])[0].tolist()), len(pat_ids)) for n in range(N)])
CLS = np.where(NF == 0, 0, np.where(INX, 2, 1))                          # 0 interior, 1 boundary with C not in x, 2 inner boundary (C in x)
assert all((NF[n] >= 1) for n in range(N) if INX[n])                        # inner boundary is part of the boundary (facets m_k >= 0)

# exact triangulation membership (2B skeleton): simplex s contains m iff barycentric coordinates >= 0 (integer adjugate form)
TRI = cert["triangulation_simplices"]; P7 = np.array([v[:7] for v in V], dtype=np.int64)
def adj_det(Mx):
    n = len(Mx); Aug = [[Fr(x) for x in Mx[i]] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]; d = Fr(1)
    for c in range(n):
        p = next(i for i in range(c, n) if Aug[i][c] != 0)
        if p != c: Aug[c], Aug[p] = Aug[p], Aug[c]; d = -d
        d *= Aug[c][c]; pv_ = Aug[c][c]; Aug[c] = [x / pv_ for x in Aug[c]]
        for i in range(n):
            if i != c and Aug[i][c] != 0: Aug[i] = [x - Aug[i][c] * y for x, y in zip(Aug[i], Aug[c])]
    inv = [r[n:] for r in Aug]; return [[int(x * d) for x in r] for r in inv], int(d)
CONT = np.zeros((N, len(TRI)), dtype=bool)
M7 = M[:, :7]
for si, s in enumerate(TRI):
    base = P7[s[0]]; E = (P7[list(s[1:])] - base).T                       # 7x7, columns = edge vectors
    adj, d = adj_det(E.tolist()); lam = (np.array(adj, dtype=np.int64) @ (M7 - base).T).T  # = d * barycentric (7 coords)
    if d < 0: lam = -lam; d = -d
    CONT[:, si] = (lam >= 0).all(1) & (lam.sum(1) <= d)
assert CONT.any(1).all()
VSET = np.zeros((N, len(V)), dtype=bool)                                    # vertices of all triangulation simplices containing m_n
for n in range(N):
    for si in np.nonzero(CONT[n])[0]: VSET[n, TRI[si]] = True
adjl = collections.defaultdict(set)
for a, b in cert["edges"]: adjl[a].add(b); adjl[b].add(a)
GD = np.full((len(V), len(V)), 99, dtype=np.int64)
for s0 in range(len(V)):
    GD[s0, s0] = 0; q = [s0]
    while q:
        nq = []
        for u in q:
            for w in adjl[u]:
                if GD[s0, w] == 99: GD[s0, w] = GD[s0, u] + 1; nq.append(w)
        q = nq
DMIN = np.array([GD[VSET[n]].min(0) for n in range(N)])                     # DMIN[n, w] = min_{u in VSET[n]} GD[u, w]
YV = np.array([[1 + sum(v[:k]) for k in range(1, 8)] for v in V], dtype=np.int64)       # vertices in y-coordinates
DN = np.abs(Y[:, None, :] - YV[None, :, :]).sum(2)                                      # exact L1 distance on y, N x 79
VNEAR = DN == DN.min(1, keepdims=True)
DMIN_N = np.array([GD[VNEAR[n]].min(0) for n in range(N)])
log("NON-IDENTIFIABLE 2B skeleton, simplex option: every simplex of the certified (pulling) triangulation contains the apex vertex %s, so any two states share a vertex and the step distance is 0 for every order ; reported, and the 'nearest vertices' option is computed as well"
    % (str(list(V[min(set.intersection(*[set(s) for s in TRI]))])) if set.intersection(*[set(s) for s in TRI]) else "none",))
log("PARAMETER 2B skeleton, nearest-vertex option: metric L1 on y (= 7 x Wasserstein-1), all vertices at minimal distance are kept (ties)")
log("PARAMETER 2B skeleton: the specification offers 'nearest vertices' or 'simplex decomposition in the 2,915 simplices'; BOTH are computed. "
    "Simplex option: m_n -> vertex set of the triangulation simplices containing m_n (exact). Step distance = min graph distance (465 edges) between the two vertex sets")
log("[1] states contained in exactly one simplex: %d ; in several (on shared simplex boundaries): %d" % (int((CONT.sum(1) == 1).sum()), int((CONT.sum(1) > 1).sum())))

# =============================== statistics helpers ===============================
def ids(a):
    a = np.asarray(a)
    return np.unique(a, axis=0, return_inverse=True)[1].ravel() if a.ndim > 1 else np.unique(a, return_inverse=True)[1]
def mi(a, b):
    ia, ib = ids(a), ids(b); na, nb = ia.max() + 1, ib.max() + 1
    c = np.bincount(ia * nb + ib, minlength=na * nb).reshape(na, nb).astype(float); p = c / c.sum()
    pa = p.sum(1, keepdims=True); pb = p.sum(0, keepdims=True); nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (pa @ pb)[nz])).sum())
def cmi(a, b, cnd):
    ic = ids(cnd); tot = 0.0; a = np.asarray(a); b = np.asarray(b)
    if ic.max() + 1 == len(ic): return 0.0                    # every conditioning value occurs once: each term is MI of one point = 0
    for v in range(ic.max() + 1):
        s = ic == v; tot += s.mean() * mi(a[s], b[s])
    return tot
def ent(a): ia = ids(a); p = np.bincount(ia) / len(ia); return float(-(p * np.log2(p)).sum())
def between(vals, groups):
    vals = np.asarray(vals, dtype=float); ig = ids(groups); mu = vals.mean(); tot = 0.0
    for v in range(ig.max() + 1):
        s = ig == v; tot += s.sum() * (vals[s].mean() - mu) ** 2
    return tot
def ks(a, b):
    a = np.sort(a); b = np.sort(b); z = np.concatenate([a, b])
    return float(np.abs(np.searchsorted(a, z, side="right") / len(a) - np.searchsorted(b, z, side="right") / len(b)).max())
HV = sorted(set(H1.tolist()))
pairs_k = [(np.arange(N - k), np.arange(k, N), k) for k in range(1, 31)]
I_ALL = np.concatenate([p[0] for p in pairs_k]); J_ALL = np.concatenate([p[1] for p in pairs_k]); K_ALL = np.concatenate([np.full(len(p[0]), p[2]) for p in pairs_k])
DT_ALL = t[J_ALL] - t[I_ALL]; dtv, dtc = np.unique(DT_ALL, return_counts=True); DT_KEEP = np.isin(DT_ALL, dtv[dtc >= 30])
log("PARAMETER 2B D1: pairs (n, n+k) for k = 1..30 ; D1(dt) over dt values carried by >= 30 pairs (%d values, %d..%d days)" % ((dtc >= 30).sum(), dtv[dtc >= 30].min(), dtv[dtc >= 30].max()))
hp_mask = Hprev >= 0
ACT = np.nonzero(INC.sum(0) > 0)[0]

# =============================== all quantities, for one state order p ===============================
def quantities(p, full=False):
    m = M[p]; y = Y[p]; x = X[p]; c = Cv[p]; jj = J[p]; ff = F[p]; nf = NF[p]; dm = DIM[p]; pat = PAT[p]; cls = CLS[p]; inx = INX[p]; inc = INC[p]
    Q_ = {}; v = np.diff(m, axis=0)
    L1 = np.abs(v).sum(1); L2s = (v * v).sum(1); Li = np.abs(v).max(1)
    # ---- 2A facet incidence vs phi_n and vs h_n ----
    Q_["2A I(phi_n; |F(m_n)|)"] = mi(phi, nf); Q_["2A I(phi_n; dim minimal face)"] = mi(phi, dm); Q_["2A I(phi_n; F(m_n) as a set)"] = mi(phi, pat)
    Q_["2A I(h_n; |F(m_n)|)"] = mi(Hprev[hp_mask], nf[hp_mask]); Q_["2A I(h_n; dim minimal face)"] = mi(Hprev[hp_mask], dm[hp_mask]); Q_["2A I(h_n; F(m_n) as a set)"] = mi(Hprev[hp_mask], pat[hp_mask])
    for f in ACT:
        Q_["2A I(phi_n; [facet %d tight])" % f] = mi(phi, inc[:, f]); Q_["2A I(h_n; [facet %d tight])" % f] = mi(Hprev[hp_mask], inc[hp_mask, f])
    # ---- 2A conditional sub-clouds E_phi: barycentre and dispersion ----
    mu = m.mean(0); Q_["2A between-phi barycentre SS"] = float(sum((phi == g).sum() * ((m[phi == g].mean(0) - mu) ** 2).sum() for g in np.unique(phi)))
    dev = np.array([((m[n] - m[phi == phi[n]].mean(0)) ** 2).sum() for n in range(N)]) if full else None
    sq = ((m - np.array([m[phi == g].mean(0) for g in range(7) if (phi == g).any()])[ids(phi)]) ** 2).sum(1)
    Q_["2A between-phi dispersion SS"] = between(sq, phi)
    # ---- 2A interior / boundary / inner boundary sequences ----
    Q_["2A I(class_n; class_n+1)"] = mi(cls[:-1], cls[1:])
    Q_["2A transitions interior<->boundary"] = float((np.diff((nf > 0).astype(int)) != 0).sum())
    Q_["2A transitions inner-boundary on/off"] = float((np.diff(inx.astype(int)) != 0).sum())
    # ---- 2B step norms by h_{n+1} ----
    for nm, arr in (("L1", L1), ("L2", np.sqrt(L2s)), ("Linf", Li)):
        Q_["2B between-h(each value) mean ||v||_%s" % nm] = between(arr, H1)
        for g1, g2 in ((3, 4), (3, 7), (4, 7)):
            s1 = H1 == g1; s2 = (H1 >= 7) if g2 == 7 else (H1 == g2)
            lab = "%d vs %s" % (g1, ">=7" if g2 == 7 else str(g2))
            Q_["2B KS ||v||_%s, h=%s" % (nm, lab)] = ks(arr[s1], arr[s2])
            Q_["2B mean diff ||v||_%s, h=%s" % (nm, lab)] = float(arr[s1].mean() - arr[s2].mean())
    # ---- 2B lag-k geometry ----
    nv = np.sqrt((v * v).sum(1)); nv[nv == 0] = 1
    for k in range(1, 11):
        Q_["2B lag-%d mean <v_n, v_n+k>" % k] = float((v[:-k] * v[k:]).sum(1).mean())
        Q_["2B lag-%d mean cos(v_n, v_n+k)" % k] = float(((v[:-k] * v[k:]).sum(1) / (nv[:-k] * nv[k:])).mean())
    d_all = np.abs(m[J_ALL] - m[I_ALL]).sum(1)
    Q_["2B D1(dn=k) between-k SS"] = between(d_all, K_ALL)
    Q_["2B D1(dt) between-dt SS"] = between(d_all[DT_KEEP], DT_ALL[DT_KEEP])
    Q_["2B D1(dt) slope (least squares)"] = float(np.polyfit(DT_ALL[DT_KEEP], d_all[DT_KEEP], 1)[0])
    # ---- 2B skeleton distance ----
    sk = np.where(VSET[p][1:], DMIN[p][:-1], 99).min(1)
    Q_["2B mean skeleton step distance (simplex option)"] = float(sk.mean()); Q_["2B I(h_n+1; skeleton step distance) (simplex option)"] = mi(H1, sk)
    skn = np.where(VNEAR[p][1:], DMIN_N[p][:-1], 99).min(1)
    Q_["2B mean skeleton step distance (nearest-vertex option)"] = float(skn.mean()); Q_["2B I(h_n+1; skeleton step distance) (nearest-vertex option)"] = mi(H1, skn)
    # ---- 2C insertion cells j ----
    Q_["2C I(j_n; j_n+1)"] = mi(jj[:-1], jj[1:]); Q_["2C I(phi_n; j_n)"] = mi(phi, jj)
    Q_["2C I(j_n; j_n+1 | h_n+1)"] = cmi(jj[:-1], jj[1:], H1); Q_["2C I(h_n+1; j_n+1 | j_n)"] = cmi(H1, jj[1:], jj[:-1])
    # ---- 2C contraction ratio ----
    rho = np.abs(np.diff(y, axis=0)).sum(1) / (np.abs(np.diff(x, axis=0)).sum(1) + np.abs(np.diff(c)))
    Q_["2C between-h mean rho"] = between(rho, H1); Q_["2C between-(j_n,j_n+1) mean rho"] = between(rho, jj[:-1] * 7 + jj[1:])
    # ---- 2C fibre sizes ----
    Q_["2C I(f_n; f_n+1)"] = mi(ff[:-1], ff[1:]); Q_["2C I(phi_n; f_n)"] = mi(phi, ff)
    a1 = (ff[:-1] == 1) & inx[:-1]; a2 = (ff[:-1] == 1) & ~inx[:-1]
    Q_["2C mean f_n+1 after (f_n=1, C in x) minus after (f_n=1, C not in x)"] = float(ff[1:][a1].mean() - ff[1:][a2].mean())
    Q_["2C KS f_n+1 after (f_n=1, C in x) vs (f_n=1, C not in x)"] = ks(ff[1:][a1], ff[1:][a2])
    # ---- 2D information: literal S_n = m_n ----
    Q_["2D I(S_n; S_n+1)  [S = m, as specified]"] = mi(m[:-1], m[1:])
    Q_["2D I((phi_n, h_n+1); S_n+1)  [as specified]"] = mi(phi[:-1] * 100 + H1, m[1:])
    Q_["2D TE (phi_n,h_n+1) -> S_n+1 = I(S_n+1; (phi_n,h_n+1) | S_n)  [as specified]"] = cmi(m[1:], phi[:-1] * 100 + H1, m[:-1])
    # ---- 2D SUPPLEMENTARY projections of S (labelled; they do not replace the specified quantities) ----
    for i in range(8):
        Q_["2D SUPPLEMENTARY I(m_n,%d; m_n+1,%d)" % (i, i)] = mi(m[:-1, i], m[1:, i])
        Q_["2D SUPPLEMENTARY I((phi_n,h_n+1); m_n+1,%d)" % i] = mi(phi[:-1] * 100 + H1, m[1:, i])
    for nm, arr in (("j", jj), ("f", ff), ("class", cls), ("|F|", nf)):
        Q_["2D SUPPLEMENTARY I(%s_n; %s_n+1)" % (nm, nm)] = mi(arr[:-1], arr[1:])
        Q_["2D SUPPLEMENTARY I((phi_n,h_n+1); %s_n+1)" % nm] = mi(phi[:-1] * 100 + H1, arr[1:])
        Q_["2D SUPPLEMENTARY TE (phi,h)->%s" % nm] = cmi(arr[1:], phi[:-1] * 100 + H1, arr[:-1])
    if full: Q_["_aux"] = dict(L1=L1, L2s=L2s, Li=Li, rho=rho, sk=sk, skn=skn, d_all=d_all)
    return Q_

IDX = np.arange(N); obs = quantities(IDX, full=True); aux = obs.pop("_aux")
names = list(obs)

# =============================== exact descriptive outputs ===============================
log("\n=== 2A facet incidence ===")
log("[2A] |F(m_n)| distribution %s ; dimension of the minimal face %s ; distinct facet sets F(m_n): %d"
    % (dict(sorted(collections.Counter(NF.tolist()).items())), dict(sorted(collections.Counter(DIM.tolist()).items())), len(pat_ids)))
log("[2A] |F| by phi:"); [log("     phi=%d: %s" % (g, dict(sorted(collections.Counter(NF[phi == g].tolist()).items())))) for g in range(7) if (phi == g).any()]
log("[2A] dim minimal face by phi:"); [log("     phi=%d: %s" % (g, dict(sorted(collections.Counter(DIM[phi == g].tolist()).items())))) for g in range(7) if (phi == g).any()]
log("[2A] |F| by h_n:"); [log("     h_n=%d: %s" % (g, dict(sorted(collections.Counter(NF[Hprev == g].tolist()).items())))) for g in HV]
log("\n=== 2A sub-clouds E_phi (exact) ===")
for g in range(7):
    s = np.nonzero(phi == g)[0]
    if not len(s): continue
    rows_g = [tuple(int(v) for v in M[n]) for n in s]
    bc = [Fr(sum(r[k] for r in rows_g), len(rows_g)) for k in range(8)]
    cov = [[Fr(sum((r[a] - bc[a]) * (r[b] - bc[b]) for r in rows_g), len(rows_g)) for b in range(8)] for a in range(8)]
    log("[2A] phi=%d n=%4d barycentre = (%s) ; inertia (covariance) diagonal = (%s) ; trace = %s = %.4f"
        % (g, len(s), ", ".join(str(x) for x in bc), ", ".join("%.3f" % float(cov[a][a]) for a in range(8)), sum(cov[a][a] for a in range(8)), float(sum(cov[a][a] for a in range(8)))))
exe = shutil.which("normaliz")
for g in range(7):
    pts = sorted({tuple(int(v) for v in M[n][:7]) for n in range(N) if phi[n] == g})
    if not pts: continue
    if not exe: log("[2A] conv(E_phi) phi=%d: SKIPPED (normaliz not installed)" % g); continue
    if len(pts) == 1: log("[2A] conv(E_phi) phi=%d: a single point" % g); continue
    with tempfile.TemporaryDirectory() as td:
        f_ = os.path.join(td, "e.in")
        open(f_, "w").write("amb_space 7\nvertices %d\n%s\nVolume\nSupportHyperplanes\n" % (len(pts), "\n".join(" ".join(map(str, p_)) + " 1" for p_ in pts)))
        try:
            subprocess.run([exe, "-x=4", f_], capture_output=True, text=True, timeout=300); o = open(os.path.join(td, "e.out")).read()
        except subprocess.TimeoutExpired:
            log("[2A] conv(E_phi) phi=%d n=%d: NOT COMPUTED (Normaliz exceeded 300 s)" % (g, len(pts))); continue
    gi = lambda pat_: (re.search(pat_, o).group(1) if re.search(pat_, o) else "?")
    da = gi(r"affine dimension of the polyhedron = (\d+)"); vo = gi(r"volume \(lattice normalized\) = (\d+)")
    log("[2A] conv(E_phi) phi=%d n=%4d: affine dimension %s ; vertices %s ; facets %s ; normalized volume %s%s" % (
        g, len(pts), da, gi(r"(\d+) vertices of polyhedron"), gi(r"(\d+) support hyperplanes"), vo, (" = %.6f of P_128" % (int(vo) / 33693524850)) if (da == "7" and vo != "?") else ""))
log("\n=== 2A interior / boundary / inner boundary along n ===")
tm = np.zeros((3, 3), dtype=int)
for a, b in zip(CLS[:-1], CLS[1:]): tm[a, b] += 1
log("[2A] classes: interior %d, boundary (C not in x) %d, inner boundary (C in x) %d" % tuple(np.bincount(CLS, minlength=3)))
log("[2A] transition counts class_n -> class_n+1 (rows/cols: interior, boundary, inner boundary): %s" % tm.tolist())
log("\n=== 2B step norms by h_{n+1} (exact integers; L2 shown as sqrt of the exact integer L2^2) ===")
for g in HV:
    s = H1 == g
    for nm, arr in (("L1", aux["L1"]), ("L2^2", aux["L2s"]), ("Linf", aux["Li"])):
        a_ = np.sort(arr[s]); qn = lambda q: int(a_[min(len(a_) - 1, int(q * (len(a_) - 1)))])
        log("[2B] h=%2d n=%4d %-5s mean %s = %.3f ; min %d q25 %d median %d q75 %d max %d" % (g, s.sum(), nm, Fr(int(a_.sum()), len(a_)), a_.mean(), a_[0], qn(.25), qn(.5), qn(.75), a_[-1]))
log("[2B] D1(dn = k), k = 1..30: %s" % ", ".join("%d:%.2f" % (k, aux["d_all"][K_ALL == k].mean()) for k in range(1, 31)))
log("[2B] D1(dt) for dt with >= 30 pairs: %s" % ", ".join("%d:%.2f" % (d, aux["d_all"][DT_ALL == d].mean()) for d in dtv[dtc >= 30]))
log("[2B] skeleton step distances, simplex option: %s ; nearest-vertex option: %s" % (dict(sorted(collections.Counter(aux["sk"].tolist()).items())), dict(sorted(collections.Counter(aux["skn"].tolist()).items()))))
log("\n=== 2C insertion cells: T_ab(h) = counts of (j_n -> j_n+1) given h_n+1 ===")
for g in HV + ["all"]:
    s = (H1 == g) if g != "all" else np.ones(N - 1, dtype=bool); T = np.zeros((7, 7), dtype=int)
    for a, b in zip(J[:-1][s], J[1:][s]): T[a, b] += 1
    used = [a for a in range(7) if T[a].any() or T[:, a].any()]
    log("[2C] h=%s (n=%d): rows j_n, cols j_n+1 over j in %s: %s" % (g, s.sum(), used, [[int(T[a, b]) for b in used] for a in used]))
rho_ex = [Fr(int(a), int(b)) for a, b in zip(np.abs(np.diff(Y, axis=0)).sum(1), np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(Cv)))]
log("[2C] contraction ratio rho_n (exact): <= 1 at all %d steps: %s ; = 1 at %d steps" % (len(rho_ex), all(r <= 1 for r in rho_ex), sum(r == 1 for r in rho_ex)))
for g in HV: log("[2C] rho by h=%2d: n=%4d mean %.4f" % (g, (H1 == g).sum(), aux["rho"][H1 == g].mean()))
for a in range(7):
    for b in range(7):
        s = (J[:-1] == a) & (J[1:] == b)
        if s.any(): log("[2C] rho by (j_n,j_n+1)=(%d,%d): n=%4d mean %.4f" % (a, b, s.sum(), aux["rho"][s].mean()))
a1 = (F[:-1] == 1) & INX[:-1]; a2 = (F[:-1] == 1) & ~INX[:-1]
log("[2C] f_n+1 after (f_n=1, C in x): %s ; after (f_n=1, C not in x): %s" % (dict(sorted(collections.Counter(F[1:][a1].tolist()).items())), dict(sorted(collections.Counter(F[1:][a2].tolist()).items()))))
log("\n=== 2D the specified information quantities with S_n = m_n ===")
Hm = ent(M[1:]); Hph = ent(phi[:-1] * 100 + H1)
log("NON-IDENTIFIABLE 2D: all %d states are distinct, so for EVERY order in Sigma_N the plug-in values are fixed: "
    "I(S_n;S_n+1) = H(S_n+1) = log2(%d) = %.4f, I((phi,h);S_n+1) = H(phi_n,h_n+1) = %.4f, TE = 0 (each S_n value occurs once). "
    "These three numbers cannot distinguish the observed order from any permutation; they are reported, and the supplementary projections are listed separately." % (N, N - 1, Hm, Hph))

# =============================== Sigma_N ===============================
import multiprocessing as mp
def _chunk(args):
    seed_seq, nper = args; rg = np.random.default_rng(seed_seq); out = []
    for _ in range(nper):
        qq = quantities(rg.permutation(N)); out.append([qq[k] for k in names])
    return out
NW = 4; per = [B // NW + (1 if i < B % NW else 0) for i in range(NW)]
log("\nrunning %d permutations of the state index (dates fixed) in %d deterministic streams (SeedSequence(%d).spawn(%d)) ..." % (B, NW, SEED, NW))
with mp.get_context("fork").Pool(NW) as pool:
    chunks = pool.map(_chunk, list(zip(np.random.SeedSequence(SEED).spawn(NW), per)))
arr = np.array([row for ch in chunks for row in ch])
PERM = {k: arr[:, i] for i, k in enumerate(names)}
log("     done (%.0fs)" % (time.time() - T0))
# RQA
Dy = np.abs(Y[:, None, :] - Y[None, :, :]).sum(2); iu = np.triu_indices(N, 1)
EPS = [int(np.quantile(Dy[iu], q)) for q in (0.01, 0.05)]
log("PARAMETER 2D recurrence: the specification gives no epsilon ; distance L1 on y (= 7 x Wasserstein-1 between the merged multisets), epsilon = 1%% and 5%% quantiles of all pairwise distances = %s, l_min = 2" % EPS)
def rqa(D, eps):
    R = D <= eps; n = len(D); rec = 0; lines = collections.Counter()
    for d in range(1, n):
        dg = np.diagonal(R, d).astype(np.int8); rec += int(dg.sum())
        if dg.any():
            e = np.diff(np.concatenate([[0], dg, [0]])); st_ = np.nonzero(e == 1)[0]; en = np.nonzero(e == -1)[0]
            for L in (en - st_): lines[int(L)] += 1
    inl = sum(L * c for L, c in lines.items() if L >= 2); pl = np.array([c for L, c in lines.items() if L >= 2], dtype=float)
    return rec / (n * (n - 1) / 2), (inl / rec if rec else 0.0), (float(-(pl / pl.sum() * np.log2(pl / pl.sum())).sum()) if pl.size else 0.0)
for eps in EPS:
    o = rqa(Dy, eps); pr = np.array([rqa(Dy[np.ix_(p_, p_)], eps) for p_ in (RNG.permutation(N) for _ in range(B_RQA))])
    for i, nm in enumerate(("RR", "DET", "ENTR")):
        k = "2D %s (eps=%d)" % (nm, eps); obs[k] = o[i]; PERM[k] = pr[:, i]; names.append(k)
log("NOTE 2D: RR is invariant under every permutation of the state index (it counts recurrent pairs of the same point set), so it is DEGENERATE against Sigma_N by construction ; DET and ENTR depend on the order")
log("     RQA done (%.0fs)" % (time.time() - T0))

# =============================== Section 3: decision ===============================
res = {}
for k in names:
    pd = PERM[k]; o = obs[k]; lo, hi = np.quantile(pd, [0.025, 0.975]); nb = len(pd)
    pl_ = (1 + (pd <= o + 1e-12).sum()) / (nb + 1); pu_ = (1 + (pd >= o - 1e-12).sum()) / (nb + 1)
    res[k] = dict(o=o, lo=lo, hi=hi, p=min(1.0, 2 * min(pl_, pu_)), inside=bool(lo - 1e-12 <= o <= hi + 1e-12), degenerate=bool(pd.max() - pd.min() < 1e-12))
keys = sorted(res, key=lambda k: res[k]["p"]); mt = len(keys); prev = 1.0
for r_, k in reversed(list(enumerate(keys, 1))):
    prev = min(prev, res[k]["p"] * mt / r_); res[k]["q"] = prev
log("\n%-78s %11s %23s %8s %8s %s" % ("quantity (section of the specification)", "observed", "Sigma_N central 95%", "p(2s)", "q_BH", "flag"))
for k in names:
    r = res[k]
    flag = "DEGENERATE" if r["degenerate"] else ("OUTSIDE" if not r["inside"] else "") + ("  q<0.05" if r["q"] < 0.05 else "")
    log("%-78s %11.5g [%10.5g,%10.5g] %8.4f %8.4f %s" % (k[:78], r["o"], r["lo"], r["hi"], r["p"], r["q"], flag))
c1, c2 = res["2D I(S_n; S_n+1)  [S = m, as specified]"], res["2D I((phi_n, h_n+1); S_n+1)  [as specified]"]
c3a, c3b = res["2B D1(dt) between-dt SS"], res["2B D1(dt) slope (least squares)"]
log("\n=== Section 3: decision criterion ===")
log("condition 1  I(S_n;S_n+1) within Sigma_N bounds: %s%s" % (c1["inside"], " (NON-IDENTIFIABLE: identical for every permutation)" if c1["degenerate"] else ""))
log("condition 2  I((phi_n,h_n+1);S_n+1) within Sigma_N bounds: %s%s" % (c2["inside"], " (NON-IDENTIFIABLE: identical for every permutation)" if c2["degenerate"] else ""))
log("condition 3  D1(dt) constant: between-dt SS within bounds: %s (p=%.4f) ; slope within bounds: %s (p=%.4f)" % (c3a["inside"], c3a["p"], c3b["inside"], c3b["p"]))
sig = [k for k in names if res[k]["q"] < 0.05 and not res[k]["degenerate"]]
out_ = [k for k in names if not res[k]["inside"] and not res[k]["degenerate"]]
def operator_type(k):
    if "phi" in k and "h" not in k.replace("phi", ""): return "phi-dependence -> periodic modulation on subsets of P_128"
    if ("h_n" in k or "h=" in k or "between-h" in k or "dt" in k or "(phi_n,h" in k or "(phi,h)" in k): return "h/time-gap dependence -> interval-dependent dynamics in V_0" if "phi" not in k else "(phi,h) dependence -> non-autonomous coupling"
    return "(m_n, j_n) -> (m_n+1, j_n+1) dependence -> transition/memory law within the PL cells"
log("quantities outside the central 95%% interval of Sigma_N: %d of %d (about %.1f expected by chance alone)" % (len(out_), len(names) - sum(res[k]["degenerate"] for k in names), 0.05 * (len(names) - sum(res[k]["degenerate"] for k in names))))
log("quantities significant after Benjamini-Hochberg (q < 0.05): %d" % len(sig))
for k in sig: log("   %s  ->  %s" % (k, operator_type(k)))
if not sig and c3a["inside"] and c3b["inside"]:
    log("DECISION: conditions 1-2 are non-identifiable on these data (all states distinct) ; condition 3 holds ; no quantity deviates after multiple-testing correction "
        "-> within the resolution of these quantities, the data are consistent with case A (t_n an order index not coupled to the geometry of P_128 or to Phi). "
        "This is a statement about these measured quantities and B permutations, not a proof that no coupling exists.")
else:
    log("DECISION: deviating quantities listed above define the coupling (section 3, second bullet).")
log("total time %.0fs ; seed %d ; B = %d ; B_RQA = %d" % (time.time() - T0, SEED, B, B_RQA))
