#!/usr/bin/env python3
# run_engines.py - step 2: runs the exact engines on inputs built only from core.json, keeps every raw output unchanged.
# Engines: lrsgmp (lrslib 7.3a, GMP only), lrs (lrslib 7.1 hybrid, cross-version comparison only), scdd_gmp (cddlib 0.94m GMP),
# pycddlib 3.0.2 (cdd.gmp: exact rationals), normaliz 3.10.2 (run with -B = BigInt, GMP integers),
# PyNormaliz 2.24 (Cone<mpz_class>: the long long variant is used only with CreateAsLongLong=True, which is not passed).
# Records for every run: command and arguments in order, UTC start/end, exit code, sha256 of every input and output file.
# Before any run, every translated inequality row is checked on vertex 0 (>= 0) and on the strict interior point (> 0).
# Usage (from this folder): python3 -I engines/run_engines.py
# No time limit and no memory limit on any engine run (timeout=None everywhere).
import json, os, sys, subprocess, hashlib, datetime, shutil, platform
from fractions import Fraction as Fr
import cdd, cdd.gmp
import PyNormaliz

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
IN = os.path.join(HERE, "inputs"); OUT = os.path.join(HERE, "outputs")
for d in (IN, OUT):
    os.makedirs(d, exist_ok=True)
core = json.load(open(os.path.join(ROOT, "core.json")))
V8 = core["vertices"]; H8 = core["inequalities_a_dot_m_le_b"]
V7 = [v[:7] for v in V8]
H7 = [([h["a"][k] - h["a"][7] for k in range(7)], h["b"] - 36 * h["a"][7]) for h in H8]
mstar8 = [Fr(p, q) for p, q in core["strict_interior_point"]["point"]]
mstar7 = mstar8[:7]
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
META = {"host": {"python": platform.python_version(), "machine": platform.machine(), "system": platform.platform()},
        "runs": [], "sign_checks": []}

def fail(msg):
    print("FAIL " + msg); sys.exit(1)

# ---------------- sign-convention checks (exact)
cdd_rows = [[b] + [-x for x in a] for a, b in H7]
nmz_rows = [[-x for x in a] + [b] for a, b in H7]
v0 = V7[0]
ok1 = all(r[0] + sum(c * x for c, x in zip(r[1:], v0)) >= 0 for r in cdd_rows) and all(r[0] + sum(c * x for c, x in zip(r[1:], mstar7)) > 0 for r in cdd_rows)
ok2 = all(sum(c * x for c, x in zip(r[:7], v0)) + r[7] >= 0 for r in nmz_rows) and all(sum(c * x for c, x in zip(r[:7], mstar7)) + r[7] > 0 for r in nmz_rows)
META["sign_checks"] = [
  {"engine": "cddlib/lrs", "row_form": "[b, -a0..-a6]", "vertex0_all_ge_0_and_mstar_all_gt_0": ok1},
  {"engine": "normaliz", "row_form": "[-a0..-a6, b]", "vertex0_all_ge_0_and_mstar_all_gt_0": ok2}]
if not (ok1 and ok2):
    fail("sign convention check")
print("sign checks: cdd/lrs rows %s, normaliz rows %s" % (ok1, ok2))

# ---------------- input files
def wr(name, text):
    p = os.path.join(IN, name); open(p, "w").write(text); return p
def hrep(name, rows, lin=None, opts=()):
    s = "%s\nH-representation\n" % name
    if lin: s += "linearity %d %s\n" % (len(lin), " ".join(map(str, lin)))
    s += "begin\n%d %d rational\n" % (len(rows), len(rows[0])) + "".join(" ".join(map(str, r)) + "\n" for r in rows) + "end\n"
    s += "".join(o + "\n" for o in opts)
    return s
def vrep(name, pts, opts=()):
    s = "%s\nV-representation\nbegin\n%d %d rational\n" % (name, len(pts), len(pts[0]) + 1)
    s += "".join("1 " + " ".join(map(str, p)) + "\n" for p in pts) + "end\n" + "".join(o + "\n" for o in opts)
    return s
