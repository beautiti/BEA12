# time_layer_v5.py - exact algebraic/geometric execution of the owner's specification (text read word by word) "אובייקטים מתמטיים ומרחבים", sections 1-4, and nothing else.
#   Section 1: objects (D, Phi, Psi, P_128, pi, O, h, phi), validated against the configuration.
#   Section 2: the three cases A/B/C are the hypotheses; they are decided in section 4.
#   Section 3: A (facets, E_phi, interior/boundary sequences), B (step vectors, lags, D1, skeleton), C (cells j, rho/Delta, fibres).
#   Section 4: Sigma_N as a group action (invariance classification), exact time classes, exact separation (rational LP), geometric decision rule.
# Every definition the specification leaves open is read from config.json; nothing else is added.
# Outputs (this folder): report.txt (stdout), states.csv, transitions.csv.
# Usage (repository root):  python3 -I simplex_identity/time_layer_v2/time_layer_v2.py
import json, datetime, collections, itertools, math, sys, time, hashlib, csv, os, re, shutil, subprocess, tempfile, warnings
import multiprocessing as mp
from fractions import Fraction as Fr
import numpy as np, openpyxl
warnings.filterwarnings("ignore")
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__))
def log(*a): print(*a); sys.stdout.flush()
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
with open(os.path.join(HERE, "states.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n", "date", "t", "phi", "x", "C", "y", "m", "j", "tight_facets", "n_tight", "dim_min_face", "class", "fibre_size", "carrier_face_vertices"])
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

# ================================ SECTION 4 - exact algebraic / geometric (owner's text) ================================
import cdd, cdd.gmp
from fractions import Fraction as Fq
from scipy.optimize import linprog
WDN = {p: datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in zip(phi.tolist(), t.tolist())}
log("\n================ SECTION 4 - exact algebraic / geometric ================")
log("[4.0] structure: %s" % CFG["structure_assumption"])
log("[4.0] metrics: states - %s ; steps - %s ; skeleton - %s ; not used - %s" % (CFG["metrics"]["states"], CFG["metrics"]["steps"], CFG["metrics"]["skeleton"], CFG["metrics"]["not_used"]))
log("[4.0] time-blind (excluded from the decision): %s" % CFG["time_blind"])
# ---------- 4.1 time coordinates ----------
phin, phin1, w = phi[:-1], phi[1:], h // 7
require(bool(((phin1 - phin) % 7 + 7 * w == h).all()), "time identity")
log("[4.1] identity h_n+1 = (phi_n+1 - phi_n) mod 7 + 7 floor(h_n+1/7) verified for all %d transitions ; for h < 7, h is a function of (phi_n, phi_n+1) ; transitions with h >= 7: %d" % (N - 1, int((h >= 7).sum())))
TC = [(int(a), int(b), int(c)) for a, b, c in zip(phin, phin1, w)]
TCC = collections.Counter(TC)
log("[4.1] full support of (phi_n, phi_n+1, w) with counts: %s" % {"%s->%s,w=%d" % (WDN[a], WDN[b], c): n_ for (a, b, c), n_ in sorted(TCC.items())})
# ---------- 4.2 Sigma_N: invariance classification ----------
log("[4.2] Sigma_N acts on the state index; quantities that are functions of the set {m_n} only are invariant (time-blind) and excluded from the decision.")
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
log("[4.3] steps v_n: all %d step vectors are distinct, so every step occurs in exactly one class by necessity (time-blind as an exclusivity count)" % len({tuple(v) for v in Vv.tolist()}))
# ---------- 4.4 face-transition relation ----------
REL = collections.Counter(zip(CAR[:-1], CAR[1:]))
src_rep = collections.defaultdict(set); src_cnt = collections.Counter()
for a, b in zip(CAR[:-1], CAR[1:]): src_rep[a].add(b); src_cnt[a] += 1
rep_src = [a for a in src_cnt if src_cnt[a] >= 2]
log("[4.4] face-transition relation F(m_n) -> F(m_n+1): %d distinct pairs ; source faces occurring >= 2 times: %d ; of these with a unique target face: %d -> the relation is %sa function"
    % (len(REL), len(rep_src), sum(1 for a in rep_src if len(src_rep[a]) == 1), "" if all(len(src_rep[a]) == 1 for a in rep_src) else "NOT "))
