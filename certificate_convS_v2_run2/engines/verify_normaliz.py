#!/usr/bin/env python3
# verify_normaliz.py - checks from the raw Normaliz 3.10.2 outputs (all runs with -B = BigInt). Reads only engines/outputs/ and core.json.
#   N1  V -> H (input: 79 vertices): Normaliz support hyperplanes = the 128 certificate inequalities (common normalization)
#   PY1 PyNormaliz 2.24 (Cone<mpz_class>) on the 79 vertices: same vertices, hyperplanes, volume, lattice points, f-vector as the CLI
#   N2  H -> V (input: 128 inhom_inequalities): Normaliz vertices = the 79 certificate vertices; its hyperplanes = the same 128
#   N3  Normaliz .inc file: every bit checked exactly against a.v = b (no bit is taken on trust)
#   R1  non-redundancy witness from the Normaliz incidence: 7 affinely independent vertices on every Normaliz facet
#   E1  edges from the Normaliz incidence: all 3,081 pairs (rank 6 of common tight rows and no third vertex) = the 465 edges
#   F1  f-vector printed by Normaliz (from V and from H); the alignment is read from the output itself:
#       Normaliz prints 9 numbers; first = 1 (empty face), then the number of vertices it printed, ..., the number of
#       support hyperplanes it printed, last = 1 (the polytope). [f0..f6] = entries 1..7.
#   F2  face lattice file (.fac, FaceLattice): 5,814 rows = 5,812 nonempty proper faces + empty face + polytope; every row's
#       vertex set and dimension recomputed exactly; set of faces = the closure of the facet vertex sets; counts by dimension = F1
#   V1  normalized volume (lattice Z^7) from V and from H = 33,693,524,850
#   P1  NumberLatticePoints from V and from H = 10,898,616
#   S1  Ehrhart series (EhrhartSeries): denominator (1-t)^8; numerator h* with h*_0 = 1, all >= 0, sum = volume,
#       h*_1 + 8 = lattice points, h*_7 = 4,688,720; Ehrhart polynomial printed by Normaliz = sum_i h*_i C(t+7-i, 7) exactly;
#       L(1) = 10,898,616 and L(-1) = -4,688,720 (Ehrhart-Macdonald reciprocity: L(-1) = (-1)^7 * #interior points)
#   A1  automorphism groups (combinatorial, integral, rational) printed by Normaliz: order 1
#   A2  independent exact check of A1 (combinatorial): colour refinement on the vertex-facet incidence graph separates all 79
#       vertices, so every combinatorial automorphism fixes every vertex (and hence every facet): the group is trivial
#   I1  IDP: read from the HilbertBasis run on 'polytope' input; reported as found, or 'not determined' (never assumed)
# Writes engines/verify_normaliz.txt and engines/verify_normaliz.json. Exit 1 on any FAIL.
import sys, os, json, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

