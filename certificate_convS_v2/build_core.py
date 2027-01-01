#!/usr/bin/env python3
# build_core.py - step 1 of the v2 certificate: writes core.json.
# Reads the original certificate from git at a fixed commit (sha256 checked) and adds everything the original left implicit:
# definitions of D, Phi and S (k = 1..6), conventions, dimensions, projection matrix, the equation as data,
# a family label for every inequality (each matched exactly to a closed formula), the vertex-facet incidence,
# and a strict interior point. All arithmetic is integer or Fraction. No engine is used here.
# Usage (from certificate_convS_v2/): python3 -I build_core.py
import json, hashlib, subprocess, sys, itertools, math
from fractions import Fraction as Fr

SRC_COMMIT = "a88efff56746487f6b884d4498f04fe832eb379b"
SRC_PATH = "branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/certificates/convS_certificate.json"
SRC_SHA = "6138ff19a4cb80291fac9398f105ed1ca8a610616e2118522b652cca7c1e2f7d"
raw = subprocess.check_output(["git", "show", SRC_COMMIT + ":" + SRC_PATH])
if hashlib.sha256(raw).hexdigest() != SRC_SHA:
    sys.exit("FAIL source sha256 mismatch")
old = json.loads(raw)
V = old["vertices"]; H = old["inequalities_a_dot_m_le_b"]; E = old["edges"]; T = old["triangulation_simplices"]
dot = lambda a, m: sum(x * y for x, y in zip(a, m))

# ---- closed formulas for the 5 inequality families (8 coefficients, a7 = 0)
def ineq(coef7, b):
    return {"a": list(coef7) + [0], "b": b}
fam = []
fam.append(("F0", "m0 >= 0", ineq([-1, 0, 0, 0, 0, 0, 0], 0)))
for r in range(1, 7):
    for I in itertools.combinations(range(1, 7), r):
        c = [0] * 7
        for i in I: c[i] = -1
        fam.append(("FI%s" % "".join(map(str, I)), "sum_{i in I} m_i >= |I|-1, I = {%s}" % ",".join(map(str, I)), ineq(c, -(len(I) - 1))))
for r in range(0, 6):
    for J in itertools.combinations(range(2, 7), r):
        c = [1, 0, 0, 0, 0, 0, 0]
        for i in J: c[i] = -(i - 1)
        fam.append(("FJ%s" % ("".join(map(str, J)) or "-"), "m0 - sum_{i in J}(i-1) m_i <= 6 - sum_{i in J}(i-1), J = {%s}" % ",".join(map(str, J)),
                    ineq(c, 6 - sum(i - 1 for i in J))))
for k in range(2, 7):
    rest = list(range(k + 1, 7))
    for r in range(0, len(rest) + 1):
        for J in itertools.combinations(rest, r):
            c = [1 if i < k else 0 for i in range(7)]
            c[k] = -(23 + k)
            for i in J: c[i] = -(23 + i)
            fam.append(("FK%d_%s" % (k, "".join(map(str, J)) or "-"),
                        "m0+...+m_(k-1) - (23+k) m_k - sum_{i in J}(23+i) m_i <= 6 - sum_{i in J}(23+i), k = %d, J = {%s}" % (k, ",".join(map(str, J))),
                        ineq(c, 6 - sum(23 + i for i in J))))
fam.append(("FSUM", "m0+...+m6 <= 36 (with the equation: m7 >= 0)", ineq([1] * 7, 36)))
assert len(fam) == 128
key = lambda h: (tuple(h["a"]), h["b"])
fmap = {key(h): (lab, txt) for lab, txt, h in fam}
labels = []
for h in H:
    if key(h) not in fmap:
        sys.exit("FAIL an inequality matches no family formula: %s" % h)
    labels.append(fmap[key(h)])
if len(set(l for l, _ in labels)) != 128:
    sys.exit("FAIL family labels not one-to-one")

incidence = [[i for i, v in enumerate(V) if dot(h["a"], v) == h["b"]] for h in H]
mstar = [Fr(sum(v[k] for v in V), len(V)) for k in range(8)]
assert sum(mstar) == 36 and all(dot(h["a"], mstar) < h["b"] for h in H)

