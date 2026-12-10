# 7_policy_checks.py - exact checks behind the three methodological decisions (resolution of the classes, threshold per side,
# sufficiency of M = 9 for a cone in dimension 7). Exact integer / rational arithmetic only (cddlib GMP LPs, integer ranks).
# Input: the transitions table written by geometric_study/4_time_layer_v6.py into geometric_study/4_time_layer_v6.txt.
# Single output: geometric_study/7_policy_checks.txt
# Run from the repository root:  python3 -I geometric_study/7_policy_checks.py
import csv, io, collections, hashlib, itertools, math
from fractions import Fraction as Fq
import cdd, cdd.gmp
SRC = "geometric_study/4_time_layer_v6.txt"
OUT = open("geometric_study/7_policy_checks.txt", "w")
def log(*a): print(*a, file=OUT); OUT.flush()
raw = open(SRC, "rb").read(); t = raw.decode()
log("input %s sha256 %s" % (SRC, hashlib.sha256(raw).hexdigest()))
h = "===== TABLE transitions (CSV) =====\n"; a = t.index(h) + len(h); b = t.index("\n===== TABLE face_transitions")
R = list(csv.DictReader(io.StringIO(t[a:b], newline="")))
import ast
WD = ast.literal_eval(next(l for l in t.split("\n") if l.startswith("[1] phi_n -> weekday:")).split(":", 1)[1].strip())   # mapping written by code 4 from the dates
log("phi -> weekday (read from code 4, line '[1] phi_n -> weekday'): %s" % WD)
V7 = [tuple(int(x) for x in r["v_n"].split())[:7] for r in R]
TC = [(int(r["phi_n"]), int(r["phi_n+1"]), int(r["h_n+1"]) // 7) for r in R]
def name(c): return "%s->%s" % (WD[c[0]], WD[c[1]]) + (",w=%d" % c[2] if len(c) == 3 else "")
def irank(Rw):
    Rw = [list(r) for r in Rw]
    if not Rw: return 0
    rk, pv, nc = 0, 1, len(Rw[0])
    for c in range(nc):
        p = next((i for i in range(rk, len(Rw)) if Rw[i][c] != 0), None)
        if p is None: continue
        Rw[rk], Rw[p] = Rw[p], Rw[rk]
        for i in range(rk + 1, len(Rw)): Rw[i] = [(Rw[rk][c] * Rw[i][j] - Rw[i][c] * Rw[rk][j]) // pv for j in range(nc)]
        pv = Rw[rk][c]; rk += 1
    return rk
def open_halfspace(vs):                                  # exact: exists a with a.v >= 1 for all v (<=> all v in an open half-space through 0)
    rows = [[-1] + list(v) for v in vs]
    lp = cdd.gmp.linprog_from_array(rows + [[0] * (len(vs[0]) + 1)], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    return lp.status == cdd.LPStatusType.OPTIMAL
def separate(A_, B_):
    rows = [[-1] + [-x for x in p] + [1] for p in A_] + [[-1] + list(q) + [-1] for q in B_]
    lp = cdd.gmp.linprog_from_array(rows + [[0] * (len(A_[0]) + 2)], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    return lp.status == cdd.LPStatusType.OPTIMAL
def proper_cone(vs):
    G = cdd.gmp.matrix_from_array([[0] + list(v) for v in vs], rep_type=cdd.RepType.GENERATOR)
    Hc = cdd.gmp.copy_inequalities(cdd.gmp.polyhedron_from_matrix(G)); return len(Hc.array) > 0
def wendel(M_, d_=7): return 2 * sum(math.comb(M_ - 1, k) for k in range(d_))
# ---------- P1: sufficiency of M = 9 (and 12) for a cone: exact sign-pattern count on the actual vectors versus Wendel ----------
log("\n================ P1 - cone threshold: exact count over all sign patterns of the actual step vectors ================")
CL = collections.defaultdict(list)
for v, c in zip(V7, TC): CL[c].append(v)
for c in sorted(CL, key=lambda c: (len(CL[c]), c)):
    vs = CL[c]
    if not (8 <= len(vs) <= 14) or not proper_cone(vs): continue
    M_ = len(vs); gp = all(irank([vs[i] for i in s]) == 7 for s in itertools.combinations(range(M_), 7))
    k = sum(open_halfspace([tuple(e * x for x in v) for e, v in zip(eps, vs)]) for eps in itertools.product((1, -1), repeat=M_))
    log("[P1] %-14s M = %2d : every 7 of the vectors linearly independent (general position): %s ; sign patterns in an open half-space: %d of %d = %s ; Wendel W(%d,7) = %d of %d = %s ; actual pattern (all +) in an open half-space: %s"
        % (name(c), M_, gp, k, 2 ** M_, Fq(k, 2 ** M_), M_, wendel(M_), 2 ** M_, Fq(wendel(M_), 2 ** M_), open_halfspace(vs)))
for M_ in range(8, 21): log("[P1] Wendel W(M,7)/2^M for M = %2d : %s" % (M_, Fq(wendel(M_), 2 ** M_)))
# ---------- P2: resolution - 22 classes (phi_n, phi_n+1, w) versus 18 classes (phi_n, phi_n+1) (w merged) ----------
log("\n================ P2 - resolution of the time classes: 22 (phi_n, phi_n+1, w) versus 18 (phi_n, phi_n+1) ================")
for label, key in (("22 classes (phi_n, phi_n+1, w)", lambda c: c), ("18 classes (phi_n, phi_n+1)", lambda c: c[:2])):
    G = collections.defaultdict(list)
    for v, c in zip(V7, TC): G[key(c)].append(v)
    elig = sorted(c for c in G if len(G[c]) >= 9)
    cones = [c for c in elig if proper_cone(G[c])]
    allv = [v for vs in G.values() for v in vs]
    cones_c = [c for c in cones if not all(v in G[c] for v in allv)]
    seps = [(c1, c2) for c1, c2 in itertools.combinations(elig, 2) if separate(G[c1], G[c2])]
    log("[P2] %-32s classes %2d ; classes with >= 9 steps %2d : %s" % (label, len(G), len(elig), {name(c): len(G[c]) for c in elig}))
    log("[P2] %-32s proper cones (classes with >= 9 steps): %s ; separations with >= 9 steps on each side: %s" % (label, [name(c) for c in cones], ["%s | %s" % (name(x), name(y)) for x, y in seps]))
OUT.close()