files = {}
files["H7.ine"] = wr("H7.ine", hrep("convS_H7", cdd_rows))
files["V7.ext"] = wr("V7.ext", vrep("convS_V7", V7))
files["V7_volume.ext"] = wr("V7_volume.ext", vrep("convS_V7_volume", V7, ["volume"]))
h8 = [[h["b"]] + [-x for x in h["a"]] for h in H8]
files["H8_with_equality.ine"] = wr("H8_with_equality.ine", hrep("convS_H8_lin", h8 + [[-36] + [1] * 8], lin=[129]))
files["H8_without_equality.ine"] = wr("H8_without_equality.ine", hrep("convS_H8_nolin", h8))
# Theorem 4 system P (IDENTITY_36D7_FORMAL.md line 134), in (m0..m6), m7 = 36 - sum
P4 = []
for i in range(7): P4.append([0] + [1 if j == i else 0 for j in range(7)])          # m_i >= 0
P4.append([36] + [-1] * 7)                                                             # m7 >= 0
P4.append([6, -1] + [0] * 6)                                                           # m0 <= 6
for a_ in range(1, 7):
    for b_ in range(a_ + 1, 7):
        P4.append([-1] + [1 if j in (a_, b_) else 0 for j in range(7)])               # m_a + m_b >= 1
for k in range(1, 7):
    P4.append([6] + [-1 if j < k else (30 if j == k else 0) for j in range(7)])        # prefix - 30 m_k <= 6
files["P_theorem4.ine"] = wr("P_theorem4.ine", hrep("P_theorem4", P4))
# Normaliz: one goal group per run, so that a slow goal cannot hide or delay the others
nmzV = "amb_space 7\nvertices %d\n" % len(V7) + "".join(" ".join(map(str, v)) + " 1\n" for v in V7)
nmzH = "amb_space 7\ninhom_inequalities %d\n" % len(nmz_rows) + "".join(" ".join(map(str, r)) + "\n" for r in nmz_rows)
NMZ = [("normaliz_from_V", nmzV + "SupportHyperplanes\nExtremeRays\nVolume\nFVector\nIncidence\nFaceLattice\n", None),
       ("normaliz_from_H", nmzH + "ExtremeRays\nSupportHyperplanes\nVolume\nFVector\nIncidence\n", None),
       ("normaliz_lattice_points_from_V", nmzV + "NumberLatticePoints\n", None),
       ("normaliz_lattice_points_from_H", nmzH + "NumberLatticePoints\n", None),
       ("normaliz_combinatorial_automorphisms", nmzV + "CombinatorialAutomorphisms\n", None),
       ("normaliz_integral_automorphisms", nmzV + "Automorphisms\n", None),
       ("normaliz_rational_automorphisms", nmzV + "RationalAutomorphisms\n", None),
       ("normaliz_ehrhart_from_V", nmzV + "EhrhartSeries\n", None),   # no time limit
       ]
# The IDP run (HilbertBasis on 'polytope' input) is a separate step without any time or memory limit: engines/run_idp.py
for tag, txt, _ in NMZ:
    files[tag + ".in"] = wr(tag + ".in", txt)

