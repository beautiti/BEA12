# 4_time_layer_v6.py - v6: pure geometric-algebraic decision on coupling to time (domain XI), owner's specification and owner's answers:
#   counting set = only the partitions induced by the time coordinates (phi_n, phi_n+1, floor(h/7)) ; exact counts of separable partitions,
#   Cover / Wendel numbers as scale ; threshold M >= 9 points (separation), M >= 8 vectors (cone) ; 100 % of the class and every valid
#   sub-segment ; integer coefficients ; not time-blind, not implied by L1-L4 ; Theta = candidates for m_n+1 after L1-L4 and after the constraints.
#   Sigma_N is outside the decision. No sampling, no statistics, no floating point in any decision.
# Input: geometric_study/config.json, geometric_study/1_hull_certificate.json, R1/data/jspreadsheet.xlsx
#        (quoted, not recomputed: archive_superseded/simplex_identity/time_layer_v2/report.txt, .../claims_check/verify_claims_output.txt)
# Single output: geometric_study/4_time_layer_v6.txt (report, followed by the tables states, transitions, face_transitions).
# Run from the repository root:  python3 -I geometric_study/4_time_layer_v6.py
import io, json, datetime, collections, itertools, math, sys, time, hashlib, csv, os, re, shutil, subprocess, tempfile, warnings
import multiprocessing as mp
from fractions import Fraction as Fr
import numpy as np, openpyxl
warnings.filterwarnings("ignore")
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__))
OUT = open(os.path.join(HERE, "4_time_layer_v6.txt"), "w"); TABLES = {}
def log(*a): print(*a, file=OUT); OUT.flush()
def require(c, msg):
    if not c: raise ValueError("VALIDATION ERROR: " + msg)
CFG = json.load(open(os.path.join(HERE, "config.json"))); S1, S3, S4 = CFG["section_1"], CFG["section_3"], CFG["section_4"]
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
log("certificate %s sha256 %s" % (S1["P128"]["certificate"], hashlib.sha256(blob).hexdigest()))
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
VI = (np.array([list(v) for v in V]) @ A.T) == bv                     # vertex-facet incidence of P_128 (exact)
NEAR = np.array([VI[:, INC[n]].all(1) for n in range(N)])             # vertices of the carrier face (minimal face containing m_n)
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
for fh in [TABLES.setdefault("states", io.StringIO(newline=""))]:
    w = csv.writer(fh); w.writerow(["n", "date", "t", "phi", "x", "C", "y", "m", "j", "tight_facets", "n_tight", "dim_min_face", "class", "fibre_size", "carrier_face_vertices"])
    for n in range(N):
        w.writerow([n, O[n][0], int(t[n]), int(phi[n]), " ".join(map(str, X[n])), int(C[n]), " ".join(map(str, Y[n])), " ".join(map(str, M[n])), int(J[n]),
                    " ".join(map(str, np.nonzero(INC[n])[0])), int(NF[n]), int(DIM[n]), CN[CLS[n]], int(F[n]), " ".join(map(str, np.nonzero(NEAR[n])[0]))])
for fh in [TABLES.setdefault("transitions", io.StringIO(newline=""))]:
    w = csv.writer(fh); w.writerow(["n", "h_n+1", "phi_n", "phi_n+1", "v_n", "L1", "L2_squared", "Linf", "j_n", "j_n+1", "rho", "Delta", "class_n", "class_n+1", "skeleton_distance"])
    for n in range(N - 1):
        w.writerow([n, int(h[n]), int(phi[n]), int(phi[n + 1]), " ".join(map(str, Vv[n])), int(L1[n]), int(L2s[n]), int(Li[n]), int(J[n]), int(J[n + 1]), str(RHO[n]), int(DEL[n]), CN[CLS[n]], CN[CLS[n + 1]], int(SK[n])])
log("[1] exact tables (printed at the end of this file): states (%d rows: m_n, tight facets, dim, class, j_n, f_n), transitions (%d rows: v_n, h_n+1, phi_n, phi_n+1, (j_n, j_n+1), rho, Delta)" % (N, N - 1))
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

