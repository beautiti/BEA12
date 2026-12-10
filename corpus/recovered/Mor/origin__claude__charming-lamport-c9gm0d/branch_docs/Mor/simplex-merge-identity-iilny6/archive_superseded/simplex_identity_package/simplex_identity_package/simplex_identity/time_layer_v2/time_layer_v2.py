# time_layer_v2.py - implementation of the owner's specification "אובייקטים מתמטיים ומרחבים", sections 1-4, and nothing else.
#   Section 1: objects (D, Phi, Psi, P_128, pi, O, h, phi), validated against the configuration.
#   Section 2: the three cases A/B/C are the hypotheses; they are decided in section 4.
#   Section 3: A (facets, E_phi, interior/boundary sequences), B (step vectors, lags, D1, skeleton), C (cells j, rho/Delta, fibres).
#   Section 4: Sigma_N (state-index permutations, dates fixed, documented seed) and the decision criterion as written.
# Every definition the specification leaves open is read from config.json; nothing else is added.
# Outputs (this folder): report.txt (stdout), states.csv, transitions.csv.
# Usage (repository root):  python3 -I simplex_identity/time_layer_v2/time_layer_v2.py
import json, datetime, collections, sys, time, hashlib, csv, os, re, shutil, subprocess, tempfile, warnings
import multiprocessing as mp
from fractions import Fraction as Fr
import numpy as np, openpyxl
warnings.filterwarnings("ignore")
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__))
def log(*a): print(*a); sys.stdout.flush()
def require(c, msg):
    if not c: raise ValueError("VALIDATION ERROR: " + msg)
CFG = json.load(open(os.path.join(HERE, "config.json"))); S1, S3, S4 = CFG["section_1"], CFG["section_3"], CFG["section_4"]
require(S4["B"] >= S4["min_B"], "B = %d < min_B = %d" % (S4["B"], S4["min_B"]))
log("config sha256 %s ; data sha256 %s" % (hashlib.sha256(open(os.path.join(HERE, "config.json"), "rb").read()).hexdigest(), hashlib.sha256(open(S1["data_path"], "rb").read()).hexdigest()))

# ================================ SECTION 1 - objects ================================
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = [r for r in list(openpyxl.load_workbook(S1["data_path"], read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
d0 = datetime.date.fromisoformat(S1["observations"]["regime_first_date"]); i0 = next(i for i, r in enumerate(recs) if r[0] == d0); O = recs[i0:]; N = len(O)
require(N == S1["observations"]["expected_N"], "N = %d" % N)
t = np.array([d.toordinal() for d, _, _ in O], dtype=np.int64); require(bool((np.diff(t) > 0).all()), "t_n not strictly increasing")
h = np.diff(t); phi = t % 7                                         # h[n] = h_{n+1}, n = 0..N-2
X = np.array([x for _, x, _ in O], dtype=np.int64); C = np.array([c for _, _, c in O], dtype=np.int64)
xl, xh = S1["D"]["x_values"]; cl, ch = S1["D"]["C_values"]
require(bool((np.diff(X, axis=1) > 0).all() and X.min() >= xl and X.max() <= xh and C.min() >= cl and C.max() <= ch), "observation outside D")
Y = np.sort(np.hstack([X, C[:, None]]), axis=1); M = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), xh - Y[:, 6:7]])
require(bool((M.sum(1) == 36).all() and (M >= 0).all()), "Phi(x, C) not in Q ∩ Lambda")
J = (X < C[:, None]).sum(1); INX = (X == C[:, None]).any(1)
for n in range(N): require(Y[n, J[n]] == C[n] and (J[n] == 0 or Y[n, J[n] - 1] < C[n]), "Psi at n=%d" % n)
def fibre(m):
    y = [1 + sum(m[:k]) for k in range(1, 8)]; out = []
    for c in range(cl, ch + 1):
        if c in y:
            r = list(y); r.remove(c)
            if all(a < b for a, b in zip(r, r[1:])) and r[0] >= xl and r[-1] <= xh: out.append((tuple(r), c))
    return out
