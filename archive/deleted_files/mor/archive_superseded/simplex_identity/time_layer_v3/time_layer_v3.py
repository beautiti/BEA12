# time_layer_v3.py - exact algebraic/geometric execution of the owner's specification "אובייקטים מתמטיים ומרחבים", sections 1-4, and nothing else.
#   Section 1: objects (D, Phi, Psi, P_128, pi, O, h, phi), validated against the configuration.
#   Section 2: the three cases A/B/C are the hypotheses; they are decided in section 4.
#   Section 3: A (facets, E_phi, interior/boundary sequences), B (step vectors, lags, D1, skeleton), C (cells j, rho/Delta, fibres).
#   Section 4: Sigma_N as a group action (invariance classification), exact time classes, exact separation (rational LP), geometric decision rule.
# Every definition the specification leaves open is read from config.json; nothing else is added.
# Outputs (this folder): report.txt (stdout), states.csv, transitions.csv.
# Usage (repository root):  python3 -I simplex_identity/time_layer_v2/time_layer_v2.py
import json, datetime, collections, itertools, sys, time, hashlib, csv, os, re, shutil, subprocess, tempfile, warnings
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

# ================================ SECTION 4 - exact algebraic / geometric ================================
import cdd, cdd.gmp
from fractions import Fraction as Fq
log("\n================ SECTION 4 - Sigma_N as a group action, exact time classes, exact separation ================")
# ---- 4.1 algebraic time coordinates ----
phin, phin1, w = phi[:-1], phi[1:], h // 7
ident = bool(((phin1 - phin) % 7 + 7 * w == h).all())
require(ident, "identity h = (phi_n+1 - phi_n) mod 7 + 7 floor(h/7) fails")
log("[4.1] identity h_n+1 = (phi_n+1 - phi_n) mod 7 + 7*floor(h_n+1/7) holds for all %d transitions: %s" % (N - 1, ident))
log("[4.1] consequence (algebraic): for h_n+1 < 7, h_n+1 is a function of (phi_n, phi_n+1); only transitions with h_n+1 >= 7 carry information beyond (phi_n, phi_n+1): %d transitions" % int((h >= 7).sum()))
PP = collections.Counter(zip(phin.tolist(), phin1.tolist(), w.tolist()))
log("[4.1] support of (phi_n, phi_n+1, w_n+1) with counts: %s" % {"%s->%s,w=%d" % (WDN[a], WDN[b], c): n_ for (a, b, c), n_ in sorted(PP.items())} if (WDN := {p: datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in zip(phi.tolist(), t.tolist())}) else "")
# ---- 4.2 Sigma_N invariance classification (by definition) with one exact counterexample (reversal) ----
rev = np.arange(N)[::-1]
def class_support(arr, p): return {int(g): sorted(set(np.asarray(arr)[p][phi == g].tolist())) for g in sorted(set(phi.tolist()))}
def steps_multiset_by_h(p):
    v = np.diff(M[p], axis=0); return {int(g): sorted(map(tuple, np.abs(v[h == g]).sum(1)[:, None].tolist())) for g in sorted(set(h.tolist()))}
def delta_multiset(p):
    xx, yy, cc = X[p], Y[p], C[p]; d = (np.abs(np.diff(xx, axis=0)).sum(1) + np.abs(np.diff(cc))) - np.abs(np.diff(yy, axis=0)).sum(1)
    return {int(g): dict(sorted(collections.Counter(d[h == g].tolist()).items())) for g in sorted(set(h.tolist()))}
INV = [("multiset of states {m_n}; |F|, dim, class, j, f overall distributions; facets tight overall; conv of all states", "function of the set {m_n} only", True)]
DEP = [("facet/cell/fibre supports per phi class", lambda p: class_support(NF, p) != class_support(NF, np.arange(N)) or class_support(J, p) != class_support(J, np.arange(N))),
       ("step-norm multisets per h", lambda p: steps_multiset_by_h(p) != steps_multiset_by_h(np.arange(N))),
       ("Delta multisets per h", lambda p: delta_multiset(p) != delta_multiset(np.arange(N)))]