with open(os.path.join(HERE, "face_transitions.csv"), "w", newline="") as fh:
    wr = csv.writer(fh); wr.writerow(["source_face_tight_facets", "target_face_tight_facets", "time_class", "count"])
    for (a, b, c), k in sorted(collections.Counter(zip(CAR[:-1], CAR[1:], TC)).items()): wr.writerow([" ".join(map(str, a)), " ".join(map(str, b)), tn(c), k])
log("[4.4] full relation with time classes written to face_transitions.csv")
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
# ---------- 4.6 convex hulls conv(E_phi): containment and full-dimensional intersection ----------
exe = shutil.which("normaliz"); HREP = {}
for g in sorted(set(phi.tolist())):
    pts = sorted({tuple(int(v) for v in M[n][:7]) for n in range(N) if phi[n] == g})
    if len(pts) < 8 or irank([[a - b for a, b in zip(p, pts[0])] for p in pts[1:]]) < 7: continue
    with tempfile.TemporaryDirectory() as td:
        f_ = os.path.join(td, "e.in"); open(f_, "w").write("amb_space 7\nvertices %d\n%s\nSupportHyperplanes\n" % (len(pts), "\n".join(" ".join(map(str, p)) + " 1" for p in pts)))
        subprocess.run([exe, "-x=4", f_], capture_output=True, timeout=1800); o = open(os.path.join(td, "e.out")).read()
    blk = o.split("support hyperplanes of polyhedron (homogenized):")[1].strip().split("\n")
    HREP[g] = np.array([[int(x) for x in ln.split()] for ln in blk if ln.strip() and len(ln.split()) == 8], dtype=np.int64)
for g in HREP: require(bool(((HREP[g][:, :7] @ M[phi == g][:, :7].T).T + HREP[g][:, 7] >= 0).all()), "H-representation of conv(E_%d) does not contain its points" % g)
log("[4.6] H-representations (Normaliz, integer) of conv(E_phi): %s facets" % {pn(g): len(H_) for g, H_ in HREP.items()})
for g1 in sorted(set(phi.tolist())):
    for g2 in HREP:
        if g1 == g2: continue
        inside = ((HREP[g2][:, :7] @ M[phi == g1][:, :7].T).T + HREP[g2][:, 7] >= 0).all(1)
        log("[4.6] points of E_%-12s inside conv(E_%s): %4d of %4d -> conv(E_%d) ⊆ conv(E_%d): %s" % (pn(g1), pn(g2), int(inside.sum()), len(inside), g1, g2, bool(inside.all())))
for g1, g2 in itertools.combinations(sorted(HREP), 2):
    Hs_ = np.vstack([HREP[g1], HREP[g2]]); nrm = np.linalg.norm(Hs_[:, :7].astype(float), axis=1)
    res = linprog(np.r_[np.zeros(7), -1.0], A_ub=np.c_[-Hs_[:, :7], nrm], b_ub=Hs_[:, 7].astype(float), bounds=[(None, None)] * 7 + [(None, 1.0)], method="highs")
    x = [Fq(v).limit_denominator(10 ** 6) for v in res.x[:7]]
    strict = all(sum(Fq(int(a)) * xi for a, xi in zip(row[:7], x)) + int(row[7]) > 0 for row in Hs_)
    log("[4.6] conv(E_%d) ∩ conv(E_%d) full-dimensional: %s%s" % (g1, g2, strict, (" (exact certificate: rational point strictly inside both, x = (%s))" % ", ".join(map(str, x))) if strict else " (no strictly interior rational point found by the LP search)"))
