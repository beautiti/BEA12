# time_layer_S11.py - the time component of regime S11 (N = 1,749), measured as specified by the data owner
# (sections 2A-2D and the decision criterion 3 of the specification). No generative model, no i.i.d. or Markov assumption.
# Reference set Sigma_N: permutations of the STATE index n with the date axis {t_n} held fixed (phi_n, h_n unchanged).
# Exactness: geometry (facet incidence, face dimensions, skeleton, contraction ratios, barycentres) is computed in
# integers / Fractions. Information quantities and permutation p-values are statistics and use floating point;
# the permutation generator has a fixed seed. p = (1 + #{perm stat >= observed}) / (B + 1). Benjamini-Hochberg over all tests.
# Choices that the specification leaves open are stated explicitly in the output (lines starting with "CHOICE").
# Run (repository root):  python3 -I simplex_identity/time_layer_S11.py
import json, datetime, itertools, collections, math, sys, time, warnings
from fractions import Fraction as Fr
import numpy as np, openpyxl
warnings.filterwarnings("ignore")
T0 = time.time(); RNG = np.random.default_rng(20261121); B = 10000; B_RQA = 200
def log(*a): print(*a); sys.stdout.flush()

# ---------- data: regime S11 exactly as A0_alphabet.py ----------
def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = [r for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5)); S11 = recs[i0:]
N = len(S11); assert N == 1749
t = np.array([d.toordinal() for d, _, _ in S11], dtype=np.int64)
phi = t % 7; h = np.diff(t)                                  # h[n] = t_{n+1} - t_n, n = 0..N-2
X = np.array([x for _, x, _ in S11], dtype=np.int64); Cv = np.array([c for _, _, c in S11], dtype=np.int64)
Y = np.sort(np.hstack([X, Cv[:, None]]), axis=1)
M = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:7]])
J = (X < Cv[:, None]).sum(1)
inx = (X == Cv[:, None]).any(1)
F = np.where(inx, 1, (Y <= 7).sum(1))                        # fibre size |Phi^{-1}(m_n)| (Theorem 3)
log("S11: N = %d records, %s .. %s ; all m distinct: %s" % (N, S11[0][0], S11[-1][0], len({tuple(r) for r in M.tolist()}) == N))
log("CHOICE phi_n = (proleptic Gregorian ordinal of the date) mod 7 ; mapping phi -> weekday: %s" %
    {int(p): datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in sorted({int(a): int(b) for a, b in zip(phi, t)}.items())})
log("h distribution: %s ; phi distribution: %s ; fibre sizes: %s" % (dict(collections.Counter(h.tolist())), dict(sorted(collections.Counter(phi.tolist()).items())), dict(sorted(collections.Counter(F.tolist()).items()))))

# ---------- exact geometry from the certificate ----------
cert = json.load(open("simplex_identity/certificates/convS_certificate.json"))
V = [tuple(v) for v in cert["vertices"]]; Hs = [(tuple(x["a"]), x["b"]) for x in cert["inequalities_a_dot_m_le_b"]]
A = np.array([a for a, b in Hs], dtype=np.int64); bvec = np.array([b for a, b in Hs], dtype=np.int64)
INC = (M @ A.T) == bvec                                     # N x 128 exact facet incidence
assert ((M @ A.T) <= bvec).all()
def irank(rows):
    Mx = [list(r) for r in rows]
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
vt = [[i for i, v in enumerate(V) if sum(x * y for x, y in zip(Hs[f][0], v)) == Hs[f][1]] for f in range(len(Hs))]
def carrier(n):                                            # vertex set of the minimal face containing m_n (exact)
    s = set(range(len(V)))
    for f in np.nonzero(INC[n])[0]: s &= set(vt[f])
    return frozenset(s)