# ---------------- runner
def run(tag, cmd, cwd, inputs, outputs, timeout=None, prefix=None):
    t0 = now()
    logp = os.path.join(OUT, tag + ".stdout.txt"); errp = os.path.join(OUT, tag + ".stderr.txt")
    with open(logp, "w") as fo, open(errp, "w") as fe:          # streamed to disk while the engine runs
        try:
            code = subprocess.run(cmd, cwd=cwd, stdout=fo, stderr=fe, timeout=timeout).returncode
        except subprocess.TimeoutExpired:
            code = "TIMEOUT after %ds (process killed; result not determined)" % timeout
    t1 = now()
    so = open(logp).read()
    if prefix:   # every file the engine wrote with this name prefix (listed after the run)
        outputs = list(outputs) + [os.path.join(OUT, q) for q in os.listdir(OUT) if q.startswith(prefix + ".")
                                   and not q.endswith((".stdout.txt", ".stderr.txt")) and os.path.join(OUT, q) not in inputs]
    outs = {os.path.relpath(p, ROOT): sha(p) for p in sorted(set(outputs)) if os.path.exists(p)}
    outs[os.path.relpath(logp, ROOT)] = sha(logp); outs[os.path.relpath(errp, ROOT)] = sha(errp)
    META["runs"].append({"tag": tag, "command": cmd, "cwd": os.path.relpath(cwd, ROOT), "start_utc": t0, "end_utc": t1, "exit_code": code,
                         "inputs_sha256": {os.path.relpath(p, ROOT): sha(p) for p in inputs},
                         "outputs_sha256": outs, "missing_outputs": [os.path.relpath(p, ROOT) for p in outputs if not os.path.exists(p)]})
    print("%-22s exit %s  %s -> %s" % (tag, code, t0, t1), flush=True)
    return code, so

def cp(src, dst):
    shutil.copy(os.path.join(IN, src), os.path.join(OUT, dst)); return os.path.join(OUT, dst)

# lrsgmp: output goes to stdout (also given as 2nd argument file)
for tag, f in (("lrsgmp_H7_to_V", "H7.ine"), ("lrsgmp_V7_to_H", "V7.ext"), ("lrsgmp_V7_volume", "V7_volume.ext"),
               ("lrsgmp_H8_with_equality", "H8_with_equality.ine"), ("lrsgmp_H8_without_equality", "H8_without_equality.ine"),
               ("lrsgmp_P_theorem4", "P_theorem4.ine")):
    o = os.path.join(OUT, tag + ".out")
    run(tag, ["lrsgmp", os.path.join(IN, f), o], ROOT, [os.path.join(IN, f)], [o])
o = os.path.join(OUT, "lrs71hybrid_H7_to_V.out")
run("lrs71hybrid_H7_to_V", ["lrs", os.path.join(IN, "H7.ine"), o], ROOT, [os.path.join(IN, "H7.ine")], [o])

# scdd_gmp writes <name>.ext / <name>.ine next to its input: run on copies inside outputs/
for tag, f, ext in (("scddgmp_H7_to_V", "H7.ine", ".ext"), ("scddgmp_V7_to_H", "V7.ext", ".ine"),
                    ("scddgmp_H8_with_equality", "H8_with_equality.ine", ".ext"), ("scddgmp_P_theorem4", "P_theorem4.ine", ".ext")):
    c = cp(f, tag + os.path.splitext(f)[1])
    o = os.path.splitext(c)[0] + ext
    run(tag, ["scdd_gmp", os.path.basename(c)], OUT, [c], [o], prefix=tag)