F = np.array([len(fibre(list(M[n]))) for n in range(N)])
for n in range(N): require((tuple(X[n]), int(C[n])) in fibre(list(M[n])), "observation %d not in its fibre" % n)
require(S1["pi"]["expected_range"][0] <= F.min() and F.max() <= S1["pi"]["expected_range"][1], "fibre sizes outside configured range")
blob = open(S1["P128"]["certificate"], "rb").read()
require(hashlib.sha256(blob).hexdigest() == open(S1["P128"]["certificate_sha256_file"]).read().split()[0], "P_128 certificate hash")
cert = json.loads(blob); V = [tuple(v) for v in cert["vertices"]]; H = [(tuple(x["a"]), x["b"]) for x in cert["inequalities_a_dot_m_le_b"]]
ex = S1["P128"]["expected"]; require((len(V), len(H), len(cert["edges"]), len(cert["triangulation_simplices"])) == (ex["vertices"], ex["facets"], ex["edges"], ex["simplices"]), "P_128 counts")
A = np.array([a for a, b in H], dtype=np.int64); bv = np.array([b for a, b in H], dtype=np.int64)
require(bool(((M @ A.T) <= bv).all()), "observation outside P_128")
log("[1] D, Phi, Psi, pi, P_128 validated on all %d observations ; t_0 = %s, t_N-1 = %s ; all m_n distinct: %s" % (N, O[0][0], O[-1][0], len({tuple(r) for r in M.tolist()}) == N))
log("[1] phi_n -> weekday: %s" % {int(p): datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in sorted({int(a): int(b) for a, b in zip(phi, t)}.items())})