# ================================ SECTION 4 - exact algebraic / geometric (owner's text) ================================
import cdd, cdd.gmp
from fractions import Fraction as Fq
from scipy.optimize import linprog
WDN = {p: datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in zip(phi.tolist(), t.tolist())}
log("\n================ SECTION 4 - exact algebraic / geometric ================")
log("[4.0] structure: %s" % CFG["structure_assumption"])
log("[4.0] metrics: states - %s ; steps - %s ; skeleton - %s ; not used - %s" % (CFG["metrics"]["states"], CFG["metrics"]["steps"], CFG["metrics"]["skeleton"], CFG["metrics"]["not_used"]))
log("[4.0] time-blind (excluded from the decision): %s" % CFG["time_blind"])
V2P = "archive_superseded/simplex_identity/time_layer_v2/report.txt"
V2_DECISION = ("%s (sha256 %s), verbatim: %s" % (V2P, hashlib.sha256(open(V2P, "rb").read()).hexdigest(), next(l for l in open(V2P) if "DECISION" in l).strip())) if os.path.exists(V2P) else "%s NOT AVAILABLE in this rerun (quote only)" % V2P
log("[4.0] Sigma_N is OUTSIDE the decision of v6. By contrast, the decision of v2 relied on Sigma_N: %s" % V2_DECISION)
# ---------- 4.1 time coordinates ----------
phin, phin1, w = phi[:-1], phi[1:], h // 7
require(bool(((phin1 - phin) % 7 + 7 * w == h).all()), "time identity")
log("[4.1] identity h_n+1 = (phi_n+1 - phi_n) mod 7 + 7 floor(h_n+1/7) verified for all %d transitions ; for h < 7, h is a function of (phi_n, phi_n+1) ; transitions with h >= 7: %d" % (N - 1, int((h >= 7).sum())))
TC = [(int(a), int(b), int(c)) for a, b, c in zip(phin, phin1, w)]
TCC = collections.Counter(TC)
log("[4.1] full support of (phi_n, phi_n+1, w) with counts: %s" % {"%s->%s,w=%d" % (WDN[a], WDN[b], c): n_ for (a, b, c), n_ in sorted(TCC.items())})
H7 = [i for i in range(N - 1) if h[i] >= 7]
for i in H7: log("[4.1] h >= 7: n=%4d  %s -> %s  h=%2d  %s->%s  w=%d  Delta=%d" % (i, O[i][0], O[i + 1][0], h[i], WDN[int(phin[i])], WDN[int(phin1[i])], w[i], DEL[i]))
log("[4.1] (item 9.4) transitions with h >= 7: %d ; of them with Delta = 0: %d ; these are the only transitions where h carries information beyond (phi_n, phi_n+1)" % (len(H7), sum(int(DEL[i] == 0) for i in H7)))
ZZ = collections.Counter(zip(phin.tolist(), phin1.tolist())); ZZ0 = collections.Counter((a, b) for a, b, c in TC if c == 0)
log("[4.1] counts in Z7 x Z7 (all w | w = 0 only): %s" % ", ".join("%s->%s %d | %d" % (WDN[a], WDN[b], k, ZZ0[(a, b)]) for (a, b), k in sorted(ZZ.items(), key=lambda z: -z[1])))
# ---------- 4.2 Sigma_N: invariance classification ----------
log("[4.2] Sigma_N acts on the state index; quantities that are functions of the set {m_n} only are invariant (time-blind) and excluded from the decision.")
# ---------- 4.2b order-only vs lattice quantities (items 14-16), computed under strictly increasing relabellings g of the values 1..37 ----------
RELAB = (("g(v) = v^2", lambda v: v * v), ("g(v) = 2^v", lambda v: 2 ** v), ("g(v) = v + 50[v > 18]", lambda v: v + 50 * (v > 18)), ("g(v) = v + 100[v > 7]", lambda v: v + 100 * (v > 7)))
for gname, g in RELAB:
    require(all(g(v) < g(v + 1) for v in range(xl, xh)), "relabelling not strictly increasing")
    gX = np.array([[g(int(v)) for v in r] for r in X], dtype=object); gC = np.array([g(int(c)) for c in C], dtype=object); CR = [g(c) for c in range(cl, ch + 1)]
    gJ = np.array([sum(1 for v in gX[n] if v < gC[n]) for n in range(N)]); gINX = np.array([gC[n] in list(gX[n]) for n in range(N)])
    def gfib(yy):
        out = 0
        for c in CR:
            if c in yy:
                r = list(yy); r.remove(c)
                if all(a_ < b_ for a_, b_ in zip(r, r[1:])): out += 1
        return out
    gY = [sorted(list(gX[n]) + [gC[n]]) for n in range(N)]; gF = np.array([gfib(gY[n]) for n in range(N)])
    gM = np.array([[gY[n][0] - g(xl)] + [gY[n][k + 1] - gY[n][k] for k in range(6)] + [g(xh) - gY[n][6]] for n in range(N)], dtype=object)
    gV = np.diff(gM, axis=0); gL1 = np.array([sum(abs(int(x)) for x in r) for r in gV])
    gDEN = np.array([sum(abs(int(a_) - int(b_)) for a_, b_ in zip(gX[n + 1], gX[n])) + abs(int(gC[n + 1]) - int(gC[n])) for n in range(N - 1)])
    gNUM = np.array([sum(abs(int(a_) - int(b_)) for a_, b_ in zip(gY[n + 1], gY[n])) for n in range(N - 1)])
    in128 = sum(1 for n in range(N) if all(sum(int(a_) * int(x) for a_, x in zip(A[i], gM[n])) <= int(bv[i]) for i in range(len(A))))
    log("[4.2b] %-22s order-only: j unchanged %s, f unchanged %s, [C in x] unchanged %s (all %d states) ; lattice: sum m = %d (not 36), m changed at %d/%d states, m in P_128 at %d/%d, ||v||_1 changed at %d/%d steps, Delta changed at %d/%d steps"
        % (gname, bool((gJ == J).all()), bool((gF == F).all()), bool((gINX == INX).all()), N, g(xh) - g(xl), sum(1 for n in range(N) if list(gM[n]) != list(M[n])), N, in128, N, int((gL1 != L1).sum()), N - 1, int(((gDEN - gNUM) != DEL).sum()), N - 1))
log("[4.2b] items 14-16: j, f and [C in x] are built from comparisons and equality only, hence unchanged under every strictly increasing relabelling (verified above) ; m, Q, P_128, faces, norms and Delta change, i.e. the geometry of P_128 presupposes the integer-lattice structure of the values")
CCP = "archive_superseded/simplex_identity/claims_check/verify_claims_output.txt"
for l in (open(CCP) if os.path.exists(CCP) else []):
    if l.startswith("[12.2]") or l.startswith("[12.3]"): log("[4.2b] quoted from %s (not recomputed here): %s" % (CCP, l.strip()))
# ---------- 4.3 supports and exclusive items ----------
CAR = [tuple(np.nonzero(INC[n])[0].tolist()) for n in range(N)]
def report_support(label, items, classes, names):
    S_ = collections.defaultdict(set)
    for it, cl in zip(items, classes): S_[cl].add(it)
    tot_excl = 0
    for cl in sorted(S_):
        excl = S_[cl] - set().union(*[S_[k] for k in S_ if k != cl]); tot_excl += len(excl)
        log("[4.3] %-22s class %-16s n=%4d : %4d distinct ; only in this class: %4d" % (label, names(cl), sum(1 for c in classes if c == cl), len(S_[cl]), len(excl)))
    log("[4.3] %-22s total items occurring in exactly one class: %d" % (label, tot_excl))
pn = lambda g: "phi=%d(%s)" % (g, WDN[g]); tn = lambda c: "%s->%s,w=%d" % (WDN[c[0]], WDN[c[1]], c[2])
report_support("carrier faces", CAR, phi.tolist(), pn)
report_support("tight facets", [f for n in range(N) for f in CAR[n]], [int(phi[n]) for n in range(N) for f in CAR[n]], pn)
report_support("cells j", J.tolist(), phi.tolist(), pn)
report_support("fibre sizes f", F.tolist(), phi.tolist(), pn)
report_support("cell transitions", list(zip(J[:-1].tolist(), J[1:].tolist())), TC, tn)
report_support("face transitions", list(zip(CAR[:-1], CAR[1:])), TC, tn)
report_support("source faces m_n", CAR[:-1], TC, tn)
report_support("target faces m_n+1", CAR[1:], TC, tn)
report_support("source cells j_n", J[:-1].tolist(), TC, tn)
report_support("target cells j_n+1", J[1:].tolist(), TC, tn)
report_support("source fibres f_n", F[:-1].tolist(), TC, tn)
report_support("target fibres f_n+1", F[1:].tolist(), TC, tn)
report_support("fibre transitions", list(zip(F[:-1].tolist(), F[1:].tolist())), TC, tn)
log("[4.3] steps v_n: all %d step vectors are distinct, so every step occurs in exactly one class by necessity (time-blind as an exclusivity count)" % len({tuple(v) for v in Vv.tolist()}))
# ---------- 4.4 face-transition relation ----------
REL = collections.Counter(zip(CAR[:-1], CAR[1:]))
src_rep = collections.defaultdict(set); src_cnt = collections.Counter()
for a, b in zip(CAR[:-1], CAR[1:]): src_rep[a].add(b); src_cnt[a] += 1
rep_src = [a for a in src_cnt if src_cnt[a] >= 2]
log("[4.4] face-transition relation F(m_n) -> F(m_n+1): %d distinct pairs ; source faces occurring >= 2 times: %d ; of these with a unique target face: %d -> the relation is %sa function"
    % (len(REL), len(rep_src), sum(1 for a in rep_src if len(src_rep[a]) == 1), "" if all(len(src_rep[a]) == 1 for a in rep_src) else "NOT "))