# ---------------- pycddlib (cdd.gmp, exact): H->V, V->H, canonicalize, adjacency, incidence, tangent-cone rays
t0 = now()
res = {}
mH = cdd.gmp.matrix_from_array(cdd_rows, rep_type=cdd.RepType.INEQUALITY)
polyH = cdd.gmp.polyhedron_from_matrix(mH)
G = cdd.gmp.copy_generators(polyH)
res["H_to_V_generators"] = [[str(x) for x in r] for r in G.array]
res["H_to_V_lin_set"] = sorted(G.lin_set)
res["H_to_V_generator_adjacency"] = [sorted(s) for s in cdd.gmp.copy_adjacency(polyH)]
res["H_to_V_generator_incidence"] = [sorted(s) for s in cdd.gmp.copy_incidence(polyH)]
mH2 = cdd.gmp.matrix_from_array(cdd_rows, rep_type=cdd.RepType.INEQUALITY)
lin_rm, red_rm, newpos = cdd.gmp.matrix_canonicalize(mH2)
res["canonicalize_H"] = {"implicit_linearities": sorted(lin_rm), "redundant_rows": sorted(red_rm), "rows_after": len(mH2.array)}
mV = cdd.gmp.matrix_from_array([[1] + v for v in V7], rep_type=cdd.RepType.GENERATOR)
polyV = cdd.gmp.polyhedron_from_matrix(mV)
Hout = cdd.gmp.copy_inequalities(polyV)
res["V_to_H_inequalities"] = [[str(x) for x in r] for r in Hout.array]
res["V_to_H_lin_set"] = sorted(Hout.lin_set)
mV2 = cdd.gmp.matrix_from_array([[1] + v for v in V7], rep_type=cdd.RepType.GENERATOR)
lin_v, red_v, _ = cdd.gmp.matrix_canonicalize(mV2)
res["canonicalize_V"] = {"redundant_points": sorted(red_v), "points_after": len(mV2.array)}
rays = []
for i, v in enumerate(V7):
    tight = [a for a, b in H7 if sum(x * y for x, y in zip(a, v)) == b]
    mc = cdd.gmp.matrix_from_array([[0] + [-x for x in a] for a in tight], rep_type=cdd.RepType.INEQUALITY)
    g = cdd.gmp.copy_generators(cdd.gmp.polyhedron_from_matrix(mc))
    rays.append({"vertex": i, "n_tight": len(tight), "lin_set": sorted(g.lin_set), "generators": [[str(x) for x in r] for r in g.array]})
res["tangent_cone_generators"] = rays
p4 = cdd.gmp.copy_generators(cdd.gmp.polyhedron_from_matrix(cdd.gmp.matrix_from_array(P4, rep_type=cdd.RepType.INEQUALITY)))
res["P_theorem4_generators"] = [[str(x) for x in r] for r in p4.array]
po = os.path.join(OUT, "pycddlib_gmp.json"); json.dump(res, open(po, "w"))
META["runs"].append({"tag": "pycddlib_gmp", "command": ["python3", "-I", "engines/run_engines.py", "(cdd.gmp calls: polyhedron_from_matrix, copy_generators, copy_inequalities, copy_adjacency, copy_incidence, matrix_canonicalize)"],
                     "cwd": ".", "start_utc": t0, "end_utc": now(), "exit_code": 0,
                     "inputs_sha256": {"core.json": sha(os.path.join(ROOT, "core.json"))}, "outputs_sha256": {os.path.relpath(po, ROOT): sha(po)}, "missing_outputs": []})
print("pycddlib_gmp done", flush=True)

# ---------------- PyNormaliz 2.24 (additional cross-check of the normaliz CLI): Cone(polytope=V7), default arithmetic mpz_class
t0 = now()
PC = PyNormaliz.Cone(polytope=[list(v) for v in V7])
pres = {"input": "Cone(polytope=V7) [79 points of Z^7, from core.json]",
        "SupportHyperplanes": PC.SupportHyperplanes(), "ExtremeRays": PC.ExtremeRays(),
        "Volume": str(PC.Volume()), "FVector": PC.FVector(), "NumberLatticePoints": PC.NumberLatticePoints()}
pres = json.loads(json.dumps(pres, default=str))
pn = os.path.join(OUT, "pynormaliz.json"); json.dump(pres, open(pn, "w"))
META["runs"].append({"tag": "pynormaliz", "command": ["python3", "-I", "engines/run_engines.py", "(PyNormaliz.Cone(polytope=V7): SupportHyperplanes, ExtremeRays, Volume, FVector, NumberLatticePoints)"],
                     "cwd": ".", "start_utc": t0, "end_utc": now(), "exit_code": 0,
                     "inputs_sha256": {"core.json": sha(os.path.join(ROOT, "core.json"))}, "outputs_sha256": {os.path.relpath(pn, ROOT): sha(pn)}, "missing_outputs": []})
print("pynormaliz done", flush=True)

# normaliz -B (BigInt) -c (verbose) -f (files); output in outputs/
for tag, _, to in NMZ:
    c = cp(tag + ".in", tag + ".in")
    run(tag, ["normaliz", "-B", "-c", "-f", "-x=4", tag], OUT, [c], [os.path.join(OUT, tag + ".out")], timeout=to, prefix=tag)


