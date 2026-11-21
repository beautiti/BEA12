# time_layer_S11.py - the time component of regime S11, as specified by the data owner (reformulated specification).
#
#   PART I   (primary, deterministic, no probabilistic assumption): exact state of every observation, exact difference
#            object of every transition, direct support constraints / forbidden transitions under phi_n and h_{n+1},
#            conv(E_phi) ⊆ P_128, isometry vs strict contraction (Delta_n), step directions, functional-rule tests.
#   PART II  (secondary sensitivity check): the same quantities against Sigma_N = permutations of the state index with the
#            date axis {t_n} fixed. Final runs require B >= 5000 and B_RQA >= 500 (enforced).
#   PART III decision (section 4 of the specification). Case A may be stated only if every specified condition was measured
#            on a non-degenerate quantity with the full number of permutations; otherwise no decision is printed.
#
# Every definition that is not derivable from the data (P_128, pi, the contraction formula, representations, metrics,
# seeds, B) is read from simplex_identity/time_layer_config.json and validated; nothing is invented in code.
# A quantity that is constant over Sigma_N (degenerate) aborts the run instead of being reported as a result.
# Outputs: this report on stdout, plus exact per-observation and per-transition tables:
#   simplex_identity/time_layer_S11_states.csv, simplex_identity/time_layer_S11_transitions.csv
# Usage (repository root):  python3 -I simplex_identity/time_layer_S11.py            (final run)
#                           python3 -I simplex_identity/time_layer_S11.py --trial B BR (trial: small B, NO decision)
import json, datetime, itertools, collections, math, sys, time, warnings, shutil, subprocess, tempfile, os, re, hashlib, csv
import multiprocessing as mp
from fractions import Fraction as Fr
import numpy as np, openpyxl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_core import ids, mi, cmi, between, ks, dcenter, dcor, perm_p_two_sided, bh_by
warnings.filterwarnings("ignore")
T0 = time.time()
def log(*a): print(*a); sys.stdout.flush()
def require(cond, msg):
    if not cond: raise ValueError("CONFIGURATION/VALIDATION ERROR: " + msg)

# =================================== configuration ===================================
CFG = json.load(open("simplex_identity/time_layer_config.json"))
PC = CFG["permutations"]; SEED = PC["seed"]; B = PC["B"]; B_RQA = PC["B_RQA"]; NW = PC["workers"]
TRIAL = len(sys.argv) > 1 and sys.argv[1] == "--trial"
if TRIAL: B, B_RQA = int(sys.argv[2]), int(sys.argv[3])
FINAL = not TRIAL
if FINAL:
    require(B >= PC["min_B_final"], "final run needs B >= %d (got %d)" % (PC["min_B_final"], B))
    require(B_RQA >= PC["min_B_RQA_final"], "final run needs B_RQA >= %d (got %d)" % (PC["min_B_RQA_final"], B_RQA))
log("RUN TYPE: %s ; B = %d ; B_RQA = %d ; seed = %d ; workers = %d" % ("FINAL" if FINAL else "TRIAL (NOT FINAL - no decision will be printed)", B, B_RQA, SEED, NW))
log("config sha256: %s" % hashlib.sha256(open("simplex_identity/time_layer_config.json", "rb").read()).hexdigest())
log("data sha256:   %s" % hashlib.sha256(open(CFG["data_path"], "rb").read()).hexdigest())
NV, KC = CFG["space"]["N_values"], CFG["space"]["K_values_of_C"]

# =================================== Section 1: objects ===================================
def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = [r for r in list(openpyxl.load_workbook(CFG["data_path"], read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
d0 = datetime.date.fromisoformat(CFG["regime"]["first_date"])
i0 = next(i for i, r in enumerate(recs) if r[0] == d0); O = recs[i0:]; N = len(O)
require(N == CFG["regime"]["expected_N"], "regime size %d != expected %d" % (N, CFG["regime"]["expected_N"]))
t = np.array([d.toordinal() for d, _, _ in O], dtype=np.int64); require(bool((np.diff(t) > 0).all()), "dates not strictly increasing")
phi = t % 7; H1 = np.diff(t); Hprev = np.concatenate([[-1], H1])
X = np.array([x for _, x, _ in O], dtype=np.int64); Cv = np.array([c for _, _, c in O], dtype=np.int64)
require(bool((np.diff(X, axis=1) > 0).all() and (X >= 1).all() and (X <= NV).all() and (Cv >= 1).all() and (Cv <= KC).all()), "records outside D = X x [7]")
Y = np.sort(np.hstack([X, Cv[:, None]]), axis=1)
M = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), NV - Y[:, 6:7]]); require(bool((M.sum(1) == 36).all() and (M >= 0).all()), "Phi(x,C) not in Q ∩ Lambda")
J = (X < Cv[:, None]).sum(1); INX = (X == Cv[:, None]).any(1)
for n in range(N): require(int(Y[n, J[n]]) == int(Cv[n]) and (J[n] == 0 or Y[n, J[n] - 1] < Cv[n]), "Psi: j != y.index(C) at n=%d" % n)
def fibre(m):                                       # pi^{-1}(m) by enumeration, as defined in the configuration
    y = [1 + sum(m[:k]) for k in range(1, 8)]; out = []
    for c in range(1, KC + 1):
        if c in y:
            yy = list(y); yy.remove(c)
            if all(a < b for a, b in zip(yy, yy[1:])) and yy[0] >= 1 and yy[-1] <= NV: out.append((tuple(yy), c))
    return out