CARR = [carrier(n) for n in range(N)]
adj = collections.defaultdict(set)
for a, b in cert["edges"]: adj[a].add(b); adj[b].add(a)
GD = np.full((len(V), len(V)), 99, dtype=np.int64)
for s in range(len(V)):
    GD[s, s] = 0; q = [s]
    while q:
        nq = []
        for u in q:
            for w in adj[u]:
                if GD[s, w] == 99: GD[s, w] = GD[s, u] + 1; nq.append(w)
        q = nq
log("geometry: facet incidence |F(m_n)| distribution %s ; dimension of the minimal face %s"
    % (dict(sorted(collections.Counter(NF.tolist()).items())), dict(sorted(collections.Counter(DIM.tolist()).items()))))
log("CHOICE skeleton distance between consecutive states = min graph distance (465-edge graph) between the vertex sets of their minimal faces; 0 when either state is interior (minimal face = conv(S))")

# ---------- statistics ----------
def mi(a, b):                                              # plug-in mutual information in bits
    a = np.asarray(a); b = np.asarray(b)
    ua, ia = np.unique(a, return_inverse=True); ub, ib = np.unique(b, return_inverse=True)
    c = np.bincount(ia * len(ub) + ib, minlength=len(ua) * len(ub)).reshape(len(ua), len(ub)).astype(float)
    p = c / c.sum(); pa = p.sum(1, keepdims=True); pb = p.sum(0, keepdims=True); nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (pa @ pb)[nz])).sum())
def cmi(a, b, cnd):
    a, b, cnd = map(np.asarray, (a, b, cnd)); tot = 0.0
    for v in np.unique(cnd):
        s = cnd == v; tot += s.mean() * mi(a[s], b[s])
    return tot
def between(vals, groups):                                 # between-group sum of squares of means (weighted)
    vals = np.asarray(vals, dtype=float); g = np.asarray(groups); mu = vals.mean(); tot = 0.0
    for v in np.unique(g):
        s = g == v; tot += s.sum() * (vals[s].mean() - mu) ** 2
    return tot
def hgroup(hh): return np.where(hh >= 7, 7, hh)            # h >= 7 pooled (spec: compare h = 3, 4, >= 7)
HG = hgroup(h)

pairs_k = {k: (np.arange(N - k), np.arange(k, N)) for k in range(1, 31)}
dt_all = np.concatenate([t[pairs_k[k][1]] - t[pairs_k[k][0]] for k in range(1, 31)])
i_all = np.concatenate([pairs_k[k][0] for k in range(1, 31)]); j_all = np.concatenate([pairs_k[k][1] for k in range(1, 31)])
dt_vals, dt_cnt = np.unique(dt_all, return_counts=True); dt_keep = set(dt_vals[dt_cnt >= 30].tolist())
sel_dt = np.array([d in dt_keep for d in dt_all])
log("CHOICE D1(dt): pairs (n, n+k), k = 1..30, grouped by dt = t_{n+k} - t_n ; groups with >= 30 pairs kept (%d groups, dt from %d to %d days)"
    % (len(dt_keep), min(dt_keep), max(dt_keep)))

