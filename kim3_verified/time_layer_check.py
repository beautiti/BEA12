"""kim3_verified/time_layer_check.py - replaces 4_time_layer_v6 (Mor99 4481d19) as an exact, checked derivation.

What is checked (every item a named check; FAIL stops the run):
  T   : data - xlsx (sha 92ef2eb4, v6 input) = stage2_colex_formal.csv (kim3 input) on S11, record by record ;
        time identity h = (phi_n+1 - phi_n) mod 7 + 7 floor(h/7) ; the 7 transitions with h >= 7 ; the A1a memory blocks ;
        day labelling Sun=0..Sat=6 (v6, theta) and Sun=1..Sat=7 (dazzling-edison CHECKLISTS 0.4): explicit map, same partitions.
  O   : observations - Phi, Psi, fibres, P_128 membership, L1-L4 (L2/L3 on all C(1749,2) pairs).
  LO  : lattice vs order (v6 [4.2b]) under 4 strictly increasing relabellings.
  CL  : the time classes (phi_n, phi_n+1, w) with and without the 7 reset transitions.
  K   : step cones per class from cddlib-GMP: R matrix (H-rep), equations, dimension, pointedness, facet certificates,
        extreme rays back from H (V -> H -> V), every observed step of the class inside, steps of other classes outside.
  SEP : integer separating hyperplanes over all time-induced partitions, written (a, b) and verified exactly ;
        bipartitions only over non-empty phi classes, deduplicated by the actual point sets ;
        threshold reported in BOTH modes: per_side (min(nA, nB) >= 9, config ab04b649) and total (nA + nB >= 9, config c844ff99).
  HUL : conv(E_phi) relations by exact LP: relative interiors, containments with counter-witnesses, full-dimensional
        intersections with a rational relative-interior witness point.
  FIN : the FINAL list of v6 [4.11] (223 items) rebuilt from the data and compared item by item with theta_final_v6.txt ;
        the 117-item list of the comparison run (config c844ff99) rebuilt in threshold mode 'total' without exclusions.
  EXC : every exclusion re-verified on the data (class never on the item, counts) ; no observed transition excluded by any item.
Output: derived_theta.json (classes, cones, separations, exclusions, both reset modes) for theta_verified.py.
"""
import collections
import datetime
import itertools
import json
import math
import os
import re
import time
from fractions import Fraction as Fq

import numpy as np

from common import Report, sha256_file, inp, irank, dot, phi_m, load_cert, h7, load_xlsx_S11, load_csv_S11, N_A, WD, HERE

RESET_N = [1000, 1001, 1049, 1394, 1585, 1586, 1668]          # transitions n -> n+1 with h >= 7 (v6 [4.1])
RX = re.compile(r"^\[4\.11\]\s+(\S+(?: \S+)?)\s{2,}(.+?)\s{2,}(.+?)\s+M=\s*(\d+)\s+\[(.+?)\]\s+(.*)$")


def parse_final(path, skip_header=0):
    rows = []
    for line in open(path).read().splitlines()[skip_header:]:
        if line.startswith("[4.11]   "):
            mt = RX.match(line)
            assert mt, line
            rows.append(tuple(s.strip() for s in mt.groups()))
    return rows