F = np.array([len(fibre(list(M[n]))) for n in range(N)])
for n in range(N): require((tuple(X[n]), int(Cv[n])) in fibre(list(M[n])), "observation %d not in its own fibre" % n)
lo_, hi_ = CFG["pi"]["expected_range"]; require(int(F.min()) >= lo_ and int(F.max()) <= hi_, "fibre sizes outside configured range")
cert_blob = open(CFG["P128"]["certificate"], "rb").read()
require(hashlib.sha256(cert_blob).hexdigest() == open(CFG["P128"]["certificate_sha256_file"]).read().split()[0], "P_128 certificate sha256 mismatch")
cert = json.loads(cert_blob)
V = [tuple(v) for v in cert["vertices"]]; Hs = [(tuple(x["a"]), x["b"]) for x in cert["inequalities_a_dot_m_le_b"]]; TRI = cert["triangulation_simplices"]
require((len(V), len(Hs), len(cert["edges"]), len(TRI)) == (CFG["P128"]["expected_vertices"], CFG["P128"]["expected_facets"], CFG["P128"]["expected_edges"], CFG["P128"]["expected_simplices"]), "P_128 certificate counts differ from configuration")
A = np.array([a for a, b in Hs], dtype=np.int64); bvec = np.array([b for a, b in Hs], dtype=np.int64)
require(bool(((M @ A.T) <= bvec).all()), "an observation violates an inequality of P_128")
INC = (M @ A.T) == bvec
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
NF = INC.sum(1); DIM = np.array([7 - irank([A7[i] for i in np.nonzero(INC[n])[0]]) for n in range(N)])
FSET = [tuple(np.nonzero(INC[n])[0].tolist()) for n in range(N)]
pid = {}; PAT = np.array([pid.setdefault(s, len(pid)) for s in FSET])
CLS = np.where(NF == 0, 0, np.where(INX, 2, 1)); CLSN = ["interior", "boundary(C not in x)", "inner boundary(C in x)"]
require(all(NF[n] >= 1 for n in range(N) if INX[n]), "inner boundary point not on the boundary")
log("[1] N = %d ; %s .. %s ; all states m_n distinct: %s ; phi -> weekday %s" % (N, O[0][0], O[-1][0], len({tuple(r) for r in M.tolist()}) == N,
    {int(p): datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in sorted({int(a): int(b) for a, b in zip(phi, t)}.items())}))
log("[1] Phi, Psi, pi validated on all %d observations ; P_128 certificate validated (79 vertices, 128 facets, 465 edges, 2915 simplices)" % N)

# exact transition objects
V8 = np.diff(M, axis=0)                                                      # v_n = m_{n+1} - m_n in V_0
require(bool((V8.sum(1) == 0).all()), "v_n not in V_0")
DEN = np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(Cv)); NUM = np.abs(np.diff(Y, axis=0)).sum(1)
require(bool((DEN > 0).all()), "zero denominator in rho (two consecutive identical (x, C))")
DELTA = DEN - NUM; require(bool((DELTA >= 0).all()), "Delta_n < 0 contradicts Theorem 7")
RHO = [Fr(int(a), int(b)) for a, b in zip(NUM, DEN)]
L1 = np.abs(V8).sum(1); L2S = (V8 * V8).sum(1); LI = np.abs(V8).max(1)
DOT1 = (V8[:-1] * V8[1:]).sum(1)                                             # v_n . v_{n+1}
# exact centroid of P_128 (volume-weighted over the certified triangulation)
P8 = [list(v) for v in V]
def idet(rows_):
    Mx = [list(r) for r in rows_]; n_ = len(Mx); sign, prev = 1, 1
    for c in range(n_ - 1):
        p = next((i for i in range(c, n_) if Mx[i][c] != 0), None)
        if p is None: return 0
        if p != c: Mx[c], Mx[p] = Mx[p], Mx[c]; sign = -sign
        for i in range(c + 1, n_):
            for j in range(c + 1, n_): Mx[i][j] = (Mx[c][c] * Mx[i][j] - Mx[i][c] * Mx[c][j]) // prev
        prev = Mx[c][c]
    return sign * Mx[n_ - 1][n_ - 1]
wsum = 0; csum = [0] * 8
for s in TRI:
    w = abs(idet([[P8[i][k] - P8[s[0]][k] for k in range(7)] for i in s[1:]])); wsum += w
    for k in range(8): csum[k] += w * sum(P8[i][k] for i in s)
CENT = [Fr(csum[k], 8 * wsum) for k in range(8)]
require(sum(CENT) == 36 and wsum == cert["claimed"]["normalized_volume"], "centroid / volume check failed")
CENTf = np.array([float(c) for c in CENT])
# skeleton (configured: nearest vertices, L1 on y)
require(CFG["skeleton"]["mapping"] == "nearest_vertices" and CFG["skeleton"]["metric"] == "L1 on y", "unsupported skeleton configuration")
YV = np.array([[1 + sum(v[:k]) for k in range(1, 8)] for v in V], dtype=np.int64)
DNV = np.abs(Y[:, None, :] - YV[None, :, :]).sum(2); VNEAR = DNV == DNV.min(1, keepdims=True)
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
require(int(GD.max()) < 99, "skeleton graph not connected")
DMIN = np.array([GD[VNEAR[n]].min(0) for n in range(N)])
SK = np.where(VNEAR[1:], DMIN[:-1], 99).min(1)

# =================================== write exact tables ===================================
with open("simplex_identity/time_layer_S11_states.csv", "w", newline="") as fh:
    w_ = csv.writer(fh)
    w_.writerow(["n", "date", "t", "phi", "h_n", "x", "C", "y", "m", "j", "tight_facets", "n_tight", "dim_min_face", "class", "C_in_x", "fibre_size", "nearest_vertices"])
    for n in range(N):
        w_.writerow([n, O[n][0].isoformat(), int(t[n]), int(phi[n]), int(Hprev[n]) if n else "", " ".join(map(str, X[n])), int(Cv[n]), " ".join(map(str, Y[n])),
                     " ".join(map(str, M[n])), int(J[n]), " ".join(map(str, FSET[n])), int(NF[n]), int(DIM[n]), CLSN[CLS[n]], int(INX[n]), int(F[n]),
                     " ".join(map(str, np.nonzero(VNEAR[n])[0]))])