def stats(p):                                              # all scalar statistics for state order p (dates fixed)
    m = M[p]; y = Y[p]; x = X[p]; c = Cv[p]; jj = J[p]; ff = F[p]; nf = NF[p]; dm = DIM[p]; inc = INC[p]; ix = inx[p]
    v = np.diff(m, axis=0); L1 = np.abs(v).sum(1); L2s = (v * v).sum(1); Li = np.abs(v).max(1)
    dy = np.abs(np.diff(y, axis=0)).sum(1); dxc = np.abs(np.diff(x, axis=0)).sum(1) + np.abs(np.diff(c))
    rho = dy / dxc
    bnd = (nf > 0).astype(int)
    s = {}
    s["A1 I(phi;|F|)"] = mi(phi, nf); s["A1 I(phi;dimface)"] = mi(phi, dm)
    s["A1 I(h_prev;|F|)"] = mi(HG, nf[1:]); s["A1 I(phi;C in x)"] = mi(phi, ix)
    onehot = np.eye(7)[phi]; cnt1 = onehot.T @ inc; n_phi = onehot.sum(0)[:, None]; tot1 = inc.sum(0)[None, :]
    pj = np.stack([cnt1, n_phi - cnt1]) / N; pa = np.stack([tot1, N - tot1]) / N
    with np.errstate(divide="ignore", invalid="ignore"):
        term = np.where(pj > 0, pj * np.log2(pj / ((n_phi / N)[None] * pa)), 0.0)
    s["_facetMI"] = term.sum((0, 1))
    s["A2 between-phi barycentre SS"] = sum(((m[phi == g].mean(0) - m.mean(0)) ** 2).sum() * (phi == g).sum() for g in np.unique(phi))
    s["A3 runs boundary"] = -float((np.diff(bnd) != 0).sum()); s["A3 runs C in x"] = -float((np.diff(ix.astype(int)) != 0).sum())
    s["B1 between-h mean L1 step"] = between(L1, HG); s["B1 between-h mean L2^2 step"] = between(L2s, HG); s["B1 between-h mean Linf step"] = between(Li, HG)
    for k in (1, 2, 3, 4, 5):
        s["B2 lag-%d mean <v_n,v_n+k>" % k] = float((v[:-k] * v[k:]).sum(1).mean())
    d_all = np.abs(m[j_all] - m[i_all]).sum(1)
    s["B2 D1(dt) between-dt SS"] = between(d_all[sel_dt], dt_all[sel_dt])
    s["B2 D1(k) between-k SS"] = between(d_all, np.concatenate([np.full(N - k, k) for k in range(1, 31)]))
    sk = np.array([0 if (len(CARR[a]) == len(V) or len(CARR[b]) == len(V)) else min(GD[u, w] for u in CARR[a] for w in CARR[b]) for a, b in zip(p[:-1], p[1:])]) if p is IDX else None
    if sk is not None: s["_skel"] = sk
    s["C1 I(j_n;j_n+1)"] = mi(jj[:-1], jj[1:]); s["C1 I(phi;j)"] = mi(phi, jj); s["C1 I(j_n;j_n+1|h)"] = cmi(jj[:-1], jj[1:], HG)
    s["C2 between-h mean rho"] = between(rho, HG); s["C2 between-(j,j') mean rho"] = between(rho, jj[:-1] * 7 + jj[1:])
    s["C3 I(f_n;f_n+1)"] = mi(ff[:-1], ff[1:]); s["C3 I(phi;f)"] = mi(phi, ff)
    one = ff[:-1] == 1
    s["C3 f_n+1 after f=1 (C in x vs not): |mean diff|"] = abs(ff[1:][one & ix[:-1]].mean() - ff[1:][one & ~ix[:-1]].mean())
    st = jj * 10 + np.minimum(nf, 9)                        # coarse state for information quantities
    s["D2 I(S_n;S_n+1) [S=(j,|F|)]"] = mi(st[:-1], st[1:])
    s["D2 TE (phi,h)->S [S=(j,|F|)]"] = cmi(st[1:], phi[:-1] * 100 + HG, st[:-1])
    s["D2 TE (phi,h)->j"] = cmi(jj[1:], phi[:-1] * 100 + HG, jj[:-1])
    s["_rho"] = rho; s["_L"] = (L1, L2s, Li); s["_dt"] = d_all
    return s

IDX = np.arange(N)
obs = stats(IDX)
# exact facts on the observed order
rho_exact = [Fr(int(a), int(b)) for a, b in zip(np.abs(np.diff(Y, axis=0)).sum(1), np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(Cv)))]
log("[EX1] contraction ratio rho_n = |y_n+1 - y_n|_1 / (|x_n+1 - x_n|_1 + |C_n+1 - C_n|) <= 1 for all %d steps (Theorem 7, exact Fractions): %s ; rho = 1 in %d steps"
    % (len(rho_exact), all(r <= 1 for r in rho_exact), sum(r == 1 for r in rho_exact)))