def run(R: Report):
    import cdd, cdd.gmp
    T0 = time.time()
    R.section("time layer (replaces 4_time_layer_v6)")
    cfgA = json.load(open(inp("config_v6_batch9.json"))); cfgB = json.load(open(inp("config_v6_comparison.json")))
    for f in ("config_v6_batch9.json", "config_v6_comparison.json", "theta_final_v6.txt", "ref_4_time_layer_v6.txt",
              "ref_4_time_layer_v6_comparison.txt", "stage2_colex_formal.csv"):
        R.info("IN", "%s sha256 %s" % (f, sha256_file(inp(f))))
    R.ok("T0", sha256_file(inp("config_v6_batch9.json")).startswith("ab04b649") and sha256_file(inp("config_v6_comparison.json")).startswith("c844ff99")
         and sha256_file(inp("ref_4_time_layer_v6.txt")).startswith("a6d17199") and sha256_file(inp("ref_4_time_layer_v6_comparison.txt")).startswith("372bcfd5"),
         "inputs: config ab04b649 (v6 run used by kim3, output a6d17199) and config c844ff99 (comparison run, output 372bcfd5, used by Kim2 §14)")
    S1 = cfgA["section_1"]
    xpath, O = load_xlsx_S11(S1)
    R.info("IN", "%s sha256 %s" % (os.path.relpath(xpath, os.path.dirname(HERE)), sha256_file(xpath)))
    N = len(O)
    R.ok("T1", sha256_file(xpath).startswith("92ef2eb4") and N == S1["observations"]["expected_N"] == 1749 and str(O[0][0]) == "2011-03-05",
         "data: jspreadsheet.xlsx (sha 92ef2eb4), contiguous block from 2011-03-05 to the end of the file: N = %d records" % N)
    csv11 = load_csv_S11()
    R.ok("T2", len(csv11) == N and all(str(O[n][0]) == csv11[n][0] and tuple(O[n][1]) == csv11[n][2] and O[n][2] == csv11[n][3] for n in range(N))
         and all(r[2] == r[4] for r in csv11) and all((r[5], r[6]) == (37, 7) for r in csv11),
         "xlsx (v6 input) = stage2_colex_formal.csv segment S11 (kim3 input): %d records, same (date, x, C) in the same order, 0 differences ; "
         "no S11 row stored unsorted ; (N_A, K) = (37, 7)" % N)
    t = np.array([d.toordinal() for d, _, _ in O], dtype=np.int64); X = np.array([x for _, x, _ in O], dtype=np.int64); C = np.array([c for _, _, c in O], dtype=np.int64)
    R.ok("T3", bool((np.diff(t) > 0).all()) and bool((np.diff(X, axis=1) > 0).all()) and X.min() >= 1 and X.max() <= 37 and C.min() >= 1 and C.max() <= 7,
         "t_n strictly increasing ; every observation (x_n, C_n) lies in D")
    h = np.diff(t); phi = t % 7; w = h // 7; phin, phin1 = phi[:-1], phi[1:]
    R.ok("T4", bool(((phin1 - phin) % 7 + 7 * w == h).all()), "time identity h_n+1 = (phi_n+1 - phi_n) mod 7 + 7 floor(h_n+1 / 7) for all %d transitions" % (N - 1))
    big = [int(i) for i in np.nonzero(h >= 7)[0]]
    R.ok("T5", big == RESET_N, "transitions with h >= 7 (the only ones where h is not a function of (phi_n, phi_n+1)): n = %s, h = %s" % (big, [int(h[i]) for i in big]))
    starts = [0] + [i + 1 for i in big]; blocks = [b - a for a, b in zip(starts, starts[1:] + [N])]
    R.ok("T6", blocks == [1001, 1, 48, 345, 191, 1, 82, 80] and sum(blocks) == N,
         "A1a memory blocks (new block iff h >= 7; kernel_checks R2): sizes %s ; 1741 within-block transitions + 7 reset transitions = 1748" % blocks)
    # ---- day labels ----
    lab0 = phi; lab1 = phi + 1
    iso = np.array([d.isoweekday() % 7 + 1 for d, _, _ in O]); names = [d.strftime("%a") for d, _, _ in O]
    R.ok("T7", bool((lab1 == iso).all()) and all(WD[int(p)] == nm for p, nm in zip(lab0, names)) and bool((lab1 == lab0 + 1).all()),
         "day labels: Sun0 (phi = t mod 7, Sun = 0 .. Sat = 6: v6, theta, robot/06) and Sun1 (Sun = 1 .. Sat = 7: isoweekday %% 7 + 1, CHECKLISTS 0.4) ; "
         "Sun1 = Sun0 + 1 on all %d records ; weekday names agree" % N)
    part0 = sorted(tuple(np.nonzero(lab0 == g)[0]) for g in set(lab0.tolist())); part1 = sorted(tuple(np.nonzero(lab1 == g)[0]) for g in set(lab1.tolist()))
    R.ok("T8", part0 == part1, "the partition of the 1749 states into day classes is identical under both labels (labels only rename classes)")
    R.info("T9", "the label (Sun0 / Sun1) enters no formula in v6 or theta: all objects are keyed by class identity ; "
                 "a formula using the numeric day value (mod 37, C = day) would have to be run under all 7 shifts - none exists in these scripts")
    cnt_phi = {WD[g]: int((phi == g).sum()) for g in range(7)}
    R.ok("T10", cnt_phi == {"Sun": 37, "Mon": 9, "Tue": 760, "Wed": 21, "Thu": 164, "Fri": 1, "Sat": 757},
         "states per day: %s - all 7 days occur on the whole series ; Fri has 1 state" % cnt_phi)

    # ---------- O : observations ----------
    cert, V, H, E, TRI = load_cert()
    A = np.array([a for a, b in H], dtype=np.int64); bv = np.array([b for a, b in H], dtype=np.int64); A7 = [list(a[:7]) for a, b in H]
    M = phi_m(X, C); Y = np.sort(np.hstack([X, C[:, None]]), axis=1)
    J = (X < C[:, None]).sum(1); INX = (X == C[:, None]).any(1)
    def fibre(m):
        y = [1 + sum(m[:k]) for k in range(1, 8)]; out = []
        for c in range(1, 8):
            if c in y:
                r = list(y); r.remove(c)
                if all(a < b for a, b in zip(r, r[1:])) and r[0] >= 1 and r[-1] <= N_A: out.append((tuple(r), c))
        return out
    F = np.array([len(fibre(list(map(int, M[n])))) for n in range(N)])
    R.ok("O1", bool((M.sum(1) == 36).all() and (M >= 0).all()) and bool(((M @ A.T) <= bv).all())
         and all((tuple(X[n]), int(C[n])) in fibre(list(map(int, M[n]))) for n in range(N)) and len({tuple(r) for r in M.tolist()}) == N,
         "every observation: m_n = Phi(x_n, C_n) in P_128 ; (x_n, C_n) in pi^-1(m_n) ; all 1749 m_n distinct")
    R.ok("O2", all(Y[n, J[n]] == C[n] and (J[n] == 0 or Y[n, J[n] - 1] < C[n]) for n in range(N)) and int(F.min()) >= 1 and int(F.max()) <= 5,
         "Psi: j_n = #{x_k < C_n} = first position of C_n in y_n ; observed fibre sizes in %d..%d (config expected_range [1, 5])" % (F.min(), F.max()))
    Vv = np.diff(M, axis=0)
    R.ok("O3", bool((Vv.sum(1) == 0).all()), "L1: every step v_n = m_n+1 - m_n lies in A_7 (sum of coordinates 0), all 1748 steps")
    i_, j_ = np.triu_indices(N, 1)
    dx = np.abs(X[i_] - X[j_]).sum(1) + np.abs(C[i_] - C[j_]); dy = np.abs(Y[i_] - Y[j_]).sum(1)
    same = J[i_] == J[j_]
    R.ok("O4", int((dy > dx).sum()) == 0 and len(i_) == math.comb(N, 2) == 1528626,
         "L2 (non-expansion) on all C(1749, 2) = %d pairs of observations: ||y - y'||_1 <= ||x - x'||_1 + |C - C'| , 0 violations" % len(i_))
    R.ok("O5", int((same & (dy != dx)).sum()) == 0, "L3 on all pairs with j = j': ||y - y'||_1 = ||x - x'||_1 + |C - C'| exactly (%d pairs, 0 violations)" % int(same.sum()))
    cons_same = J[:-1] == J[1:]
    DEN = np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(C)); NUM = np.abs(np.diff(Y, axis=0)).sum(1)
    R.ok("O6", int(cons_same.sum()) == 829 and bool((NUM[cons_same] == DEN[cons_same]).all()) and bool((NUM <= DEN).all()),
         "consecutive steps: L1-isometry at all 829 steps with j_n = j_n+1 (829/829) ; non-expansion at all 1748")
    R.ok("O7", bool(np.where(INX, F == 1, F >= J + 1).all()), "L4 on the observations: f_n = 1 when C_n in x_n, f_n >= j_n + 1 otherwise")
    R.ok("O8", len({tuple(r) for r in X.tolist()}) == N,
         "non-repetition: the 1749 6-sets x_n are pairwise distinct")

    # ---------- LO : lattice vs order (v6 [4.2b]) ----------
    RELAB = (("v^2", lambda v: v * v), ("2^v", lambda v: 2 ** v), ("v+50[v>18]", lambda v: v + 50 * (v > 18)), ("v+100[v>7]", lambda v: v + 100 * (v > 7)))
    exp = {"v^2": (1368, 0), "2^v": (137438953470, 0), "v+50[v>18]": (86, 17), "v+100[v>7]": (136, 0)}
    for gname, g in RELAB:
        inc = all(g(v) < g(v + 1) for v in range(1, 37))
        gX = [[g(int(v)) for v in r] for r in X]; gC = [g(int(c)) for c in C]; CR = [g(c) for c in range(1, 8)]
        gJ = np.array([sum(1 for v in gX[n] if v < gC[n]) for n in range(N)]); gINX = np.array([gC[n] in gX[n] for n in range(N)])
        gY = [sorted(gX[n] + [gC[n]]) for n in range(N)]
        def gfib(yy):
            out = 0
            for c in CR:
                if c in yy:
                    r = list(yy); r.remove(c)
                    if all(a_ < b_ for a_, b_ in zip(r, r[1:])): out += 1
            return out
        gF = np.array([gfib(gY[n]) for n in range(N)])
        gM = [[gY[n][0] - g(1)] + [gY[n][k + 1] - gY[n][k] for k in range(6)] + [g(37) - gY[n][6]] for n in range(N)]
        in128 = sum(1 for n in range(N) if all(sum(int(a_) * int(x) for a_, x in zip(A[i], gM[n])) <= int(bv[i]) for i in range(128)))
        chg = sum(1 for n in range(N) if gM[n] != list(map(int, M[n])))
        R.ok("LO-%s" % gname, inc and bool((gJ == J).all() and (gF == F).all() and (gINX == INX).all()) and (g(37) - g(1), in128) == exp[gname] and chg == N,
             "g(v) = %-11s strictly increasing ; order-only quantities j, f, [C in x] unchanged on all 1749 states ; lattice: sum m = %d (not 36), "
             "m changed at %d/1749, m in P_128 at %d/1749" % (gname, g(37) - g(1), chg, in128))

    # ---------- CL : time classes ----------
    TC = [(int(a), int(b), int(c)) for a, b, c in zip(phin, phin1, w)]
    tn = lambda c: "%s->%s,w=%d" % (WD[c[0]], WD[c[1]], c[2]); pn = lambda g: "phi=%d(%s)" % (g, WD[g])
    TCC = collections.Counter(TC)
    keep = [i for i in range(N - 1) if i not in RESET_N]
    TCC_nr = collections.Counter(TC[i] for i in keep)
    lost = sorted(set(TCC) - set(TCC_nr))
    R.ok("CL1", len(TCC) == 22 and sum(TCC.values()) == 1748, "time classes (phi_n, phi_n+1, w) with all 1748 transitions: %d classes ; counts %s"
         % (len(TCC), {tn(c): k for c, k in sorted(TCC.items())}))
    R.ok("CL2", len(TCC_nr) + len(lost) == 22 and sum(TCC_nr.values()) == 1741,
         "without the 7 reset transitions (A1a, robot/06: to be excluded from H/C/E): %d classes, 1741 transitions ; classes that disappear: %s ; "
         "changed counts: %s" % (len(TCC_nr), [tn(c) for c in lost], {tn(c): (TCC[c], TCC_nr[c]) for c in TCC if TCC[c] != TCC_nr.get(c, 0) and c in TCC_nr}))

    # ---------- exact LP tools (cddlib GMP) ----------
    def separate(A_, B_):
        rows = [[-1] + [-int(x) for x in p] + [1] for p in A_] + [[-1] + [int(x) for x in q] + [-1] for q in B_]
        lp = cdd.gmp.linprog_from_array(rows + [[0] * (len(A_[0]) + 2)], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
        if lp.status != cdd.LPStatusType.OPTIMAL: return None
        sol = [Fq(v) for v in lp.primal_solution]; L = math.lcm(*[s.denominator for s in sol]); ints = [int(s * L) for s in sol]
        g_ = math.gcd(*ints) or 1; ints = [x // g_ for x in ints]; a, b = ints[:-1], ints[-1]
        if not (all(dot(a, p) < b for p in A_) and all(dot(a, q) > b for q in B_)):
            R.ok("SEP0", False, "integer separating hyperplane failed exact verification")
        return a, b
    def proper_sep(A_, B_):
        rows = [[0] + [-int(x) for x in p] + [1] for p in A_] + [[0] + [int(x) for x in q] + [-1] for q in B_]
        rows.append([-1] + [sum(int(q[k]) for q in B_) - sum(int(p[k]) for p in A_) for k in range(7)] + [len(A_) - len(B_)])
        lp = cdd.gmp.linprog_from_array(rows + [[0] * 9], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
        if lp.status == cdd.LPStatusType.OPTIMAL:
            sol = [Fq(v) for v in lp.primal_solution]; a, b = sol[:7], sol[7]
            ok_ = all(dot(a, p) <= b for p in A_) and all(dot(a, q) >= b for q in B_) and \
                sum(b - dot(a, p) for p in A_) + sum(dot(a, q) - b for q in B_) >= 1
            if not ok_: R.ok("HUL0", False, "proper separation failed exact verification")
            return (a, b)
        if lp.status != cdd.LPStatusType.INCONSISTENT: R.ok("HUL0", False, "proper-separation LP neither optimal nor inconsistent")
        return None
    def relint_witness(A_, B_):
        """max s : p = sum l_i a_i = sum u_j b_j, sum l = sum u = 1, l_i >= s, u_j >= s. s > 0 -> p in relint conv(A) ∩ relint conv(B)."""
        nA, nB = len(A_), len(B_); nv = nA + nB + 1                     # variables l (nA), u (nB), s
        rows = []
        for i in range(nA): rows.append([0] + [int(k == i) for k in range(nA)] + [0] * nB + [-1])
        for j in range(nB): rows.append([0] + [0] * nA + [int(k == j) for k in range(nB)] + [-1])
        eq = [[-1] + [1] * nA + [0] * nB + [0], [-1] + [0] * nA + [1] * nB + [0]]
        for k in range(7): eq.append([0] + [int(p[k]) for p in A_] + [-int(q[k]) for q in B_] + [0])
        rows += [[1] + [0] * (nv - 1) + [-1]]                            # s <= 1 (bounded)
        mat = cdd.gmp.matrix_from_array(rows + eq, rep_type=cdd.RepType.INEQUALITY, lin_set=set(range(len(rows), len(rows) + len(eq))),
                                        obj_type=cdd.LPObjType.MAX, obj_func=[0] * nv + [1])
        lp = cdd.gmp.linprog_from_matrix(mat); cdd.gmp.linprog_solve(lp)
        if lp.status != cdd.LPStatusType.OPTIMAL: return None
        sol = [Fq(v) for v in lp.primal_solution]; l, u, s = sol[:nA], sol[nA:nA + nB], sol[-1]
        if s <= 0: return None
        p = [sum(l[i] * A_[i][k] for i in range(nA)) for k in range(7)]; q = [sum(u[j] * B_[j][k] for j in range(nB)) for k in range(7)]
        if not (p == q and sum(l) == 1 and sum(u) == 1 and min(l) > 0 and min(u) > 0): R.ok("HUL0", False, "relint witness failed exact verification")
        return p, s
    def contained_witness(A_, B_):
        for p in A_:
            r = separate([p], B_)
            if r is not None: return p, r                                # p outside conv(B), with a strict separator
        return None
    affdim = lambda P: 0 if len(P) < 2 else irank([[x - y for x, y in zip(p, P[0])] for p in P[1:]])

    # ---------- K : step cones ----------
    def cone_of(G):
        mat = cdd.gmp.matrix_from_array([[0] + [int(x) for x in v] for v in G], rep_type=cdd.RepType.GENERATOR)
        P_ = cdd.gmp.polyhedron_from_matrix(mat); Hc = cdd.gmp.copy_inequalities(P_)
        rows_ = [[Fq(x) for x in r_] for r_ in Hc.array]; lin = set(Hc.lin_set)
        toint = lambda r_: (lambda L: [int(x * L) for x in r_])(math.lcm(*[x.denominator for x in r_]))
        ineq = [toint(r_)[1:] for i, r_ in enumerate(rows_) if i not in lin]; eqs = [toint(r_)[1:] for i, r_ in enumerate(rows_) if i in lin]
        return ineq, eqs
    def cone_certify(G, ineq, eqs):
        """non-circular checks of an H-rep produced by cddlib for cone(G)."""
        d = irank(G)
        c1 = all(dot(r, v) >= 0 for r in ineq for v in G) and all(dot(e, v) == 0 for e in eqs for v in G)
        c2 = irank(eqs) == 7 - d if eqs else d == 7
        c3 = all(irank([v for v in G if dot(r, v) == 0] + eqs) == 6 for r in ineq)            # each row is a facet: tight generators span d-1
        Pc = cdd.gmp.polyhedron_from_matrix(cdd.gmp.matrix_from_array([[0] + list(r) for r in ineq] + [[0] + list(e) for e in eqs],
                                                                       rep_type=cdd.RepType.INEQUALITY, lin_set=set(range(len(ineq), len(ineq) + len(eqs)))))
        Gb = cdd.gmp.copy_generators(Pc); lin_gen = set(Gb.lin_set)
        rays = [tuple(Fq(x) for x in row[1:]) for i, row in enumerate(Gb.array) if i not in lin_gen]
        pointed = len(lin_gen) == 0
        gset = {tuple(Fq(x) for x in v) for v in G}
        def is_pos_multiple(r):
            for v in G:
                k = next((Fq(r[i]) / v[i] for i in range(7) if v[i] != 0), None)
                if k is not None and k > 0 and all(Fq(r[i]) == k * v[i] for i in range(7)): return True
            return False
        c4 = all(is_pos_multiple(r) for r in rays) if pointed else True     # a non-pointed cone is reported (pointed = False), not certified by rays
        return d, c1, c2, c3, c4, pointed, len(rays)
    V7all = Vv[:, :7].tolist()
    def build_cones(idx_of):
        out = {}
        for c in sorted(idx_of):
            G = [list(map(int, Vv[i][:7])) for i in idx_of[c]]
            ineq, eqs = cone_of(G)
            proper = bool(ineq) or bool(eqs)
            d, c1, c2, c3, c4, pointed, nr = cone_certify(G, ineq, eqs) if proper else (irank(G), True, True, True, True, False, 0)
            inside = lambda v: all(dot(r, v) >= 0 for r in ineq) and all(dot(e, v) == 0 for e in eqs)
            outside = sum(1 for v in V7all if not inside(v)) if proper else 0
            out[c] = dict(n=len(G), dim=d, proper=proper, ineq=ineq, eqs=eqs, outside=outside, pointed=pointed, rays=nr, certs=(c1, c2, c3, c4))
        return out
    idx_all = collections.defaultdict(list); idx_nr = collections.defaultdict(list)
    for i in range(N - 1):
        idx_all[TC[i]].append(i)
        if i not in RESET_N: idx_nr[TC[i]].append(i)
    t_ = time.time()
    CONE = build_cones(idx_all); CONE_NR = build_cones(idx_nr)
    for label, CN in (("all transitions", CONE), ("without resets", CONE_NR)):
        bad = [tn(c) for c, k in CN.items() if k["proper"] and not all(k["certs"])]
        R.ok("K1-%s" % label.split()[0], not bad,
             "%s: cones of all %d classes computed by cddlib-GMP (V -> H) and certified without trusting the engine: every generator satisfies every row and "
             "every equation ; #equations = 7 - dim ; every row is tight on generators spanning a hyperplane of the cone (facet) ; "
             "H -> V gives back only positive multiples of generators (pointed, no lineality)" % (label, len(CN)))
        R.info("K2-%s" % label.split()[0], "proper cones: %s ; whole space V_0 (no constraint): %s" % (
            {tn(c): "n=%d dim %d, %d ineq, %d eq, %d extreme rays, other steps outside %d" % (k["n"], k["dim"], len(k["ineq"]), len(k["eqs"]), k["rays"], k["outside"])
             for c, k in CN.items() if k["proper"]}, [tn(c) for c, k in CN.items() if not k["proper"]]))
    for c, k in CONE.items():
        if k["proper"] and k["n"] >= 8 and k["outside"] > 0:
            R.line("[K3] R matrix of the cone of %s (rows r: r.v >= 0 ; %d rows ; equations %s):" % (tn(c), len(k["ineq"]), k["eqs"]))
            for r in k["ineq"]: R.line("       %s" % (r,))
    R.info("K", "cones in %.0fs" % (time.time() - t_))
    # cross-check with kim3/theta.py cone_facets (combinatorial facet enumeration) for the 4 FINAL cones
    src = open(inp("ref_theta.py")).read()
    ns = {}
    exec(compile("import itertools\nfrom fractions import Fraction\nfrom math import gcd\nimport numpy as np\nfrom typing import List\n"
                 + src[src.index("def _nullvec"):src.index("# ---------------------------------------------------------------- the FINAL list")], "ref_theta.py", "exec"), ns)
    fin_cones = [c for c, k in CONE.items() if k["proper"] and k["n"] >= 8 and k["outside"] > 0]
    same_cf = all({tuple(r) for r in ns["cone_facets"](np.array([Vv[i][:7] for i in idx_all[c]], dtype=np.int64)).tolist()}
                  == {tuple(r) for r in CONE[c]["ineq"]} for c in fin_cones)
    R.ok("K4", same_cf and len(fin_cones) == 4, "kim3/theta.py cone_facets() (copy, unmodified) gives exactly the cddlib-GMP R matrix for the %d threshold cones %s"
         % (len(fin_cones), [tn(c) for c in fin_cones]))

    # ---------- SEP : separations over the time-induced partitions ----------
    SC = {g: M[phi == g][:, :7].tolist() for g in sorted(set(phi.tolist()))}
    def sep_families(idx_of):
        VC = {c: [list(map(int, Vv[i][:7])) for i in idx_of[c]] for c in sorted(idx_of)}
        fams = []
        fams.append(("states: pairs of E_phi", [("%s | %s" % (pn(a), pn(b)), SC[a], SC[b]) for a, b in itertools.combinations(sorted(SC), 2)]))
        present = sorted(g for g in range(7) if len(SC.get(g, [])))
        seen = {}; bip = []
        for mask in range(1, 2 ** 7 - 1):                       # v6 order; the smallest present class is always on side B
            Aset = [g for g in range(7) if mask >> g & 1 and g in present]
            if not Aset or present[0] in Aset or len(Aset) == len(present): continue
            key = frozenset([frozenset(Aset), frozenset(set(present) - set(Aset))])
            if key in seen: continue
            seen[key] = True
            a_ = np.isin(phi, Aset)
            bip.append(("{%s} | rest" % ",".join(WD[g] for g in Aset), M[a_][:, :7].tolist(), M[~a_][:, :7].tolist()))
        fams.append(("states: bipartitions", bip))
        fams.append(("steps: pairs of classes", [("%s | %s" % (tn(a), tn(b)), VC[a], VC[b]) for a, b in itertools.combinations(sorted(VC), 2)]))
        rest = lambda c: [list(map(int, Vv[i][:7])) for i in sorted(sum((idx_of[d] for d in idx_of if d != c), []))]
        fams.append(("steps: class vs rest", [("%s | rest" % tn(c), VC[c], rest(c)) for c in sorted(VC)]))
        ww = [i for c in idx_of for i in idx_of[c] if w[i] >= 1]; w0 = [i for c in idx_of for i in idx_of[c] if w[i] == 0]
        fams.append(("steps: w>=1 vs w=0", [("w>=1 | w=0", [list(map(int, Vv[i][:7])) for i in sorted(ww)], [list(map(int, Vv[i][:7])) for i in sorted(w0)])]))
        empty = [(f, lab) for f, it in fams for lab, a_, b_ in it if not len(a_) or not len(b_)]
        fams = [(f, [(lab, a_, b_) for lab, a_, b_ in it if len(a_) and len(b_)]) for f, it in fams]
        return fams, VC, present, empty
    t_ = time.time()
    FAMS, VC, present, empty_all = sep_families(idx_all)
    nbip = len(dict(FAMS)["states: bipartitions"])
    R.ok("SEP1", present == list(range(7)) and nbip == 2 ** (len(present) - 1) - 1 == 63 and not empty_all,
         "bipartitions over the non-empty day classes only: k = %d non-empty classes -> 2^(k-1) - 1 = %d distinct bipartitions (deduplicated by point sets) ; "
         "no family has an empty side" % (len(present), nbip))
    SEP = []
    for fam, items in FAMS:
        for lab, A_, B_ in items:
            r = separate(A_, B_); SEP.append((fam, lab, len(A_), len(B_), r))
    cnt_sep = {fam: "%d of %d separable" % (sum(1 for s in SEP if s[0] == fam and s[4]), sum(1 for s in SEP if s[0] == fam)) for fam, _ in FAMS}
    ref_cnt = re.search(r"\[4\.11\] exact counts over the time-induced partitions: (\{.*\})", open(inp("ref_4_time_layer_v6.txt")).read()).group(1)
    R.ok("SEP2", str(cnt_sep) == ref_cnt,
         "exact LP (cddlib-GMP) over all time-induced partitions, every separator verified a.p < b < a.q in integers: %s = v6 [4.11]" % cnt_sep)
    NS, NT = cfgA["section_4_v6"]["min_points_separation"], cfgA["section_4_v6"]["min_vectors_cone"]
    R.ok("SEP3", (NS, NT) == (9, 8) and "EACH SIDE" in cfgA["section_4_v6"]["threshold"] and "EACH SIDE" not in cfgB["section_4_v6"]["threshold"],
         "threshold sources: config ab04b649 'applied to EACH SIDE separately (owner's decision: M >= 9 points on each side...)' ; "
         "config c844ff99 'M >= 9 points for a separation' (total) ; both modes are reported, none chosen silently")
    per_side = [s for s in SEP if s[4] and min(s[2], s[3]) >= NS]; total = [s for s in SEP if s[4] and s[2] + s[3] >= NS]
    R.info("SEP4", "separable partitions meeting the threshold: per_side (min(nA, nB) >= 9) %d ; total (nA + nB >= 9) %d" % (len(per_side), len(total)))
    for fam, lab, nA, nB, r in per_side:
        R.line("[SEP5] per_side %-24s %-44s nA = %4d, nB = %4d : a = %s, b = %d" % (fam, lab, nA, nB, r[0], r[1]))
    R.info("SEP", "separations in %.0fs" % (time.time() - t_))
    FAMS_nr, VC_nr, _, empty_nr = sep_families(idx_nr)
    R.info("SEP6", "without the 7 reset transitions, partitions with an empty side are dropped (not separable, not constraints): %s" % empty_nr)
    SEP_nr = [(fam, lab, len(A_), len(B_), separate(A_, B_)) for fam, items in FAMS_nr if fam.startswith("steps") for lab, A_, B_ in items]
    SEP_nr += [s for s in SEP if s[0].startswith("states")]

    # ---------- HUL : relations of conv(E_phi) ----------
    t_ = time.time()
    HULL = {}
    for k1, k2 in itertools.combinations(sorted(SC), 2):
        A_, B_ = SC[k1], SC[k2]
        ps = proper_sep(A_, B_); c12 = contained_witness(A_, B_); c21 = contained_witness(B_, A_)
        HULL[(k1, k2)] = (ps is None, c12 is None, c21 is None, c12, c21, ps)
    ref = open(inp("ref_4_time_layer_v6.txt")).read()
    agree = True
    for (k1, k2), (mt, i12, i21, *_r) in HULL.items():
        m_ = re.search(r"\[4\.6\] states %s\s*\| %s\s*: relative interiors meet (\w+)\s*; conv\(1\) ⊆ conv\(2\): (\w+)\s*; conv\(2\) ⊆ conv\(1\): (\w+)"
                       % (re.escape(pn(k1)), re.escape(pn(k2))), ref)
        agree &= bool(m_) and (m_.group(1), m_.group(2), m_.group(3)) == (str(mt), str(i12), str(i21))
    R.ok("HUL1", agree and len(HULL) == 21, "conv(E_phi) for all 21 pairs of day classes: relative-interior meeting and both containments, exact LP, = v6 [4.6] on every pair")
    for k in range(5):
        if (k, 6) in HULL:
            _, _, i21, _, w21, _ = HULL[(k, 6)]
            R.ok("HUL2-%d" % k, not i21, "conv(E_6 Sat) ⊄ conv(E_%d %s): witness m = %s of E_6 with a.m > b >= a.q for all q in E_%d, a = %s, b = %d (exact)"
                 % (k, WD[k], w21[0], k, w21[1][0], w21[1][1]) if w21 else "no witness")
    p01 = relint_witness(SC[0], SC[1])
    R.ok("HUL3", p01 is not None and affdim(SC[0]) == 7 and affdim(SC[1]) == 7,
         "conv(E_0 Sun) ∩ conv(E_1 Mon) is full-dimensional: both hulls have affine dimension 7 and the rational point p = %s lies in the relative interior of both "
         "(strictly positive convex weights on all %d + %d points, min weight %s, exact)" % ([str(x) for x in p01[0]], len(SC[0]), len(SC[1]), p01[1]) if p01 else "no witness")
    R.info("HUL", "affine dimensions of conv(E_phi): %s ; hull relations in %.0fs" % ({pn(g): affdim(SC[g]) for g in SC}, time.time() - t_))

    # ---------- FIN : rebuild the FINAL list from the data (v6 4.9 rule) ----------
    CAR = [tuple(int(f) for f in np.nonzero(((M[n] @ A.T) == bv))[0]) for n in range(N)]
    def exclusions(label, items, classes, names, kind, thr_mode):
        occ = collections.defaultdict(collections.Counter); size = collections.Counter(classes); out = []
        for it, cl in zip(items, classes): occ[it][cl] += 1
        for it, cnt in occ.items():
            for cl in size:
                if cnt.get(cl, 0) == 0:
                    others = sum(cnt.values())
                    okt = (size[cl] >= NS and others >= NS) if thr_mode == "per_side" else (size[cl] + others >= NS)
                    if okt: out.append((label, it, cl, size[cl], others, kind, names))
        return out
    def build_final(TCl, sel, cones, seps, thr_mode, with_excl):
        FIN = []
        for fam, lab, nA, nB, r in seps:
            okt = (min(nA, nB) >= NS) if thr_mode == "per_side" else (nA + nB >= NS)
            if r and okt: FIN.append(("separation", fam, lab, nA + nB, "a = %s, b = %d" % (r[0], r[1]), "lattice (m / v, integer hyperplane)"))
        for c in sorted(cones):
            k = cones[c]
            if k["proper"] and k["outside"] > 0 and k["n"] >= NT:
                FIN.append(("cone", "steps", tn(c), k["n"], "%d inequalities, %d equations ; violated by %d other steps" % (len(k["ineq"]), len(k["eqs"]), k["outside"]), "lattice (v in V_0)"))
        EXCL = []
        if with_excl:
            src = [i for i in sel]; TCs = [TCl[i] for i in src]
            EXCL += exclusions("carrier face", CAR, phi.tolist(), pn, "lattice (P_128 face)", thr_mode)
            EXCL += exclusions("cell j", J.tolist(), phi.tolist(), pn, "order (j)", thr_mode)
            EXCL += exclusions("fibre size f", F.tolist(), phi.tolist(), pn, "order (f)", thr_mode)
            EXCL += exclusions("source face m_n", [CAR[i] for i in src], TCs, tn, "lattice (P_128 face)", thr_mode)
            EXCL += exclusions("target face m_n+1", [CAR[i + 1] for i in src], TCs, tn, "lattice (P_128 face)", thr_mode)
            EXCL += exclusions("source cell j_n", [int(J[i]) for i in src], TCs, tn, "order (j)", thr_mode)
            EXCL += exclusions("target cell j_n+1", [int(J[i + 1]) for i in src], TCs, tn, "order (j)", thr_mode)
            EXCL += exclusions("source fibre f_n", [int(F[i]) for i in src], TCs, tn, "order (f)", thr_mode)
            EXCL += exclusions("target fibre f_n+1", [int(F[i + 1]) for i in src], TCs, tn, "order (f)", thr_mode)
            for label, it, ecl, nc, others, kind, names in EXCL:
                FIN.append(("exclusion", label, "%s never on %s" % (names(ecl), str(it)), nc, "other classes on the item: %d" % others, kind))
        return FIN, EXCL
    # order of v6: separations, cones, (common faces, containments, exclusive occupation: none meet the rule, see FIN2), exclusions
    FINAL_A, EXCL_A = build_final(TC, range(N - 1), CONE, SEP, "per_side", True)
    ref_final = parse_final(inp("theta_final_v6.txt"))
    norm = lambda rows: [(a, b, c, int(d), e, f) for a, b, c, d, e, f in rows]
    mine = [(typ, fam, lab, n_, kind, desc) for typ, fam, lab, n_, desc, kind in FINAL_A]
    R.ok("FIN0", len(ref_final) == 223 and all(len(r[2].split(" never on ")[1]) < 34 for r in ref_final if r[0] == "exclusion"),
         "theta_final_v6.txt: 223 items parsed (= v6 [4.11] lines 1779-2001 verbatim) ; no exclusion item reaches the str(it)[:34] cut of v6 (no truncation)")
    R.ok("FIN1", norm(ref_final) == norm(mine),
         "the FINAL list rebuilt from the data (config ab04b649: per-side threshold 9 / 8, exclusions on) = theta_final_v6.txt item by item, in order: "
         "%s" % dict(collections.Counter(r[0] for r in mine)))
    R.info("FIN2", "rule items that produce no FINAL entry on S11 (as in v6): common faces, hull containments, exclusive occupation - "
                   "v6 [4.9] logs them below threshold or not consistent ; not re-derived here beyond the separations, cones and exclusions above")
    FINAL_B, _ = build_final(TC, range(N - 1), CONE, SEP, "total", False)
    ref_B = parse_final(inp("ref_4_time_layer_v6_comparison.txt"))
    mineB = [(typ, fam, lab, n_, kind, desc) for typ, fam, lab, n_, desc, kind in FINAL_B]
    R.ok("FIN3", len(ref_B) == 117 and sorted(norm(ref_B)) == sorted(norm(mineB)),
         "the comparison run (config c844ff99, output 372bcfd5, used by Kim2 §14) is reproduced in threshold mode 'total' without exclusions: "
         "%d items %s" % (len(mineB), dict(collections.Counter(r[0] for r in mineB))))
    FINAL_C, EXCL_C = build_final(TC, keep, CONE_NR, SEP_nr, "per_side", True)
    setA = {(r[0], r[1], r[2]) for r in FINAL_A}; setC = {(r[0], r[1], r[2]) for r in FINAL_C}
    R.info("FIN4", "FINAL without the 7 reset transitions (per_side): %d items %s ; only with resets: %d %s ; only without resets: %d %s" % (
        len(FINAL_C), dict(collections.Counter(r[0] for r in FINAL_C)), len(setA - setC), sorted(setA - setC)[:12], len(setC - setA), sorted(setC - setA)[:12]))

    # ---------- EXC : every exclusion re-verified ; no observed transition excluded ----------
    def holds(label, it, ecl, sel):
        if label in ("carrier face", "cell j", "fibre size f"):
            vals = {"carrier face": CAR, "cell j": J.tolist(), "fibre size f": F.tolist()}[label]
            return all(not (int(phi[n]) == ecl and vals[n] == it) for n in range(N))
        get = {"source face m_n": lambda i: CAR[i], "target face m_n+1": lambda i: CAR[i + 1], "source cell j_n": lambda i: int(J[i]),
               "target cell j_n+1": lambda i: int(J[i + 1]), "source fibre f_n": lambda i: int(F[i]), "target fibre f_n+1": lambda i: int(F[i + 1])}[label]
        return all(not (TC[i] == ecl and get(i) == it) for i in sel)
    R.ok("EXC1", all(holds(lb, it, ecl, range(N - 1)) for lb, it, ecl, *_ in EXCL_A) and len(EXCL_A) == 217,
         "all 217 exclusions hold on the data: the class never touches the item over the whole series (100%%) ; class size >= 9 and item >= 9 points of other classes")
    kinds = collections.Counter(e[0] for e in EXCL_A)
    R.info("EXC2", "exclusions by kind: %s ; v6 [4.10] applies only 4 kinds (target face, target fibre, carrier face, fibre size) = %d items ; "
                   "kim3/theta.py applies all 9 kinds = 217 items" % (dict(kinds), sum(kinds[k] for k in ("target face m_n+1", "target fibre f_n+1", "carrier face", "fibre size f"))))
    for c, k in CONE.items():
        if k["proper"]:
            assert all(dot(r, Vv[i][:7]) >= 0 for r in k["ineq"] for i in idx_all[c])
    viol = 0; nchk = 0
    for fam, lab, nA, nB, r in per_side:
        if not fam.startswith("steps: pairs"): continue
        p0, p1 = [q.strip() for q in lab.split("|")]
        for side, nm in ((0, p0), (1, p1)):
            for i in range(N - 1):
                if tn(TC[i]) == nm:
                    val = dot(r[0], Vv[i][:7]); nchk += 1
                    viol += not ((val < r[1]) if side == 0 else (val > r[1]))
    for c, k in CONE.items():
        if k["proper"]:
            for i in idx_all[c]:
                nchk += 1; viol += not all(dot(rr, Vv[i][:7]) >= 0 for rr in k["ineq"])
    R.ok("EXC3", viol == 0, "no observed step violates its own class's cone or the per-side separations of its class: %d (step, constraint-set) checks, 0 violations" % nchk)

    # ---------- save derived objects ----------
    def ser_cones(CN):
        return {tn(c): dict(cls=list(c), n=k["n"], dim=k["dim"], proper=k["proper"], R=k["ineq"], E=k["eqs"], outside=k["outside"], pointed=k["pointed"]) for c, k in CN.items()}
    out = dict(classes_all={tn(c): k for c, k in TCC.items()}, classes_no_reset={tn(c): k for c, k in TCC_nr.items()}, reset_transitions=RESET_N,
               cones_all=ser_cones(CONE), cones_no_reset=ser_cones(CONE_NR),
               separations_all=[dict(family=f, label=l, nA=a, nB=b, a=(r[0] if r else None), b=(r[1] if r else None)) for f, l, a, b, r in SEP],
               separations_no_reset=[dict(family=f, label=l, nA=a, nB=b, a=(r[0] if r else None), b=(r[1] if r else None)) for f, l, a, b, r in SEP_nr],
               final_per_side_all=[list(r) for r in FINAL_A], final_total_noexcl=[list(r) for r in FINAL_B], final_per_side_no_reset=[list(r) for r in FINAL_C])
    json.dump(out, open(os.path.join(HERE, "derived_theta.json"), "w"), indent=1, default=str)
    R.info("TL", "derived objects written to kim3_verified/derived_theta.json ; section time %.0fs" % (time.time() - T0))


if __name__ == "__main__":
    R = Report(os.path.join(HERE, "out_time_layer_check.txt"))
    run(R); R.line("time_layer_check: all checks passed")