# ---------- 4.7 separating hyperplanes with integer coefficients ----------
def separate(A_, B_):
    rows = [[-1] + [-int(x) for x in p] + [1] for p in A_] + [[-1] + [int(x) for x in q] + [-1] for q in B_]
    lp = cdd.gmp.linprog_from_array(rows + [[0] * (len(A_[0]) + 2)], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    if lp.status != cdd.LPStatusType.OPTIMAL: return None
    sol = [Fq(v) for v in lp.primal_solution]; L = math.lcm(*[s.denominator for s in sol]); ints = [int(s * L) for s in sol]; g_ = math.gcd(*ints) or 1; ints = [x // g_ for x in ints]
    a, b = ints[:-1], ints[-1]
    require(all(sum(x * y for x, y in zip(a, p)) < b for p in A_) and all(sum(x * y for x, y in zip(a, q)) > b for q in B_), "integer separating hyperplane failed exact verification")
    return a, b
def cover(n_, d_): return 2 * sum(math.comb(n_ - 1, k) for k in range(d_ + 1))
def affdim(P): P = np.asarray(P); return 0 if len(P) < 2 else irank((P[1:] - P[0]).tolist())
CONSTR = []
SC = {g: M[phi == g][:, :7] for g in sorted(set(phi.tolist()))}
for g1, g2 in itertools.combinations(sorted(SC), 2):
    r = separate(SC[g1].tolist(), SC[g2].tolist()); n_ = len(SC[g1]) + len(SC[g2])
    if r: CONSTR.append(("separation (states)", "%s | %s" % (pn(g1), pn(g2)), "a.m < b on %s, a.m > b on %s ; a = %s, b = %d" % (pn(g1), pn(g2), r[0], r[1]), n_, (affdim(SC[g1]), affdim(SC[g2])), cover(n_, 7) / 2 ** n_))
    log("[4.7] states %s vs %s (n = %d + %d): integer separating hyperplane exists: %s%s" % (pn(g1), pn(g2), len(SC[g1]), len(SC[g2]), bool(r), ("  a = %s, b = %d" % (r[0], r[1])) if r else ""))
VC = {c: Vv[[i for i in range(N - 1) if TC[i] == c]][:, :7] for c in sorted(TCC)}
nsep = 0
for c1, c2 in itertools.combinations(sorted(VC), 2):
    r = separate(VC[c1].tolist(), VC[c2].tolist()); n_ = len(VC[c1]) + len(VC[c2])
    if r: nsep += 1; CONSTR.append(("separation (steps)", "%s | %s" % (tn(c1), tn(c2)), "a.v < b on %s, a.v > b on %s ; a = %s, b = %d" % (tn(c1), tn(c2), r[0], r[1]), n_, (affdim(VC[c1]), affdim(VC[c2])), cover(n_, 7) / 2 ** n_))
log("[4.7] step classes: %d classes, %d pairs ; pairs with an integer separating hyperplane: %d (listed in 4.9)" % (len(VC), len(VC) * (len(VC) - 1) // 2, nsep))
# ---------- 4.8 universal constraints: common faces (states), cones (steps) ----------
for g in SC:
    cf = sorted(set.intersection(*[set(CAR[n]) for n in np.nonzero(phi == g)[0]]))
    log("[4.8] states %s: facets of P_128 containing every point of the class: %s" % (pn(g), cf if cf else "none"))
    if cf: CONSTR.append(("common face (states)", pn(g), "every m_n with phi_n = %d lies on facets %s" % (g, cf), len(SC[g]), (affdim(SC[g]),), None))
V7all = Vv[:, :7]
for c in sorted(VC):
    G = cdd.gmp.matrix_from_array([[0] + [int(x) for x in v] for v in VC[c].tolist()], rep_type=cdd.RepType.GENERATOR)
    Hc = cdd.gmp.copy_inequalities(cdd.gmp.polyhedron_from_matrix(G)); rows_ = [[Fq(x) for x in r_] for r_ in Hc.array]; lin = set(Hc.lin_set)
    ineq = [r_ for i, r_ in enumerate(rows_) if i not in lin]; eqs = [r_ for i, r_ in enumerate(rows_) if i in lin]
    proper = bool(ineq) or bool(eqs)
    holds_all = all(all(sum(a * x for a, x in zip(r_[1:], v)) >= 0 for r_ in ineq) and all(sum(a * x for a, x in zip(r_[1:], v)) == 0 for r_ in eqs) for v in V7all.tolist()) if proper else True
    log("[4.8] steps %-16s n=%4d affine dim %d : cone generated by its steps is %s ; constraint holds for ALL %d steps: %s"
        % (tn(c), len(VC[c]), affdim(VC[c]), ("a proper cone (%d inequalities, %d equations)" % (len(ineq), len(eqs))) if proper else "the whole space V_0 (no constraint)", N - 1, holds_all))
    if proper and not holds_all: CONSTR.append(("cone (steps)", tn(c), "every v_n of the class lies in a cone with %d inequalities and %d equations, violated by other steps" % (len(ineq), len(eqs)), len(VC[c]), (affdim(VC[c]),), None))
# ---------- 4.9 size condition (Radon) and block consistency (owner's decisions) ----------
S4c = CFG["section_4"]
log("\n================ 4.9 - decisions: size condition (Radon) and consistency over blocks ================")
log("[4.9] size condition: %s" % S4c["decision_size_condition"]["class_condition"])
log("[4.9] consistency: %s" % S4c["consistency"]["rule"])
def ok_class(P): return len(P) >= 8 and affdim(P) == 7
BS = [(0, 437), (437, 874), (874, 1311), (1311, N)]                     # state blocks by n
BT = [(0, 437), (437, 874), (874, 1311), (1311, N - 1)]                 # transition blocks by source n
log("[4.9] state blocks %s ; transition blocks %s" % ([b - a for a, b in BS], [b - a for a, b in BT]))
for g in SC: log("[4.9] state class %-12s n=%4d aff dim %d : %s" % (pn(g), len(SC[g]), affdim(SC[g]), "meets the size condition" if ok_class(SC[g]) else "too small to decide"))
for c in VC: log("[4.9] step class  %-16s n=%4d aff dim %d : %s" % (tn(c), len(VC[c]), affdim(VC[c]), "meets the size condition" if ok_class(VC[c]) else "too small to decide"))
FINAL = []
# --- hereditary: separations (whole data) ---
for g1, g2 in itertools.combinations(sorted(SC), 2):
    if ok_class(SC[g1]) and ok_class(SC[g2]):
        r = separate(SC[g1].tolist(), SC[g2].tolist())
        log("[4.9] separation states %s | %s (both meet the condition): %s" % (pn(g1), pn(g2), ("YES a = %s, b = %d" % r) if r else "no"))
        if r: FINAL.append(("separation (states)", "%s | %s" % (pn(g1), pn(g2))))
for c1, c2 in itertools.combinations(sorted(VC), 2):
    if ok_class(VC[c1]) and ok_class(VC[c2]):
        r = separate(VC[c1].tolist(), VC[c2].tolist())
        log("[4.9] separation steps %s | %s (both meet the condition): %s" % (tn(c1), tn(c2), ("YES a = %s, b = %d" % r) if r else "no"))
        if r: FINAL.append(("separation (steps)", "%s | %s" % (tn(c1), tn(c2))))
# --- hereditary: universal face claims (states), cones (steps) ---
for g in SC:
    cf = sorted(set.intersection(*[set(CAR[n]) for n in np.nonzero(phi == g)[0]]))
    if cf:
        k = 7 - irank([A7[f] for f in cf])
        need = k + 2
        log("[4.9] common face of %s: facets %s, face dimension %d ; n = %d, required n >= %d : %s" % (pn(g), cf, k, len(SC[g]), need, "enters" if len(SC[g]) >= need else "too small to decide"))
        if len(SC[g]) >= need: FINAL.append(("common face (states)", pn(g)))
for c in VC:
    if not ok_class(VC[c]): continue
    G = cdd.gmp.matrix_from_array([[0] + [int(x) for x in v] for v in VC[c].tolist()], rep_type=cdd.RepType.GENERATOR)
    Hc = cdd.gmp.copy_inequalities(cdd.gmp.polyhedron_from_matrix(G)); rows_ = [[Fq(x) for x in r_] for r_ in Hc.array]; lin = set(Hc.lin_set)
    ineq = [r_ for i, r_ in enumerate(rows_) if i not in lin]; eqs = [r_ for i, r_ in enumerate(rows_) if i in lin]
    if ineq or eqs:
        holds_all = all(all(sum(a * x for a, x in zip(r_[1:], v)) >= 0 for r_ in ineq) and all(sum(a * x for a, x in zip(r_[1:], v)) == 0 for r_ in eqs) for v in V7all.tolist())
        log("[4.9] cone of steps %s (meets the condition, n=%d): proper (%d inequalities) ; holds for all steps: %s" % (tn(c), len(VC[c]), len(ineq), holds_all))
        if not holds_all: FINAL.append(("cone (steps)", tn(c)))
    else:
        log("[4.9] cone of steps %s (meets the condition, n=%d): the whole space V_0 - no constraint" % (tn(c), len(VC[c])))
# --- non-hereditary: exclusive occupation, with >= 8 points of c, consistent over blocks ---
def exclusive_items(items, classes, idx_range):
    occ = collections.defaultdict(collections.Counter)
    for i in idx_range: occ[items[i]][classes[i]] += 1
    return occ
def SC_block(g, rng): idx = [n for n in range(*rng) if phi[n] == g]; return M[idx][:, :7]
def VC_block(c, rng): idx = [n for n in range(*rng) if TC[n] == c]; return Vv[idx][:, :7]
for label, items, classes, blocks, blockfun, ncls in (
        ("carrier face", CAR, phi.tolist(), BS, SC_block, SC),
        ("cell j", J.tolist(), phi.tolist(), BS, SC_block, SC),
        ("fibre size f", F.tolist(), phi.tolist(), BS, SC_block, SC),
        ("cell transition", list(zip(J[:-1].tolist(), J[1:].tolist())), TC, BT, VC_block, VC),
        ("face transition", list(zip(CAR[:-1], CAR[1:])), TC, BT, VC_block, VC)):
    occ = exclusive_items(items, classes, range(len(items)))
    cand = [(it, list(cnt)[0], cnt[list(cnt)[0]]) for it, cnt in occ.items() if len(cnt) == 1 and list(cnt.values())[0] >= 8]
    log("[4.9] exclusive %-16s items occupied by one class only and holding >= 8 points of it: %d" % (label, len(cand)))
    for it, c, k in cand:
        if not ok_class(ncls[c]): log("[4.9]    item %s of class %s: class too small to decide" % (str(it)[:60], c)); continue
        verdicts = []
        for rng in blocks:
            if not ok_class(blockfun(c, rng)): verdicts.append("n/a"); continue
            occ_b = exclusive_items(items, classes, range(*rng)).get(it, collections.Counter())
            verdicts.append("holds" if (occ_b and set(occ_b) == {c}) else "fails")
        status = "cannot decide" if all(v == "n/a" for v in verdicts) else ("consistent" if all(v in ("holds", "n/a") for v in verdicts) else "not consistent")
        log("[4.9]    item %-40s class %-16s points %3d ; blocks %s -> %s" % (str(it)[:40], (pn(c) if isinstance(c, int) else tn(c)), k, verdicts, status))
        if status == "consistent": FINAL.append(("exclusive %s" % label, "%s in %s" % (str(it)[:40], (pn(c) if isinstance(c, int) else tn(c)))))
# --- non-hereditary: hull intersection and containment, per block ---
def hrep(P):
    pts = sorted({tuple(int(x) for x in p) for p in P})
    with tempfile.TemporaryDirectory() as td:
        f_ = os.path.join(td, "e.in"); open(f_, "w").write("amb_space 7\nvertices %d\n%s\nSupportHyperplanes\n" % (len(pts), "\n".join(" ".join(map(str, p)) + " 1" for p in pts)))
        subprocess.run([exe, "-x=4", f_], capture_output=True, timeout=1800); o = open(os.path.join(td, "e.out")).read()
    blk = o.split("support hyperplanes of polyhedron (homogenized):")[1].strip().split("\n")
    return np.array([[int(x) for x in ln.split()] for ln in blk if ln.strip() and len(ln.split()) == 8], dtype=np.int64)
def interior_meet(H1_, H2_):
    Hs_ = np.vstack([H1_, H2_]); nrm = np.linalg.norm(Hs_[:, :7].astype(float), axis=1)
    res = linprog(np.r_[np.zeros(7), -1.0], A_ub=np.c_[-Hs_[:, :7], nrm], b_ub=Hs_[:, 7].astype(float), bounds=[(None, None)] * 7 + [(None, 1.0)], method="highs")
    if res.status != 0: return False
    x = [Fq(v).limit_denominator(10 ** 6) for v in res.x[:7]]
    return all(sum(Fq(int(a)) * xi for a, xi in zip(row[:7], x)) + int(row[7]) > 0 for row in Hs_)
def contained(P, H_): return bool((((H_[:, :7] @ np.asarray(P).T).T + H_[:, 7]) >= 0).all())
adm = [g for g in SC if ok_class(SC[g])]
for g1, g2 in itertools.combinations(adm, 2):
    whole_meet = interior_meet(HREP[g1], HREP[g2]); whole_c12 = contained(SC[g1], HREP[g2]); whole_c21 = contained(SC[g2], HREP[g1])
    vm, vc = [], []
    for rng in BS:
        A_, B_ = SC_block(g1, rng), SC_block(g2, rng)
        if not (ok_class(A_) and ok_class(B_)): vm.append("n/a"); vc.append("n/a"); continue
        Ha, Hb = hrep(A_), hrep(B_)
        vm.append("meet" if interior_meet(Ha, Hb) else "disjoint interiors")
        vc.append("contained" if (contained(A_, Hb) or contained(B_, Ha)) else "none")
    stat_m = "cannot decide" if all(v == "n/a" for v in vm) else ("consistent" if len(set(v for v in vm if v != "n/a")) == 1 else "not consistent")
    stat_c = "cannot decide" if all(v == "n/a" for v in vc) else ("consistent" if len(set(v for v in vc if v != "n/a")) == 1 else "not consistent")
    log("[4.9] hulls %s, %s: whole data - full-dimensional intersection %s, containment %s/%s ; blocks intersection %s -> %s ; blocks containment %s -> %s"
        % (pn(g1), pn(g2), whole_meet, whole_c12, whole_c21, vm, stat_m, vc, stat_c))
    if stat_m == "consistent" and "disjoint interiors" in vm: FINAL.append(("disjoint hulls", "%s | %s" % (pn(g1), pn(g2))))
    if stat_c == "consistent" and "contained" in vc: FINAL.append(("hull containment", "%s | %s" % (pn(g1), pn(g2))))
# ---------- 4.10 decision ----------
log("\n[4.10] constraints that meet the size condition (and, if non-hereditary, are consistent over the blocks): %d" % len(FINAL))
for typ, desc in FINAL: log("[4.10]   %-26s %s" % (typ, desc))
log("[4.10] DECISION: %s" % ("CASE B/C - time-dependent geometric constraints exist (listed above)" if FINAL else "CASE A - no time-dependent geometric constraint meets the size condition and the consistency rule"))
log("total time %.0fs" % (time.time() - T0))
