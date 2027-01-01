#!/usr/bin/env python3
# extras.py - the additional data requested for the certificate, each item checked exactly:
#   X1  the 930 extreme rays of the 79 tangent cones (cdd.gmp output): at every vertex v the rays correspond one-to-one to the
#       edges at v (ray = positive multiple of w - v for exactly one neighbour w) -> extras/tangent_cone_rays.json
#   X2  the 665 ridges (faces of dimension 5), each with its 2 facets (labels) -> extras/ridges.json
#   X3  the full face lattice: 5,812 nonempty proper faces (vertex indices, dimension, facets containing the face) and all
#       covering relations; taken from the Normaliz .fac file and compared with the closure of the certificate facets -> extras/face_lattice.json
#   X4  symmetry: Normaliz group orders (combinatorial / integral / rational), colour refinement, all 8! = 40,320 coordinate
#       permutations of (m0..m7) tested on the vertex set -> extras/symmetry.json
#   X5  the identifiers of the old verifier (verify_certificate.py, 25 identifiers in the source, 23 printed on success),
#       read from git, with the v2 checks that cover the same content -> extras/old_verifier_id_mapping.json
# Exit 1 on any FAIL.
import sys, os, json, itertools, subprocess, re
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engines"))
from common import *

core = load_core()
V8 = [tuple(v) for v in core["vertices"]]; V7 = [v[:7] for v in V8]
H7 = cert_H7(core); LAB = core["inequality_labels"]
CE = {tuple(sorted(e)) for e in core["edges"]}
idxH = {canon_le(a, b): j for j, (a, b) in enumerate(H7)}
facets = [frozenset(i for i, p in enumerate(V7) if dot(a, p) == b) for a, b in H7]
os.makedirs("extras", exist_ok=True)
LINES = []; RES = []
def out(cid, ok, msg):
    RES.append(bool(ok)); LINES.append("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg)); print(LINES[-1], flush=True)

# X1
pc = json.load(open(os.path.join(OUT, "pycddlib_gmp.json")))
nb = {i: set() for i in range(79)}
for u, v in CE:
    nb[u].add(v); nb[v].add(u)
X1 = []; ok1 = True; tot = 0
for c in pc["tangent_cone_generators"]:
    i = c["vertex"]; rays = [[Fr(x) for x in r[1:]] for r in c["generators"] if Fr(r[0]) == 0]
    match = []
    for r in rays:
        hits = []
        for w in nb[i]:
            d = [Fr(x - y) for x, y in zip(V7[w], V7[i])]
            k = next(t for t in range(7) if r[t] != 0) if any(r) else None
            if k is not None and d[k] != 0 and d[k] / r[k] > 0 and all(d[t] == d[k] / r[k] * r[t] for t in range(7)):
                hits.append((w, d[k] / r[k]))
        ok1 &= len(hits) == 1
        match.append({"ray": [str(x) for x in r], "neighbour": hits[0][0] if len(hits) == 1 else None, "w_minus_v_over_ray": str(hits[0][1]) if len(hits) == 1 else None})
    ok1 &= len(rays) == len(nb[i]) and {m["neighbour"] for m in match} == nb[i] and not c["lin_set"]
    tot += len(rays)
    X1.append({"vertex": i, "vertex_m": list(V8[i]), "n_tight_facets": c["n_tight"], "rays": match})
json.dump({"description": "extreme rays of the tangent cone {d : a.d <= 0 for the facets tight at v} at each vertex v (cdd.gmp, exact); coordinates m0..m6; "
           "each ray is a positive multiple of w - v for exactly one neighbour w (edge {v, w})", "n_rays_total": tot, "per_vertex": X1},
          open("extras/tangent_cone_rays.json", "w"), indent=0)
out("X1", ok1 and tot == 930, "tangent cones: %d extreme rays in total; at every vertex they match the edges at that vertex one-to-one (ray = positive multiple of w - v)" % tot)

# X3 (and X2 from it)
EVn = [tuple(r[:7]) for r in nmz_matrix(nmz_text("normaliz_from_V"), r"vertices of polyhedron")]
EHn = [canon_le([-c for c in h[:7]], h[7]) for h in nmz_matrix(nmz_text("normaliz_from_V"), r"support hyperplanes of polyhedron \(homogenized\)")]
vmap = [V7.index(p) for p in EVn]; hmap = [idxH[h] for h in EHn]
fac = open(os.path.join(OUT, "normaliz_from_V.fac")).read().split()
nfac = int(fac[0]); faces = []
for k in range(nfac):
    bits, codim = fac[2 + 2 * k], int(fac[3 + 2 * k])
    Fs = frozenset(hmap[j] for j in range(128) if bits[j] == "1")
    vs = frozenset(range(79)) if not Fs else frozenset.intersection(*[facets[j] for j in Fs])
    d = affine_rank([V7[i] for i in sorted(vs)]) if vs else -1
    if 0 <= d <= 6:
        faces.append({"dim": d, "codim_normaliz": codim, "vertices": sorted(vs), "facets": sorted(Fs)})
faces.sort(key=lambda f: (f["dim"], f["vertices"]))
okd = all(f["dim"] == 7 - f["codim_normaliz"] for f in faces)
for f in faces:   # each face's facet list must be exactly the facets containing its vertex set
    okd &= f["facets"] == sorted(j for j in range(128) if set(f["vertices"]) <= facets[j])
vsets = [frozenset(f["vertices"]) for f in faces]
pos = {s: k for k, s in enumerate(vsets)}
cover = []
for k, f in enumerate(faces):
    if f["dim"] < 6:
        for g in range(len(faces)):
            if faces[g]["dim"] == f["dim"] + 1 and vsets[k] < vsets[g]:
                cover.append([k, g])
fv = [sum(1 for f in faces if f["dim"] == d) for d in range(7)]
okc = set(vsets) == face_closure(facets) and len(faces) == 5812
json.dump({"description": "all nonempty proper faces of conv(S) (from Normaliz FaceLattice, re-derived exactly): vertex indices refer to the certificate vertex list, "
           "facet indices to the certificate inequality list (labels in inequality_labels); covering = [i, j] with face i of dimension d inside face j of dimension d+1",
           "f_vector_f0_to_f6": fv, "n_faces": len(faces), "faces": faces, "covering_relations": cover,
           "facet_labels": LAB}, open("extras/face_lattice.json", "w"))
out("X3", okd and okc and fv == [79, 465, 1224, 1775, 1476, 665, 128],
    "face lattice: %d faces, f = %s, each with its exact vertex set and facet set; = closure of the certificate facets; %d covering relations" % (len(faces), fv, len(cover)))
ridges = [{"vertices": f["vertices"], "facets": f["facets"], "facet_labels": [LAB[j] for j in f["facets"]]} for f in faces if f["dim"] == 5]
json.dump({"description": "the 665 ridges (faces of dimension 5) of conv(S); each lies in exactly 2 facets", "n_ridges": len(ridges), "ridges": ridges},
          open("extras/ridges.json", "w"), indent=0)
out("X2", len(ridges) == 665 and all(len(r["facets"]) == 2 for r in ridges), "ridges: %d, each in exactly 2 facets (labels listed)" % len(ridges))

# X4
orders = {k: nmz_group_order(nmz_text("normaliz_%s_automorphisms" % t), k) for k, t in
          (("combinatorial", "combinatorial"), ("Integral", "integral"), ("Rational", "rational"))}
Vset = set(V8)
perms = [p for p in itertools.permutations(range(8)) if all(tuple(v[p[i]] for i in range(8)) in Vset for v in V8)]
vn = json.load(open("engines/verify_normaliz.json")) if os.path.exists("engines/verify_normaliz.json") else {}
json.dump({"normaliz_group_orders": orders,
           "normaliz_note": "Normaliz prints '(possibly approximation if very large)' after every order; the order here is 1",
           "colour_refinement": "see engines/verify_normaliz.txt check A2: 79 vertex classes and 128 facet classes -> trivial combinatorial group",
           "coordinate_permutations_of_m0_to_m7_preserving_the_vertex_set": [list(p) for p in perms],
           "conclusion": "every affine bijection of aff(S) mapping S onto S maps conv(S) onto itself and induces a combinatorial automorphism; "
                         "that group is trivial, so the map fixes all 79 vertices, which affinely span aff(S): it is the identity. "
                         "So the only symmetry (affine, hence also lattice or coordinate permutation) preserving S is the identity."},
          open("extras/symmetry.json", "w"), indent=1)
out("X4", all(o == 1 for o in orders.values()) and perms == [tuple(range(8))],
    "symmetry: Normaliz orders %s; of the 40,320 coordinate permutations of (m0..m7) only the identity preserves the vertex set" % orders)

# X5
# needs the objects of origin/Kim3 locally: git fetch origin Kim3
def gshow(rev, path):
    return subprocess.run(["git", "show", "%s:%s" % (rev, path)], capture_output=True, text=True).stdout
SRC_REV = "247bfde71ad9e0c6a02551d63d028cd565e06407"   # origin/Kim3
SRC = "archive/deleted_files/mor/archive_superseded/simplex_identity/verify_certificate.py"
OUTREV = "a88efff56746487f6b884d4498f04fe832eb379b"
OUTP = "branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/verify_certificate_output.txt"
src = gshow(SRC_REV, SRC); outp = gshow(OUTREV, OUTP)
ids_src = []
for n, l in enumerate(src.splitlines(), 1):
    for m in re.finditer(r'ok\("([A-Z]\d)"', l):
        ids_src.append((m.group(1), n, l.strip()))
printed = re.findall(r"^\[([A-Z]\d)\] PASS", outp, re.M)
cover_v2 = {"Z0": "certificate.json.sha256 + SHA256SUMS", "Z1": "verify_independent (integer data)", "Z2": "verify_independent (counts, no duplicates)",
            "Z3": "verify_independent (vertices in 36*Delta_7)", "A1": "verify_independent (V subset of S)", "A2": "verify_independent (every vertex satisfies every inequality)",
            "A3": "R1 in verify_lrsgmp / verify_cddgmp / verify_normaliz", "A4": "verify_independent (rank 7 at every vertex) + V1/N2 in the three engines",
            "B1": "verify_lrsgmp V1 (+ L5 lrs 7.1)", "B2": "verify_cddgmp V1, C1", "B3": "verify_cddgmp E2 + E1 in all three engines",
            "C0": "verify_cddgmp C4 (pointed tangent cones)", "C1": "verify_cddgmp C4 + extras X1", "C2": "extras X1 (rays = edge directions)",
            "C3": "E1 in all three engines (edge test on all 3,081 pairs)", "C4": "E1 in all three engines", "C5": "E1 in all three engines + extras X1",
            "T0": "triangulation_witnesses T1", "T1": "triangulation_witnesses T2", "T2": "triangulation_witnesses T4", "T3": "triangulation_witnesses T6",
            "T4": "triangulation_witnesses T3 + lrsgmp L1 + normaliz V1", "L1": "integrality_report I2-I5", "N1": "verify_normaliz V1, P1", "N2": "verify_normaliz S1"}
rows = []
for i in sorted({x[0] for x in ids_src}, key=lambda s: [x[0] for x in ids_src].index(s)):
    ls = [(n, t) for k, n, t in ids_src if k == i]
    silent = all((" if " in t and "else None" in t) or t.startswith("if ") or t.startswith("ok(\"%s\", False" % i) for n, t in ls)
    const_true = any(t.startswith('ok("%s", True' % i) for n, t in ls)
    rows.append({"id": i, "source_lines": [n for n, t in ls], "printed_as_PASS_in_old_output": i in printed,
                 "printed_only_on_failure": silent, "PASS_line_uses_constant_True": const_true, "covered_in_v2_by": cover_v2.get(i)})
json.dump({"source": {"verifier": "%s @ %s" % (SRC, SRC_REV), "output": "%s @ %s" % (OUTP, OUTREV)},
           "n_identifiers_in_source": len(rows), "n_identifiers_printed_as_PASS": len(printed), "printed_ids": printed, "identifiers": rows},
          open("extras/old_verifier_id_mapping.json", "w"), indent=1)
silent_ids = [r["id"] for r in rows if not r["printed_as_PASS_in_old_output"]]
out("X5", len(rows) == 25 and len(printed) == 23 and silent_ids == ["C0", "C3"] and all(r["covered_in_v2_by"] for r in rows),
    "old verifier: %d identifiers in the source, %d printed as PASS; not printed: %s (printed only on failure); PASS line with constant True: %s"
    % (len(rows), len(printed), silent_ids, [r["id"] for r in rows if r["PASS_line_uses_constant_True"]]))

nf = RES.count(False)
LINES.append("TOTAL: %d checks, %d PASS, %d FAIL" % (len(RES), len(RES) - nf, nf)); print(LINES[-1])
open("extras/extras_report.txt", "w").write("\n".join(LINES) + "\n")
sys.exit(1 if nf else 0)