with open("simplex_identity/time_layer_S11_transitions.csv", "w", newline="") as fh:
    w_ = csv.writer(fh)
    w_.writerow(["n", "h_n+1", "phi_n", "phi_n+1", "v_n", "L1", "L2_squared", "Linf", "j_n", "j_n+1", "rho", "Delta", "isometry", "v_n.v_n+1", "class_n", "class_n+1", "skeleton_distance"])
    for n in range(N - 1):
        w_.writerow([n, int(H1[n]), int(phi[n]), int(phi[n + 1]), " ".join(map(str, V8[n])), int(L1[n]), int(L2S[n]), int(LI[n]), int(J[n]), int(J[n + 1]),
                     str(RHO[n]), int(DELTA[n]), int(DELTA[n] == 0), int(DOT1[n]) if n < N - 2 else "", CLSN[CLS[n]], CLSN[CLS[n + 1]], int(SK[n])])
log("[1] exact tables written: time_layer_S11_states.csv (%d rows), time_layer_S11_transitions.csv (%d rows)" % (N, N - 1))

# =================================== PART I: deterministic ===================================
def dist(a): return dict(sorted(collections.Counter(np.asarray(a).tolist()).items()))
PHIV = sorted(set(phi.tolist())); HV = sorted(set(H1.tolist()))
log("\n" + "=" * 30 + " PART I - deterministic (primary) " + "=" * 30)
log("[I.1] phi_n counts %s ; h_n+1 counts %s ; fibre sizes %s" % (dist(phi), dist(H1), dist(F)))
# ---- 2A facet incidence ----
log("\n--- 2A facet incidence F(m_n) (exact; full per-observation list in time_layer_S11_states.csv) ---")
log("[2A] |F(m_n)| %s ; dim of minimal face %s ; distinct facet sets %d ; facets tight at >= 1 observation: %d of 128" % (dist(NF), dist(DIM), len(pid), int((INC.sum(0) > 0).sum())))
log("[2A] tight-facet frequency (facet index: number of observations): %s" % {int(f): int(c) for f, c in enumerate(INC.sum(0)) if c})
for nm, g_arr, vals in (("phi_n", phi, PHIV), ("h_n", Hprev, HV), ("h_n+1", np.concatenate([H1, [-1]]), HV)):
    for g in vals:
        s = g_arr == g
        if not s.any(): continue
        tight = set(np.nonzero(INC[s].sum(0))[0].tolist())
        log("[2A] %s=%-2d n=%4d |F| %s dim %s ; facets present %d" % (nm, g, s.sum(), dist(NF[s]), dist(DIM[s]), len(tight)))
allt = set(np.nonzero(INC.sum(0))[0].tolist())
for nm, g_arr, vals in (("phi_n", phi, PHIV), ("h_n+1", np.concatenate([H1, [-1]]), HV)):
    big = [g for g in vals if (g_arr == g).sum() >= 100]
    for g in big:
        s = g_arr == g; tight = set(np.nonzero(INC[s].sum(0))[0].tolist())
        log("[2A] support: %s=%d (n=%d): facets tight overall but never tight in this group: %s" % (nm, g, s.sum(), sorted(allt - tight)))
log("[2A] (support differences are listed only for groups with >= 100 observations; smaller groups cannot show absence meaningfully)")
# ---- 2A E_phi ----
log("\n--- 2A sub-clouds E_phi ---")
for g in PHIV:
    s = np.nonzero(phi == g)[0]; rows_g = [tuple(int(v) for v in M[n]) for n in s]
    inside = all(sum(a * b for a, b in zip(h_[0], r)) <= h_[1] for r in rows_g for h_ in Hs)
    bc = [Fr(sum(r[k] for r in rows_g), len(rows_g)) for k in range(8)]
    cov = [[Fr(sum((r[a] - bc[a]) * (r[b] - bc[b]) for r in rows_g), len(rows_g)) for b in range(8)] for a in range(8)]
    log("[2A] phi=%d n=%4d conv(E_phi) ⊆ P_128 (all points satisfy all 128 inequalities, exact): %s" % (g, len(s), inside))
    log("      barycentre = (%s)" % ", ".join(str(x) for x in bc))
    log("      inertia matrix (covariance, exact, shown to 3 decimals) = %s ; trace = %s" % ([[round(float(cov[a][b]), 3) for b in range(8)] for a in range(8)], sum(cov[a][a] for a in range(8))))
log("[2A] centroid of P_128 (exact, volume-weighted): (%s)" % ", ".join(str(c) for c in CENT))
exe = shutil.which("normaliz")
for g in PHIV:
    pts = sorted({tuple(int(v) for v in M[n][:7]) for n in range(N) if phi[n] == g})
    if not exe: log("[2A] conv(E_phi) phi=%d: normaliz not installed - not computed" % g); continue
    if len(pts) < 2: log("[2A] conv(E_phi) phi=%d: a single point" % g); continue
    with tempfile.TemporaryDirectory() as td:
        f_ = os.path.join(td, "e.in")
        open(f_, "w").write("amb_space 7\nvertices %d\n%s\nVolume\nSupportHyperplanes\n" % (len(pts), "\n".join(" ".join(map(str, p_)) + " 1" for p_ in pts)))
        try:
            subprocess.run([exe, "-x=4", f_], capture_output=True, text=True, timeout=300); o = open(os.path.join(td, "e.out")).read()
        except subprocess.TimeoutExpired:
            log("[2A] conv(E_phi) phi=%d n=%d: hull NOT COMPUTED (Normaliz > 300 s)" % (g, len(pts))); continue
    gi = lambda pat_: (re.search(pat_, o).group(1) if re.search(pat_, o) else "?")
    da, vo = gi(r"affine dimension of the polyhedron = (\d+)"), gi(r"volume \(lattice normalized\) = (\d+)")
    log("[2A] conv(E_phi) phi=%d n=%4d: affine dim %s, vertices %s, facets %s, normalized volume %s%s" % (g, len(pts), da, gi(r"(\d+) vertices of polyhedron"), gi(r"(\d+) support hyperplanes"), vo,
        (" = %s of P_128" % Fr(int(vo), 33693524850)) if (da == "7" and vo != "?") else ""))