# ---------------- versions
def out_of(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True); return (r.stdout + r.stderr).strip()
    except Exception as e:
        return "ERROR %s" % e
def binsha(name):
    p = shutil.which(name); return {"path": p, "sha256": sha(p) if p else None}
lrsg = open(os.path.join(OUT, "lrsgmp_H7_to_V.out")).read()
META["engines"] = {
  "lrsgmp": dict(binsha("lrsgmp"), version_line=next((l for l in lrsg.splitlines() if "lrslib" in l), None),
                 arithmetic="GMP only (lrsgmp.h, gmp 6.3); built from lrslib-073a.tar.gz sha256 7fb16ad5c2b7380ef8deaecbfaf53599eef074fd225012aa431b76ee0bded6a6 with the official makefile target 'make lrsgmp'",
                 source_url="https://cgm.cs.mcgill.ca/~avis/C/lrslib/archive/lrslib-073a.tar.gz"),
  "lrs_7.1_hybrid": dict(binsha("lrs"), dpkg=out_of(["dpkg-query", "-W", "lrslib"]), arithmetic="hybrid 64-bit with overflow checking, then GMP; used only for a cross-version comparison"),
  "scdd_gmp": dict(binsha("scdd_gmp"), dpkg=out_of(["dpkg-query", "-W", "libcdd-tools"]), arithmetic="GMP rational ('compiled for GMP rational arithmetic')"),
  "pycddlib": {"version": out_of(["python3", "-c", "import importlib.metadata as m; print(m.version('pycddlib'))"]), "module": "cdd.gmp (Fraction arithmetic)"},
  "normaliz": dict(binsha("normaliz"), dpkg=out_of(["dpkg-query", "-W", "normaliz"]), version=out_of(["normaliz", "--version"]).splitlines()[0],
                   arithmetic="run with -B (--BigInt: 'directly use indefinite precision arithmetic'); linked to libgmp and libgmpxx"),
  "pynormaliz": {"version": out_of(["python3", "-c", "import importlib.metadata as m; print(m.version('PyNormaliz'))"]),
                 "module": "PyNormaliz.Cone -> PyNormaliz_cpp.NmzCone, Cone<mpz_class> (GMP); CreateAsLongLong not passed"},
  "gmp": out_of(["dpkg-query", "-W", "libgmp-dev"])}
# lrsgmp and scdd_gmp have no --help option: the attempt is recorded as is (each tries to open a file named '--help')
for nm in ("lrsgmp", "scdd_gmp"):
    r = subprocess.run([nm, "--help"], cwd=OUT, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    hp = os.path.join(OUT, nm + "_help_attempt.txt")
    open(hp, "w").write("command: %s --help\nexit: %s\n--- stdout\n%s\n--- stderr\n%s\n" % (nm, r.returncode, r.stdout, r.stderr))
lrs71 = open(os.path.join(OUT, "lrs71hybrid_H7_to_V.out")).read()
META["engines"]["lrs_7.1_hybrid"]["version_line"] = next((l for l in lrs71.splitlines() if "lrslib" in l), None)
open(os.path.join(OUT, "normaliz_help.txt"), "w").write(out_of(["normaliz", "--help"]))
open(os.path.join(OUT, "lrsgmp_version.txt"), "w").write(META["engines"]["lrsgmp"]["version_line"] or "")
META["help_files"] = {"engines/outputs/" + q: sha(os.path.join(OUT, q)) for q in ("normaliz_help.txt", "lrsgmp_help_attempt.txt", "scdd_gmp_help_attempt.txt")}
json.dump(META, open(os.path.join(HERE, "run_metadata.json"), "w"), indent=1)
bad = [r["tag"] for r in META["runs"] if r["exit_code"] != 0 or r["missing_outputs"]]
print("runs: %d ; runs with nonzero exit or missing output: %s" % (len(META["runs"]), bad or "none"))