for fh in [TABLES.setdefault("face_transitions", io.StringIO(newline=""))]:
    wr = csv.writer(fh); wr.writerow(["source_face_tight_facets", "target_face_tight_facets", "time_class", "count"])
    for (a, b, c), k in sorted(collections.Counter(zip(CAR[:-1], CAR[1:], TC)).items()): wr.writerow([" ".join(map(str, a)), " ".join(map(str, b)), tn(c), k])
log("[4.4] full relation with time classes: table face_transitions at the end of this file")
# ---------- 4.5 placing triangulation and skeleton distances ----------
P7 = [list(v[:7]) for v in V]
def hyper(ids):                                         # integer normal (n, c) of the hyperplane through 7 points: n.x = c
    base = P7[ids[0]]; rows = [[P7[i][k] - base[k] for k in range(7)] for i in ids[1:]]
    nrm = [(-1) ** k * irank_det([r[:k] + r[k + 1:] for r in rows]) for k in range(7)]
    return nrm, sum(a * b for a, b in zip(nrm, base))
def irank_det(R):
    Mx = [list(r) for r in R]; n_ = len(Mx); sign, prev = 1, 1
    for c in range(n_ - 1):
        p = next((i for i in range(c, n_) if Mx[i][c] != 0), None)
        if p is None: return 0
        if p != c: Mx[c], Mx[p] = Mx[p], Mx[c]; sign = -sign
        for i in range(c + 1, n_):
            for j in range(c + 1, n_): Mx[i][j] = (Mx[c][c] * Mx[i][j] - Mx[i][c] * Mx[c][j]) // prev
        prev = Mx[c][c]
    return sign * Mx[n_ - 1][n_ - 1]
order = list(range(len(V))); init = [order[0]]
for i in order[1:]:
    if irank([[P7[k][c] - P7[init[0]][c] for c in range(7)] for k in init[1:] + [i]]) == len(init): init.append(i)
    if len(init) == 8: break
TRI_P = [tuple(sorted(init))]
for p in [i for i in order if i not in init]:
    ridges = collections.Counter(); opp = {}
    for s in TRI_P:
        for k in range(8):
            r = tuple(x for x in s if x != s[k]); ridges[r] += 1; opp[r] = s[k]
    new = []
    for r, cnt in ridges.items():
        if cnt != 1: continue
        nrm, c0 = hyper(list(r)); so = sum(a * b for a, b in zip(nrm, P7[opp[r]])) - c0; sp = sum(a * b for a, b in zip(nrm, P7[p])) - c0
        if so * sp < 0: new.append(tuple(sorted(r + (p,))))
    TRI_P += new
vol = sum(abs(irank_det([[P7[i][k] - P7[s[0]][k] for k in range(7)] for i in s[1:]])) for s in TRI_P)
ridges = collections.Counter(r for s in TRI_P for r in itertools.combinations(s, 7))
common = set(range(len(V)))
for s in TRI_P: common &= set(s)
require(vol == cert["claimed"]["normalized_volume"] and max(ridges.values()) <= 2, "placing triangulation certificate failed")
log("[4.5] placing triangulation (exact): %d simplices ; sum |det| = %d = normalized volume of P_128 ; every ridge in <= 2 simplices ; vertices common to all simplices: %d"
    % (len(TRI_P), vol, len(common)))
def adj_inv(Mx):
    n_ = len(Mx); Aug = [[Fq(x) for x in Mx[i]] + [Fq(int(i == j)) for j in range(n_)] for i in range(n_)]; d = Fq(1)
    for c in range(n_):
        p = next(i for i in range(c, n_) if Aug[i][c] != 0)
        if p != c: Aug[c], Aug[p] = Aug[p], Aug[c]; d = -d
        d *= Aug[c][c]; pv = Aug[c][c]; Aug[c] = [x / pv for x in Aug[c]]
        for i in range(n_):
            if i != c and Aug[i][c] != 0: Aug[i] = [x - Aug[i][c] * y for x, y in zip(Aug[i], Aug[c])]
    return [[int(x * d) for x in r[n_:]] for r in Aug], int(d)
P7a = np.array(P7, dtype=np.int64); CONTP = np.zeros((N, len(TRI_P)), dtype=bool)
for si, s in enumerate(TRI_P):
    base = P7a[s[0]]; Ad, d = adj_inv((P7a[list(s[1:])] - base).T.tolist()); lam = (np.array(Ad, dtype=np.int64) @ (M[:, :7] - base).T).T
    if d < 0: lam, d = -lam, -d
    CONTP[:, si] = (lam >= 0).all(1) & (lam.sum(1) <= d)
require(bool(CONTP.any(1).all()), "a state is in no simplex")
VSETP = np.zeros((N, len(V)), dtype=bool)
for n in range(N):
    for si in np.nonzero(CONTP[n])[0]: VSETP[n, list(TRI_P[si])] = True
def skel_dist(VS):
    DM_ = np.array([GD[VS[n]].min(0) for n in range(N)]); return np.where(VS[1:], DM_[:-1], 10 ** 6).min(1)