# ---- exact derived objects ----
INC = (M @ A.T) == bv; NF = INC.sum(1)
def irank(R):
    R = [list(r) for r in R]
    if not R: return 0
    rk, pv, nc = 0, 1, len(R[0])
    for c in range(nc):
        p = next((i for i in range(rk, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(rk + 1, len(R)): R[i] = [(R[rk][c] * R[i][j] - R[i][c] * R[rk][j]) // pv for j in range(nc)]
        pv = R[rk][c]; rk += 1
    return rk
A7 = [[a[k] - a[7] for k in range(7)] for a, b in H]
DIM = np.array([7 - irank([A7[i] for i in np.nonzero(INC[n])[0]]) for n in range(N)])
CLS = np.where(NF == 0, 0, np.where(INX, 2, 1)); CN = ["interior", "boundary", "inner boundary (C in x)"]
require(all(NF[n] >= 1 for n in range(N) if INX[n]), "inner boundary point not on the boundary")
Vv = np.diff(M, axis=0); require(bool((Vv.sum(1) == 0).all()), "v_n not in V_0")
L1 = np.abs(Vv).sum(1); L2s = (Vv * Vv).sum(1); Li = np.abs(Vv).max(1)
DEN = np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(C)); NUM = np.abs(np.diff(Y, axis=0)).sum(1)
require(bool((DEN > 0).all()), "rho undefined (two identical consecutive (x, C))"); DEL = DEN - NUM; require(bool((DEL >= 0).all()), "Delta < 0")
RHO = [Fr(int(a), int(b)) for a, b in zip(NUM, DEN)]
YV = np.array([[1 + sum(v[:k]) for k in range(1, 8)] for v in V], dtype=np.int64)
DNV = np.abs(Y[:, None, :] - YV[None]).sum(2); NEAR = DNV == DNV.min(1, keepdims=True)
adj = collections.defaultdict(set)
for a, b in cert["edges"]: adj[a].add(b); adj[b].add(a)
GD = np.full((len(V), len(V)), 10 ** 6, dtype=np.int64)
for s in range(len(V)):
    GD[s, s] = 0; q = [s]
    while q:
        nq = []
        for u in q:
            for w in adj[u]:
                if GD[s, w] > GD[s, u] + 1: GD[s, w] = GD[s, u] + 1; nq.append(w)
        q = nq
require(int(GD.max()) < 10 ** 6, "skeleton graph disconnected")
DMIN = np.array([GD[NEAR[n]].min(0) for n in range(N)]); SK = np.where(NEAR[1:], DMIN[:-1], 10 ** 6).min(1)
with open(os.path.join(HERE, "states.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n", "date", "t", "phi", "x", "C", "y", "m", "j", "tight_facets", "n_tight", "dim_min_face", "class", "fibre_size", "nearest_vertices"])
    for n in range(N):
        w.writerow([n, O[n][0], int(t[n]), int(phi[n]), " ".join(map(str, X[n])), int(C[n]), " ".join(map(str, Y[n])), " ".join(map(str, M[n])), int(J[n]),
                    " ".join(map(str, np.nonzero(INC[n])[0])), int(NF[n]), int(DIM[n]), CN[CLS[n]], int(F[n]), " ".join(map(str, np.nonzero(NEAR[n])[0]))])
with open(os.path.join(HERE, "transitions.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n", "h_n+1", "phi_n", "phi_n+1", "v_n", "L1", "L2_squared", "Linf", "j_n", "j_n+1", "rho", "Delta", "class_n", "class_n+1", "skeleton_distance"])
    for n in range(N - 1):
        w.writerow([n, int(h[n]), int(phi[n]), int(phi[n + 1]), " ".join(map(str, Vv[n])), int(L1[n]), int(L2s[n]), int(Li[n]), int(J[n]), int(J[n + 1]), str(RHO[n]), int(DEL[n]), CN[CLS[n]], CN[CLS[n + 1]], int(SK[n])])
log("[1] exact tables: states.csv (%d rows: m_n, tight facets, dim, class, j_n, f_n), transitions.csv (%d rows: v_n, h_n+1, phi_n, phi_n+1, (j_n, j_n+1), rho, Delta)" % (N, N - 1))
def dist(a): return dict(sorted(collections.Counter(np.asarray(a).tolist()).items()))
PHV = sorted(set(phi.tolist())); HV = sorted(set(h.tolist()))
log("[1] phi_n: %s ; h_n+1: %s" % (dist(phi), dist(h)))

# ================================ SECTION 3A ================================
log("\n================ SECTION 3A - geometry and topology on Q and P_128 ================")
log("[3A] facet incidence: tight-facet count |F(m_n)| %s ; dimension of the minimal face %s ; facets tight at >= 1 observation: %d of 128" % (dist(NF), dist(DIM), int((INC.sum(0) > 0).sum())))
log("[3A] tight-facet frequencies (facet: observations): %s" % {int(f): int(c) for f, c in enumerate(INC.sum(0)) if c})
for g in PHV:
    s = phi == g; log("[3A] phi_n=%d (n=%d): dim %s ; facets tight in this group: %s" % (g, s.sum(), dist(DIM[s]), sorted(np.nonzero(INC[s].sum(0))[0].tolist())))
hh = np.concatenate([h, [-1]])
for g in HV:
    s = hh == g; log("[3A] h_n+1=%d (n=%d): dim %s ; facets tight in this group: %s" % (g, s.sum(), dist(DIM[s]), sorted(np.nonzero(INC[s].sum(0))[0].tolist())))
for g in PHV:
    idx = np.nonzero(phi == g)[0]; R = [tuple(int(v) for v in M[n]) for n in idx]
    inside = all(sum(a * b for a, b in zip(hs[0], r)) <= hs[1] for r in R for hs in H)
    bc = [Fr(sum(r[k] for r in R), len(R)) for k in range(8)]
    cov = [[Fr(sum((r[a] - bc[a]) * (r[b] - bc[b]) for r in R), len(R)) for b in range(8)] for a in range(8)]
    log("[3A] E_phi, phi=%d, n=%d: conv(E_phi) ⊆ P_128: %s ; barycentre = (%s)" % (g, len(R), inside, ", ".join(map(str, bc))))
    log("[3A]     inertia matrix (exact) = %s" % [[str(cov[a][b]) for b in range(8)] for a in range(8)])
exe = shutil.which("normaliz")
for g in PHV:
    pts = sorted({tuple(int(v) for v in M[n][:7]) for n in range(N) if phi[n] == g})
    if len(pts) < 2: log("[3A] conv(E_phi) phi=%d: a single point" % g); continue
    if not exe: log("[3A] conv(E_phi) phi=%d: normaliz not installed - volume not computed" % g); continue
    with tempfile.TemporaryDirectory() as td:
        f_ = os.path.join(td, "e.in"); open(f_, "w").write("amb_space 7\nvertices %d\n%s\nVolume\n" % (len(pts), "\n".join(" ".join(map(str, p)) + " 1" for p in pts)))
        try: subprocess.run([exe, "-x=4", f_], capture_output=True, timeout=600); o = open(os.path.join(td, "e.out")).read()
        except subprocess.TimeoutExpired: log("[3A] conv(E_phi) phi=%d: volume NOT computed (Normaliz > 600 s)" % g); continue
    da = re.search(r"affine dimension of the polyhedron = (\d+)", o); vo = re.search(r"volume \(lattice normalized\) = (\d+)", o); nv = re.search(r"(\d+) vertices of polyhedron", o)
    log("[3A] conv(E_phi) phi=%d: affine dimension %s, vertices %s, normalized volume %s = %s of P_128" % (g, da.group(1), nv.group(1), vo.group(1), Fr(int(vo.group(1)), cert["claimed"]["normalized_volume"])))
TM = np.zeros((3, 3), dtype=int)
for a, b in zip(CLS[:-1], CLS[1:]): TM[a, b] += 1
log("[3A] classes %s ; transitions class_n -> class_n+1 (rows/cols %s): %s" % (dict(zip(CN, np.bincount(CLS, minlength=3).tolist())), CN, TM.tolist()))
log("[3A] binary sequences along n: interior/boundary switches %d of %d steps ; inner-boundary switches %d" % (int((np.diff((NF > 0).astype(int)) != 0).sum()), N - 1, int((np.diff(INX.astype(int)) != 0).sum())))
for g in PHV: log("[3A] class by phi=%d: %s" % (g, dict(zip(CN, np.bincount(CLS[phi == g], minlength=3).tolist()))))

# ================================ SECTION 3B ================================
log("\n================ SECTION 3B - vectors and graph distances in V_0 ================")
for g in HV:
    s = h == g; log("[3B] h_n+1=%d (n=%d): ||v||_1 %s ; ||v||_2^2 %s ; ||v||_inf %s" % (g, s.sum(), dist(L1[s]), dist(L2s[s]), dist(Li[s])))
HG = S3["B_h_groups_direct_comparison"]; hgl = ["h=" + "/".join(map(str, g_)) for g_ in HG]
for g_, lab in zip(HG, hgl):
    s = np.isin(h, g_); log("[3B] direct comparison group %s (n=%d): mean ||v||_1 = %s, mean ||v||_2^2 = %s, mean ||v||_inf = %s" % (lab, s.sum(), Fr(int(L1[s].sum()), int(s.sum())), Fr(int(L2s[s].sum()), int(s.sum())), Fr(int(Li[s].sum()), int(s.sum()))))
for k in S3["B_lags_k"]:
    d = (Vv[:-k] * Vv[k:]).sum(1); cs = d / np.sqrt(L2s[:-k] * L2s[k:]); dl = np.abs(Vv[:-k] - Vv[k:]).sum(1)
    log("[3B] lag k=%2d: mean v_n.v_n+k = %s ; mean cos = %.6f ; mean ||v_n - v_n+k||_1 = %s" % (k, Fr(int(d.sum()), len(d)), cs.mean(), Fr(int(dl.sum()), len(dl))))
KX = S3["B_D1"]["max_k"]
IA = np.concatenate([np.arange(N - k) for k in range(1, KX + 1)]); JA = np.concatenate([np.arange(k, N) for k in range(1, KX + 1)]); KA = np.concatenate([np.full(N - k, k) for k in range(1, KX + 1)])
DT = t[JA] - t[IA]; dtv, dtc = np.unique(DT, return_counts=True); KEEP = np.isin(DT, dtv[dtc >= S3["B_D1"]["min_pairs_per_dt"]])
DA = np.abs(M[JA] - M[IA]).sum(1)
log("[3B] D1(dn=k), k=1..%d: %s" % (KX, ", ".join("%d:%s" % (k, Fr(int(DA[KA == k].sum()), int((KA == k).sum()))) for k in range(1, KX + 1))))
log("[3B] D1(dt), dt with >= %d pairs: %s" % (S3["B_D1"]["min_pairs_per_dt"], ", ".join("%d:%.4f" % (d, DA[DT == d].mean()) for d in dtv[dtc >= S3["B_D1"]["min_pairs_per_dt"]])))
log("[3B] skeleton distance between consecutive states: %s" % dist(SK))
for g in HV: log("[3B] skeleton distance at h_n+1=%d: %s" % (g, dist(SK[h == g])))

# ================================ SECTION 3C ================================
log("\n================ SECTION 3C - coupling to the PL maps Phi, Psi ================")
for g in HV:
    s = h == g; T = np.zeros((7, 7), dtype=int)
    for a, b in zip(J[:-1][s], J[1:][s]): T[a, b] += 1
    u = [a for a in range(7) if T[a].any() or T[:, a].any()]
    log("[3C] transition matrix j_n -> j_n+1 at h_n+1=%d (n=%d), j in %s: %s" % (g, s.sum(), u, [[int(T[a, b]) for b in u] for a in u]))
for g in PHV: log("[3C] j_n distribution at phi=%d: %s" % (g, dist(J[phi == g])))
log("[3C] rho_n <= 1 at all %d transitions: %s ; isometries Delta_n = 0: %d ; strict contractions Delta_n > 0: %d ; Delta distribution %s" % (N - 1, all(r <= 1 for r in RHO), int((DEL == 0).sum()), int((DEL > 0).sum()), dist(DEL)))
for g in HV: log("[3C] h_n+1=%d: Delta %s ; mean rho = %s" % (g, dist(DEL[h == g]), sum((RHO[i] for i in np.nonzero(h == g)[0]), Fr(0)) / int((h == g).sum())))
for a in range(7):
    for b in range(7):
        s = (J[:-1] == a) & (J[1:] == b)
        if s.any(): log("[3C] (j_n, j_n+1) = (%d, %d): n=%d ; Delta %s ; mean rho = %s" % (a, b, s.sum(), dist(DEL[s]), sum((RHO[i] for i in np.nonzero(s)[0]), Fr(0)) / int(s.sum())))
FT = np.zeros((6, 6), dtype=int)
for a, b in zip(F[:-1], F[1:]): FT[a, b] += 1
log("[3C] f_n -> f_n+1 (rows f_n = 1..5, columns f_n+1 = 1..5): %s" % FT[1:, 1:].tolist())
for g in PHV: log("[3C] f_n distribution at phi=%d: %s" % (g, dist(F[phi == g])))
a1 = (F[:-1] == 1) & INX[:-1]; a2 = (F[:-1] == 1) & ~INX[:-1]
log("[3C] f_n+1 after f_n=1 with C_n in x_n (n=%d): %s ; after f_n=1 with C_n not in x_n (n=%d): %s" % (a1.sum(), dist(F[1:][a1]), a2.sum(), dist(F[1:][a2])))

# ================================ SECTION 4 - Sigma_N ================================
def tv(a, b):                                        # total variation distance between the empirical distributions of a and b
    ca, cb = collections.Counter(np.asarray(a).tolist()), collections.Counter(np.asarray(b).tolist())
    return 0.5 * sum(abs(ca[k] / len(a) - cb[k] / len(b)) for k in set(ca) | set(cb))
def wtv(vals, groups):                               # sum_g (n_g / N) TV(vals | g, vals)
    vals = np.asarray(vals); groups = np.asarray(groups)
    return sum((groups == g).mean() * tv(vals[groups == g], vals) for g in np.unique(groups))
def wl1(mat, groups):                                # sum_g (n_g / N) || mean(mat | g) - mean(mat) ||_1
    mu = mat.mean(0); return sum((groups == g).mean() * np.abs(mat[groups == g].mean(0) - mu).sum() for g in np.unique(groups))
def wvar(vals, groups):                              # sum_g (n_g / N) (mean(vals | g) - mean(vals))^2
    vals = np.asarray(vals, float); mu = vals.mean(); return sum((groups == g).mean() * (vals[groups == g].mean() - mu) ** 2 for g in np.unique(groups))
def quantities(p):
    m, y, x, c, jj, ff, nf, dm, inc, cls, inx = M[p], Y[p], X[p], C[p], J[p], F[p], NF[p], DIM[p], INC[p].astype(float), CLS[p], INX[p]
    v = np.diff(m, axis=0); l1 = np.abs(v).sum(1); l2 = (v * v).sum(1); li = np.abs(v).max(1); q = {}
    # 3A
    q["3A dim of minimal face vs phi_n (wTV)"] = wtv(dm, phi); q["3A dim of minimal face vs h_n+1 (wTV)"] = wtv(dm[:-1], h)
    q["3A facet incidence vs phi_n (wL1 of incidence rates)"] = wl1(inc, phi); q["3A facet incidence vs h_n+1 (wL1)"] = wl1(inc[:-1], h)
    q["3A barycentres of E_phi (sum n_g/N ||bar m_g - bar m||^2)"] = float(sum((phi == g).mean() * ((m[phi == g].mean(0) - m.mean(0)) ** 2).sum() for g in PHV))
    tr = ((m - m.mean(0)) ** 2).sum(1).mean()
    q["3A inertia of E_phi (sum n_g/N |tr Cov_g - tr Cov|)"] = float(sum((phi == g).mean() * abs(((m[phi == g] - m[phi == g].mean(0)) ** 2).sum(1).mean() - tr) for g in PHV))
    q["3A interior/boundary switches along n"] = float((np.diff((nf > 0).astype(int)) != 0).sum()); q["3A inner-boundary switches along n"] = float((np.diff(inx.astype(int)) != 0).sum())
    # 3B
    for nm, arr in (("||v||_1", l1), ("||v||_2", l2), ("||v||_inf", li)):
        q["3B %s vs h_n+1 (wTV)" % nm] = wtv(arr, h)
        for (g1, l1_), (g2, l2_) in ((( HG[0], hgl[0]), (HG[1], hgl[1])), ((HG[0], hgl[0]), (HG[2], hgl[2])), ((HG[1], hgl[1]), (HG[2], hgl[2]))):
            q["3B %s %s vs %s (TV)" % (nm, l1_, l2_)] = tv(arr[np.isin(h, g1)], arr[np.isin(h, g2)])
    for k in S3["B_lags_k"]:
        d = (v[:-k] * v[k:]).sum(1)
        q["3B lag %d mean v_n.v_n+k" % k] = float(d.mean()); q["3B lag %d mean cos" % k] = float((d / np.sqrt(l2[:-k] * l2[k:])).mean()); q["3B lag %d mean ||v_n-v_n+k||_1" % k] = float(np.abs(v[:-k] - v[k:]).sum(1).mean())
    da = np.abs(m[JA] - m[IA]).sum(1)
    q["3B D1(dt) stability (wvar over dt)"] = wvar(da[KEEP], DT[KEEP]); q["3B D1(dn) stability (wvar over k)"] = wvar(da, KA)
    sk = np.where(NEAR[p][1:], DMIN[p][:-1], 10 ** 6).min(1)
    q["3B mean skeleton distance"] = float(sk.mean()); q["3B skeleton distance vs h_n+1 (wTV)"] = wtv(sk, h)
    # 3C
    q["3C transitions (j_n,j_n+1) vs h_n+1 (wTV)"] = wtv(jj[:-1] * 7 + jj[1:], h); q["3C j_n vs phi_n (wTV)"] = wtv(jj, phi)
    den = np.abs(np.diff(x, axis=0)).sum(1) + np.abs(np.diff(c)); num = np.abs(np.diff(y, axis=0)).sum(1)
    q["3C Delta vs h_n+1 (wTV)"] = wtv(den - num, h); q["3C Delta vs (j_n,j_n+1) (wTV)"] = wtv(den - num, jj[:-1] * 7 + jj[1:]); q["3C mean rho vs h_n+1 (wvar)"] = wvar(num / den, h)
    q["3C f_n+1 vs f_n (wTV)"] = wtv(ff[1:], ff[:-1]); q["3C f_n vs phi_n (wTV)"] = wtv(ff, phi)
    b1 = (ff[:-1] == 1) & inx[:-1]; b2 = (ff[:-1] == 1) & ~inx[:-1]; q["3C f_n+1 after f_n=1: C in x vs C not in x (TV)"] = tv(ff[1:][b1], ff[1:][b2])
    return q
obs = quantities(np.arange(N)); names = list(obs)
def chunk(a):
    ss, k = a; rg = np.random.default_rng(ss); out = []
    for _ in range(k):
        qq = quantities(rg.permutation(N)); out.append([qq[nm] for nm in names])   # one permutation -> all quantities
    return out
B, NW = S4["B"], S4["workers"]; per = [B // NW + (1 if i < B % NW else 0) for i in range(NW)]
log("\n================ SECTION 4 - Sigma_N and decision ================")
log("[4] Sigma_N: permutations of the state index, dates fixed ; seed %d, streams SeedSequence(%d).spawn(%d), B = %d" % (S4["seed"], S4["seed"], NW, B))
with mp.get_context("fork").Pool(NW) as pool: ch_ = pool.map(chunk, list(zip(np.random.SeedSequence(S4["seed"]).spawn(NW), per)))
P = np.array([r for c_ in ch_ for r in c_])
lo_q, hi_q = S4["range_of_Sigma_N"]
require(all(P[:, i].max() > P[:, i].min() for i in range(len(names))), "a quantity is constant over Sigma_N: %s" % [nm for i, nm in enumerate(names) if P[:, i].max() == P[:, i].min()])
log("[4] %-62s %14s %32s %s" % ("quantity (section)", "observed", "Sigma_N range (%.1f%%-%.1f%%)" % (100 * lo_q, 100 * hi_q), "outside"))
dev = []
for i, nm in enumerate(names):
    lo, hi = np.quantile(P[:, i], [lo_q, hi_q]); out = not (lo - 1e-12 <= obs[nm] <= hi + 1e-12)
    if out: dev.append(nm)
    log("[4] %-62s %14.6g [%14.6g, %14.6g] %s" % (nm, obs[nm], lo, hi, "OUTSIDE" if out else ""))
def coupling(nm):
    if "phi" in nm: return "dependence on phi_n -> periodic modulation / rotation"
    if "h_n+1" in nm or "h=" in nm or "D1(dt)" in nm: return "dependence on h_n+1 -> interval-dependent dynamics in V_0"
    return "dependence on (m_n, j_n) -> (m_n+1, j_n+1) -> constraint / transition in the cells of the map"
log("[4] quantities outside the Sigma_N range: %d of %d" % (len(dev), len(names)))
for nm in dev: log("[4]    %s  =>  %s" % (nm, coupling(nm)))
if not dev:
    log("[4] DECISION (section 4): no geometric or algebraic quantity deviates from the Sigma_N range ; D1(dt) is stable ; no dependence of facets, norms, cells or fibres on phi_n or h_n+1 -> supports case A (decoupled time component).")
else:
    log("[4] DECISION (section 4): the quantities above deviate from the Sigma_N range ; each characterises the coupling type shown. Case A is supported only for the quantities that do not deviate.")
log("total time %.0fs" % (time.time() - T0))
