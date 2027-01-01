#!/usr/bin/env python3
# verify_lrs_cdd.py ENGINE  (ENGINE = lrsgmp or cddgmp)
# Verifies the V <-> H correspondence from the raw outputs of one engine (not from the certificate's own lists):
#   V1  H -> V by the engine equals the 79 certificate vertices (no rays, no linearity)
#   H1  V -> H by the engine equals the 128 certificate inequalities (after common normalization: integer, gcd 1, a.x <= b)
#   R1  non-redundancy witness: on every engine facet, 7 affinely independent engine vertices (indices listed)
#   E1  edges: all 3,081 vertex pairs tested on the engine incidence (rank of common tight rows = 6 and no third vertex);
#       the edge set equals the 465 certificate edges; for cddgmp also the engine's own adjacency file (.ead)
#   F1  f_vector from the engine's incidence (closure of facet intersections, exact ranks), aligned to [f0..f6]
# plus engine-specific checks (volume, 8-dimensional run with and without the equality, Theorem 4 system P, tangent cones).
# Writes engines/verify_ENGINE.txt (report) and engines/verify_ENGINE.json (witnesses). Exit 1 on any FAIL.
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

ENG = sys.argv[1]
assert ENG in ("lrsgmp", "cddgmp")
core = load_core()
CV7 = [tuple(v[:7]) for v in core["vertices"]]
CH7 = {canon_le(a, b) for a, b in cert_H7(core)}
CE = {tuple(sorted(e)) for e in core["edges"]}
FV = [79, 465, 1224, 1775, 1476, 665, 128]
LINES = []; RES = []; W = {"engine": ENG}
def out(cid, ok, msg):
    RES.append(bool(ok)); LINES.append("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg)); print(LINES[-1], flush=True)
def info(msg):
    LINES.append("     " + msg); print(LINES[-1], flush=True)

if ENG == "lrsgmp":
    fH2V, fV2H = "lrsgmp_H7_to_V.out", "lrsgmp_V7_to_H.out"
else:
    fH2V, fV2H = "scddgmp_H7_to_V.ext", "scddgmp_V7_to_H.ine"
LINES.append("verify_lrs_cdd.py %s ; engine outputs: %s (sha256 %s), %s (sha256 %s)" % (ENG, fH2V, sha(os.path.join(OUT, fH2V)), fV2H, sha(os.path.join(OUT, fV2H))))
print(LINES[-1])

kind, lin, rows = parse_rep(os.path.join(OUT, fH2V))
pts = [tuple(r[1:]) for r in rows if r[0] == 1]; rays = [r for r in rows if r[0] == 0]
EV = [tuple(int(x) for x in p) if all(x.denominator == 1 for x in p) else p for p in pts]
out("V1", kind == "V" and not lin and not rays and len(EV) == 79 and set(EV) == set(CV7),
    "H->V: engine found %d vertices, %d rays, %d linearities; vertex set equal to the 79 certificate vertices" % (len(EV), len(rays), len(lin)))
kind2, lin2, rows2 = parse_rep(os.path.join(OUT, fV2H))
EH = [canon_le([-x for x in r[1:]], r[0]) for r in rows2]
out("H1", kind2 == "H" and not lin2 and len(EH) == 128 and len(set(EH)) == 128 and set(EH) == CH7,
    "V->H: engine found %d inequalities (%d distinct after normalization), %d linearities; set equal to the 128 certificate inequalities" % (len(EH), len(set(EH)), len(lin2)))

# incidence computed from the engine's own V and H
tight = [frozenset(j for j, (a, b) in enumerate(EH) if dot(a, p) == b) for p in EV]
facets = [frozenset(i for i, p in enumerate(EV) if dot(a, p) == b) for a, b in EH]
wit = []; okR = True
for j, F in enumerate(facets):
    chosen = []
    for i in sorted(F):
        if affine_rank([EV[k] for k in chosen + [i]]) == len(chosen):
            chosen.append(i)
        if len(chosen) == 7:
            break
    okR &= len(chosen) == 7 and affine_rank([EV[k] for k in chosen]) == 6
    wit.append({"facet": [list(EH[j][0]), EH[j][1]], "n_vertices_on_facet": len(F), "seven_affinely_independent_vertices": chosen})
W["non_redundancy_witness"] = wit
out("R1", okR and len(set(facets)) == 128,
    "non-redundancy: each of the 128 engine facets carries 7 affinely independent engine vertices (listed in verify_%s.json); facet vertex sets pairwise distinct" % ENG)

normals = [a for a, b in EH]
et = edge_test(len(EV), normals, tight)
edges = {(u, v) for (u, v), (nc, rk, th) in et.items() if rk == 6 and th == 0}
cert_idx = {p: i for i, p in enumerate(CV7)}
edges_c = {tuple(sorted((cert_idx[EV[u]], cert_idx[EV[v]]))) for u, v in edges}
W["edge_report"] = [{"pair_engine_index": [u, v], "pair_certificate_index": list(sorted((cert_idx[EV[u]], cert_idx[EV[v]]))),
                     "n_common_tight_rows": et[(u, v)][0], "rank_common_tight_rows": et[(u, v)][1]} for u, v in sorted(edges)]
nonedge_rank6 = sum(1 for k, (nc, rk, th) in et.items() if rk == 6 and th > 0)
out("E1", len(et) == 3081 and edges_c == CE and all(et[e][1] == 6 for e in edges),
    "all 3,081 pairs tested on the engine incidence: %d pairs have common tight rows of rank 6 and no third vertex; = the 465 certificate edges "
    "(pairs with rank 6 but a third vertex on all common rows: %d)" % (len(edges), nonedge_rank6))
if ENG == "cddgmp":
    ead = open(os.path.join(OUT, "scddgmp_H7_to_V.ead")).read().split("begin")[1].split("end")[0].strip().splitlines()
    adj = set()
    for line in ead[1:]:
        lhs, rhs = line.split(":"); i, k = lhs.split(); i = int(i) - 1; k = int(k); lst = [int(t) - 1 for t in rhs.split()]
        if k < 0:
            lst = [t for t in range(79) if t not in lst and t != i]
        for j in lst:
            adj.add(tuple(sorted((i, j))))
    adj_c = {tuple(sorted((cert_idx[EV[u]], cert_idx[EV[v]]))) for u, v in adj}
    out("E2", adj_c == CE, "cddlib's own adjacency output (scddgmp_H7_to_V.ead): %d adjacent vertex pairs = the 465 certificate edges" % len(adj))

fv, bydim, faces = f_vector_from_incidence(EV, facets)
out("F1", fv == FV, "f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: %s" % fv)
eu = sum((-1) ** k * x for k, x in enumerate(fv))
out("F2", eu == 2, "Euler-Poincare sanity check (necessary, not a proof): sum (-1)^k f_k = %d" % eu)

if ENG == "lrsgmp":
    txt = open(os.path.join(OUT, "lrsgmp_V7_volume.out")).read()
    vol = Fr(re.search(r"\*Volume=\s*(\S+)", txt).group(1))
    out("L1", vol * 5040 == 33693524850, "lrsgmp volume option: Volume = %s (Lebesgue, coordinates m0..m6); 7! * Volume = %s" % (vol, vol * 5040))
    k8, l8, r8 = parse_rep(os.path.join(OUT, "lrsgmp_H8_with_equality.out"))
    p8 = {tuple(int(x) for x in r[1:]) for r in r8 if r[0] == 1}
    out("L2", p8 == {tuple(v) for v in core["vertices"]} and not any(r[0] == 0 for r in r8),
        "8-dimensional input with the equality m0+...+m7 = 36 as 'linearity': %d vertices in R^8 = the certificate vertices, no rays" % len(p8))
    k0, l0, r0 = parse_rep(os.path.join(OUT, "lrsgmp_H8_without_equality.out"))
    line_dirs = [r for i, r in enumerate(r0, 1) if i in l0]
    out("L3", len(l0) == 1 and line_dirs and line_dirs[0][:8] == [0] * 8 and line_dirs[0][8] != 0,
        "8-dimensional input WITHOUT the equality: lrs reports a linearity (a whole line) in direction %s: the 128 rows alone do not bound m7" % [str(x) for x in (line_dirs[0][1:] if line_dirs else [])])
    k4, l4, r4 = parse_rep(os.path.join(OUT, "lrsgmp_P_theorem4.out"))
    pv = [r[1:] for r in r4 if r[0] == 1]; nonint = [p for p in pv if any(x.denominator != 1 for x in p)]
    out("L4", len(pv) == 276 and len(nonint) == 199,
        "Theorem 4 system P (IDENTITY_36D7_FORMAL.md line 134): %d vertices, %d non-integral -> P is not integral, P != conv(S)" % (len(pv), len(nonint)))
    W["P_theorem4_vertices"] = [[str(x) for x in p] for p in pv]
    k7, l7, r7 = parse_rep(os.path.join(OUT, "lrs71hybrid_H7_to_V.out"))
    p71 = {tuple(int(x) for x in r[1:]) for r in r7 if r[0] == 1}
    out("L5", p71 == set(CV7), "cross-version: lrs 7.1 (hybrid arithmetic) finds the same 79 vertices")
    BADOPT = ("maxcobases", "maxdepth", "maxoutput", "maxincidence", "truncate", "mindepth", "startingcobasis", "estimates", "printcobasis", "restart")
    runs = [("H7.ine", "lrsgmp_H7_to_V.out"), ("V7.ext", "lrsgmp_V7_to_H.out"), ("V7_volume.ext", "lrsgmp_V7_volume.out"), ("H8_with_equality.ine", "lrsgmp_H8_with_equality.out"),
            ("H8_without_equality.ine", "lrsgmp_H8_without_equality.out"), ("P_theorem4.ine", "lrsgmp_P_theorem4.out"), ("H7.ine", "lrs71hybrid_H7_to_V.out")]
    okt = True; det_ = []
    for fi, fo in runs:
        tin = open(os.path.join(HERE, "inputs", fi)).read().split("end", 1)[1].split()
        tout = open(os.path.join(OUT, fo)).read()
        good = not any(o in tin for o in BADOPT) and re.search(r"^end\s*$", tout, re.M) is not None and "*Totals:" in tout
        okt &= good; det_.append("%s: options after 'end' %s, Totals line present" % (fo, tin or "none"))
    out("L6", okt, "no truncation: no lrs input carries a truncation/limit option (%s); every lrs output has 'end' and a '*Totals:' line (complete reverse search). %s"
        % (", ".join(BADOPT), "; ".join(det_)))
else:
    pc = json.load(open(os.path.join(OUT, "pycddlib_gmp.json")))
    gens = {tuple(Fr(x) for x in r[1:]) for r in pc["H_to_V_generators"] if Fr(r[0]) == 1}
    out("C1", gens == {tuple(Fr(x) for x in p) for p in CV7} and not pc["H_to_V_lin_set"], "pycddlib cdd.gmp H->V: 79 generators = certificate vertices, no linearity")
    out("C2", pc["canonicalize_H"]["redundant_rows"] == [] and pc["canonicalize_H"]["implicit_linearities"] == [] and pc["canonicalize_H"]["rows_after"] == 128,
        "cdd.gmp matrix_canonicalize on the 128 rows: 0 redundant rows, 0 implicit linearities, 128 rows remain")
    out("C3", pc["canonicalize_V"]["redundant_points"] == [] and pc["canonicalize_V"]["points_after"] == 79,
        "cdd.gmp matrix_canonicalize on the 79 points: 0 redundant points (every point is a vertex)")
    tot = 0; okc = True
    for c in pc["tangent_cone_generators"]:
        rs = [r for r in c["generators"] if Fr(r[0]) == 0]
        okc &= not c["lin_set"] and len(rs) == len(c["generators"])
        tot += len(rs)
    out("C4", okc and tot == 930, "cdd.gmp tangent cones {d : a.d <= 0 for the tight rows} at the 79 vertices: pointed, %d extreme rays in total (= 2 x 465)" % tot)
    k8, l8, r8 = parse_rep(os.path.join(OUT, "scddgmp_H8_with_equality.ext"))
    p8 = {tuple(int(x) for x in r[1:]) for r in r8 if r[0] == 1}
    out("C5", p8 == {tuple(v) for v in core["vertices"]}, "scdd_gmp 8-dimensional input with the equality as linearity: %d vertices = the certificate vertices" % len(p8))
    k4, l4, r4 = parse_rep(os.path.join(OUT, "scddgmp_P_theorem4.ext"))
    pv = [r[1:] for r in r4 if r[0] == 1]; nonint = [p for p in pv if any(x.denominator != 1 for x in p)]
    out("C6", len(pv) == 276 and len(nonint) == 199, "Theorem 4 system P: %d vertices, %d non-integral (same as lrsgmp)" % (len(pv), len(nonint)))
    okd = True; det_ = []
    for tag, fo in (("scddgmp_H7_to_V", "scddgmp_H7_to_V.ext"), ("scddgmp_V7_to_H", "scddgmp_V7_to_H.ine"), ("scddgmp_H8_with_equality", "scddgmp_H8_with_equality.ext"),
                    ("scddgmp_P_theorem4", "scddgmp_P_theorem4.ext")):
        tout = open(os.path.join(OUT, fo)).read(); log = open(os.path.join(OUT, tag + ".stdout.txt")).read() + open(os.path.join(OUT, tag + ".stderr.txt")).read()
        good = re.search(r"^end\s*$", tout, re.M) is not None and "rational" in tout and not re.search(r"error|overflow|inconsisten", log, re.I)
        okd &= good; det_.append(fo)
    out("C7", okd, "complete runs: every scdd_gmp output (%s) has its begin..end block in 'rational' (GMP) format and the logs contain no error/overflow message" % ", ".join(det_))
    W["tangent_cone_rays"] = [{"vertex_engine_order": c["vertex"], "rays": [r[1:] for r in c["generators"]]} for c in pc["tangent_cone_generators"]]

nf = RES.count(False)
LINES.append("TOTAL: %d checks, %d PASS, %d FAIL" % (len(RES), len(RES) - nf, nf)); print(LINES[-1])
open(os.path.join(HERE, "verify_%s.txt" % ENG), "w").write("\n".join(LINES) + "\n")
json.dump(W, open(os.path.join(HERE, "verify_%s.json" % ENG), "w"))
sys.exit(1 if nf else 0)