# ---- 2A interior / boundary / inner boundary ----
log("\n--- 2A interior / boundary / inner boundary along n ---")
tm = np.zeros((3, 3), dtype=int)
for a, b in zip(CLS[:-1], CLS[1:]): tm[a, b] += 1
log("[2A] class counts %s ; transition matrix (rows class_n, cols class_n+1; order %s): %s" % (dict(zip(CLSN, np.bincount(CLS, minlength=3).tolist())), CLSN, tm.tolist()))
log("[2A] binary sequence interior/boundary: %d switches in %d steps ; inner-boundary on/off: %d switches" % (int((np.diff((NF > 0).astype(int)) != 0).sum()), N - 1, int((np.diff(INX.astype(int)) != 0).sum())))
for g in PHIV: log("[2A] class by phi=%d: %s" % (g, dict(zip(CLSN, np.bincount(CLS[phi == g], minlength=3).tolist()))))
# ---- 2B norms ----
log("\n--- 2B step vectors v_n in V_0 (exact; full list in time_layer_S11_transitions.csv) ---")
log("[2B] distinct v_n: %d of %d ; sum(v_n) = 0 for all n: True ; max ||v||_inf = %d" % (len({tuple(v) for v in V8.tolist()}), N - 1, int(LI.max())))
def qs(a):
    a = np.sort(a); f = lambda q: int(a[min(len(a) - 1, int(q * (len(a) - 1)))]); return "min %d q25 %d med %d q75 %d max %d mean %s=%.3f" % (a[0], f(.25), f(.5), f(.75), a[-1], Fr(int(a.sum()), len(a)), a.mean())
for g in HV + ["3", "4", ">=7"]:
    s = (H1 >= 7) if g == ">=7" else (H1 == int(g))
    if isinstance(g, str) and g in ("3", "4"): continue
    log("[2B] h=%-3s n=%4d | L1 %s | L2^2 %s | Linf %s" % (g, s.sum(), qs(L1[s]), qs(L2S[s]), qs(LI[s])))
log("[2B] exact distributions of L1 by h: " + " ; ".join("h=%s:%s" % (g, dist(L1[(H1 >= 7) if g == ">=7" else (H1 == g)])) for g in [3, 4, ">=7"]))
# ---- 2B direction ----
cosv = DOT1 / np.sqrt(L2S[:-1] * L2S[1:])
log("[2B] v_n . v_n+1 (exact integers): mean %s = %.3f ; negative %d, zero %d, positive %d ; mean cos %.4f" % (Fr(int(DOT1.sum()), len(DOT1)), DOT1.mean(), int((DOT1 < 0).sum()), int((DOT1 == 0).sum()), int((DOT1 > 0).sum()), cosv.mean()))
for k in CFG["lags_vector"]:
    dk = (V8[:-k] * V8[k:]).sum(1); log("[2B] lag %2d: mean v_n.v_n+k = %8.3f ; mean cos = %.4f" % (k, dk.mean(), (dk / np.sqrt(L2S[:-k] * L2S[k:])).mean()))
rest = (V8 * (CENTf[None, :] - M[:-1])).sum(1) / np.sqrt(L2S * ((CENTf[None, :] - M[:-1]) ** 2).sum(1))
log("[2B] cos(v_n, centroid(P_128) - m_n): mean %.4f ; fraction > 0 (step towards the centroid): %.4f" % (rest.mean(), (rest > 0).mean()))
# ---- 2B D1 ----
KMAX = CFG["D1"]["max_lag_k"]
IA = np.concatenate([np.arange(N - k) for k in range(1, KMAX + 1)]); JA = np.concatenate([np.arange(k, N) for k in range(1, KMAX + 1)])
KA = np.concatenate([np.full(N - k, k) for k in range(1, KMAX + 1)]); DTA = t[JA] - t[IA]
dtv, dtc = np.unique(DTA, return_counts=True); KEEP = np.isin(DTA, dtv[dtc >= CFG["D1"]["min_pairs_per_dt"]])
DA = np.abs(M[JA] - M[IA]).sum(1)
log("[2B] D1(dn=k): " + ", ".join("%d:%.3f" % (k, DA[KA == k].mean()) for k in range(1, KMAX + 1)))
log("[2B] D1(dt), dt with >= %d pairs: " % CFG["D1"]["min_pairs_per_dt"] + ", ".join("%d:%.3f" % (d, DA[DTA == d].mean()) for d in dtv[dtc >= CFG["D1"]["min_pairs_per_dt"]]))
# ---- 2B skeleton ----
log("[2B] skeleton step distance (nearest vertices, L1 on y; 465-edge graph): %s ; by h: %s" % (dist(SK), {g: round(float(SK[H1 == g].mean()), 3) for g in HV}))
# ---- 2C cells ----
log("\n--- 2C insertion cells j_n, contraction, fibres ---")
for g in HV + ["all"]:
    s = (H1 == g) if g != "all" else np.ones(N - 1, dtype=bool); T = np.zeros((7, 7), dtype=int)
    for a, b in zip(J[:-1][s], J[1:][s]): T[a, b] += 1
    used = [a for a in range(7) if T[a].any() or T[:, a].any()]
    log("[2C] T(h=%s), n=%d, j in %s: %s" % (g, s.sum(), used, [[int(T[a, b]) for b in used] for a in used]))
for g in PHIV: log("[2C] j distribution at phi=%d: %s" % (g, dist(J[phi == g])))
present = {(a, b) for a, b in zip(J[:-1], J[1:])}
for g in HV:
    s = H1 == g
    if s.sum() >= 100: log("[2C] support: h=%d (n=%d): transitions (j,j') occurring overall but never at this h: %s" % (g, s.sum(), sorted(present - {(a, b) for a, b in zip(J[:-1][s], J[1:][s])})))
