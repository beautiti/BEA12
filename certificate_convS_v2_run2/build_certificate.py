#!/usr/bin/env python3
# build_certificate.py - last build step: certificate.json = core.json (definitions, conventions, data, labels, incidence, m*)
#   + machine-readable family rules + 'claimed' values + metadata of every engine run + sha256 of every script and witness file.
# Reads: core.json, engines/run_metadata.json, engines/verify_*.json/.txt, triangulation_witnesses.json, integrality_report.json, extras/*.
# Writes certificate.json and certificate.json.sha256. Every claimed value is re-checked by verify_independent.py from certificate.json alone
# and by the engine reports; this script only assembles.
import json, os, sys, hashlib, datetime, glob, re, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python3 -I leaves the script folder off sys.path
from fractions import Fraction as Fr
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
J = lambda p: json.load(open(p))
cert = J("core.json")
md = J("engines/run_metadata.json"); vn = J("engines/verify_normaliz.json"); tw = J("triangulation_witnesses.json"); ir = J("integrality_report.json")
sym = J("extras/symmetry.json")

cert["inequality_family_rules"] = {
 "note": "every row has a7 = 0; a = (a0..a7), row means a . m <= b; the label of row j is inequality_labels[j].label",
 "F0":   {"label": "F0", "a": "a0 = -1, all other a_i = 0", "b": "0", "count": 1},
 "FI":   {"label": "FI followed by the digits of I in increasing order", "index_set": "I = nonempty subset of {1..6}",
          "a": "a_i = -1 for i in I, all other a_i = 0", "b": "-(|I| - 1)", "count": 63},
 "FJ":   {"label": "FJ followed by the digits of J in increasing order, or 'FJ-' for J empty", "index_set": "J = subset of {2..6} with |J| <= 5",
          "a": "a0 = 1, a_i = -(i - 1) for i in J, all other a_i = 0", "b": "6 - sum_{i in J} (i - 1)", "count": 32},
 "FK":   {"label": "FK<k>_ followed by the digits of J in increasing order, or 'FK<k>_-' for J empty", "index_set": "k in {2..6}, J = subset of {k+1..6}",
          "a": "a_i = 1 for 0 <= i < k, a_k = -(23 + k), a_i = -(23 + i) for i in J, all other a_i = 0", "b": "6 - sum_{i in J} (23 + i)", "count": 31},
 "FSUM": {"label": "FSUM", "a": "a_i = 1 for i = 0..6, a7 = 0", "b": "36", "count": 1, "meaning": "with the equality: m7 >= 0"}}

se = vn.get("ehrhart")
L5040 = vn.get("ehrhart_polynomial_coefficients_times_5040")
cert["claimed"] = {
 "n_vertices": 79, "n_edges": 465, "n_facets": 128,
 "f_vector": [79, 465, 1224, 1775, 1476, 665, 128], "f_vector_convention": "[f0..f6]; empty face and the polytope not included",
 "n_nonempty_proper_faces": 5812, "n_ridges": 665, "n_tangent_cone_extreme_rays": 930,
 "lattice_points": 10898616, "lattice_points_equal_S": True, "n_interior_lattice_points": 4688720,
 "normalized_volume": 33693524850, "normalized_volume_lattice": "Z^7 in (m0..m6)",
 "vol_ratio_vs_36Delta7": "5615587475/13060694016", "vol_ratio_definition": "normalized_volume / 36^7 (36^7 = 78364164096), reduced",
 "n_simplices": 2915, "triangulation_type": tw["type"], "triangulation_lifting_weights": tw["lifting_weights"],
 "n_unimodular_simplices": tw["n_unimodular_simplices"], "triangulation_is_unimodular": False,
 "max_abs_det": max(abs(int(d)) for d in tw["determinants"]),
 "h_star": vn.get("h_star"), "h_star_source": "Normaliz 3.10.2 -B EhrhartSeries (engines/outputs/normaliz_ehrhart_from_V.out)",
 "ehrhart_polynomial": {"coefficients_t0_to_t7_times_5040": L5040, "common_denominator": 5040} if L5040 else None,
 "is_simple": False, "is_simple_witness": {"min_facets_per_vertex": 11, "max_facets_per_vertex": 64},
 "is_simplicial": False, "is_simplicial_witness": {"n_facets_with_more_than_7_vertices": 121, "max_vertices_per_facet": 57},
 "automorphism_group_order": {"combinatorial": 1, "integral": 1, "rational": 1}, "symmetry_preserving_S": "identity only",
 "IDP": ir.get("IDP"), "IDP_definition": ir.get("IDP_definition"),
 "P_theorem4_equals_convS": False, "P_theorem4": "276 vertices, 199 of them non-integral (lrsgmp and cddlib GMP)"}

# ---- fields required by section 4 of the specification (USER_SPEC_verbatim.md)
cert["canonical_projection"] = {"formula": "m7 = 36 - (m0 + ... + m6); work in x = (m0..m6) in Z^7",
  "matrix": cert["dimensions"]["projection_matrix"], "sign_convention": "a_dot_m_le_b",
  "row_in_7_coordinates": "a'_k = a_k - a_7 (k = 0..6), b' = b - 36 a_7 (here a_7 = 0, so a' = a[0..6], b' = b)",
  "canonicalization": "a row (a', b') is scaled to integers and divided by gcd(a'_0, ..., a'_6, b') (positive factor only, the direction of <= is kept); two rows are equal iff their canonical forms are equal; a point is canonical as its integer coordinates (m0..m6)"}
