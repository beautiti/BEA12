"""sprt_U_vs_M/build_M.py - builds the mechanism M (the FINAL list of v6 [4.9]/[4.11]) from a given prefix of the S11 records.

The rule is the one rebuilt and verified in kim3_verified/time_layer_check.py (FIN1: = theta_final_v6.txt, 223 items, item by item):
  separations (exact integer hyperplanes, cddlib-GMP LP, verified in integers) over the time-induced partitions,
  step cones per class (cddlib-GMP V -> H), exclusions of 9 kinds ; per-side threshold min(nA, nB) >= 9, cones n >= 8
  (config ab04b649).  Common faces, hull containments and exclusive occupation are not derived (they give no item on S11).
The function build() receives ONLY the records it is allowed to see (the training prefix); it never reads the file itself.
kim3_verified/ is imported read-only; nothing there is modified.
"""
import collections
import itertools
import math
import os
import sys
from fractions import Fraction as Fq

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KV = os.path.join(os.path.dirname(HERE), "kim3_verified")
sys.path.insert(0, KV)
from common import dot, phi_m, N_A, WD  # noqa: E402

tn = lambda c: "%s->%s,w=%d" % (WD[c[0]], WD[c[1]], c[2])
pn = lambda g: "phi=%d(%s)" % (g, WD[g])


def fibre_size(m):
    y = [1 + sum(m[:k]) for k in range(1, 8)]; out = 0
    for c in range(1, 8):
        if c in y:
            r = list(y); r.remove(c)
            if all(a < b for a, b in zip(r, r[1:])) and r[0] >= 1 and r[-1] <= N_A: out += 1
    return out