log("[2C] rho_n exact (full list in transitions table): rho <= 1 at all steps: %s ; isometries (Delta_n = 0): %d ; strict contractions (Delta_n > 0): %d" % (all(r <= 1 for r in RHO), int((DELTA == 0).sum()), int((DELTA > 0).sum())))
log("[2C] Delta_n distribution: %s" % dist(DELTA))
for g in HV: log("[2C] h=%2d: n=%4d isometries %4d ; mean rho %.4f ; Delta %s" % (g, (H1 == g).sum(), int(((H1 == g) & (DELTA == 0)).sum()), float(np.mean([float(r) for r, hh in zip(RHO, H1) if hh == g])), dist(DELTA[H1 == g])))
for a in range(7):
    for b in range(7):
        s = (J[:-1] == a) & (J[1:] == b)
        if s.any(): log("[2C] (j_n,j_n+1)=(%d,%d): n=%4d isometries %4d ; mean rho %.4f" % (a, b, s.sum(), int((s & (DELTA == 0)).sum()), float(np.mean([float(RHO[i]) for i in np.nonzero(s)[0]]))))
FT = np.zeros((6, 6), dtype=int)
for a, b in zip(F[:-1], F[1:]): FT[a, b] += 1
log("[2C] f_n -> f_n+1 counts (rows f_n=1..5, cols f_n+1=1..5): %s" % FT[1:, 1:].tolist())
for g in PHIV: log("[2C] f distribution at phi=%d: %s" % (g, dist(F[phi == g])))
a1 = (F[:-1] == 1) & INX[:-1]; a2 = (F[:-1] == 1) & ~INX[:-1]
log("[2C] f_n+1 after (f_n=1, C_n in x_n) [n=%d]: %s ; after (f_n=1, C_n not in x_n) [n=%d]: %s" % (a1.sum(), dist(F[1:][a1]), a2.sum(), dist(F[1:][a2])))
# ---- functional-rule tests ----
log("\n--- functional-rule tests: does (R_{n-k+1..n}, phi_n, h_{n+1}) determine R_{n+1}? ---")
REP = {"facet_set": PAT, "class3": CLS, "j": J, "f": F, "dim_min_face": DIM, "n_facets": NF}
for r in CFG["functional_rule"]["representations"]: require(r in REP, "unknown representation " + r)
def conflicts(R, k, with_time):
    ctx = collections.defaultdict(set); cnt = collections.Counter()
    for n in range(k - 1, len(R) - 1):
        key = tuple(R[n - k + 1:n + 1].tolist()) + ((int(phi[n]), int(H1[n])) if with_time else ())
        ctx[key].add(int(R[n + 1])); cnt[key] += 1
    rep = [c for c in cnt if cnt[c] >= 2]
    return len(cnt), len(rep), sum(1 for c in rep if len(ctx[c]) > 1)
FR = {}
for r in CFG["functional_rule"]["representations"]:
    for k in CFG["functional_rule"]["memories_k"]:
        for wt in (False, True):
            nc, nr, nf_ = conflicts(REP[r], k, wt); FR[(r, k, wt)] = (nc, nr, nf_)
            log("[FR] R=%-12s k=%d %-14s contexts %5d ; repeated %5d ; repeated with >1 successor %5d -> functional rule %s"
                % (r, k, "with (phi,h)" if wt else "without time", nc, nr, nf_, "FALSIFIED" if nf_ else ("not falsified (%d repeated contexts)" % nr)))
log("[FR] raw states m_n: all %d states distinct, so every history is unique and a functional rule on raw m cannot be falsified by repetition ; "
    "the nearest-neighbour test below is the configured non-degenerate replacement" % N)
Dy = np.abs(Y[:, None, :] - Y[None, :, :]).sum(2)
MEDD = float(np.median(Dy[np.triu_indices(N, 1)]))
def nn_succ(D, k):
    n_idx = np.arange(k - 1, N - 1); Hk = sum(D[np.ix_(n_idx - i, n_idx - i)] for i in range(k)).astype(float)
    Hk[np.abs(n_idx[:, None] - n_idx[None, :]) <= k] = np.inf
    nn = Hk.argmin(1); sd = D[n_idx + 1, n_idx[nn] + 1]
    return float(sd.mean()), float((sd > MEDD).mean())
NNO = {}
for k in CFG["functional_rule"]["memories_k"]:
    NNO[k] = nn_succ(Dy, k)
    log("[FR] nearest-neighbour determinism, k=%d: mean successor distance of nearest-history pairs %.3f (median pairwise distance %.1f) ; fraction of false neighbours (successor distance > median) %.4f" % (k, NNO[k][0], MEDD, NNO[k][1]))
# ---- 2D RQA (deterministic values) ----
iu = np.triu_indices(N, 1); EPS = [int(np.quantile(Dy[iu], q)) for q in CFG["rqa"]["eps_quantiles"]]
def rqa(D, eps):
    R = D <= eps; rec = 0; lines = collections.Counter()
    for d in range(1, len(D)):
        dg = np.diagonal(R, d).astype(np.int8); rec += int(dg.sum())
        if dg.any():
            e = np.diff(np.concatenate([[0], dg, [0]])); st_ = np.nonzero(e == 1)[0]; en = np.nonzero(e == -1)[0]
            for Ln in (en - st_): lines[int(Ln)] += 1
    inl = sum(Ln * c for Ln, c in lines.items() if Ln >= CFG["rqa"]["l_min"]); pl = np.array([c for Ln, c in lines.items() if Ln >= CFG["rqa"]["l_min"]], dtype=float)
    return rec / (len(D) * (len(D) - 1) / 2), (inl / rec if rec else 0.0), (float(-(pl / pl.sum() * np.log2(pl / pl.sum())).sum()) if pl.size else 0.0)
RQO = {eps: rqa(Dy, eps) for eps in EPS}
for eps in EPS: log("[2D] RQA eps=%d (L1 on y, quantile): RR %.6f, DET %.6f, ENTR %.6f ; RR is invariant under any reordering (fixed point set), DET and ENTR are order-dependent" % ((eps,) + RQO[eps]))