core = load_core()
CV7 = [tuple(v[:7]) for v in core["vertices"]]
CH7 = {canon_le(a, b) for a, b in cert_H7(core)}
CE = {tuple(sorted(e)) for e in core["edges"]}
FV = [79, 465, 1224, 1775, 1476, 665, 128]
VOL = 33693524850; NLP = 10898616; NINT = 4688720
LINES = []; RES = []; W = {"engine": "normaliz 3.10.2, -B (BigInt)"}
def out(cid, ok, msg):
    RES.append(bool(ok)); LINES.append("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg)); print(LINES[-1], flush=True)
def info(msg):
    LINES.append("     " + msg); print(LINES[-1], flush=True)

tags = ["normaliz_from_V", "normaliz_from_H", "normaliz_lattice_points_from_V", "normaliz_lattice_points_from_H",
        "normaliz_combinatorial_automorphisms", "normaliz_integral_automorphisms", "normaliz_rational_automorphisms",
        "normaliz_ehrhart_from_V", "normaliz_idp_hilbert_basis"]
LINES.append("verify_normaliz.py ; Normaliz outputs: " + ", ".join("%s.out (%s)" % (t, sha(os.path.join(OUT, t + ".out"))[:16] if os.path.exists(os.path.join(OUT, t + ".out")) else "MISSING") for t in tags))
print(LINES[-1])

def read_poly(tag):
    txt = nmz_text(tag)
    V = nmz_matrix(txt, r"vertices of polyhedron"); H = nmz_matrix(txt, r"support hyperplanes of polyhedron \(homogenized\)")
    R = nmz_matrix(txt, r"extreme rays of recession cone")
    if V is None or H is None:
        return txt, None, None, None
    ok_dehom = all(v[7] == 1 for v in V)          # vertices printed as [x, 1] (dehomogenization = last coordinate)
    EV = [tuple(v[:7]) for v in V] if ok_dehom else None
    EH = [canon_le([-c for c in h[:7]], h[7]) for h in H]     # Normaliz row h: h[:7].x + h[7] >= 0  <=>  (-h[:7]).x <= h[7]
    return txt, EV, EH, R

tV, EV, EH, RV = read_poly("normaliz_from_V")
out("N1", EV is not None and set(EV) == set(CV7) and len(EV) == 79 and RV == [] and len(EH) == 128 and set(EH) == CH7,
    "input 79 vertices -> Normaliz: %s vertices, %s recession rays, %s support hyperplanes; hyperplane set (row h read as h[:7].x + h[7] >= 0) = the 128 certificate inequalities"
    % (len(EV) if EV else None, len(RV) if RV is not None else None, len(EH) if EH else None))
tH, EV2, EH2, RH = read_poly("normaliz_from_H")
out("N2", EV2 is not None and set(EV2) == set(CV7) and len(EV2) == 79 and RH == [] and set(EH2) == CH7 and len(EH2) == 128,
    "input 128 inhom_inequalities -> Normaliz: %s vertices = the 79 certificate vertices, %s support hyperplanes = the 128 inequalities, no recession rays"
    % (len(EV2) if EV2 else None, len(EH2) if EH2 else None))

# .inc: line1 = #hyperplanes, line2 = #vertices, line3 = #recession rays, then one 0/1 row per hyperplane (order of .out)
inc = open(os.path.join(OUT, "normaliz_from_V.inc")).read().split()
nh, nv, nr = int(inc[0]), int(inc[1]), int(inc[2]); rows = inc[3:3 + nh]
okinc = (nh, nv, nr) == (128, 79, 0) and all(len(r) == nv for r in rows) and inc[3 + nh] == "primal"
bad_bits = sum(1 for j, (a, b) in enumerate(EH) for i, p in enumerate(EV) if (rows[j][i] == "1") != (dot(a, p) == b)) if okinc else -1
out("N3", okinc and bad_bits == 0, "Normaliz incidence file (128 x 79 bits, 'primal'): every bit recomputed exactly from a.v = b; mismatches: %d" % bad_bits)
facets = [frozenset(i for i in range(79) if rows[j][i] == "1") for j in range(128)]
tight = [frozenset(j for j in range(128) if rows[j][i] == "1") for i in range(79)]

wit = []; okR = True
for j, F in enumerate(facets):
    chosen = []
    for i in sorted(F):
        if affine_rank([EV[k] for k in chosen + [i]]) == len(chosen):
            chosen.append(i)
        if len(chosen) == 7:
            break
    okR &= len(chosen) == 7
    wit.append({"facet": [list(EH[j][0]), EH[j][1]], "n_vertices_on_facet": len(F), "seven_affinely_independent_vertices_normaliz_order": chosen})
W["non_redundancy_witness"] = wit
out("R1", okR and len(set(facets)) == 128, "non-redundancy: each of the 128 Normaliz facets carries 7 affinely independent Normaliz vertices (listed in verify_normaliz.json)")

cert_idx = {p: i for i, p in enumerate(CV7)}
et = edge_test(79, [a for a, b in EH], tight)
edges = {(u, v) for (u, v), (nc, rk, th) in et.items() if rk == 6 and th == 0}
edges_c = {tuple(sorted((cert_idx[EV[u]], cert_idx[EV[v]]))) for u, v in edges}
W["edge_report"] = [{"pair_certificate_index": list(sorted((cert_idx[EV[u]], cert_idx[EV[v]]))), "n_common_tight_rows": et[(u, v)][0],
                     "rank_common_tight_rows": et[(u, v)][1]} for u, v in sorted(edges)]
out("E1", len(et) == 3081 and edges_c == CE, "all 3,081 pairs on the Normaliz incidence: %d pairs with common tight rows of rank 6 and no third vertex = the 465 certificate edges" % len(edges))

fvV, fvH = nmz_fvector(tV), nmz_fvector(tH)
dims_ok = all("embedding dimension = 8" in t and "affine dimension of the polyhedron = 7 (maximal)" in t and "rank of recession monoid = 0 (polyhedron is polytope)" in t for t in (tV, tH))
info("Normaliz log, both runs: 'embedding dimension = 8', 'affine dimension of the polyhedron = 7 (maximal)', 'rank of recession monoid = 0 (polyhedron is polytope)': %s" % dims_ok)
align_ok = dims_ok and fvV is not None and len(fvV) == 9 and fvV[0] == 1 and fvV[8] == 1 and fvV[1] == len(EV) and fvV[7] == len(EH)
out("F1", align_ok and fvV == fvH and fvV[1:8] == FV,
    "Normaliz f-vector from V: %s, from H: %s. Alignment read from the output: 9 entries, first 1 = empty face, second = %s = number of vertices Normaliz printed, "
    "eighth = %s = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = %s" % (fvV, fvH, fvV[1] if fvV else None, fvV[7] if fvV else None, fvV[1:8] if fvV else None))

fac = open(os.path.join(OUT, "normaliz_from_V.fac")).read().split()
nfac, nhy = int(fac[0]), int(fac[1]); body = fac[2:2 + 2 * nfac]
faces = []; okfac = fac[2 + 2 * nfac] == "primal" and nhy == 128
for k in range(nfac):
    bits, codim = body[2 * k], int(body[2 * k + 1])
    Fset = frozenset(j for j in range(128) if bits[j] == "1")
    verts = frozenset(range(79)) if not Fset else frozenset.intersection(*[facets[j] for j in Fset])
    dim = affine_rank([EV[i] for i in sorted(verts)]) if verts else -1
    okfac &= (dim == 7 - codim)
    faces.append((Fset, verts, dim))
proper = {v for F, v, d in faces if 0 <= d <= 6}
closure = face_closure(facets)
bydim = [sum(1 for F, v, d in faces if d == k) for k in range(-1, 8)]
out("F2", okfac and nfac == 5814 and len(proper) == 5812 and proper == closure and bydim[1:8] == FV and bydim[0] == 1 and bydim[8] == 1,
    "Normaliz face lattice (.fac): %d rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; "
    "counts by dimension -1..7: %s; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets" % (nfac, bydim))
hasse = 0
byd = {}
for F, v, d in faces:
    byd.setdefault(d, []).append(v)
for d in range(0, 6):
    for v in byd.get(d, []):
        hasse += sum(1 for w in byd.get(d + 1, []) if v < w)
W["face_lattice_covering_relations_between_dims_0_to_6"] = hasse
info("face lattice: %d covering relations (face of dim d inside face of dim d+1, 0 <= d <= 5) among the nonempty proper faces" % hasse)
ridges = byd.get(5, [])
ok_ridge = all(sum(1 for f in facets if r <= f) == 2 for r in ridges)
out("F3", len(ridges) == 665 and ok_ridge, "ridges (faces of dimension 5): %d, each contained in exactly 2 facets" % len(ridges))

vV, vH = nmz_volume(tV), nmz_volume(tH)
out("V1", vV == VOL and vH == VOL, "'volume (lattice normalized)' printed by Normaliz: from V %s, from H %s (lattice Z^7 in m0..m6)" % (vV, vH))
lpV, lpH = nmz_lattice_points(nmz_text("normaliz_lattice_points_from_V")), nmz_lattice_points(nmz_text("normaliz_lattice_points_from_H"))
out("P1", lpV == NLP and lpH == NLP, "NumberLatticePoints: from V %s, from H %s" % (lpV, lpH))

# PY1: PyNormaliz 2.24 (Cone<mpz_class>), an additional cross-check of the normaliz CLI results above
pyp = os.path.join(OUT, "pynormaliz.json")
if os.path.exists(pyp):
    py = json.load(open(pyp))
    pV = [tuple(v[:7]) for v in py["ExtremeRays"]] if all(v[7] == 1 for v in py["ExtremeRays"]) else None
    pH = {canon_le([-c for c in h[:7]], h[7]) for h in py["SupportHyperplanes"]}
    okpy = (pV is not None and len(pV) == 79 and set(pV) == set(CV7) and len(py["SupportHyperplanes"]) == 128 and pH == CH7
            and py["Volume"] == str(VOL) and py["NumberLatticePoints"] == NLP and py["FVector"] == fvV)
    out("PY1", okpy, "PyNormaliz 2.24 Cone(polytope=V7): %s extreme rays [x,1] = the 79 vertices; %d support hyperplanes = the 128 inequalities; Volume %s; "
        "NumberLatticePoints %s; FVector %s = normaliz CLI f-vector %s" % (len(pV) if pV else None, len(py["SupportHyperplanes"]), py["Volume"], py["NumberLatticePoints"], py["FVector"], fvV))
else:
    out("PY1", False, "PyNormaliz output engines/outputs/pynormaliz.json missing")

se = nmz_series(nmz_text("normaliz_ehrhart_from_V"))
W["ehrhart"] = se
if se is None:
    out("S1", False, "Ehrhart series: not found in normaliz_ehrhart_from_V.out (run missing, timed out, or format differs)")
else:
    h = (se["numerator"] + [0] * 8)[:8]
    from math import comb
    def L_from_h(t):
        return sum(Fr(h[i]) * Fr(math.prod(t + 7 - i - j for j in range(7)), 5040) for i in range(8))   # C(t+7-i, 7) as a polynomial in t
    poly = [Fr(c, se["polynomial_common_denominator"]) for c in se["polynomial"]]
    Lp = lambda t: sum(c * Fr(t) ** k for k, c in enumerate(poly))
    same_poly = len(poly) <= 8 and all(L_from_h(t) == Lp(t) for t in range(-8, 9))   # degree <= 7: agreement at 17 points = identity
    ok = (se["denominator_factors"] == {1: 8} and len(se["numerator"]) <= 8 and all(x >= 0 for x in h) and h[0] == 1 and sum(h) == VOL
          and h[1] + 8 == NLP and h[7] == NINT and same_poly and Lp(1) == NLP and Lp(-1) == -NINT and Lp(0) == 1 and poly[7] * 5040 == VOL)
    W["h_star"] = h; W["ehrhart_polynomial_coefficients_times_5040"] = [str(c * 5040) for c in poly]
    out("S1", ok, "Ehrhart series: denominator %s (= (1-t)^8); h* = %s; sum = %d; h*_1 + 8 = %d; h*_7 = %d; Ehrhart polynomial printed by Normaliz = sum h*_i C(t+7-i,7) "
        "(checked at t = -8..8): %s; L(0) = %s, L(1) = %s, L(-1) = %s; 7! * leading coefficient = %s"
        % (se["denominator_factors"], h, sum(h), h[1] + 8, h[7], same_poly, Lp(0), Lp(1), Lp(-1), poly[7] * 5040 if len(poly) == 8 else None))
    info("L(t) * 5040 coefficients (t^0..t^7): %s" % [str(c * 5040) for c in poly])

orders = {k: nmz_group_order(nmz_text("normaliz_%s_automorphisms" % t), k) for k, t in
          (("combinatorial", "combinatorial"), ("Integral", "integral"), ("Rational", "rational"))}
out("A1", all(o == 1 for o in orders.values()), "Normaliz automorphism group orders: %s" % orders)
# colour refinement (1-dimensional Weisfeiler-Leman) on the bipartite vertex-facet graph
cv = [0] * 79; cf = [0] * 128
for _ in range(200):
    nf_ = [(cf[j], tuple(sorted(cv[i] for i in facets[j]))) for j in range(128)]
    m = {x: k for k, x in enumerate(sorted(set(nf_)))}; cf2 = [m[x] for x in nf_]
    nv_ = [(cv[i], tuple(sorted(cf2[j] for j in tight[i]))) for i in range(79)]
    m = {x: k for k, x in enumerate(sorted(set(nv_)))}; cv2 = [m[x] for x in nv_]
    if len(set(cv2)) == len(set(cv)) and len(set(cf2)) == len(set(cf)):
        break
    cv, cf = cv2, cf2
out("A2", len(set(cv)) == 79 and len(set(cf)) == 128,
    "colour refinement on the vertex-facet incidence: %d vertex classes of 79, %d facet classes of 128 -> every combinatorial automorphism is the identity" % (len(set(cv)), len(set(cf))))

ti = nmz_text("normaliz_idp_hilbert_basis")
if "Hilbert basis elements are of degree 1" in ti:
    idp = "IDP holds: Normaliz printed 'Hilbert basis elements are of degree 1' for the cone over P x {1}"
elif "Hilbert basis elements are not of degree 1" in ti:
    idp = "IDP fails: Normaliz printed 'Hilbert basis elements are not of degree 1' for the cone over P x {1}"
else:
    mp = os.path.join(HERE, "run_idp_metadata.json")
    if os.path.exists(mp):
        idp = "not determined: the Normaliz HilbertBasis run (engines/run_idp.py, no limits) ended without an answer (exit status: %s)" % json.load(open(mp))["exit_code"]
    else:
        idp = "pending: the IDP run (engines/run_idp.py, no time or memory limit) had not been run when this report was made; run_all.sh runs it next and then rebuilds every report"
W["IDP"] = idp
info("I1 INFO IDP (integer decomposition property): %s. Not a claim of this certificate; not used by any check." % idp)

nf = RES.count(False)
LINES.append("TOTAL: %d checks, %d PASS, %d FAIL" % (len(RES), len(RES) - nf, nf)); print(LINES[-1])
open(os.path.join(HERE, "verify_normaliz.txt"), "w").write("\n".join(LINES) + "\n")
json.dump(W, open(os.path.join(HERE, "verify_normaliz.json"), "w"))
sys.exit(1 if nf else 0)