log("[EX2] barycentres (exact) and dispersion tr Cov (exact) per phi:")
for g in sorted(set(phi.tolist())):
    rows_g = [tuple(int(v) for v in M[n]) for n in range(N) if phi[n] == g]
    bc = [Fr(sum(r[k] for r in rows_g), len(rows_g)) for k in range(8)]
    disp = Fr(sum(sum((r[k] - bc[k]) ** 2 for k in range(8)) for r in rows_g), len(rows_g))
    log("     phi=%d n=%4d  barycentre = (%s)  tr Cov = %s = %.4f" % (g, len(rows_g), ", ".join("%.3f" % float(x) for x in bc), disp, float(disp)))
import shutil, subprocess, tempfile, os, re
exe = shutil.which("normaliz")
log("[EX6] conv(E_phi) per phi (exact, Normaliz; coordinates m0..m6): " + ("" if exe else "SKIPPED normaliz not installed"))
if exe:
    for g in sorted(set(phi.tolist())):
        pts = sorted({tuple(int(v) for v in M[n][:7]) for n in range(N) if phi[n] == g})
        if len(pts) < 2: log("     phi=%d: %d point(s), conv is a point" % (g, len(pts))); continue
        with tempfile.TemporaryDirectory() as td:
            f = os.path.join(td, "e.in")
            open(f, "w").write("amb_space 7\nvertices %d\n%s\nVolume\nSupportHyperplanes\n" % (len(pts), "\n".join(" ".join(map(str, p)) + " 1" for p in pts)))
            try:
                subprocess.run([exe, "-x=4", f], capture_output=True, text=True, timeout=300)
                o = open(os.path.join(td, "e.out")).read()
            except subprocess.TimeoutExpired:
                log("     phi=%d n=%4d: NOT COMPUTED (Normaliz exceeded the 300 s limit for this hull)" % (g, len(pts))); continue
        nv = re.search(r"(\d+) vertices of polyhedron", o); dimm = re.search(r"embedding dimension = (\d+)", o); rk = re.search(r"affine dimension of the polyhedron = (\d+)", o)
        vol = re.search(r"volume \(lattice normalized\) = (\d+)", o); nf = re.search(r"(\d+) support hyperplanes", o)
        d_aff = int(rk.group(1)) if rk else None
        log("     phi=%d n=%4d: affine dimension %s ; vertices %s ; facets %s ; normalized volume %s%s" % (
            g, len(pts), d_aff, nv.group(1) if nv else "?", nf.group(1) if nf else "?", vol.group(1) if vol else "?",
            (" = %.4f of conv(S)" % (int(vol.group(1)) / 33693524850)) if (vol and d_aff == 7) else " (lower-dimensional: volume is relative to its own lattice)"))
L1, L2s, Li = obs["_L"]
log("[EX3] step norms by h (means; h>=7 pooled):")
for g in sorted(set(HG.tolist())):
    s_ = HG == g
    log("     h=%s n=%4d  mean L1 = %.3f  mean L2^2 = %.3f  mean Linf = %.3f" % ("%d" % g if g < 7 else ">=7", s_.sum(), L1[s_].mean(), L2s[s_].mean(), Li[s_].mean()))
log("[EX4] j transition counts (rows j_n, cols j_n+1):")
tc = np.zeros((7, 7), dtype=int)
for a, b in zip(J[:-1], J[1:]): tc[a, b] += 1
for a in range(5): log("     j=%d: %s" % (a, tc[a, :5].tolist()))
sk = obs["_skel"]
log("[EX5] skeleton distance of consecutive states: %s (interior states give 0 by construction: %d of %d states are interior)"
    % (dict(sorted(collections.Counter(sk.tolist()).items())), int((NF == 0).sum()), N))