SKC, SKP = skel_dist(NEAR), skel_dist(VSETP)
log("[4.5] skeleton distance of consecutive states, carrier-face vertices: %s (interior states: carrier face = P_128, %d states)" % (dict(sorted(collections.Counter(SKC.tolist()).items())), int((NF == 0).sum())))
log("[4.5] skeleton distance of consecutive states, placing-simplex vertices: %s" % dict(sorted(collections.Counter(SKP.tolist()).items())))
for c in sorted(TCC): log("[4.5]   class %-16s n=%4d : carrier-face distances %s ; simplex distances %s" % (tn(c), TCC[c], dict(sorted(collections.Counter(SKC[[i for i in range(N - 1) if TC[i] == c]].tolist()).items())), dict(sorted(collections.Counter(SKP[[i for i in range(N - 1) if TC[i] == c]].tolist()).items()))))
# ---------- 4.6 convex hulls (exact): conv(E_phi) and the hulls of the step-vector classes ----------
log("\n================ 4.6 - convex hulls (exact integer / rational arithmetic only) ================")
def affdim(P): P = np.asarray(P); return 0 if len(P) < 2 else irank((P[1:] - P[0]).tolist())
def separate(A_, B_):                                    # exact strict separation a.p < b < a.q with integer a, b (cddlib GMP), verified exactly
    rows = [[-1] + [-int(x) for x in p] + [1] for p in A_] + [[-1] + [int(x) for x in q] + [-1] for q in B_]
    lp = cdd.gmp.linprog_from_array(rows + [[0] * (len(A_[0]) + 2)], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    if lp.status != cdd.LPStatusType.OPTIMAL: return None
    sol = [Fq(v) for v in lp.primal_solution]; L = math.lcm(*[s.denominator for s in sol]); ints = [int(s * L) for s in sol]; g_ = math.gcd(*ints) or 1; ints = [x // g_ for x in ints]
    a, b = ints[:-1], ints[-1]
    require(all(sum(x * y for x, y in zip(a, p)) < b for p in A_) and all(sum(x * y for x, y in zip(a, q)) > b for q in B_), "integer separating hyperplane failed exact verification")
    return a, b
def relint_meet(A_, B_):                                 # Rockafellar Thm 11.3: relint conv(A) ∩ relint conv(B) = ∅  <=>  A, B properly separable
    rows = [[0] + [-int(x) for x in p] + [1] for p in A_] + [[0] + [int(x) for x in q] + [-1] for q in B_]     # b - a.p >= 0 ; a.q - b >= 0
    rows.append([-1] + [sum(int(q[k]) for q in B_) - sum(int(p[k]) for p in A_) for k in range(7)] + [len(A_) - len(B_)])   # total slack >= 1
    lp = cdd.gmp.linprog_from_array(rows + [[0] * 9], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    if lp.status == cdd.LPStatusType.OPTIMAL:
        sol = [Fq(v) for v in lp.primal_solution]; a, b = sol[:7], sol[7]
        require(all(sum(x * y for x, y in zip(a, p)) <= b for p in A_) and all(sum(x * y for x, y in zip(a, q)) >= b for q in B_)
                and sum(b - sum(x * y for x, y in zip(a, p)) for p in A_) + sum(sum(x * y for x, y in zip(a, q)) - b for q in B_) >= 1, "proper separation failed exact verification")
        return False
    require(lp.status == cdd.LPStatusType.INCONSISTENT, "proper-separation LP neither optimal nor inconsistent")
    return True
def contained(A_, B_): return all(separate([a], B_) is None for a in A_)        # a in conv(B)  <=>  {a} and B are not strictly separable
SC = {g: M[phi == g][:, :7] for g in sorted(set(phi.tolist()))}
VC = {c: Vv[[i for i in range(N - 1) if TC[i] == c]][:, :7] for c in sorted(TCC)}
log("[4.6] state classes: %s" % {pn(g): "n=%d affdim %d" % (len(SC[g]), affdim(SC[g])) for g in SC})
log("[4.6] step classes:  %s" % {tn(c): "n=%d affdim %d" % (len(VC[c]), affdim(VC[c])) for c in VC})
log("[4.6] method: relative interiors meet <=> no proper separating hyperplane exists (Rockafellar, Convex Analysis, Thm 11.3), exact LP ; conv(A) ⊆ conv(B) <=> no point of A is strictly separable from B, exact LP")
HULL = {}
for fam, CL, nm in (("states", SC, pn), ("steps", VC, tn)):
    for k1, k2 in itertools.combinations(sorted(CL), 2):
        mt = relint_meet(CL[k1].tolist(), CL[k2].tolist())
        c12 = contained(CL[k1].tolist(), CL[k2].tolist()); c21 = contained(CL[k2].tolist(), CL[k1].tolist())
        HULL[(fam, k1, k2)] = (mt, c12, c21)
        log("[4.6] %-6s %-16s | %-16s : relative interiors meet %-5s ; conv(1) ⊆ conv(2): %-5s ; conv(2) ⊆ conv(1): %s" % (fam, nm(k1), nm(k2), mt, c12, c21))
log("[4.6] states: pairs with meeting relative interiors %d of %d ; containments %d" % (sum(v[0] for k, v in HULL.items() if k[0] == "states"), sum(1 for k in HULL if k[0] == "states"), sum(v[1] + v[2] for k, v in HULL.items() if k[0] == "states")))
log("[4.6] steps:  pairs with meeting relative interiors %d of %d ; containments %d" % (sum(v[0] for k, v in HULL.items() if k[0] == "steps"), sum(1 for k in HULL if k[0] == "steps"), sum(v[1] + v[2] for k, v in HULL.items() if k[0] == "steps")))

# ---------- 4.7 separating hyperplanes with integer coefficients, over the partitions induced by the time coordinates ----------
log("\n================ 4.7 - integer separating hyperplanes over the time-induced partitions (exact LP, cddlib GMP) ================")
def cover(M_, d_=7): return 2 * sum(math.comb(M_ - 1, k) for k in range(d_ + 1))       # Cover (1965): separable dichotomies of M points in general position, affine R^d
def wendel(M_, d_=7): return 2 * sum(math.comb(M_ - 1, k) for k in range(d_))          # Wendel (1962): sign patterns of M vectors in general position in R^d lying in an open half-space
def scale_txt(count, M_): return ("%d/2^%d = %s" % (count, M_, Fq(count, 2 ** M_))) if M_ <= 64 else ("%d/2^%d (< 2^-%d)" % (count, M_, M_ - count.bit_length()))
SEP = []                                                 # (family, label, A-class description, n_A, n_B, result)
def run_family(fam, items):
    k = 0
    for lab, A_, B_ in items:
        r = separate(A_.tolist(), B_.tolist()); M_ = len(A_) + len(B_); k += bool(r)
        SEP.append((fam, lab, len(A_), len(B_), r))
        log("[4.7] %-24s %-44s n = %4d + %4d (M = %4d): separable %-5s ; Cover scale C(M,8) = %s%s" % (fam, lab, len(A_), len(B_), M_, bool(r), scale_txt(cover(M_), M_), ("  a = %s, b = %d" % (r[0], r[1])) if r else ""))
    log("[4.7] %-24s exact count: %d of %d time-induced partitions are separable by an integer hyperplane" % (fam, k, len(items)))
GS = sorted(SC)
run_family("states: pairs of E_phi", [("%s | %s" % (pn(a), pn(b)), SC[a], SC[b]) for a, b in itertools.combinations(GS, 2)])
bip = []
for mask in range(1, 2 ** 7 - 1):
    if mask & 1: continue                                # unordered: phi=0 always on side B ; 63 non-trivial bipartitions of the 7 phi-classes
    Aset = [g for g in range(7) if mask >> g & 1]; a = np.isin(phi, Aset)
    bip.append(("{%s} | rest" % ",".join(WDN[g] for g in Aset), M[a][:, :7], M[~a][:, :7]))
run_family("states: bipartitions", bip)
CS = sorted(VC)
run_family("steps: pairs of classes", [("%s | %s" % (tn(a), tn(b)), VC[a], VC[b]) for a, b in itertools.combinations(CS, 2)])
TCa = np.array([TC[i] for i in range(N - 1)], dtype=object)
run_family("steps: class vs rest", [("%s | rest" % tn(c), VC[c], Vv[[i for i in range(N - 1) if TC[i] != c]][:, :7]) for c in CS])
run_family("steps: w>=1 vs w=0", [("w>=1 | w=0", Vv[w >= 1][:, :7], Vv[w == 0][:, :7])])

# ---------- 4.8 universal constraints: faces (states, sources, targets), cones (steps) ----------
log("\n================ 4.8 - universal constraints: common faces and step cones ================")
FACE = []                                                # (label, n, facets, face dimension)
def common_face(label, idx):
    cf = sorted(set.intersection(*[set(CAR[n]) for n in idx])) if len(idx) else []
    k = 7 - irank([A7[f] for f in cf]) if cf else 7
    FACE.append((label, len(idx), cf, k))
    log("[4.8] %-40s n=%4d : facets of P_128 containing every point: %s%s" % (label, len(idx), cf if cf else "none", (" (face dimension %d)" % k) if cf else ""))
for g in GS: common_face("states %s" % pn(g), list(np.nonzero(phi == g)[0]))
for c in CS:
    src = [i for i in range(N - 1) if TC[i] == c]
    common_face("sources m_n of %s" % tn(c), src); common_face("targets m_n+1 of %s" % tn(c), [i + 1 for i in src])
CONE = {}
V7all = Vv[:, :7]
for c in CS:
    G = cdd.gmp.matrix_from_array([[0] + [int(x) for x in v] for v in VC[c].tolist()], rep_type=cdd.RepType.GENERATOR)
    Hc = cdd.gmp.copy_inequalities(cdd.gmp.polyhedron_from_matrix(G)); rows_ = [[Fq(x) for x in r_] for r_ in Hc.array]; lin = set(Hc.lin_set)
    ineq = [r_ for i, r_ in enumerate(rows_) if i not in lin]; eqs = [r_ for i, r_ in enumerate(rows_) if i in lin]
    def toint(r_): L = math.lcm(*[x.denominator for x in r_]); return [int(x * L) for x in r_]
    ineq = [toint(r_) for r_ in ineq]; eqs = [toint(r_) for r_ in eqs]
    proper = bool(ineq) or bool(eqs)
    def in_cone(v): return all(sum(a * x for a, x in zip(r_[1:], v)) >= 0 for r_ in ineq) and all(sum(a * x for a, x in zip(r_[1:], v)) == 0 for r_ in eqs)
    require(all(in_cone(v) for v in VC[c].tolist()), "cone does not contain its generators")
    outside = sum(1 for v in V7all.tolist() if not in_cone(v)) if proper else 0
    CONE[c] = (proper, ineq, eqs, outside)
    log("[4.8] cone of steps %-16s M=%4d affdim %d : %s ; steps of other classes outside it: %d ; Wendel scale W(M,7) = %s"
        % (tn(c), len(VC[c]), affdim(VC[c]), ("proper (%d inequalities, %d equations)" % (len(ineq), len(eqs))) if proper else "the whole space V_0 (no constraint)", outside, scale_txt(wendel(len(VC[c])), len(VC[c]))))

# ---------- 4.9 decision rule v6 (owner's answers): threshold, 100 %, every valid sub-segment, integer coefficients, not time-blind, not L1-L4 ----------
S6 = CFG["section_4_v6"]
log("\n================ 4.9 - decision rule v6 ================")
for k_ in ("counting_set", "threshold", "consistency", "exclusion", "Sigma_N"): log("[4.9] %s: %s" % (k_, S6[k_]))
NS, NT = S6["min_points_separation"], S6["min_vectors_cone"]
FINAL = []
# hereditary constraints: hold for every member over the whole series => in every sub-segment (the same certificate restricted)
for fam, lab, nA, nB, r in SEP:
    M_ = nA + nB
    if r and min(nA, nB) >= NS: FINAL.append(("separation", fam, lab, M_, "a = %s, b = %d" % (r[0], r[1]), "lattice (m / v, integer hyperplane)"))
    elif r: log("[4.9] separation %-44s n = %d + %d : a side has fewer than %d points (threshold per side) : below the threshold" % (lab, nA, nB, NS))
for c in CS:
    pr, ineq, eqs, outside = CONE[c]
    if pr and outside > 0 and len(VC[c]) >= NT: FINAL.append(("cone", "steps", tn(c), len(VC[c]), "%d inequalities, %d equations ; violated by %d other steps" % (len(ineq), len(eqs), outside), "lattice (v in V_0)"))
    elif pr and outside > 0: log("[4.9] cone %-16s M = %d < %d : below the threshold" % (tn(c), len(VC[c]), NT))
ALLCAR = [set(CAR[n]) for n in range(N)]
for label, n_, cf, k in FACE:
    if cf and not any(not set(cf) <= s for s in ALLCAR): log("[4.9] common face %s holds for every state: not a time-dependent constraint" % label); continue
    if cf and n_ >= k + 2: FINAL.append(("common face", "faces", label, n_, "facets %s, face dimension %d" % (cf, k), "lattice (P_128)"))
    elif cf: log("[4.9] common face %-40s n = %d < k + 2 = %d : below the threshold" % (label, n_, k + 2))
# non-hereditary findings: every contiguous sub-segment that belongs to a chronological partition into sub-segments meeting the threshold
def valid_segments_minimal(count_ok, L):              # minimal (by inclusion) valid segments [a, b) ; count_ok(a, b) is monotone in the segment
    best = {}                                            # valid: count_ok(a, b), prefix [0, a) empty or valid, suffix [b, L) empty or valid
    def ok(a, b): return a == b or count_ok(a, b)
    b = 0
    for a in range(L):
        if not ok(0, a): continue
        b = max(b, a + 1)
        while b <= L and not count_ok(a, b): b += 1
        if b > L: break
        bb = b if ok(b, L) else L
        best[bb] = a                                     # for equal right end, the larger a gives the smaller segment
    return sorted((a, b) for b, a in best.items())
def seg_ok_states(gs, thr):
    pre = {g: np.r_[0, np.cumsum(phi == g)] for g in gs}
    return lambda a, b: all(int(pre[g][b] - pre[g][a]) >= thr for g in gs)          # threshold per side
def seg_ok_steps(cs, thr):
    pre = {c: np.r_[0, np.cumsum([TC[i] == c for i in range(N - 1)])] for c in cs}
    return lambda a, b: all(int(pre[c][b] - pre[c][a]) >= thr for c in cs)          # threshold per side
NONH = []
for (fam, k1, k2), (mt, c12, c21) in HULL.items():
    for nm_, holds, A_, B_ in (("conv(1) ⊆ conv(2)", c12, k1, k2), ("conv(2) ⊆ conv(1)", c21, k2, k1)):
        if not holds: continue
        Mtot = (len(SC[A_]) + len(SC[B_])) if fam == "states" else (len(VC[A_]) + len(VC[B_]))
        thr = NS if fam == "states" else NT
        nmin = min(len(SC[A_]), len(SC[B_])) if fam == "states" else min(len(VC[A_]), len(VC[B_]))
        if nmin < thr: log("[4.9] containment %s %s %s: a side has %d < %d points (threshold per side) : below the threshold" % (fam, nm_, (k1, k2), nmin, thr)); continue
        okf = seg_ok_states([A_, B_], thr) if fam == "states" else seg_ok_steps([A_, B_], thr); L = N if fam == "states" else N - 1
        fails = 0; total = 0
        for a in range(L):
            for b in range(a + 1, L + 1):
                if not okf(a, b) or (a > 0 and not okf(0, a)) or (b < L and not okf(b, L)): continue
                total += 1
                if fam == "states": PA = [M[n][:7] for n in range(a, b) if phi[n] == A_]; PB = [M[n][:7] for n in range(a, b) if phi[n] == B_]
                else: PA = [Vv[n][:7] for n in range(a, b) if TC[n] == A_]; PB = [Vv[n][:7] for n in range(a, b) if TC[n] == B_]
                if not PA or not PB or not contained(PA, PB): fails += 1; break
            if fails: break
        st = "consistent" if not fails else "not consistent (fails in a valid sub-segment)"
        log("[4.9] containment %s %s (%s, %s): %s" % (fam, nm_, k1, k2, st)); NONH.append(("containment", fam, nm_, st))
        if not fails: FINAL.append(("hull containment", fam, "%s %s" % (nm_, (k1, k2)), Mtot, "every valid sub-segment", "lattice (conv)"))
# relative-interior intersection (not a constraint): monotone increasing => it holds in every valid sub-segment iff it holds in every minimal one
for (fam, k1, k2), (mt, c12, c21) in HULL.items():
    if not mt: continue
    thr = NS if fam == "states" else NT
    okf = seg_ok_states([k1, k2], thr) if fam == "states" else seg_ok_steps([k1, k2], thr); L = N if fam == "states" else N - 1
    segs = valid_segments_minimal(okf, L); bad = 0
    for a, b in segs:
        if fam == "states": PA = [M[n][:7].tolist() for n in range(a, b) if phi[n] == k1]; PB = [M[n][:7].tolist() for n in range(a, b) if phi[n] == k2]
        else: PA = [Vv[n][:7].tolist() for n in range(a, b) if TC[n] == k1]; PB = [Vv[n][:7].tolist() for n in range(a, b) if TC[n] == k2]
        if not PA or not PB or not relint_meet(PA, PB): bad += 1
    NONH.append(("intersection", fam, (k1, k2), len(segs), bad))
log("[4.9] relative-interior intersection (a non-constraint): pairs meeting on the whole series %d ; of these, meeting in every minimal valid sub-segment: %d ; failing in at least one: %d"
    % (sum(1 for x in NONH if x[0] == "intersection"), sum(1 for x in NONH if x[0] == "intersection" and x[4] == 0), sum(1 for x in NONH if x[0] == "intersection" and x[4] > 0)))
for x in NONH:
    if x[0] == "intersection": log("[4.9]   intersection %-6s %-40s minimal valid sub-segments %4d ; failing %4d" % (x[1], "%s | %s" % ((pn if x[1] == "states" else tn)(x[2][0]), (pn if x[1] == "states" else tn)(x[2][1])), x[3], x[4]))
# exclusive occupation (prior decision: face, cell j, fibre f ; >= 8 points of c) ; consistency in every valid sub-segment (class c has >= NS points)
for label, items in (("carrier face", CAR), ("cell j", J.tolist()), ("fibre size f", F.tolist())):
    occ = collections.defaultdict(collections.Counter)
    for i in range(N): occ[items[i]][int(phi[i])] += 1
    cand = [(it, list(cnt)[0], list(cnt.values())[0]) for it, cnt in occ.items() if len(cnt) == 1 and list(cnt.values())[0] >= 8]
    log("[4.9] exclusive %-14s items occupied by one phi-class only with >= 8 of its points: %d" % (label, len(cand)))
    for it, g, k in cand:
        okf = seg_ok_states([g], NS); pos = [i for i in range(N) if items[i] == it]
        brk = None                                       # exclusive on the whole series => it can only break in a valid sub-segment that misses the item
        for lo, hi in zip([0] + [p + 1 for p in pos], pos + [N]):
            for a in range(lo, hi):
                if not (a == 0 or okf(0, a)): continue
                b = next((bb for bb in range(a + 1, hi + 1) if okf(a, bb)), None)
                if b is not None and (b == N or okf(b, N)): brk = (a, b); break
            if brk: break
        st = "consistent" if brk is None else "not consistent (valid sub-segment [%d, %d) without exclusive occupation)" % brk
        log("[4.9]   item %-40s class %s points %d : %s" % (str(it)[:40], pn(g), k, st))
        if brk is None: FINAL.append(("exclusive occupation", "states", "%s %s in %s" % (label, str(it)[:40], pn(g)), k, "every valid sub-segment", "order (j, f)" if label != "carrier face" else "lattice (P_128 face)"))
# exclusion (owner's decision: enters the decision): a time class never touches an item that the other classes touch ;
# threshold per side: the excluded class has >= NS points and the item holds >= NS points of the other classes ;
# hereditary in the sense of the rule (if the class never touches the item on the whole series, it never touches it in any sub-segment)
EXCL = []
def exclusions(label, items, classes, names, kind):
    occ = collections.defaultdict(collections.Counter); size = collections.Counter(classes)
    for it, cl in zip(items, classes): occ[it][cl] += 1
    k_all = k_ok = 0
    for it, cnt in occ.items():
        for cl in size:
            if cnt.get(cl, 0) == 0:
                k_all += 1; others = sum(cnt.values())
                if size[cl] >= NS and others >= NS:
                    k_ok += 1; EXCL.append((label, it, cl, size[cl], others, kind, names))
    log("[4.9] exclusion %-22s (class, item) pairs with the class absent from an occupied item: %6d ; meeting the threshold per side (class >= %d points, item >= %d points of other classes): %d" % (label, k_all, NS, NS, k_ok))
exclusions("carrier face", CAR, phi.tolist(), pn, "lattice (P_128 face)")
exclusions("cell j", J.tolist(), phi.tolist(), pn, "order (j)")
exclusions("fibre size f", F.tolist(), phi.tolist(), pn, "order (f)")
exclusions("source face m_n", CAR[:-1], TC, tn, "lattice (P_128 face)")
exclusions("target face m_n+1", CAR[1:], TC, tn, "lattice (P_128 face)")
exclusions("source cell j_n", J[:-1].tolist(), TC, tn, "order (j)")
exclusions("target cell j_n+1", J[1:].tolist(), TC, tn, "order (j)")
exclusions("source fibre f_n", F[:-1].tolist(), TC, tn, "order (f)")
exclusions("target fibre f_n+1", F[1:].tolist(), TC, tn, "order (f)")
for label, it, ecl, nc, others, kind, names in EXCL:
    log("[4.9]   exclusion %-20s item %-34s class %-16s (n = %4d) never touches it ; other classes on it: %4d" % (label, str(it)[:34], names(ecl), nc, others))
    FINAL.append(("exclusion", label, "%s never on %s" % (names(ecl), str(it)[:34]), nc, "other classes on the item: %d" % others, kind))
# not time-blind and not L1-L4: each constraint is indexed by a time class and is violated outside it, while L1-L4 hold for all transitions (4.10)
log("[4.9] every listed constraint is defined on a time-induced class and fails for at least one state/step outside that class ; L1-L4 hold for all 1748 transitions (4.10) ; hence none follows from L1-L4 or from a time-blind invariant")

# ---------- 4.10 transition relation Theta: candidates for m_n+1 after L1-L4, and after the constraints ----------
log("\n================ 4.10 - transition relation Theta ================")
for k_, v_ in CFG["section_4_v6"]["L1_L4"].items(): log("[4.10] %s: %s" % (k_, v_))
xs = np.array(list(itertools.combinations(range(xl, xh + 1), 6)), dtype=np.int16)          # all x in X: C(37,6)
YC = {c: np.sort(np.hstack([xs, np.full((len(xs), 1), c, dtype=np.int16)]), axis=1) for c in range(cl, ch + 1)}
JC = {c: (xs < c).sum(1).astype(np.int16) for c in YC}; DUP = {c: (xs == c).any(1) for c in YC}
BASE = xh + 1; Wt = np.array([BASE ** i for i in range(7)], dtype=np.int64)
KEY = {c: YC[c].astype(np.int64) @ Wt for c in YC}
allk = np.concatenate([KEY[c] for c in YC]); uk, inv, cnt = np.unique(allk, return_inverse=True, return_counts=True)
require(len(allk) == 7 * math.comb(37, 6) and len(uk) == 10898616, "|D| or |S| wrong")
FC = {}; off = 0
for c in YC: FC[c] = cnt[inv[off:off + len(xs)]]; off += len(xs)
l4 = all(bool(np.where(DUP[c], FC[c] == 1, FC[c] >= JC[c] + 1).all()) for c in YC)
require(l4, "L4 fails"); log("[4.10] L4 verified on all %d pairs (x, C) of D: f = 1 when C in x, f >= j + 1 otherwise (f counted independently as the multiplicity of m in Phi(D))" % len(allk))
def l23_fail(n):
    dx = np.abs(xs - X[n].astype(np.int16)).sum(1); fails = 0
    for c in YC:
        den = dx + abs(c - int(C[n])); dy = np.abs(YC[c] - Y[n].astype(np.int16)).sum(1)
        fails += int((dy > den).sum()) + int(((JC[c] == J[n]) & (dy != den)).sum())
    return fails
with mp.Pool(4) as pool: FAILS = pool.map(l23_fail, range(N - 1), chunksize=16)
require(sum(FAILS) == 0, "L2/L3 fail for some (n, (x', C'))")
log("[4.10] L1 (v in A_7) holds for all %d steps ; L2 and L3 verified for every n = 0..%d against all %d pairs (x', C') of D: 0 violations"
    % (N - 1, N - 2, len(allk)))
log("[4.10] candidates for m_n+1 after L1-L4, for every n: all %d points of S (each m' in S has a representation satisfying L1-L4) -> L1-L4 do not reduce the candidate set" % len(uk))
US = np.stack([(uk // BASE ** i) % BASE for i in range(7)], axis=1); SM = np.hstack([US[:, :1] - 1, np.diff(US, axis=1), xh - US[:, 6:7]])[:, :7].astype(np.int64)
THETA = []
for typ, fam, lab, n_, desc, kind in FINAL:
    if typ == "cone":
        c = next(cc for cc in CS if tn(cc) == lab); pr, ineq, eqs, _ = CONE[c]; idx = [i for i in range(N - 1) if TC[i] == c]
        R = np.array([r_[1:] for r_ in ineq], dtype=np.int64).reshape(-1, 7); E = np.array([r_[1:] for r_ in eqs], dtype=np.int64).reshape(-1, 7)
        sizes = []; SMR = SM @ R.T if len(R) else None; SME = SM @ E.T if len(E) else None     # m' - m_n in K  <=>  R m' >= R m_n and E m' = E m_n
        for i in idx:
            ok_ = np.ones(len(SM), dtype=bool)
            if len(R): ok_ &= (SMR >= (M[i][:7] @ R.T)).all(1)
            if len(E): ok_ &= (SME == (M[i][:7] @ E.T)).all(1)
            require(bool(ok_[np.searchsorted(uk, int(Y[i + 1].astype(np.int64) @ Wt))]), "actual m_n+1 not among the candidates"); sizes.append(int(ok_.sum()))
        THETA.append((typ, lab, len(idx), min(sizes), max(sizes), kind))
    elif typ == "separation" and fam.startswith("steps"):
        parts = lab.split(" | "); a, b = [int(z) for z in desc.replace("a = [", "").split("], b = ")[0].split(", ")], int(desc.split("b = ")[1])
        a = np.array(a, dtype=np.int64); VAL = SM @ a; SVAL = np.sort(VAL)
        for side, nm_ in ((0, parts[0]), (1, parts[1])):
            if nm_ == "rest" or nm_ == "w=0": continue
            if nm_ == "w>=1": idx = [i for i in range(N - 1) if w[i] >= 1]
            else: idx = [i for i in range(N - 1) if tn(TC[i]) == nm_]
            sizes = []
            for i in idx:                                # a.(m' - m_n) < b  <=>  a.m' < b + a.m_n ; exact count by binary search in the sorted values a.m'
                thr = b + int(M[i][:7] @ a); k_ = np.searchsorted(uk, int(Y[i + 1].astype(np.int64) @ Wt))
                require(bool((VAL[k_] < thr) if side == 0 else (VAL[k_] > thr)), "actual m_n+1 not among the candidates")
                sizes.append(int(np.searchsorted(SVAL, thr, "left")) if side == 0 else int(len(SVAL) - np.searchsorted(SVAL, thr, "right")))
            THETA.append(("half-space (%s)" % lab, nm_, len(idx), min(sizes), max(sizes), kind))
    elif typ == "separation" and fam.startswith("states"):
        parts = lab.split(" | "); a = np.array([int(z) for z in desc.replace("a = [", "").split("], b = ")[0].split(", ")], dtype=np.int64); b = int(desc.split("b = ")[1])
        val = SM @ a
        for side, nm_ in ((0, parts[0]), (1, parts[1])):
            if nm_ == "rest": continue
            gs = [g for g in GS if WDN[g] in nm_.strip("{}").split(",")] if nm_.startswith("{") else [g for g in GS if pn(g) == nm_]
            idx = [i for i in range(N - 1) if phi[i + 1] in gs]; ok_ = (val < b) if side == 0 else (val > b)
            require(all(bool(ok_[np.searchsorted(uk, int(Y[i + 1].astype(np.int64) @ Wt))]) for i in idx), "actual m_n+1 not among the candidates")
            THETA.append(("half-space on m_n+1 (%s)" % lab, nm_, len(idx), int(ok_.sum()), int(ok_.sum()), kind))
    elif typ == "common face" and lab.startswith("targets"):
        cf = [int(z) for z in desc.split("facets [")[1].split("]")[0].split(", ")]
        S8 = np.hstack([SM, (36 - SM.sum(1))[:, None]]); ok_ = ((S8 @ A[cf].T) == bv[cf]).all(1)
        THETA.append(("face (%s)" % lab, lab, n_, int(ok_.sum()), int(ok_.sum()), kind))
CFKEY = None
for label, it, ecl, nc, others, kind, names in EXCL:
    if label not in ("target face m_n+1", "target fibre f_n+1", "carrier face", "fibre size f"): continue
    if label in ("target face m_n+1", "carrier face"):
        if CFKEY is None:                                # carrier face (set of tight facets) of every point of S, packed to bits
            S8 = np.hstack([SM, (36 - SM.sum(1))[:, None]]); CFKEY = np.empty((len(S8), 16), dtype=np.uint8)
            for s0 in range(0, len(S8), 500000): CFKEY[s0:s0 + 500000] = np.packbits((S8[s0:s0 + 500000] @ A.T) == bv, axis=1)
        tgt = np.zeros(128, dtype=bool); tgt[list(it)] = True; ok_ = ~(CFKEY == np.packbits(tgt)).all(1)
    else:
        ok_ = cnt != int(it)                             # cnt[k] = |pi^-1(uk[k])| = f of the k-th point of S
    idx = [i for i in range(N - 1) if (TC[i] == ecl if label.startswith("target") else int(phi[i + 1]) == ecl)]
    require(all(bool(ok_[np.searchsorted(uk, int(Y[i + 1].astype(np.int64) @ Wt))]) for i in idx), "actual m_n+1 excluded by an exclusion constraint")
    THETA.append(("exclusion (%s %s)" % (label, str(it)[:30]), names(ecl), len(idx), int(ok_.sum()), int(ok_.sum()), kind))
for th in THETA: log("[4.10] Theta reduction %-50s class %-16s transitions %4d : candidates for m_n+1 %d .. %d of %d (actual m_n+1 always among them)" % (th[0], th[1], th[2], th[3], th[4], len(uk)))

# ---------- 4.11 formal decision ----------
log("\n================ 4.11 - formal decision ================")
log("[4.11] Sigma_N is outside the decision (used only to classify time-blind quantities) ; in v2 the decision relied on Sigma_N: %s" % V2_DECISION)
log("[4.11] exact counts over the time-induced partitions: %s" % {fam: "%d of %d separable" % (sum(1 for s in SEP if s[0] == fam and s[4]), sum(1 for s in SEP if s[0] == fam)) for fam in dict.fromkeys(s[0] for s in SEP)})
log("[4.11] constraints meeting the threshold, holding in 100%% of the class and in every valid sub-segment: %d" % len(FINAL))
for typ, fam, lab, n_, desc, kind in FINAL: log("[4.11]   %-20s %-26s %-52s M=%4d  [%s]  %s" % (typ, fam, lab, n_, kind, desc))
classes_used = set()
for typ, fam, lab, n_, desc, kind in FINAL:
    for c in CS:
        if tn(c) in lab: classes_used.add(c)
wmax = {c[2] for c in classes_used}
dist_cls = sorted(c for c in CS if c[2] >= 1)
log("[4.11] time classes carrying the constraints: %s ; their w values: %s" % (sorted(tn(c) for c in classes_used), sorted(wmax)))
log("[4.11] classes with w >= 1 (the only ones that distinguish h from (phi_n, phi_n+1)): %s" % {tn(c): TCC[c] for c in dist_cls})
log("[4.11] j_n enters a listed constraint: %s" % any(("cell j" in x[1]) or ("cell j" in x[2]) for x in FINAL))
log("[4.11] order-only constraints (j, f, C in x): %d ; lattice constraints (m, v, P_128, hulls): %d" % (sum(1 for x in FINAL if x[5].startswith("order")), sum(1 for x in FINAL if x[5].startswith("lattice"))))
if not FINAL:
    log("[4.11] DECISION: CASE A - Theta does not reduce the candidates beyond L1-L4 ; no time-dependent geometric constraint meets the threshold and the consistency rule")
else:
    bc = "B and C are not separable on these constraints: every constraint is indexed by (phi_n, phi_n+1) with w = 0, where h is a function of (phi_n, phi_n+1) ; the classes with w >= 1 that could separate them are below the threshold" \
        if all(c[2] == 0 for c in classes_used) and all(TCC[c] < NT for c in dist_cls) else "a constraint on a class with w >= 1 exists: see the list"
    log("[4.11] DECISION: NOT CASE A - Theta reduces the candidates for m_n+1 beyond L1-L4 (listed above) ; case B vs case C: %s" % bc)
log("total time %.0fs" % (time.time() - T0))
for name in ("states", "transitions", "face_transitions"):
    log("\n===== TABLE %s (CSV) =====" % name); OUT.write(TABLES[name].getvalue()); OUT.flush()
OUT.close()
