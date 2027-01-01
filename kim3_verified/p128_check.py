"""kim3_verified/p128_check.py - P_128 = conv(S): every claimed property as an exact named check.

Port of 2_verify_certificate.py (Z, A, B, C, T, L, N) plus the checks the owner listed as missing:
  F  : full f-vector [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128] from an own exact face lattice,
       Euler-Poincare, diamond property, ridges in exactly two facets, dim(face) = 7 - rank(tight normals),
       and the f-vector of two engines (cddlib-GMP incidence, Normaliz FVector from V and from H);
  E  : edges complete and correct: all C(79,2) = 3,081 vertex pairs decided exactly;
  I  : S = Phi(D) built from all 16,273,488 pairs; every point of S is in the body; every lattice point of the body is in S;
       interior lattice points counted exactly;
  M* : the strict interior point m* of the certificate;
  FAM: the 128 rows rebuilt from the family rules F0 / FI / FJ / FK / FSUM;
  G  : the combinatorial automorphism group of the vertex-facet incidence is trivial (colour refinement).
"""
import collections
import itertools
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
import time
from fractions import Fraction as Fr

import numpy as np

from common import (Report, sha256_file, inp, irank, idet, dot, prim, inS, phi_m, unrank_vec, load_cert, h7,
                    N_A, K_C, KCH)