# =================================== PART II: Sigma_N ===================================
# statistical functions: unit-tested module simplex_identity/stats_core.py (tests/test_stats_core.py)
DM = np.abs(M[:, None, :] - M[None, :, :]).sum(2).astype(float)
TH = phi[:-1] * 100 + H1; DTH = (TH[:, None] != TH[None, :]).astype(float); DTHc = dcenter(DTH)
REPALL = dict(REP); [REPALL.__setitem__("m%d" % i, M[:, i]) for i in range(8)]
for r in CFG["representations_for_information_quantities"]: require(r in REPALL, "unknown representation " + r)
G7 = np.where(H1 >= 7, 7, H1)
def quantities(p):
    m = M[p]; y = Y[p]; x = X[p]; c = Cv[p]; jj = J[p]; ff = F[p]; nf = NF[p]; dm = DIM[p]; pat = PAT[p]; cls = CLS[p]; inx = INX[p]; inc = INC[p]
    q = {}; v = np.diff(m, axis=0); l1 = np.abs(v).sum(1); l2 = np.sqrt((v * v).sum(1)); li = np.abs(v).max(1)
    # conditions 1 and 2 on raw states (non-degenerate: distance correlation)
    Dp = DM[np.ix_(p, p)]
    q["C1 dCor(m_n, m_n+1) [raw states]"] = dcor(dcenter(Dp[:-1, :-1]), dcenter(Dp[1:, 1:]))
    q["C2 dCor((phi_n,h_n+1), m_n+1) [raw states]"] = dcor(DTHc, dcenter(Dp[1:, 1:]))
    for r in CFG["representations_for_information_quantities"]:
        R = REPALL[r][p]
        q["C1 I(R_n; R_n+1) R=%s" % r] = mi(R[:-1], R[1:]); q["C2 I((phi_n,h_n+1); R_n+1) R=%s" % r] = mi(TH, R[1:])
        q["TE (phi_n,h_n+1)->R_n+1 | R_n, R=%s" % r] = cmi(R[1:], TH, R[:-1])
    # condition 3
    da = np.abs(m[JA] - m[IA]).sum(1)
    q["C3 D1(dt) between-dt SS"] = between(da[KEEP], DTA[KEEP]); q["C3 D1(dt) slope"] = float(np.polyfit(DTA[KEEP], da[KEEP], 1)[0]); q["2B D1(dn) between-k SS"] = between(da, KA)
    # 2A
    q["2A I(phi_n; facet set)"] = mi(phi, pat); q["2A I(phi_n; dim)"] = mi(phi, dm); q["2A I(phi_n; class)"] = mi(phi, cls)
    q["2A I(h_n+1; facet set_n)"] = mi(H1, pat[:-1]); q["2A I(h_n+1; dim_n)"] = mi(H1, dm[:-1]); q["2A I(h_n; facet set_n)"] = mi(H1, pat[1:]); q["2A I(h_n; dim_n)"] = mi(H1, dm[1:])
    q["2A I(class_n; class_n+1)"] = mi(cls[:-1], cls[1:])
    q["2A between-phi barycentre SS"] = float(sum((phi == g).sum() * ((m[phi == g].mean(0) - m.mean(0)) ** 2).sum() for g in PHIV))
    cnt_phi = np.array([(inc[phi == g].sum(0) > 0) for g in PHIV if (phi == g).sum() >= 100])
    q["2A support asymmetry: facets absent in a large phi group but present overall"] = float(((cnt_phi == 0) & (inc.sum(0) > 0)[None, :]).sum())
    # 2B
    for nm, arr in (("L1", l1), ("L2", l2), ("Linf", li)):
        q["2B between-h ||v||_%s" % nm] = between(arr, H1)
        for g1, g2 in ((3, 4), (3, 7), (4, 7)):
            s1 = H1 == g1; s2 = (H1 >= 7) if g2 == 7 else (H1 == g2)
            q["2B KS ||v||_%s h=%d vs %s" % (nm, g1, ">=7" if g2 == 7 else g2)] = ks(arr[s1], arr[s2])
    dot = (v[:-1] * v[1:]).sum(1)
    q["2B mean v_n.v_n+1"] = float(dot.mean()); q["2B mean cos(v_n,v_n+1)"] = float((dot / (l2[:-1] * l2[1:])).mean())
    for k in CFG["lags_vector"][1:]:
        q["2B mean v_n.v_n+%d" % k] = float((v[:-k] * v[k:]).sum(1).mean())
    q["2B mean cos(v_n, centroid - m_n)"] = float(((v * (CENTf[None, :] - m[:-1])).sum(1) / (l2 * np.sqrt(((CENTf[None, :] - m[:-1]) ** 2).sum(1)))).mean())
    sk = np.where(VNEAR[p][1:], DMIN[p][:-1], 99).min(1)
    q["2B mean skeleton step distance"] = float(sk.mean()); q["2B between-h skeleton distance"] = between(sk, H1)
    # 2C
    q["2C I(j_n; j_n+1)"] = mi(jj[:-1], jj[1:]); q["2C I(phi_n; j_n)"] = mi(phi, jj); q["2C I(j_n+1; h_n+1 | j_n)"] = cmi(jj[1:], H1, jj[:-1])
    pres = {(a, b) for a, b in zip(jj[:-1], jj[1:])}
    q["2C support asymmetry: (j,j') absent at a large h but present overall"] = float(sum(len(pres - {(a, b) for a, b in zip(jj[:-1][H1 == g], jj[1:][H1 == g])}) for g in HV if (H1 == g).sum() >= 100))
    num = np.abs(np.diff(y, axis=0)).sum(1); den = np.abs(np.diff(x, axis=0)).sum(1) + np.abs(np.diff(c)); rho = num / den
    q["2C isometry count (Delta_n = 0)"] = float((den == num).sum()); q["2C between-h rho"] = between(rho, H1); q["2C between-(j,j') rho"] = between(rho, jj[:-1] * 7 + jj[1:])
    q["2C I(h_n+1; isometry)"] = mi(H1, den == num)
    q["2C I(f_n; f_n+1)"] = mi(ff[:-1], ff[1:]); q["2C I(phi_n; f_n)"] = mi(phi, ff)
    a1 = (ff[:-1] == 1) & inx[:-1]; a2 = (ff[:-1] == 1) & ~inx[:-1]
    q["2C KS f_n+1 after f_n=1 (C in x vs not)"] = ks(ff[1:][a1], ff[1:][a2])
    # functional rule (conflict fraction among repeated contexts, with time)
    for r in CFG["functional_rule"]["representations"]:
        R = REP[r][p]; ctx = collections.defaultdict(set); cnt = collections.Counter()
        for n in range(N - 1):
            key = (int(R[n]), int(phi[n]), int(H1[n])); ctx[key].add(int(R[n + 1])); cnt[key] += 1
        rep = [k_ for k_ in cnt if cnt[k_] >= 2]
        q["FR conflict fraction k=1 with (phi,h), R=%s" % r] = (sum(1 for k_ in rep if len(ctx[k_]) > 1) / len(rep)) if rep else 0.0
    Dyp = Dy[np.ix_(p, p)]
    for k in CFG["functional_rule"]["memories_k"]:
        mean_sd, fnn = nn_succ(Dyp, k); q["FR nearest-neighbour mean successor distance k=%d" % k] = mean_sd; q["FR false-neighbour fraction k=%d" % k] = fnn
    return q
