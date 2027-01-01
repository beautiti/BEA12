# build_certificate.py - builds certificate.json for conv(S) as a self-contained file.
# Source of the geometric data (vertices, inequalities, edges, triangulation): the earlier certificate,
# read from git at a fixed commit, never from a working copy:
#   commit a88efff56746487f6b884d4498f04fe832eb379b
#   path   branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/certificates/convS_certificate.json
#   sha256 6138ff19a4cb80291fac9398f105ed1ca8a610616e2118522b652cca7c1e2f7d
# The script copies those four lists unchanged. It adds what the earlier file left implicit: the definitions of D, Phi and S,
# the index range of k, the equation sum m = 36 as data, and every numeric claim that verify.py checks.
# Usage (repository root): python3 -I certificate_convS_closed/build_certificate.py
import json, hashlib, subprocess, sys
SRC_COMMIT = "a88efff56746487f6b884d4498f04fe832eb379b"
SRC_PATH = "branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/certificates/convS_certificate.json"
SRC_SHA = "6138ff19a4cb80291fac9398f105ed1ca8a610616e2118522b652cca7c1e2f7d"
raw = subprocess.check_output(["git", "show", SRC_COMMIT + ":" + SRC_PATH])
got = hashlib.sha256(raw).hexdigest()
if got != SRC_SHA:
    sys.exit("source sha256 mismatch: %s" % got)
old = json.loads(raw)

cert = {
 "title": "conv(S): the convex hull of the state set S, with all definitions inside this file",
 "source_of_geometric_data": {"commit": SRC_COMMIT, "path": SRC_PATH, "sha256": SRC_SHA,
   "copied_unchanged": ["vertices", "inequalities_a_dot_m_le_b", "edges", "triangulation_simplices"]},
 "definitions": {
  "D": "the set of all pairs (x, C): x = (x1, ..., x6) are integers with 1 <= x1 < x2 < ... < x6 <= 37 ; C is an integer with 1 <= C <= 7. C may be equal to one of the x_i.",
  "y": "y = (y1, ..., y7): the seven numbers x1, ..., x6, C written in non-decreasing order (a value that occurs twice is written twice).",
  "Phi": "Phi(x, C) = m = (m0, ..., m7) with m0 = y1 - 1 ; m_k = y_(k+1) - y_k for k = 1, ..., 6 ; m7 = 37 - y7.",
  "S": "S = Phi(D) = { Phi(x, C) : (x, C) in D }, the set of all values of Phi.",
  "lattice_points_of_36_Delta_7": "all m in Z^8 with m_i >= 0 for i = 0..7 and m0 + ... + m7 = 36.",
  "characterization_of_S": "A lattice point m of 36*Delta_7 is in S if and only if all three hold: (i) m0 <= 6 ; (ii) among m1, ..., m6 at most one equals 0 ; (iii) for every k in {1, 2, 3, 4, 5, 6} with m_k = 0: m0 + ... + m_(k-1) <= 6. The index k ranges over 1..6 only; m7 = 0 is allowed with no further condition.",
  "conv(S)": "the convex hull of S in R^8: all convex combinations of points of S.",
  "P_H": "{ m in R^8 : every equation a.m = b of 'equations_a_dot_m_eq_b' holds and every inequality a.m <= b of 'inequalities_a_dot_m_le_b' holds }.",
  "coordinates_for_volume": "points are written in the 7 coordinates (m0, ..., m6); m7 = 36 - (m0 + ... + m6). This map is a bijection between {m in Z^8 : sum m = 36} and Z^7.",
  "normalized_volume": "7! times the Lebesgue volume of conv(S) written in the coordinates (m0, ..., m6).",
  "vertex_index": "a vertex is named by its position (0..78) in the list 'vertices'; 'edges' and 'triangulation_simplices' use these positions.",
  "f_vector": "f_d = number of faces of conv(S) of dimension d, for d = 0..6 (f_0 = vertices, f_1 = edges, f_6 = facets)."
 },
 "equations_a_dot_m_eq_b": [{"a": [1, 1, 1, 1, 1, 1, 1, 1], "b": 36}],
 "inequalities_a_dot_m_le_b": old["inequalities_a_dot_m_le_b"],
 "vertices": old["vertices"],
 "edges": old["edges"],
 "triangulation_simplices": old["triangulation_simplices"],
 "claimed": {
  "size_D": 16273488,
  "size_S": 10898616,
  "lattice_points_of_36_Delta_7": 32224114,
  "size_S_with_m7_equal_0": 1839292,
  "size_if_condition_iii_also_applied_to_k_equal_7": 9059324,
  "n_vertices": 79,
  "n_facets": 128,
  "n_edges": 465,
  "f_vector": [79, 465, 1224, 1775, 1476, 665, 128],
  "n_faces_dim_0_to_6": 5812,
  "n_tangent_cone_rays": 930,
  "n_simplices": 2915,
  "lattice_points": 10898616,
  "normalized_volume": 33693524850
 }
}
for k in ("vertices", "inequalities_a_dot_m_le_b", "edges", "triangulation_simplices"):
    assert cert[k] == old[k]
for k in ("f_vector", "lattice_points", "n_edges", "n_facets", "n_vertices", "normalized_volume"):
    assert cert["claimed"][k] == old["claimed"][k], k

# one list element per line, so that every vertex / inequality / edge / simplex has its own line number
def dump(o, ind=0):
    p = " " * ind
    if isinstance(o, dict):
        items = ['%s "%s": %s' % (p + " ", k, dump(v, ind + 1).lstrip()) for k, v in o.items()]
        return p + "{\n" + ",\n".join(items) + "\n" + p + "}"
    if isinstance(o, list) and o and isinstance(o[0], (list, dict)):
        return p + "[\n" + ",\n".join(p + "  " + json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in o) + "\n" + p + "]"
    return p + json.dumps(o, ensure_ascii=False)
text = dump(cert) + "\n"
assert json.loads(text) == cert
open("certificate_convS_closed/certificate.json", "w").write(text)
h = hashlib.sha256(text.encode()).hexdigest()
open("certificate_convS_closed/certificate.json.sha256", "w").write(h + "  certificate.json\n")
print("source sha256 %s (matches)" % got)
print("certificate.json written: %d lines, sha256 %s" % (text.count("\n"), h))