log("[4.2] Sigma_N-invariant by definition: %s (%s)" % (INV[0][0], INV[0][1]))
for name, test in DEP: log("[4.2] pairing-dependent: %-45s exact counterexample (reversal n -> N-1-n changes it): %s" % (name, test(rev)))
# ---- 4.3 exact supports per time class ----
CAR = [tuple(np.nonzero(INC[n])[0].tolist()) for n in range(N)]          # carrier face = set of tight facets
def supp(vals, groups, gv): return {g: set(v for v, gg in zip(vals, groups) if gg == g) for g in gv}
for label, vals in (("carrier faces", CAR), ("tight facets", [f for n in range(N) for f in CAR[n]]), ("cells j", J.tolist()), ("fibre sizes f", F.tolist())):
    if label == "tight facets": gv = sorted(set(phi.tolist())); groups = [phi[n] for n in range(N) for f in CAR[n]]
    else: gv = sorted(set(phi.tolist())); groups = phi.tolist()
    S_ = supp(vals, groups, gv); allv = set(vals)
    for g in gv:
        excl = S_[g] - set().union(*[S_[k] for k in gv if k != g])
        log("[4.3] %-14s phi=%d (%s, n=%d): %d distinct ; occurring only in this class: %d%s" % (label, g, WDN[g], int((phi == g).sum()), len(S_[g]), len(excl), (" -> %s" % sorted(excl)[:12]) if excl and label != "carrier faces" else ""))