IDX = np.arange(N); obs = quantities(IDX); names = list(obs)
def _chunk(args):
    ss, nper = args; rg = np.random.default_rng(ss); out = []
    for _ in range(nper):
        qq = quantities(rg.permutation(N)); out.append([qq[k] for k in names])
    return out
def _rqa_chunk(args):
    ss, nper = args; rg = np.random.default_rng(ss); out = []
    for _ in range(nper):
        p = rg.permutation(N); Dp = Dy[np.ix_(p, p)]; out.append([v for eps in EPS for v in rqa(Dp, eps)[1:]])
    return out
log("\n" + "=" * 30 + " PART II - Sigma_N (secondary) " + "=" * 30)
seqs = np.random.SeedSequence(SEED).spawn(2 * NW)
per = [B // NW + (1 if i < B % NW else 0) for i in range(NW)]; perR = [B_RQA // NW + (1 if i < B_RQA % NW else 0) for i in range(NW)]
log("permutation streams: SeedSequence(%d).spawn(%d) ; %d workers ; B = %d ; B_RQA = %d" % (SEED, 2 * NW, NW, B, B_RQA))
with mp.get_context("fork").Pool(NW) as pool:
    ch = pool.map(_chunk, list(zip(seqs[:NW], per)))
    chR = pool.map(_rqa_chunk, list(zip(seqs[NW:], perR)))
ARR = np.array([r for c_ in ch for r in c_]); PERM = {k: ARR[:, i] for i, k in enumerate(names)}
ARRR = np.array([r for c_ in chR for r in c_])
for i, (eps, nm) in enumerate([(e, n_) for e in EPS for n_ in ("DET", "ENTR")]):
    k = "2D RQA %s (eps=%d)" % (nm, eps); obs[k] = RQO[eps][1 if nm == "DET" else 2]; PERM[k] = ARRR[:, i]; names.append(k)
log("     permutations done (%.0fs)" % (time.time() - T0))
degen = [k for k in names if PERM[k].max() - PERM[k].min() < 1e-12]
require(not degen, "degenerate quantities over Sigma_N (forbidden by the specification): %s" % degen)
log("[II] no quantity is constant over Sigma_N (degeneracy check passed for all %d quantities)" % len(names))
res = {}; e_lo, e_hi = CFG["decision"]["envelope"]
for k in names:
    pd = PERM[k]; o = obs[k]; lo, hi = np.quantile(pd, [e_lo, e_hi]); pp = perm_p_two_sided(o, pd); sd = float(pd.std(ddof=1))
    res[k] = dict(o=o, lo=lo, hi=hi, p=pp, inside=bool(lo - 1e-12 <= o <= hi + 1e-12), z=(o - float(pd.mean())) / sd, mcse=math.sqrt(pp * (1 - pp) / (len(pd) + 1)))
qbh, qby = bh_by([res[k]["p"] for k in names])
for k, a_, b_ in zip(names, qbh, qby): res[k]["q"] = float(a_); res[k]["qBY"] = float(b_)
log("p: two-sided permutation p-value (Phipson & Smyth 2010 form, (1+b)/(B+1), doubled minimum tail) ; MCSE: Monte Carlo standard error of p ; "
    "z: standardised effect (observed - mean_perm) / sd_perm ; q_BH: Benjamini-Hochberg ; q_BY: Benjamini-Yekutieli (valid under arbitrary dependence)")
log("%-70s %11s %25s %7s %7s %7s %7s %7s %s" % ("quantity", "observed", "Sigma_N central 95%", "z", "p(2s)", "MCSE", "q_BH", "q_BY", "flag"))
for k in names:
    r = res[k]; log("%-70s %11.5g [%11.5g,%11.5g] %7.2f %7.4f %7.4f %7.4f %7.4f %s" % (k[:70], r["o"], r["lo"], r["hi"], r["z"], r["p"], r["mcse"], r["q"], r["qBY"], ("OUTSIDE" if not r["inside"] else "") + ("  q_BH<%.2f" % CFG["decision"]["fdr_q"] if r["q"] < CFG["decision"]["fdr_q"] else "")))

# =================================== PART II-b: positive controls (power) ===================================
# The null distribution of every statistic is the same for ANY ordering of the same 1,749 states with the same dates,
# so planted orderings (same states, known coupling of strength alpha) are evaluated against the Sigma_N envelopes above.
PCC = CFG["positive_controls"]; rgc = np.random.default_rng(np.random.SeedSequence(SEED).spawn(2 * NW + 1)[-1])
def plant_persistence(alpha):                # with prob alpha the next state is the nearest unused state (L1 on m) to the current one
    unused = np.ones(N, bool); cur = int(rgc.integers(N)); seq = [cur]; unused[cur] = False
    for _ in range(N - 1):
        cand = np.nonzero(unused)[0]
        nxt = int(cand[np.argmin(DM[cur, cand])]) if rgc.random() < alpha else int(rgc.choice(cand))
        seq.append(nxt); unused[nxt] = False; cur = nxt
    return np.array(seq)
TOP = set(np.argsort(-M[:, 0])[: N // 3].tolist())
def plant_time(alpha):                       # with prob alpha, a position following phi = 6 receives a state from the top third of m_0
    pool_top = [i for i in rgc.permutation(N) if i in TOP]; pool_rest = [i for i in rgc.permutation(N) if i not in TOP]; seq = []
    for n in range(N):
        want_top = n > 0 and phi[n - 1] == 6 and rgc.random() < alpha
        src = pool_top if (want_top and pool_top) or not pool_rest else pool_rest
        seq.append(src.pop())
    return np.array(seq)
def plant_drift(alpha):                      # with prob alpha the next state is the unused state with the smallest m_0 (a time trend)
    unused = np.ones(N, bool); seq = []; order0 = np.argsort(M[:, 0], kind="stable")
    for _ in range(N):
        cand = np.nonzero(unused)[0]
        nxt = int(next(i for i in order0 if unused[i])) if rgc.random() < alpha else int(rgc.choice(cand))
        seq.append(nxt); unused[nxt] = False
    return np.array(seq)
def stat_c1(p): Dp = DM[np.ix_(p, p)]; return dcor(dcenter(Dp[:-1, :-1]), dcenter(Dp[1:, 1:]))
def stat_c2(p): Dp = DM[np.ix_(p, p)]; return dcor(DTHc, dcenter(Dp[1:, 1:]))
def stat_c3(p): m = M[p]; da = np.abs(m[JA] - m[IA]).sum(1); return float(np.polyfit(DTA[KEEP], da[KEEP], 1)[0])
controls = [("condition 1 (state persistence)", plant_persistence, stat_c1, "C1 dCor(m_n, m_n+1) [raw states]"),
            ("condition 2 (dependence on phi)", plant_time, stat_c2, "C2 dCor((phi_n,h_n+1), m_n+1) [raw states]"),
            ("condition 3 (drift in time)", plant_drift, stat_c3, "C3 D1(dt) slope")]
log("\n" + "=" * 30 + " PART II-b - positive controls (power of the decision statistics) " + "=" * 30)
log("planted orderings of the SAME 1,749 states (same dates): R = %d per strength ; power = fraction outside the Sigma_N central 95%% interval" % PCC["R"])
POWER = {}
for label, gen, stat, key in controls:
    lo, hi = res[key]["lo"], res[key]["hi"]; row = []
    for a in PCC["alphas"]:
        vals = np.array([stat(gen(a)) for _ in range(PCC["R"])]); pw = float(((vals < lo) | (vals > hi)).mean()); POWER[(key, a)] = pw; row.append("alpha=%.2f: power %.3f" % (a, pw))
    log("[II-b] %-34s %s" % (label, " ; ".join(row)))
log("     positive controls done (%.0fs)" % (time.time() - T0))

# =================================== PART III: decision ===================================
log("\n" + "=" * 30 + " PART III - decision (section 4) " + "=" * 30)
fq = CFG["decision"]["fdr_q"]; sig = [k for k in names if res[k]["q"] < fq]
outside = [k for k in names if not res[k]["inside"]]
log("quantities outside the central 95%% of Sigma_N: %d of %d (%.1f expected by chance) ; significant after BH (q < %.2f): %d" % (len(outside), len(names), 0.05 * len(names), fq, len(sig)))
def ctype(k):
    if "(phi_n,h_n+1)" in k or "(phi,h)" in k: return "joint (phi_n, h_n+1) dependence"
    if "phi" in k: return "phi-dependence -> periodic modulation on subsets of P_128"
    if "h_n" in k or "h=" in k or "between-h" in k or "dt" in k: return "h-dependence -> interval-dependent dynamics in V_0"
    return "(m_n, j_n) -> (m_n+1, j_n+1) dependence -> constraint/transition law in the PL cells"
for k in sig: log("   SIGNIFICANT  %-70s -> %s" % (k, ctype(k)))
if not FINAL:
    log("DECISION: NOT PRINTED - trial run (B = %d, B_RQA = %d). Only a final run with B >= %d and B_RQA >= %d may state a decision." % (B, B_RQA, PC["min_B_final"], PC["min_B_RQA_final"]))
else:
    c_ok = all(any(k.startswith(pfx) for k in names) for pfx in ("C1 ", "C2 ", "C3 "))
    require(c_ok, "a decision condition was not measured")
    cond_sig = [k for k in sig if k[:3] in ("C1 ", "C2 ", "C3 ")]
    if not sig:
        log("DECISION: every specified quantity was measured on a non-degenerate representation with B = %d (RQA %d); none deviates from Sigma_N after BH or BY. "
            "Conditions 1-3 are inside the Sigma_N concentration bounds. Case B and case C are therefore NOT supported by these data at the measured sensitivity, "
            "and the data are CONSISTENT WITH case A. Non-rejection is not proof of case A: the sensitivity is quantified by the positive controls above "
            "(a coupling weaker than the smallest planted strength with high power can be present without being detected)." % (B, B_RQA))
    else:
        log("DECISION: case A is NOT supported. Deviating quantities (q < %.2f) and the coupling type they define:" % fq)
        for k in sig: log("   %s -> %s" % (k, ctype(k)))
        log("   decision conditions among them: %s" % (cond_sig if cond_sig else "none (conditions 1-3 hold; deviations are in other specified quantities)"))
log("total time %.0fs" % (time.time() - T0))