core = {
 "spec_version": "convS-certificate-v2",
 "title": "conv(S): convex hull of the state set S; all definitions, conventions and witnesses inside this file",
 "source_of_geometric_data": {"commit": SRC_COMMIT, "path": SRC_PATH, "sha256": SRC_SHA,
     "copied_unchanged": ["vertices", "inequalities_a_dot_m_le_b", "edges", "triangulation_simplices"]},
 "conventions": {
   "inequality_convention": "each row {a, b} means a . m <= b (a has 8 integer entries for m0..m7)",
   "equality_convention": "each row {a, b} of 'equalities' means a . m = b",
   "engine_translation": {
     "cddlib_and_lrs": "H-representation row [b, -a0, ..., -a6] means b + (-a) . x >= 0 (x = (m0..m6)); V-representation row [1, x0, ..., x6] is a point",
     "normaliz": "inhom_inequalities row [-a0, ..., -a6, b] means (-a) . x + b >= 0; vertices row [x0, ..., x6, 1]",
     "checked_by": "engines/run_engines.py checks every translated row on one vertex and on the strict interior point before running"},
   "f_vector_convention": "f_vector = [f0, ..., f6]: number of faces of dimension 0..6 of the 7-dimensional polytope; the empty face (dim -1) and the polytope itself (dim 7) are NOT included",
   "the_numbers_36_and_37": {
     "37": "range of the values: x1..x6 in {1..37}; y7 <= 37; m7 = 37 - y7 (source: IDENTITY_36D7_FORMAL.md @ a88efff, lines 39 and 43)",
     "36_in_sum": "m0 + ... + m7 = 36: telescoping (y1 - 1) + (y7 - y1) + (37 - y7) = 36 (source: same document, line 72). 36 is the edge length of the simplex 36*Delta_7",
     "36_in_C(36,5)": "when C is one of the x_i (C = v <= 7), the other 5 values of x are chosen from the 36 values of {1..37} other than v (source of the formula: same document, line 108; the wording '36 = 37 without v' is this certificate's own explanation, checked by direct count 2,638,944 = 7*C(36,5))"}},
 "dimensions": {
   "ambient_dim": 8, "intrinsic_dim": 7,
   "affine_hull": "{m in R^8 : m0 + ... + m7 = 36}",
   "projection_matrix": [[1 if j == i else 0 for j in range(8)] for i in range(7)],
   "projection": "pi(m0, ..., m7) = (m0, ..., m6)",
   "lift": "pi^-1(x0, ..., x6) = (x0, ..., x6, 36 - (x0 + ... + x6))",
   "unimodularity": "the direction lattice {m in Z^8 : sum m = 0} has basis e_i - e_7 (i = 0..6); pi maps it to e_0..e_6, a 7x7 matrix with det 1. pi is a bijection from {m in Z^8 : sum m = 36} onto Z^7 with integer inverse (the lift), so lattice-point counts and normalized volume are preserved",
   "lattice": "Z^7 in the coordinates (m0..m6)",
   "normalized_volume": "7! times the Lebesgue volume in the coordinates (m0..m6)"},
 "state_set_definition": {
   "D": "all pairs (x, C): x = (x1..x6) integers, 1 <= x1 < x2 < ... < x6 <= 37; C integer, 1 <= C <= 7; C may equal one of the x_i",
   "y": "y1 <= ... <= y7: the seven numbers x1..x6, C in non-decreasing order (a value occurring twice is written twice)",
   "Phi": "m0 = y1 - 1 ; m_k = y_(k+1) - y_k for k = 1..6 ; m7 = 37 - y7",
   "S": "S = Phi(D)",
   "characterization": {"text": "a lattice point m of 36*Delta_7 is in S iff (i) m0 <= 6 ; (ii) at most one of m1..m6 is 0 ; (iii) for every k in {1..6} with m_k = 0: m0 + ... + m_(k-1) <= 6",
                        "k_range": [1, 6], "m7_equal_0_allowed": True,
                        "reason_k_stops_at_6": "a repeated value of y is y_k = y_(k+1), i.e. m_k = 0 for some k in 1..6; m7 = 37 - y7 is not a difference of two y values"},
   "size_formula": "|S| = C(37,7) - C(30,7) + 7*C(36,5) = 10295472 - 2035800 + 2638944 = 10898616",
   "size_formula_parts": {"all_y_distinct": "C(37,7) - C(30,7) = 8259672", "one_repeated_value_v_le_7": "7*C(36,5) = 2638944"},
   "m7_equal_0": "(C(36,6) - C(29,6)) + 7*C(35,4) = 1472772 + 366520 = 1839292 points of S have m7 = 0 (y7 = 37)",
   "if_condition_iii_were_applied_to_k_equal_7": "9059324 = 10898616 - 1839292 (wrong: it would remove every point with m7 = 0)"},
 "equalities": [{"a": [1] * 8, "b": 36}],
 "inequalities_a_dot_m_le_b": H,
 "inequality_labels": [{"index": i, "label": l, "formula": t} for i, (l, t) in enumerate(labels)],
 "inequality_families": {"F0": 1, "FI": 63, "FJ": 32, "FK": 31, "FSUM": 1},
 "vertices": V,
 "edges": E,
 "triangulation_simplices": T,
 "vertex_facet_incidence": incidence,
 "strict_interior_point": {"point": [[q.numerator, q.denominator] for q in mstar],
                           "meaning": "m* = centroid of the 79 vertices, each coordinate p/q; sum = 36 and a . m* < b for all 128 rows"}}
json.dump(core, open("core.json", "w"), indent=1)
print("core.json written: 128 inequalities matched to closed family formulas (F0 1, FI 63, FJ 32, FK 31, FSUM 1); incidence; m* strict")