# ---------- permutation reference Sigma_N ----------
names = [k for k in obs if not k.startswith("_")]
ge = collections.Counter(); facet_ge = np.zeros(len(Hs))
active = INC.sum(0) > 0
log("running %d permutations of the state index (dates fixed) ..." % B)
for b in range(B):
    s = stats(RNG.permutation(N))
    for k in names: ge[k] += s[k] >= obs[k] - 1e-12
    facet_ge += s["_facetMI"] >= obs["_facetMI"] - 1e-12
pv = {k: (1 + ge[k]) / (B + 1) for k in names}
for f in np.nonzero(active)[0]: pv["A1 I(phi; facet %d incidence)" % f] = (1 + facet_ge[f]) / (B + 1)
log("     done (%.0fs)" % (time.time() - T0))

# ---------- recurrence quantification (fewer permutations: cost) ----------
Dy = np.abs(Y[:, None, :] - Y[None, :, :]).sum(2)
iu = np.triu_indices(N, 1); eps_list = [int(np.quantile(Dy[iu], q)) for q in (0.01, 0.05)]
log("CHOICE recurrence: distance L1 on y (= 7 x Wasserstein-1 between the merged multisets) ; eps = 1%% and 5%% quantiles of all pairwise distances = %s ; l_min = 2" % eps_list)
def rqa(D, eps):
    R = D <= eps; n = len(D); rec = 0; lines = collections.Counter()
    for d in range(1, n):
        diag = np.diagonal(R, d).astype(np.int8); rec += int(diag.sum())
        if diag.any():
            e = np.diff(np.concatenate([[0], diag, [0]])); st_ = np.nonzero(e == 1)[0]; en = np.nonzero(e == -1)[0]
            for L in (en - st_): lines[int(L)] += 1
    tot = n * (n - 1) / 2; inl = sum(L * c for L, c in lines.items() if L >= 2)
    pl = np.array([c for L, c in lines.items() if L >= 2], dtype=float)
    ent = float(-(pl / pl.sum() * np.log2(pl / pl.sum())).sum()) if pl.size else 0.0
    return rec / tot, (inl / rec if rec else 0.0), ent
for eps in eps_list:
    o = rqa(Dy, eps); g = [0, 0, 0]
    for b in range(B_RQA):
        p = RNG.permutation(N); r = rqa(Dy[np.ix_(p, p)], eps)
        for i in range(3): g[i] += r[i] >= o[i] - 1e-12
    for i, nm in enumerate(("RR", "DET", "ENTR")):
        pv["D1 %s (eps=%d)" % (nm, eps)] = (1 + g[i]) / (B_RQA + 1); obs["D1 %s (eps=%d)" % (nm, eps)] = o[i]
log("     RQA done (%.0fs)" % (time.time() - T0))

# ---------- Benjamini-Hochberg over all tests, and the decision criterion ----------
keys = sorted(pv, key=lambda k: pv[k]); mtests = len(keys); q = {}
prev = 1.0
for r_, k in reversed(list(enumerate(keys, 1))):
    prev = min(prev, pv[k] * mtests / r_); q[k] = prev
log("\n%-62s %12s %10s %10s" % ("statistic (one-sided: observed >= permutations)", "observed", "p_perm", "q_BH"))
for k in sorted(pv):
    o = obs.get(k, None)
    log("%-62s %12s %10.4f %10.4f%s" % (k[:62], ("%.5g" % o) if o is not None else "-", pv[k], q[k], "  <-- q < 0.05" if q[k] < 0.05 else ""))
sig = [k for k in pv if q[k] < 0.05]
log("\ntests: %d ; permutations: %d (RQA: %d) ; seed 20261121 ; deviations at FDR 0.05: %d" % (mtests, B, B_RQA, len(sig)))
log("DECISION (criterion 3 of the specification): %s" % (
    "no statistic deviates from Sigma_N at FDR 0.05 -> case A (time index decoupled from the geometry, within the resolution of these tests)"
    if not sig else "statistics deviating from Sigma_N: " + "; ".join(sorted(sig))))
log("total time %.0fs" % (time.time() - T0))