ir_by_k = ir.get("size_S_by_k")
cert["state_set_definition"]["size_by_k"] = {
  "formula": "|S| = [C(37,7) - C(30,7)] + sum_{k=1..6} N_k,  N_k = sum_{v=1..7} C(v-1, k-1) * C(37-v, 6-k) (points of S with m_k = 0: repeated value v = y_k = y_(k+1) <= 7)",
  "no_zero_among_m1_to_m6": 8259672, "N_k": {"1": 1731009, "2": 733467, "3": 157962, "4": 15862, "5": 637, "6": 7}, "sum_N_k": 2638944,
  "checked_against_enumeration": ir_by_k}
tri_w = [str(-(100 ** (78 - i))) for i in range(79)]
cert["triangulation_lifting_weights"] = {"weights": tri_w, "formula": "w_i = -100^(78-i), i = 0..78 (certificate vertex order)",
  "meaning": "lift vertex i to height w_i; the 2915 simplices are exactly the lower facets of the lifted point set (triangulation_witnesses T8)",
  "ridge_pairing": tw["ridges"], "covering_degree_at_generic_points": tw["covering_degree_at_generic_points"]}
cert["ehrhart_h_star_vector"] = {"h_star": vn.get("h_star"), "source": "Normaliz 3.10.2 -B, EhrhartSeries, engines/outputs/normaliz_ehrhart_from_V.out",
  "n_interior_lattice_points_of_P": ir.get("interior_lattice_points"), "h_star_7_equals_interior": (vn.get("h_star") or [None] * 8)[7] == ir.get("interior_lattice_points")}
att = []
for r in md["runs"]:
    eng = r["tag"].split("_")[0]
    e = {"lrsgmp": "lrsgmp", "lrs71hybrid": "lrs_7.1_hybrid", "scddgmp": "scdd_gmp", "pycddlib": "pycddlib", "pynormaliz": "pynormaliz", "normaliz": "normaliz"}[eng]
    info = md["engines"][e]
    att.append({"run": r["tag"], "engine": e, "version": info.get("version_line") or info.get("version") or info.get("dpkg"),
                "binary_sha256": info.get("sha256"), "arithmetic": info.get("arithmetic") or info.get("module"),
                "exact_GMP": e != "lrs_7.1_hybrid", "command": r["command"], "start_utc": r["start_utc"], "end_utc": r["end_utc"], "exit_code": r["exit_code"],
                "inputs_sha256": r["inputs_sha256"], "outputs_sha256": r["outputs_sha256"]})
ip = "engines/run_idp_metadata.json"
if os.path.exists(ip):
    r = J(ip); info = md["engines"]["normaliz"]
    att.append({"run": r["tag"], "engine": "normaliz", "version": info.get("version"), "binary_sha256": info.get("sha256"), "arithmetic": info.get("arithmetic"),
                "exact_GMP": True, "command": r["command"], "start_utc": r["start_utc"], "end_utc": r["end_utc"], "exit_code": r["exit_code"],
                "limits": r["limits"], "wall_seconds": r["wall_seconds"], "peak_resident_memory_kB_measured": r["peak_resident_memory_kB_measured"],
                "inputs_sha256": r["inputs_sha256"], "outputs_sha256": r["outputs_sha256"]})
cert["engine_attestations"] = att
import claim_map
cert["claim_to_check_map"] = {"reports": {k: {"file": v[0], "source": v[1]} for k, v in claim_map.REPORTS.items()},
  "claims": [{"id": c["id"], "statement": c["statement"], "checks": c["checks"]} for c in claim_map.CLAIMS + claim_map.EXTRA],
  "rule": "every claim has at least one check and every check identifier in every report belongs to a claim (enforced by build_report.py)"}

files = sorted(set(glob.glob("*.py") + glob.glob("engines/*.py") + glob.glob("engines/verify_*") + glob.glob("*.txt") + glob.glob("*.json")
                   + glob.glob("extras/*") + glob.glob("*.md") + ["engines/run_metadata.json"] + glob.glob("engines/run_idp_metadata.json"))
               - {"certificate.json", "verification_report.json", "verification_report.md", "verify_independent.txt", "negative_controls.txt"})
# not listed (they are produced from certificate.json, after it): verify_independent.txt, negative_controls.txt, verification_report.*, SHA256SUMS
reports = {}
for p in sorted(glob.glob("engines/verify_*.txt") + ["triangulation_witnesses.txt", "integrality_report.txt", "extras/extras_report.txt"]):
    t = open(p).read(); m = re.search(r"TOTAL: (\d+) checks, (\d+) PASS, (\d+) FAIL", t)
    reports[p] = {"sha256": sha(p), "total": m.group(0) if m else None}
cert["metadata"] = {
 "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
 "engines": md["engines"], "runs_in_order": md["runs"], "sign_checks": md["sign_checks"], "host": md["host"], "help_files": md.get("help_files"),
 "engine_notes": {
   "lrs_cdd_f_vector": "lrs and cddlib do not compute f-vectors; in their reports the f-vector is derived from the incidence each engine output (exact face closure)",
   "normaliz_f_vector": "Normaliz prints 9 numbers [1, f0, ..., f6, 1] (empty face first, polytope last); alignment read from its output (verify_normaliz F1)",
   "normaliz_IsIntegrallyClosed": "not used: it concerns the monoid generated by the input vectors, not IDP of the polytope (Normaliz manual 3.10.2, section 5.2.15)",
   "euler": "the Euler-Poincare relation is reported only as a necessary sanity check, never as a proof"},
 "reports": reports,
 "files_sha256": {p: sha(p) for p in files}}
json.dump(cert, open("certificate.json", "w"), indent=1)
json.loads(open("certificate.json").read())     # parses back
open("certificate.json.sha256", "w").write("%s  certificate.json\n" % sha("certificate.json"))
print("certificate.json written; sha256", sha("certificate.json"))