def separate(A_, B_):
    """integer (a, b) with a.p < b < a.q for all p in A_, q in B_, or None (exact LP, cddlib-GMP; verified in integers)."""
    import cdd, cdd.gmp
    rows = [[-1] + [-int(x) for x in p] + [1] for p in A_] + [[-1] + [int(x) for x in q] + [-1] for q in B_]
    lp = cdd.gmp.linprog_from_array(rows + [[0] * (len(A_[0]) + 2)], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    if lp.status != cdd.LPStatusType.OPTIMAL: return None
    sol = [Fq(v) for v in lp.primal_solution]; L = math.lcm(*[s.denominator for s in sol]); ints = [int(s * L) for s in sol]
    g_ = math.gcd(*ints) or 1; ints = [x // g_ for x in ints]; a, b = ints[:-1], ints[-1]
    if not (all(dot(a, p) < b for p in A_) and all(dot(a, q) > b for q in B_)):
        raise RuntimeError("integer separating hyperplane failed exact verification")
    return a, b


def cone_of(G):
    import cdd, cdd.gmp
    mat = cdd.gmp.matrix_from_array([[0] + [int(x) for x in v] for v in G], rep_type=cdd.RepType.GENERATOR)
    P_ = cdd.gmp.polyhedron_from_matrix(mat); Hc = cdd.gmp.copy_inequalities(P_)
    rows_ = [[Fq(x) for x in r_] for r_ in Hc.array]; lin = set(Hc.lin_set)
    toint = lambda r_: (lambda L: [int(x * L) for x in r_])(math.lcm(*[x.denominator for x in r_]))
    ineq = [toint(r_)[1:] for i, r_ in enumerate(rows_) if i not in lin]; eqs = [toint(r_)[1:] for i, r_ in enumerate(rows_) if i in lin]
    if not (all(dot(r, v) >= 0 for r in ineq for v in G) and all(dot(e, v) == 0 for e in eqs for v in G)):
        raise RuntimeError("cone H-rep does not contain its generators")
    return ineq, eqs


def build(t, X, C, A, bv, NS, NT):
    """t (ordinals), X (n x 6), C (n): the records the builder may see. Returns the FINAL list and its structured form."""
    N = len(t)
    h = np.diff(t); phi = t % 7; w = h // 7
    TC = [(int(phi[i]), int(phi[i + 1]), int(w[i])) for i in range(N - 1)]
    M = phi_m(X, C); J = (X < C[:, None]).sum(1)
    F = np.array([fibre_size(list(map(int, M[n]))) for n in range(N)])
    Vv = np.diff(M, axis=0)
    idx = collections.defaultdict(list)
    for i in range(N - 1): idx[TC[i]].append(i)
    classes = sorted(idx)
    # ---- cones
    V7all = Vv[:, :7].tolist(); CONE = {}
    for c in classes:
        G = [list(map(int, Vv[i][:7])) for i in idx[c]]
        ineq, eqs = cone_of(G); proper = bool(ineq) or bool(eqs)
        inside = lambda v: all(dot(r, v) >= 0 for r in ineq) and all(dot(e, v) == 0 for e in eqs)
        CONE[c] = dict(n=len(G), proper=proper, ineq=ineq, eqs=eqs, outside=sum(1 for v in V7all if not inside(v)) if proper else 0)
    # ---- separations (families and order exactly as time_layer_check sep_families)
    SC = {g: M[phi == g][:, :7].tolist() for g in sorted(set(phi.tolist()))}
    VC = {c: [list(map(int, Vv[i][:7])) for i in idx[c]] for c in classes}
    present = sorted(g for g in range(7) if len(SC.get(g, [])))
    fams = [("states: pairs of E_phi", [("%s | %s" % (pn(a), pn(b)), SC[a], SC[b], ("day", {a}, {b})) for a, b in itertools.combinations(sorted(SC), 2)])]
    seen = {}; bip = []
    for mask in range(1, 2 ** 7 - 1):
        Aset = [g for g in range(7) if mask >> g & 1 and g in present]
        if not Aset or present[0] in Aset or len(Aset) == len(present): continue
        key = frozenset([frozenset(Aset), frozenset(set(present) - set(Aset))])
        if key in seen: continue
        seen[key] = True
        a_ = np.isin(phi, Aset)
        bip.append(("{%s} | rest" % ",".join(WD[g] for g in Aset), M[a_][:, :7].tolist(), M[~a_][:, :7].tolist(), ("day", set(Aset), set(present) - set(Aset))))
    fams.append(("states: bipartitions", bip))
    fams.append(("steps: pairs of classes", [("%s | %s" % (tn(a), tn(b)), VC[a], VC[b], ("class", {a}, {b})) for a, b in itertools.combinations(classes, 2)]))
    rest = lambda c: [list(map(int, Vv[i][:7])) for i in sorted(sum((idx[d] for d in idx if d != c), []))]
    fams.append(("steps: class vs rest", [("%s | rest" % tn(c), VC[c], rest(c), ("class", {c}, set(classes) - {c})) for c in classes]))
    ww = [i for c in idx for i in idx[c] if w[i] >= 1]; w0 = [i for c in idx for i in idx[c] if w[i] == 0]
    fams.append(("steps: w>=1 vs w=0", [("w>=1 | w=0", [list(map(int, Vv[i][:7])) for i in sorted(ww)], [list(map(int, Vv[i][:7])) for i in sorted(w0)], ("w", None, None))]))
    fams = [(f, [it for it in items if len(it[1]) and len(it[2])]) for f, items in fams]
    SEP = [(fam, lab, len(A_), len(B_), separate(A_, B_), sides) for fam, items in fams for lab, A_, B_, sides in items]
    # ---- exclusions (as time_layer_check exclusions/build_final)
    CAR = [tuple(int(f) for f in np.nonzero(((M[n].astype(np.int64) @ A.T) == bv))[0]) for n in range(N)]

    def exclusions(label, items, cls, names, kind):
        occ = collections.defaultdict(collections.Counter); size = collections.Counter(cls); out = []
        for it, cl in zip(items, cls): occ[it][cl] += 1
        for it, cnt in occ.items():
            for cl in size:
                if cnt.get(cl, 0) == 0 and size[cl] >= NS and sum(cnt.values()) >= NS:
                    out.append((label, it, cl, size[cl], sum(cnt.values()), kind, names))
        return out
    FIN = []; STRUCT = dict(step_seps=[], day_seps=[], w_seps=[], cones={}, excl=[])
    for fam, lab, nA, nB, r, sides in SEP:
        if r and min(nA, nB) >= NS:
            FIN.append(("separation", fam, lab, nA + nB, "a = %s, b = %d" % (r[0], r[1]), "lattice (m / v, integer hyperplane)"))
            kind, sA, sB = sides
            if kind == "day": STRUCT["day_seps"].append((r[0], r[1], sA, sB, lab))
            elif kind == "class": STRUCT["step_seps"].append((r[0], r[1], sA, sB, lab))
            else: STRUCT["w_seps"].append((r[0], r[1], lab))
    for c in classes:
        k = CONE[c]
        if k["proper"] and k["outside"] > 0 and k["n"] >= NT:
            FIN.append(("cone", "steps", tn(c), k["n"], "%d inequalities, %d equations ; violated by %d other steps" % (len(k["ineq"]), len(k["eqs"]), k["outside"]), "lattice (v in V_0)"))
            STRUCT["cones"][c] = (k["ineq"], k["eqs"])
    src = list(range(N - 1)); TCs = TC; ph = phi.tolist()
    EX = []
    EX += exclusions("carrier face", CAR, ph, pn, "lattice (P_128 face)")
    EX += exclusions("cell j", J.tolist(), ph, pn, "order (j)")
    EX += exclusions("fibre size f", F.tolist(), ph, pn, "order (f)")
    EX += exclusions("source face m_n", [CAR[i] for i in src], TCs, tn, "lattice (P_128 face)")
    EX += exclusions("target face m_n+1", [CAR[i + 1] for i in src], TCs, tn, "lattice (P_128 face)")
    EX += exclusions("source cell j_n", [int(J[i]) for i in src], TCs, tn, "order (j)")
    EX += exclusions("target cell j_n+1", [int(J[i + 1]) for i in src], TCs, tn, "order (j)")
    EX += exclusions("source fibre f_n", [int(F[i]) for i in src], TCs, tn, "order (f)")
    EX += exclusions("target fibre f_n+1", [int(F[i + 1]) for i in src], TCs, tn, "order (f)")
    for label, it, ecl, nc, others, kind, names in EX:
        FIN.append(("exclusion", label, "%s never on %s" % (names(ecl), str(it)), nc, "other classes on the item: %d" % others, kind))
        STRUCT["excl"].append((label, it, ecl))
    return dict(FINAL=FIN, STRUCT=STRUCT, classes=classes, present_days=present, TC=TC, n_records=N)