TR = collections.Counter((CAR[n], CAR[n + 1]) for n in range(N - 1))
log("[4.3] carrier-face transitions F(m_n) -> F(m_n+1): %d distinct pairs over %d transitions ; pairs occurring more than once: %d" % (len(TR), N - 1, sum(1 for c in TR.values() if c > 1)))
# ---- 4.4 exact separation (rational LP) ----
def affdim(P): P = np.asarray(P); return 0 if len(P) < 2 else irank((P[1:] - P[0]).tolist())
CERT = {}
def separable(A_, B_):
    rows = [[-1] + [-int(x) for x in p] + [1] for p in A_] + [[-1] + [int(x) for x in q] + [-1] for q in B_]
    lp = cdd.gmp.linprog_from_array(rows + [[0] * (len(A_[0]) + 2)], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    if lp.status != cdd.LPStatusType.OPTIMAL: return False
    sol = [Fq(v) for v in lp.primal_solution]; a, b = sol[:-1], sol[-1]          # exact certificate, re-verified below
    ok = all(sum(ai * x for ai, x in zip(a, p)) - b <= -1 for p in A_) and all(sum(ai * x for ai, x in zip(a, q)) - b >= 1 for q in B_)
    require(ok, "separating hyperplane certificate failed exact verification")
    CERT[(len(A_), len(B_), tuple(map(tuple, A_))[:1])] = (a, b); return True
statesP = M[:, :7]
classes_s = {("phi", g): statesP[phi == g] for g in sorted(set(phi.tolist()))}
adm_s = {k: v for k, v in classes_s.items() if affdim(v) == 7}
log("[4.4] state classes and affine dimension (admissible iff 7): %s" % {"%s=%d(%s)" % (k[0], k[1], WDN[k[1]]): (len(v), affdim(v)) for k, v in classes_s.items()})
sep_s = []
for (k1, A_), (k2, B_) in itertools.combinations(adm_s.items(), 2):
    s = separable(A_.tolist(), B_.tolist()); sep_s.append((k1, k2, s)); log("[4.4] states: phi=%d vs phi=%d strictly separable (exact LP): %s" % (k1[1], k2[1], s))
common_facet = {k: sorted(set.intersection(*[set(CAR[n]) for n in np.nonzero(phi == k[1])[0]])) for k in adm_s}
for k, cf in common_facet.items(): log("[4.4] states: all points of phi=%d lie on a common facet of P_128: %s%s" % (k[1], bool(cf), (" " + str(cf)) if cf else ""))
V7 = np.diff(M, axis=0)[:, :7]
classes_v = {("h", g): V7[h == g] for g in sorted(set(h.tolist()))}
classes_v.update({("phi->phi", (a, b)): V7[(phin == a) & (phin1 == b)] for a, b in sorted(set(zip(phin.tolist(), phin1.tolist())))})
adm_v = {k: v for k, v in classes_v.items() if affdim(v) == 7}
log("[4.4] step classes and affine dimension (admissible iff 7): %s" % {"%s=%s" % (k[0], k[1]): (len(v), affdim(v)) for k, v in classes_v.items()})
sep_v = []
for (k1, A_), (k2, B_) in itertools.combinations(adm_v.items(), 2):
    s = separable(A_.tolist(), B_.tolist()); sep_v.append((k1, k2, s)); log("[4.4] steps: %s=%s vs %s=%s strictly separable (exact LP): %s" % (k1[0], k1[1], k2[0], k2[1], s))
for (k1, k2, s) in sep_v:
    if s:
        a, b = list(CERT.values())[-1] if CERT else (None, None)
        log("[4.4] certificate for %s=%s vs %s=%s: hyperplane a.v = b with a = (%s), b = %s ; all %d + %d inequalities verified exactly" % (k1[0], k1[1], k2[0], k2[1], ", ".join(map(str, a)), b, len(classes_v[k1]), len(classes_v[k2])))
# Cover's function-counting theorem (exact combinatorial geometry): n points in general position in R^d admit exactly
# C(n, d) = 2 * sum_{k=0}^{d} binom(n-1, k) affinely separable dichotomies out of 2^n (an upper bound if not in general position).
def cover(n, d): return 2 * sum(math.comb(n - 1, k) for k in range(d + 1))
import math
for (k1, k2, s) in sep_v + sep_s:
    if s:
        n_ = len((classes_v if k1 in classes_v else classes_s)[k1]) + len((classes_v if k2 in classes_v else classes_s)[k2])
        log("[4.4] size check (Cover): %d points in dimension 7 admit at most %d of the 2^%d = %d dichotomies as affinely separable (%.4f) ; separability of this pair is therefore possible for a large fraction of all splits of %d points, whatever their time class"
            % (n_, cover(n_, 7), n_, 2 ** n_, cover(n_, 7) / 2 ** n_, n_))
# ---- 4.5 decision ----
any_sep = any(s for _, _, s in sep_s + sep_v); any_face = any(bool(cf) for cf in common_facet.values())
log("\n[4.5] decision rule (config): case B/C iff two admissible classes are strictly separable or an admissible state class lies on a common facet of P_128")
log("[4.5] admissible state classes: %d ; pairs tested: %d ; separable pairs: %d ; classes on a common facet: %d" % (len(adm_s), len(sep_s), sum(s for _, _, s in sep_s), sum(bool(c) for c in common_facet.values())))
log("[4.5] admissible step classes: %d ; pairs tested: %d ; separable pairs: %d" % (len(adm_v), len(sep_v), sum(s for _, _, s in sep_v)))
log("[4.5] DECISION: %s" % ("case B/C indicated: a time class is geometrically separated or confined (see the lines above)" if (any_sep or any_face) else
    "no admissible time class is separable from another and none is confined to a facet of P_128 -> case A in the exact geometric sense (no time-dependent geometric constraint on P_128 or V_0)"))
log("[4.5] not used in the decision (affine dimension < 7, a proper affine subspace by necessity): states %s ; steps %s" % (
    ["phi=%d" % k[1] for k in classes_s if k not in adm_s], ["%s=%s" % k for k in classes_v if k not in adm_v]))
log("total time %.0fs" % (time.time() - T0))
