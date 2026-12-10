# 6_layer_checks.py - exact checks for layers I-III of the Master Synthesis Document (population S11, N = 1,749) and the
# closure ledger. Every number is computed here, exactly (Python int / Fraction, integer numpy). Definitions that are not
# from the owner's text are marked "DEFINITION (mine)". REPORT.pdf was not received; nothing here is taken from it.
# Input: R1/data/jspreadsheet.xlsx, geometric_study/1_hull_certificate.json
# Single output: geometric_study/6_layer_checks.txt
# Run from the repository root:  python3 -I geometric_study/6_layer_checks.py
import json, hashlib, itertools, math, collections, datetime, time
from fractions import Fraction as Fr
import numpy as np, openpyxl
T0 = time.time()
OUT = open("geometric_study/6_layer_checks.txt", "w")
def log(*a): print(*a, file=OUT); OUT.flush()
def require(c, msg):
    if not c: raise SystemExit("CHECK FAILED: " + msg)
DATA, CERT = "R1/data/jspreadsheet.xlsx", "geometric_study/1_hull_certificate.json"
blob = open(CERT, "rb").read(); cert = json.loads(blob)
log("inputs: %s sha256 %s ; %s sha256 %s" % (DATA, hashlib.sha256(open(DATA, "rb").read()).hexdigest(), CERT, hashlib.sha256(blob).hexdigest()))
V = np.array(cert["vertices"], dtype=np.int64); A = np.array([h["a"] for h in cert["inequalities_a_dot_m_le_b"]], dtype=np.int64); b = np.array([h["b"] for h in cert["inequalities_a_dot_m_le_b"]], dtype=np.int64)
require(V.shape == (79, 8) and A.shape == (128, 8), "certificate shape")
def irank(R):
    R = [list(map(int, r)) for r in R]
    if not R: return 0
    rk, pv, nc = 0, 1, len(R[0])
    for c in range(nc):
        p = next((i for i in range(rk, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(rk + 1, len(R)): R[i] = [(R[rk][c] * R[i][j] - R[i][c] * R[rk][j]) // pv for j in range(nc)]
        pv = R[rk][c]; rk += 1
    return rk
A7 = [[int(a[k] - a[7]) for k in range(7)] for a in A]       # facet normals in coordinates m0..m6 (m7 = 36 - sum)

# ================= the space D, S =================
N_, K_ = 37, 7
xs = np.array(list(itertools.combinations(range(1, N_ + 1), 6)), dtype=np.int16)
BASE = N_ + 1; Wt = np.array([BASE ** i for i in range(7)], dtype=np.int64)
keys, js, dups, Cs = [], [], [], []
for c in range(1, K_ + 1):
    Y = np.sort(np.hstack([xs, np.full((len(xs), 1), c, dtype=np.int16)]), axis=1)
    keys.append(Y.astype(np.int64) @ Wt); js.append((xs < c).sum(1)); dups.append((xs == c).any(1)); Cs.append(np.full(len(xs), c))
keys = np.concatenate(keys); js = np.concatenate(js); dups = np.concatenate(dups)
uk, inv, f_of = np.unique(keys, return_inverse=True, return_counts=True)
US = np.stack([(uk // BASE ** i) % BASE for i in range(7)], axis=1)
SM = np.hstack([US[:, :1] - 1, np.diff(US, axis=1), N_ - US[:, 6:7]]).astype(np.int64)     # all points m of S (8 coordinates)
nD, nS = len(keys), len(uk)
require(nD == 7 * math.comb(37, 6) and nS == math.comb(37, 7) - math.comb(30, 7) + 7 * math.comb(36, 5), "|D| or |S|")
log("\n================ LAYER I - the space (independent of S11) ================")
# I1 carrier faces of all points of S (set of tight facets T(m); DEFINITION (mine): T(m) := set of facet inequalities tight at m)
TIGHT = np.empty((nS, 16), dtype=np.uint8); NT = np.empty(nS, dtype=np.int16)
for s0 in range(0, nS, 250000):
    Pv = SM[s0:s0 + 250000] @ A.T; require(bool((Pv <= b).all()), "a point of S violates a facet inequality")
    Tb = Pv == b; TIGHT[s0:s0 + 250000] = np.packbits(Tb, axis=1); NT[s0:s0 + 250000] = Tb.sum(1)
del Pv, Tb
tv = TIGHT.view(np.dtype((np.void, 16))).ravel(); ufaces, finv, fcnt = np.unique(tv, return_inverse=True, return_counts=True)
fdim = []
for u in ufaces:
    T_ = np.nonzero(np.unpackbits(np.frombuffer(u.tobytes(), dtype=np.uint8))[:128])[0]
    fdim.append(7 - irank([A7[i] for i in T_]))
fdim = np.array(fdim)
log("[I1] faces of P_128 that carry points of S (distinct tight-facet sets T(m) over all %d points): %d ; the interior (T empty) is one of them" % (nS, len(ufaces)))
log("[I1] points of S by dimension of the carrier face dim F(m): %s ; sum = %d" % ({int(d): int(fcnt[fdim == d].sum()) for d in sorted(set(fdim.tolist()))}, int(fcnt.sum())))
log("[I1] carrier faces by dimension: %s" % dict(sorted(collections.Counter(fdim.tolist()).items())))
log("[I1] points of S by |T(m)| (number of tight facets): %s" % dict(sorted(collections.Counter(NT.tolist()).items())))
log("[I1] the f-vector of P_128 is %s (all faces) ; faces carrying lattice points of S: %d of %d proper faces + interior" % (cert["claimed"]["f_vector"], len(ufaces), sum(cert["claimed"]["f_vector"])))
# I2 automorphisms: colour refinement on the vertex-facet incidence graph (an affine lattice automorphism of P_128 induces a combinatorial one)
INC = (V @ A.T) == b
col = {("v", i): 0 for i in range(79)}; col.update({("f", j): 1 for j in range(128)})
for _ in range(400):
    sig = {}
    for i in range(79): sig[("v", i)] = (col[("v", i)], tuple(sorted(col[("f", j)] for j in np.nonzero(INC[i])[0])))
    for j in range(128): sig[("f", j)] = (col[("f", j)], tuple(sorted(col[("v", i)] for i in np.nonzero(INC[:, j])[0])))
    ids = {s: k for k, s in enumerate(sorted(set(sig.values())))}; new = {x: ids[sig[x]] for x in sig}
    if len(set(new.values())) == len(set(col.values())): col = new; break
    col = new
discrete = len(set(col.values())) == 79 + 128
log("[I2] colour refinement on the vertex-facet incidence of P_128: %d colour classes for 207 elements ; discrete: %s -> the combinatorial automorphism group is %s, hence Aut(P_128) (affine lattice automorphisms) = {id}%s"
    % (len(set(col.values())), discrete, "trivial" if discrete else "not decided by refinement", "" if discrete else " NOT established"))
# I3 diameter of S in the lattice move metric d(m, m') = (1/2)||m - m'||_1 (convex, so the maximum over S is attained at two vertices)
DV = np.abs(V[:, None, :] - V[None, :, :]).sum(2) // 2
i_, j_ = np.unravel_index(int(DV.argmax()), DV.shape)
log("[I3] diameter of S in d(m, m') = (1/2)||m - m'||_1: %d (attained at vertices %s and %s)" % (int(DV.max()), V[i_].tolist(), V[j_].tolist()))
# I4 S_dup = Phi({C in x}) lies on the boundary
dupS = np.zeros(nS, dtype=bool); dupS[inv[dups]] = True
require(bool((f_of[dupS] == 1).all()), "f != 1 on S_dup")
log("[I4] |S_dup| = %d = 7*C(36,5) = %d ; every m in S_dup has f = 1 and lies on the boundary of P_128 (|T(m)| >= 1): %s ; S_dup points with a zero coordinate m_k (1<=k<=6): %d"
    % (int(dupS.sum()), 7 * math.comb(36, 5), bool((NT[dupS] >= 1).all()), int((SM[dupS][:, 1:7] == 0).any(1).sum())))
# I5 local affinity in each cell D_j: u = (x_1..x_6, C) ; y = P_j u ; m = Dif y + e  ->  A_j = Dif P_j ; singular values from A_j^T A_j
Dif = np.zeros((8, 7), dtype=np.int64)
for r in range(8):
    if r < 7: Dif[r, r] += 1
    if r > 0: Dif[r, r - 1] -= 1
def charpoly(Mx):                                          # Faddeev-LeVerrier, exact
    n = len(Mx); Mx = [[Fr(int(v)) for v in r] for r in Mx]; c = [Fr(1)]; Mk = [[Fr(0)] * n for _ in range(n)]
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        Mk = [[sum(Mx[i][t] * Mk[t][j] for t in range(n)) + (c[-1] * I[i][j]) for j in range(n)] for i in range(n)]
        AM = [[sum(Mx[i][t] * Mk[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        c.append(-sum(AM[i][i] for i in range(n)) / k)
    return tuple(c)
polys = []
for j in range(7):
    P = np.zeros((7, 7), dtype=np.int64)                  # y_k = u_k for k < j ; y_j = C = u_6 ; y_k = u_{k-1} for k > j
    for k in range(7): P[k, k if k < j else (6 if k == j else k - 1)] = 1
    Aj = Dif @ P; polys.append(charpoly((Aj.T @ Aj).tolist()))
log("[I5] in each cell D_j the map u = (x, C) -> m is affine, m = A_j u + e_j with A_j = Dif * P_j (P_j a permutation) ; characteristic polynomials of A_j^T A_j equal for all 7 cells: %s -> identical singular values (exact)" % (len(set(polys)) == 1))
log("[I5] characteristic polynomial coefficients of A_j^T A_j: %s" % [str(x) for x in polys[0]])

# ================= S11 =================
log("\n================ LAYER II / III - the series S11 ================")
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = [r for r in list(openpyxl.load_workbook(DATA, read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5)); O = recs[i0:]; N = len(O)
PRE = [r for r in recs[:i0] if max(r[1]) <= N_ and r[2] <= K_]
X = np.array([x for _, x, _ in O], dtype=np.int64); C = np.array([c for _, _, c in O], dtype=np.int64)
Yn = np.sort(np.hstack([X, C[:, None]]), axis=1); M = np.hstack([Yn[:, :1] - 1, np.diff(Yn, axis=1), N_ - Yn[:, 6:7]])
J = (X < C[:, None]).sum(1); INX = (X == C[:, None]).any(1)
kidx = np.searchsorted(uk, Yn @ Wt); require(bool((uk[kidx] == Yn @ Wt).all()), "an observation is not in S")
F = f_of[kidx]; TS = (M @ A.T) == b
log("[III1] N = %d states, all distinct: %s ; 1,748 steps" % (N, len(set(map(tuple, M.tolist()))) == N))
hit = TS.any(0)
log("[III2] facets of P_128 tight at >= 1 state of S11: %d of 128 ; facets never hit: %d" % (int(hit.sum()), int((~hit).sum())))
car = [tuple(np.nonzero(TS[n])[0].tolist()) for n in range(N)]
log("[III3] distinct carrier faces among the 1,749 states: %d ; distinct carrier faces among sources and targets of the 1,748 steps: %d ; distinct face-transition pairs: %d"
    % (len(set(car)), len(set(car[:-1]) | set(car[1:])), len(set(zip(car[:-1], car[1:])))))
log("[III3] distinct (face, j, f) triples: %d ; distinct (j, f): %d ; distinct (face, f): %d" % (len(set(zip(car, J.tolist(), F.tolist()))), len(set(zip(J.tolist(), F.tolist()))), len(set(zip(car, F.tolist())))))
vset = {tuple(v) for v in V.tolist()}
log("[III4] states that are vertices of P_128: %d ; per phi class: %s" % (sum(tuple(m) in vset for m in M.tolist()), "see code 4" if True else ""))
# II: L1-norm non-expansion and isometry on all pairs of S11 ; L2 ratio in m coordinates
din = np.abs(X[:, None, :] - X[None, :, :]).sum(2) + np.abs(C[:, None] - C[None, :])
dy = np.abs(Yn[:, None, :] - Yn[None, :, :]).sum(2)
iu = np.triu_indices(N, 1); din_u, dy_u = din[iu], dy[iu]; samej = (J[:, None] == J[None, :])[iu]
log("[II1] L2 lemma on all %d = C(1749,2) pairs of S11: violations ||dy||_1 > ||dx||_1 + |dC|: %d ; pairs in the same cell j: %d, of them with equality: %d"
    % (len(din_u), int((dy_u > din_u).sum()), int(samej.sum()), int((dy_u[samej] == din_u[samej]).sum())))
st = J[:-1] == J[1:]; dyc = np.abs(np.diff(Yn, axis=0)).sum(1); dic = np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(C))
log("[II2] consecutive steps with j_n = j_n+1: %d of %d ; of them with equality (L3): %d" % (int(st.sum()), N - 1, int((dyc[st] == dic[st]).sum())))
dm2 = ((M[:, None, :] - M[None, :, :]) ** 2).sum(2)[iu]; du2 = (((X[:, None, :] - X[None, :, :]) ** 2).sum(2) + (C[:, None] - C[None, :]) ** 2)[iu]
k_ = int(np.argmax(dm2 / du2)); rmax = Fr(int(dm2[k_]), int(du2[k_]))
log("[II3] ratio ||dm||_2^2 / ||(dx, dC)||_2^2 over all pairs of S11: maximum %s (ratio of norms = sqrt = %.4f) ; pairs with ratio of norms > 1: %d" % (rmax, math.sqrt(rmax), int((dm2 > du2).sum())))
dyy2 = ((Yn[:, None, :] - Yn[None, :, :]) ** 2).sum(2)[iu]
log("[II3] in y coordinates (sorted values): pairs with ||dy||_2 > ||(dx, dC)||_2: %d (sorting is non-expansive)" % int((dyy2 > du2).sum()))
# III5 alternative fibre members of one record equal to the (x, C) or the x of another record
xsets = {tuple(x): n for n, x in enumerate(X.tolist())}; hits = []
for n in range(N):
    yy = Yn[n].tolist()
    for c in range(1, K_ + 1):
        if c in yy:
            r = list(yy); r.remove(c)
            if all(a < b_ for a, b_ in zip(r, r[1:])) and (tuple(r), c) != (tuple(X[n]), int(C[n])) and tuple(r) in xsets and xsets[tuple(r)] != n:
                hits.append((n, xsets[tuple(r)], c))
log("[III5] alternative fibre members (x', C') of a state whose x' equals the x of another record: %d ; list (n, other record, C'): %s" % (len(hits), hits))
# B: DEFINITION (mine) - incidence matrix B (states x facets), B[n, i] = 1 iff facet i is tight at m_n ; G = B^T B (facet co-occurrence)
B = TS.astype(np.int64); G = B.T @ B
log("[III6] DEFINITION (mine): B = state x facet incidence (1749 x 128), G = B^T B. Row sums sum = %d ; column sums sum = %d ; trace(G) = %d ; sum of all entries of G = %d = sum_n |T(m_n)|^2 = %d"
    % (int(B.sum(1).sum()), int(B.sum(0).sum()), int(np.trace(G)), int(G.sum()), int((B.sum(1) ** 2).sum())))

# ================= closure ledger (my list; REPORT.pdf's 34 identities were not received) =================
log("\n================ CLOSURE LEDGER (each identity computed on both sides here) ================")
L = []
def ident(name, lhs, rhs): L.append((name, lhs, rhs)); log("[Z%02d] %-74s %s = %s : %s" % (len(L), name, lhs, rhs, "HOLDS" if lhs == rhs else "FAILS"))
Dj = collections.Counter(js.tolist())
ident("|D| = 7 C(37,6) = sum_{m in S} f(m)", nD, int(f_of.sum()))
ident("|D| = sum_j |D_j|", nD, sum(Dj.values()))
ident("|S| = C(37,7) - C(30,7) + 7 C(36,5) = number of distinct m", math.comb(37, 7) - math.comb(30, 7) + 7 * math.comb(36, 5), nS)
ident("|S| = sum over carrier faces of the points on them", nS, int(fcnt.sum()))
ident("|S| = sum over fibre sizes r of |S_r|", nS, sum(collections.Counter(f_of.tolist()).values()))
ident("|S_dup| = 7 C(36,5) = number of pairs with C in x", int(dupS.sum()), int(dups.sum()))
ident("|D| - |S_dup| = sum of f over S_dist", nD - int(dupS.sum()), int(f_of[~dupS].sum()))
fv = cert["claimed"]["f_vector"]
ident("Euler-Poincare: f0 - f1 + f2 - ... + f6 = 2", sum((-1) ** k * x for k, x in enumerate(fv)), 2)
ident("|S11| = 1749 = sum over phi classes", N, sum(collections.Counter((np.array([d.toordinal() for d, _, _ in O]) % 7).tolist()).values()))
tt = np.array([d.toordinal() for d, _, _ in O]); hh = np.diff(tt)
ident("N - 1 = 1748 = sum over transition classes (phi_n, phi_n+1, floor(h/7))", N - 1, sum(collections.Counter(zip((tt % 7)[:-1].tolist(), (tt % 7)[1:].tolist(), (hh // 7).tolist())).values()))
ident("sum_n v_n = m_1748 - m_0 (telescoping)", tuple(np.diff(M, axis=0).sum(0).tolist()), tuple((M[-1] - M[0]).tolist()))
ident("coordinate sum of every v_n = 0 (v_n in A_7): number of steps", int((np.diff(M, axis=0).sum(1) == 0).sum()), N - 1)
ident("number of pairs of S11 = C(1749, 2)", len(din_u), math.comb(N, 2))
ident("sum_n |T(m_n)| = sum of column sums of B = trace(G)", int(B.sum()), int(np.trace(G)))
ident("sum_n |T(m_n)|^2 = sum of all entries of G", int((B.sum(1) ** 2).sum()), int(G.sum()))
ident("|S11| + |pre| = 1749 + 756 = 2505 (records with max(x) <= 37, C <= 7)", N + len(PRE), 2505)
ident("sum_j #{n : j_n = j} = 1749", sum(collections.Counter(J.tolist()).values()), N)
ident("sum_f #{n : f_n = f} = 1749", sum(collections.Counter(F.tolist()).values()), N)
ident("|S11 cap S_dup| = #{n : C_n in x_n}", int(dupS[kidx].sum()), int(INX.sum()))
log("[Z] identities: %d ; holding: %d ; failing: %d" % (len(L), sum(l == r for _, l, r in L), sum(l != r for _, l, r in L)))
log("total time %.0fs" % (time.time() - T0))
OUT.close()