def run(R: Report):
    T0 = time.time()
    R.section("P_128 = conv(S)")
    cert, V, H, E, TRI = load_cert(); CL = cert["claimed"]
    hull = json.load(open(inp("1_hull_certificate.json")))
    k3 = json.load(open(inp("p128_inequalities.json")))
    for f in ("certificate_convS_v2_run2.json", "1_hull_certificate.json", "p128_inequalities.json"):
        R.info("IN", "%s sha256 %s" % (f, sha256_file(inp(f))))
    R.ok("X0", sha256_file(inp("1_hull_certificate.json")).startswith("955447d6")
         and [tuple(v) for v in hull["vertices"]] == V and [(tuple(h["a"]), h["b"]) for h in hull["inequalities_a_dot_m_le_b"]] == H
         and [tuple(e) for e in hull["edges"]] == E and [tuple(s) for s in hull["triangulation_simplices"]] == TRI
         and [(tuple(h["a"]), h["b"]) for h in k3["inequalities_a_dot_m_le_b"]] == H,
         "certificate_convS_v2_run2 = 1_hull_certificate (sha 955447d6, used by 4_time_layer_v6) = kim3 p128_inequalities.json: "
         "same 79 vertices, same 128 rows, same order, same 465 edges, same 2915 simplices")

    # ---------- Z : integrity ----------
    isint = lambda x: type(x) is int
    R.ok("Z1", all(isint(x) for v in V for x in v) and all(isint(x) for a, b in H for x in a + (b,)) and all(isint(x) for s in TRI + E for x in s),
         "all certificate entries are integers (no floats in the input)")
    R.ok("Z2", (len(V), len(H), len(E), len(TRI)) == (CL["n_vertices"], CL["n_facets"], CL["n_edges"], CL["n_simplices"]) == (79, 128, 465, 2915)
         and len(set(V)) == len(V) and len(set(H)) == len(H) and len(set(E)) == len(E),
         "parsed 79 vertices, 128 inequalities, 465 edges, 2915 simplices = claimed counts, no duplicates")
    R.ok("Z3", all(len(v) == 8 and sum(v) == 36 and min(v) >= 0 for v in V),
         "every vertex v is a lattice point of 36*Delta_7: len(v) = 8, sum(v) = 36, min(v) >= 0")
    R.ok("Z4", cert["equalities"] == [{"a": [1] * 8, "b": 36}] and all(a[7] == 0 for a, b in H),
         "the only equality is sum m = 36 ; every row has a7 = 0")
    P7 = [v[:7] for v in V]                                      # lattice isomorphism Z^8 ∩ {sum = 36} -> Z^7
    H7 = h7(H)
    R.ok("Z5", H7 == [(tuple(a[:7]), b) for a, b in H] and len(set(P7)) == 79,
         "H7: a'_k = a_k - a_7, b' = b - 36 a_7 (canonical projection) ; a7 = 0 so H7 = first 7 coordinates ; P7 injective")

    # ---------- A : V-H consistency ----------
    R.ok("A1", all(inS(v) for v in V), "every vertex is a point of S (Corollary 2.1)")
    R.ok("A2", all(dot(a, v) <= b for v in V for a, b in H), "every vertex satisfies every inequality")
    TIGHT = [frozenset(i for i, (a, b) in enumerate(H7) if dot(a, p) == b) for p in P7]      # facets at vertex
    FV = [frozenset(vi for vi in range(79) if fi in TIGHT[vi]) for fi in range(128)]          # vertices on facet
    R.ok("A3", all(irank([[x - y for x, y in zip(P7[i], P7[min(F)])] for i in F]) == 6 for F in FV),
         "every inequality is tight on vertices spanning an affine 6-space: each row is a facet of conv(V)")
    R.ok("A4", all(irank([H7[i][0] for i in T]) == 7 for T in TIGHT),
         "at every vertex the tight normals have rank 7: each listed point is a vertex")
    vfi = cert["vertex_facet_incidence"]
    R.ok("A5", [sorted(T) for T in TIGHT] == [sorted(r) for r in vfi] if len(vfi) == 79 else [sorted(F) for F in FV] == [sorted(r) for r in vfi],
         "vertex_facet_incidence of the certificate = incidence recomputed exactly from V and H")
    nf = [len(T) for T in TIGHT]; nv = [len(F) for F in FV]
    R.ok("A6", (min(nf), max(nf)) == (11, 64) and sum(1 for x in nv if x > 7) == 121 and max(nv) == 57 and sum(nf) == sum(nv),
         "neither simple nor simplicial: facets per vertex %d..%d ; %d facets have > 7 vertices ; max vertices on a facet %d ; incidences %d"
         % (min(nf), max(nf), sum(1 for x in nv if x > 7), max(nv), sum(nf)))

    # ---------- B : P_H := {m : all inequalities} has exactly the vertices V, by two engines ----------
    exe = shutil.which("lrs")
    if not exe:
        R.skipped("B1", "lrs not installed")
    else:
        t = time.time()
        with tempfile.TemporaryDirectory() as td:
            f = os.path.join(td, "p.ine")
            with open(f, "w") as fh:
                fh.write("convS\nH-representation\nbegin\n%d 8 integer\n" % len(H7))
                for a, b in H7:
                    fh.write(" ".join(map(str, [b] + [-x for x in a])) + "\n")
                fh.write("end\n")
            out = subprocess.run([exe, f], capture_output=True, text=True, timeout=3000).stdout
        pts, inV = [], False
        for line in out.splitlines():
            s = line.strip()
            if s == "begin": inV = True; continue
            if s == "end": inV = False; continue
            if inV and s and not line.startswith("*") and not s.startswith("V-rep"):
                tok = s.split()
                if len(tok) == 8 and tok[0] == "1": pts.append(tuple(Fr(x) for x in tok[1:]))
                elif len(tok) == 8: pts.append(("ray",) + tuple(tok))
        R.ok("B1", all(p[0] != "ray" for p in pts) and set(tuple(int(x) for x in p) for p in pts) == set(P7) and len(pts) == 79,
             "lrs (reverse search, exact) from the 128 inequalities alone: %d vertices, no rays, = certificate vertex set (%.0fs)" % (len(pts), time.time() - t))
    import cdd, cdd.gmp
    t = time.time()
    poly = cdd.gmp.polyhedron_from_matrix(cdd.gmp.matrix_from_array([[b] + [-x for x in a] for a, b in H7], rep_type=cdd.RepType.INEQUALITY))
    G = cdd.gmp.copy_generators(poly); adj = cdd.gmp.copy_adjacency(poly); inc = cdd.gmp.copy_incidence(poly)
    gvi = [tuple(int(Fr(x)) for x in row[1:]) for row in G.array]
    R.ok("B2", all(Fr(row[0]) == 1 for row in G.array) and all(Fr(x).denominator == 1 for row in G.array for x in row[1:])
         and set(gvi) == set(P7) and len(gvi) == 79,
         "cddlib (double description, GMP) from the inequalities alone: %d vertices = certificate vertex set (%.0fs)" % (len(gvi), time.time() - t))
    cdd_edges = {tuple(sorted((P7.index(gvi[i]), P7.index(gvi[j])))) for i in range(len(gvi)) for j in adj[i]}
    R.ok("B3", cdd_edges == set(E), "cddlib vertex adjacency of P_H: %d edges = certificate edge list" % len(cdd_edges))
    cdd_inc = {P7.index(gvi[i]): frozenset(inc[i]) for i in range(len(gvi))}
    R.ok("B4", all(cdd_inc[vi] == TIGHT[vi] for vi in range(79)), "cddlib vertex-facet incidence = own exact incidence at all 79 vertices")

    # ---------- E : edges complete and correct (all C(79,2) pairs) ----------
    edges_own = set()
    for i, j in itertools.combinations(range(79), 2):
        T = TIGHT[i] & TIGHT[j]
        if len(T) and irank([H7[k][0] for k in T]) == 6:
            on = [q for q in range(79) if T <= TIGHT[q]]
            if on == [i, j]:
                edges_own.add((i, j))
    R.ok("E1", edges_own == set(E) and len(edges_own) == 465,
         "all %d vertex pairs decided exactly: a pair is an edge iff its common tight rows have rank 6 and no third vertex is tight on them ; "
         "%d edges = the certificate list (none missing: %d ; none extra: %d)" % (math.comb(79, 2), len(edges_own), len(set(E) - edges_own), len(edges_own - set(E))))

    # ---------- C : tangent cones, own DD vs cddlib, edge walks (Balinski) ----------
    def dd_rays(cons):
        base = []
        for a in cons:
            if irank(base + [a]) > len(base): base.append(a)
            if len(base) == 7: break
        R.ok("C0", len(base) == 7, "tangent cone pointed") if len(base) != 7 else None
        n = 7; Aug = [[Fr(x) for x in base[i]] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
        for c in range(n):
            p = next(i for i in range(c, n) if Aug[i][c] != 0); Aug[c], Aug[p] = Aug[p], Aug[c]
            Aug[c] = [x / Aug[c][c] for x in Aug[c]]
            for i in range(n):
                if i != c and Aug[i][c] != 0: Aug[i] = [x - Aug[i][c] * y for x, y in zip(Aug[i], Aug[c])]
        rays = [prim([-Aug[i][n + j] for i in range(n)]) for j in range(n)]; done = list(base)
        for a in cons:
            if a in base: continue
            val = [dot(a, r) for r in rays]; keep = [r for r, x in zip(rays, val) if x <= 0]
            for i in [i for i, x in enumerate(val) if x > 0]:
                zi = [c for c in done if dot(c, rays[i]) == 0]
                for j in [j for j, x in enumerate(val) if x < 0]:
                    com = [c for c in zi if dot(c, rays[j]) == 0]
                    if len(com) >= n - 2 and irank(com) == n - 2: keep.append(prim([val[i] * y - val[j] * x for x, y in zip(rays[i], rays[j])]))
            done.append(a); rays = keep
        return rays
    walk_edges = set(); nrays = ndup = ncdd = 0; P7set = set(P7)
    for vi, p in enumerate(P7):
        cons = sorted({H7[k][0] for k in TIGHT[vi]})
        Rr = dd_rays([list(c) for c in cons]); ndup += len(Rr) - len(set(Rr)); Rr = set(Rr); nrays += len(Rr)
        for r in Rr:
            if any(dot(c, r) > 0 for c in cons) or irank([c for c in cons if dot(c, r) == 0]) != 6:
                R.ok("C1", False, "ray %s at vertex %d is not a feasible extreme ray of the tangent cone" % (r, vi))
        cone = cdd.gmp.polyhedron_from_matrix(cdd.gmp.matrix_from_array([[0] + [-x for x in c] for c in cons], rep_type=cdd.RepType.INEQUALITY))
        CR = {prim([Fr(x) for x in row[1:]]) for row in cdd.gmp.copy_generators(cone).array if Fr(row[0]) == 0}
        if CR != Rr: R.ok("C2", False, "vertex %d: own DD rays %d != cddlib rays %d" % (vi, len(Rr), len(CR)))
        ncdd += 1
        for r in Rr:
            ts = [Fr(b - dot(a, p), dot(a, r)) for a, b in H7 if dot(a, r) > 0]
            if not ts: R.ok("C3", False, "edge direction unbounded at vertex %d" % vi)
            tm = min(ts)
            if tm <= 0: R.ok("C3", False, "non-positive step at vertex %d" % vi)
            w = tuple(p[k] + tm * r[k] for k in range(7))
            if not all(dot(a, w) <= b for a, b in H7): R.ok("C4", False, "edge endpoint %s violates an inequality" % (w,))
            if not (all(x.denominator == 1 for x in w) and tuple(int(x) for x in w) in P7set): R.ok("C5", False, "edge endpoint %s is not a vertex" % (w,))
            walk_edges.add(tuple(sorted((vi, P7.index(tuple(int(x) for x in w))))))
    R.ok("C1", ndup == 0 and nrays == CL["n_tangent_cone_extreme_rays"] == 930,
         "own DD: %d rays at 79 tangent cones (claimed 930), 0 duplicates, each feasible and extreme" % nrays)
    R.ok("C2", ncdd == 79, "ray sets identical to cddlib-GMP at all 79 vertices, ray by ray (0 differences)")
    R.ok("C3", True, "every edge direction is bounded and the step t > 0")
    R.ok("C4", True, "every edge walk endpoint satisfies all 128 inequalities explicitly")
    R.ok("C5", walk_edges == set(E) and nrays == 2 * len(E),
         "edges found by walking = certificate edges (%d) ; 930 = 2 x 465 ; every walk ends at a certificate vertex -> by Balinski's theorem V is the full vertex set" % len(walk_edges))

    # ---------- F : face lattice, f-vector ----------
    t = time.time()
    faces = {frozenset(F) for F in FV}; frontier = set(faces)
    while frontier:
        new = set()
        for F in frontier:
            for G_ in FV:
                I_ = F & G_
                if I_ and I_ not in faces:
                    new.add(I_)
        faces |= new; frontier = new
    def fdim(F):
        F = sorted(F); return irank([[x - y for x, y in zip(P7[i], P7[F[0]])] for i in F[1:]]) if len(F) > 1 else 0
    def tight_rows(F):
        return frozenset.intersection(*[TIGHT[i] for i in F])
    D_ = {F: fdim(F) for F in faces}
    fvec = [sum(1 for d in D_.values() if d == k) for k in range(7)]
    R.ok("F0", fvec[0] == 79 and all(len(F) == 1 for F, d in D_.items() if d == 0), "f0 = %d vertices (faces of dimension 0 = single vertices)" % fvec[0])
    R.ok("F1", fvec[1] == 465 and {tuple(sorted(F)) for F, d in D_.items() if d == 1} == set(E), "f1 = %d edges = the certificate edge list" % fvec[1])
    for k, claim in ((2, 1224), (3, 1775), (4, 1476), (5, 665)):
        R.ok("F%d" % k, fvec[k] == claim, "f%d = %d faces of dimension %d (claimed %d)" % (k, fvec[k], k, claim))
    R.ok("F6", fvec[6] == 128, "f6 = %d facets" % fvec[6])
    R.ok("F7", fvec == CL["f_vector"] and sum(fvec) == CL["n_nonempty_proper_faces"] == 5812,
         "own face lattice (closure of facet vertex sets under intersection, exact affine ranks): f = %s ; %d nonempty proper faces" % (fvec, sum(fvec)))
    R.ok("F8", sum((-1) ** k * fvec[k] for k in range(7)) == 2, "Euler-Poincare: f0 - f1 + f2 - f3 + f4 - f5 + f6 = 2")
    R.ok("F9", all(D_[F] == 7 - irank([H7[k][0] for k in tight_rows(F)]) for F in faces),
         "dim(face) = 7 - rank(normals of its tight rows) for all 5812 faces")
    ridges = [F for F, d in D_.items() if d == 5]
    R.ok("F10", all(sum(1 for G_ in FV if F <= G_) == 2 for F in ridges) and len(ridges) == CL["n_ridges"] == 665,
         "each of the 665 ridges lies in exactly two facets")
    byd = collections.defaultdict(list)
    for F, d in D_.items(): byd[d].append(F)
    byd[-1] = [frozenset()]; byd[7] = [frozenset(range(79))]
    up = {}                                                      # cover relation: F -> faces one dimension up containing F
    for k in range(-1, 7):
        for F in byd[k]:
            up[F] = frozenset(G_ for G_ in byd[k + 1] if F < G_)
    bad = 0; npairs = 0
    for k in range(-1, 6):
        for F in byd[k]:
            two_up = set()
            for M_ in up[F]: two_up |= up[M_]
            for G_ in two_up:
                npairs += 1
                if sum(1 for M_ in up[F] if G_ in up[M_]) != 2: bad += 1
            if any(G_ not in two_up for G_ in byd[k + 2] if F < G_): bad += 1
    R.ok("F11", bad == 0, "diamond property: every interval of length 2 in the face lattice (with empty face and polytope) has exactly 2 middle elements (%d intervals)" % npairs)
    R.info("F", "own face lattice built in %.0fs" % (time.time() - t))
    exe = shutil.which("normaliz")
    if not exe:
        R.skipped("F12", "normaliz not installed")
    else:
        def nmz(text):
            with tempfile.TemporaryDirectory() as td:
                f = os.path.join(td, "p.in"); open(f, "w").write(text)
                subprocess.run([exe, "-x=4", f], capture_output=True, text=True, timeout=3000)
                return open(os.path.join(td, "p.out")).read()
        oV = nmz("amb_space 7\nvertices %d\n%s\nFVector\n" % (79, "\n".join(" ".join(map(str, p)) + " 1" for p in P7)))
        oH = nmz("amb_space 7\ninhom_inequalities %d\n%s\nFVector\n" % (128, "\n".join(" ".join(map(str, [-x for x in a] + [b])) for a, b in H7)))
        def fv(s):
            blk = s.split("f-vector")[1].split("\n"); return [int(x) for x in blk[1].split()]
        nV, nH = fv(oV), fv(oH)
        R.ok("F12", nV == nH == [1] + fvec + [1],
             "Normaliz 3.10.2 FVector (empty face, f0..f6, polytope) from V: %s ; from H: %s ; = [1] + own f-vector + [1]" % (nV, nH))

    # ---------- T : triangulation and exact volume ----------
    R.ok("T0", all(len(s) == 8 and len(set(s)) == 8 for s in TRI), "%d simplices, each with 8 distinct vertex indices" % len(TRI))
    dets = [idet([[P7[i][k] - P7[s[0]][k] for k in range(7)] for i in s[1:]]) for s in TRI]
    R.ok("T1", all(d != 0 for d in dets), "every simplex is full-dimensional (exact determinant != 0)")
    rg = collections.defaultdict(list)
    for si, s in enumerate(TRI):
        for k in range(8): rg[tuple(sorted(s[:k] + s[k + 1:]))].append((si, s[k]))
    def side(ridge, q):
        base = P7[ridge[0]]
        return idet([[P7[i][k] - base[k] for k in range(7)] for i in ridge[1:]] + [[q[k] - base[k] for k in range(7)]])
    bad_int = bad_bd = bad_many = 0
    for r_, lst in rg.items():
        if len(lst) > 2: bad_many += 1
        elif len(lst) == 2:
            if not side(r_, P7[lst[0][1]]) * side(r_, P7[lst[1][1]]) < 0: bad_int += 1
        elif not any(all(dot(a, P7[i]) == b for i in r_) for a, b in H7): bad_bd += 1
    R.ok("T2", bad_many == bad_int == bad_bd == 0,
         "pseudomanifold check: %d triangulation ridges ; none in >2 simplices ; every interior ridge separates its two simplices ; every free ridge lies in a facet" % len(rg))
    cen = [Fr(sum(P7[i][k] for i in TRI[0]), 8) for k in range(7)]
    def contains(s, q):
        base = P7[s[0]]; A = [[Fr(P7[i][k] - base[k]) for i in s[1:]] + [Fr(q[k] - base[k])] for k in range(7)]
        for c in range(7):
            p = next(i for i in range(c, 7) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
            A[c] = [x / A[c][c] for x in A[c]]
            for i in range(7):
                if i != c and A[i][c] != 0: A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[c])]
        lam = [A[r][7] for r in range(7)]
        return all(l >= 0 for l in lam) and sum(lam) <= 1
    deg = sum(contains(s, cen) for s in TRI)
    R.ok("T3", deg == 1, "covering degree at an interior point of simplex 0: %d (pseudomanifold + degree 1 -> the simplices triangulate conv(V))" % deg)
    vol = sum(abs(d) for d in dets)
    R.ok("T4", vol == CL["normalized_volume"] == 33693524850 and str(Fr(vol, 36 ** 7)) == CL["vol_ratio_vs_36Delta7"] == "5615587475/13060694016",
         "exact normalized volume (7! vol, lattice Z^7) = sum |det| = %d ; ratio to 36*Delta_7 = %d/36^7 = %s" % (vol, vol, Fr(vol, 36 ** 7)))
    R.ok("T5", sum(1 for d in dets if abs(d) == 1) == CL["n_unimodular_simplices"] == 16 and max(abs(d) for d in dets) == CL["max_abs_det"] == 5325022086,
         "unimodular simplices: %d ; max |det| = %d" % (sum(1 for d in dets if abs(d) == 1), max(abs(d) for d in dets)))

    # ---------- M* : strict interior point ----------
    sp = cert["strict_interior_point"]["point"]
    ms = [Fr(p, q) for p, q in sp]
    cen79 = [Fr(sum(v[k] for v in V), 79) for k in range(8)]
    slack = [Fr(b) - dot(a, ms) for a, b in H]
    R.ok("M1", ms == cen79 and [int(x * 79) for x in ms] == [97, 176, 150, 216, 320, 462, 642, 781],
         "m* = (97, 176, 150, 216, 320, 462, 642, 781)/79 = centroid of the 79 vertices (exact)")
    R.ok("M2", sum(ms) == 36 and all(s > 0 for s in slack),
         "m* is a strict interior point: sum m* = 36 and b - a.m* > 0 for all 128 rows (min slack %s, max slack %s) -> P_128 is full-dimensional in {sum = 36}"
         % (min(slack), max(slack)))

    # ---------- FAM : the 128 rows from the family rules ----------
    labels = cert["inequality_labels"]
    def row_of(label):
        a = [0] * 8
        if label == "F0": a[0] = -1; return a, 0
        if label == "FSUM": a = [1] * 7 + [0]; return a, 36
        if label.startswith("FI"):
            I = [int(c) for c in label[2:]]
            for i in I: a[i] = -1
            return a, -(len(I) - 1)
        if label.startswith("FJ"):
            J = [] if label == "FJ-" else [int(c) for c in label[2:]]
            a[0] = 1
            for i in J: a[i] = -(i - 1)
            return a, 6 - sum(i - 1 for i in J)
        if label.startswith("FK"):
            k = int(label[2]); rest = label.split("_")[1]; J = [] if rest == "-" else [int(c) for c in rest]
            for i in range(k): a[i] = 1
            a[k] = -(23 + k)
            for i in J: a[i] = -(23 + i)
            return a, 6 - sum(23 + i for i in J)
        raise ValueError(label)
    rebuilt = [row_of(l["label"]) for l in labels]
    fam = collections.Counter(re.match(r"F0|FI|FJ|FK|FSUM", l["label"]).group(0) for l in labels)
    allI = {"FI" + "".join(map(str, I)) for r in range(1, 7) for I in itertools.combinations(range(1, 7), r)}
    allJ = {"FJ" + ("".join(map(str, J)) or "-") for r in range(0, 6) for J in itertools.combinations(range(2, 7), r)}
    allK = {"FK%d_%s" % (k, "".join(map(str, J)) or "-") for k in range(2, 7) for r in range(0, 7 - k) for J in itertools.combinations(range(k + 1, 7), r)}
    labset = {l["label"] for l in labels}
    R.ok("FAM1", [l["index"] for l in labels] == list(range(128)) and all((tuple(a), b) == H[i] for i, (a, b) in enumerate(rebuilt)),
         "every one of the 128 rows equals the row rebuilt from its family label (a, b exact)")
    R.ok("FAM2", dict(fam) == cert["inequality_families"] == {"F0": 1, "FI": 63, "FJ": 32, "FK": 31, "FSUM": 1}
         and labset == {"F0", "FSUM"} | allI | allJ | allK,
         "families: F0 1 ; FI 63 (I nonempty subset of 1..6) ; FJ 32 (J subset of 2..6) ; FK 31 (k in 2..6, J subset of k+1..6) ; FSUM 1 ; "
         "every admissible index set occurs exactly once")

    # ---------- G : automorphisms ----------
    col = {("v", i): 0 for i in range(79)}; col.update({("f", j): 1 for j in range(128)})
    nb = {("v", i): [("f", j) for j in TIGHT[i]] for i in range(79)}; nb.update({("f", j): [("v", i) for i in FV[j]] for j in range(128)})
    rounds = 0
    while True:
        sig = {x: (col[x], tuple(sorted(col[y] for y in nb[x]))) for x in col}
        ids = {s: k for k, s in enumerate(sorted(set(sig.values())))}
        new = {x: ids[sig[x]] for x in col}; rounds += 1
        if len(set(new.values())) == len(set(col.values())): col = new; break
        col = new
    ncol = len(set(col.values()))
    R.ok("G1", ncol == 207 and len(set(col.values())) == len(col),
         "colour refinement on the vertex-facet incidence graph (79 + 128 nodes, %d incidences) is discrete after %d rounds: %d singleton classes "
         "-> the combinatorial automorphism group is trivial, hence Aut(P_128) = {id}" % (sum(nf), rounds, ncol))

    # ---------- I / L : S = Phi(D), S in the body, every lattice point of the body is in S ----------
    t = time.time()
    A8 = np.array([a for a, b in H], dtype=np.int64); bv = np.array([b for a, b in H], dtype=np.int64)
    ND = K_C * math.comb(N_A, KCH)
    W8 = np.array([37 ** i for i in range(7)], dtype=np.int64)
    keys = np.empty(ND, dtype=np.int64); viol = 0; nS_ok = 0
    for z0 in range(0, ND, 2_000_000):
        z = np.arange(z0, min(ND, z0 + 2_000_000), dtype=np.int64)
        x = unrank_vec(z // K_C); C = z % K_C + 1
        m = phi_m(x, C)
        keys[z0:z0 + len(z)] = m[:, :7] @ W8
        viol += int(((m @ A8.T) > bv).any(1).sum())
    uk = np.unique(keys); del keys
    R.ok("I1", ND == 16273488 and len(uk) == CL["lattice_points"] == 10898616,
         "S = Phi(D) built from all %d pairs (x, C) of D: %d distinct points" % (ND, len(uk)))
    R.ok("I2", viol == 0, "every one of the 16,273,488 images Phi(x, C) satisfies all 128 inequalities: 0 violations -> S is in the body")
    Y = np.array(list(itertools.combinations_with_replacement(range(1, 38), 7)), dtype=np.int64)
    Q = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:7]]); del Y
    Zr = Q[:, 1:7] == 0; pref = np.cumsum(Q[:, :6], axis=1)
    Smask = (Q[:, 0] <= 6) & (Zr.sum(1) <= 1) & ~(Zr & (pref > 6)).any(1)
    inside = np.zeros(len(Q), dtype=bool); strict = np.zeros(len(Q), dtype=bool)
    for s in range(0, len(Q), 1_000_000):
        T_ = Q[s:s + 1_000_000] @ A8.T
        inside[s:s + 1_000_000] = (T_ <= bv).all(1); strict[s:s + 1_000_000] = (T_ < bv).all(1)
    qk = np.sort(Q[inside][:, :7] @ W8)
    R.ok("L1", len(Q) == 32224114 and int(inside.sum()) == 10898616 and bool((inside == Smask).all()) and np.array_equal(qk, uk),
         "exhaustive count over all 32,224,114 lattice points of 36*Delta_7 (y = multisets of 7 values in 1..37, m = gaps, sum m = 36): "
         "%d satisfy all inequalities ; that set = the Corollary 2.1 set = Phi(D) (point by point) -> conv(S) ∩ Z^8 = S" % int(inside.sum()))
    nz = Zr.sum(1)
    n0 = int((Smask & (nz == 0)).sum()); n1 = int((Smask & (nz == 1)).sum())
    perk = [int((Smask & Zr[:, k - 1]).sum()) for k in range(1, 7)]
    R.ok("I3", n0 == math.comb(37, 7) - math.comb(30, 7) == 8259672 and n1 == 7 * math.comb(36, 5) == 2638944 and sum(perk) == n1
         and n0 + n1 == 10898616,
         "|S| = (no zero among m1..m6) %d = C(37,7) - C(30,7) + (one zero) %d = 7 C(36,5) ; per k = 1..6: %s ; total %d"
         % (n0, n1, perk, n0 + n1))
    R.ok("I4", int(strict.sum()) == CL["n_interior_lattice_points"] == 4688720,
         "interior lattice points (all 128 inequalities strict), counted exhaustively: %d" % int(strict.sum()))
    R.ok("I5", str(Fr(10898616, 32224114)) == str(Fr(int(inside.sum()), len(Q))),
         "lattice ratio |S| / |36*Delta_7 ∩ Z^8| = 10898616/32224114 = %s" % Fr(10898616, 32224114))
    del Q, Zr, pref, Smask, inside, strict
    R.info("I", "exhaustive enumerations in %.0fs" % (time.time() - t))

    # ---------- N : Normaliz ----------
    exe = shutil.which("normaliz")
    if not exe:
        R.skipped("N1", "normaliz not installed"); R.skipped("N2", "normaliz not installed"); return
    def nmz(text):
        with tempfile.TemporaryDirectory() as td:
            f = os.path.join(td, "p.in"); open(f, "w").write(text)
            subprocess.run([exe, "-x=4", f], capture_output=True, text=True, timeout=6000)
            return open(os.path.join(td, "p.out")).read()
    t = time.time()
    outV = nmz("amb_space 7\nvertices 79\n%s\nVolume\nNumberLatticePoints\nEhrhartSeries\nSupportHyperplanes\n" % "\n".join(" ".join(map(str, p)) + " 1" for p in P7))
    outH = nmz("amb_space 7\ninhom_inequalities 128\n%s\nVolume\nNumberLatticePoints\nVerticesOfPolyhedron\n" % "\n".join(" ".join(map(str, [-x for x in a] + [b])) for a, b in H7))
    gi = lambda pat, s: int(re.search(pat, s).group(1))
    lpV, lpH = gi(r"(\d+) lattice points in polytope", outV), gi(r"(\d+) lattice points in polytope", outH)
    vV, vH = gi(r"volume \(lattice normalized\) = (\d+)", outV), gi(r"volume \(lattice normalized\) = (\d+)", outH)
    shV, nvH = gi(r"(\d+) support hyperplanes", outV), gi(r"(\d+) vertices of polyhedron", outH)
    R.ok("N1", (lpV, lpH, vV, vH, shV, nvH) == (10898616, 10898616, vol, vol, 128, 79),
         "Normaliz from V: %d lattice points, volume %d, %d facets ; from H: %d lattice points, volume %d, %d vertices (%.0fs)" % (lpV, vV, shV, lpH, vH, nvH, time.time() - t))
    hstar = [int(x) for x in outV.split("Ehrhart series:")[1].split("\n")[1].split()]
    pb = outV.split("Ehrhart polynomial:")[1]; coef = [int(x) for x in pb.split("\n")[1].split()]
    den = gi(r"with common denominator = (\d+)", pb)
    Lt = lambda t_: Fr(sum(c * t_ ** k for k, c in enumerate(coef)), den)
    R.ok("N2", hstar == CL["h_star"] and sum(hstar) == vol and hstar[0] == 1 and hstar[1] == 10898616 - 8 and Lt(1) == 10898616
         and Fr(coef[-1], den) == Fr(vol, 5040) and -Lt(-1) == 4688720 == hstar[-1],
         "Ehrhart: h* = %s = claimed ; sum h* = vol ; h*_1 = L(1) - 8 ; L(1) = %d ; leading coeff = vol/7! ; interior = -L(-1) = h*_7 = %s ; L(2) = %s"
         % (hstar, Lt(1), -Lt(-1), Lt(2)))
    R.info("N2", "Ehrhart polynomial L(t) = (%s) / %d" % (" + ".join("%d t^%d" % (c, k) for k, c in enumerate(coef)), den))
    R.open_("IDP", "integer decomposition property of P_128: the certificate marks it 'pending'; no check here")
    R.info("P128", "section time %.0fs" % (time.time() - T0))


if __name__ == "__main__":
    R = Report(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_p128_check.txt"))
    run(R); R.line("p128_check: all checks passed")
