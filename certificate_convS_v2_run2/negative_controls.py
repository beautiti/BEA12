#!/usr/bin/env python3
# negative_controls.py - shows that the checks can fail: each corrupted copy must be rejected.
#   Part A: 12 corrupted copies of certificate.json, each run through verify_independent.py (separate process, own temp folder):
#           every copy must end with exit code 1 and at least one FAIL line, and no Python traceback (a crash is not a rejection).
#   Part B: corrupted engine inputs run through the real engines, compared with the same normalization as the engine reports:
#           lrsgmp (one row removed), scdd_gmp (one vertex removed), Normaliz -B (one vertex replaced): each comparison must fail.
# Writes negative_controls.txt. Exit 1 if any corruption is NOT rejected.
import sys, os, json, copy, subprocess, tempfile, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engines"))
from common import *

HERE = os.path.dirname(os.path.abspath(__file__))
C0 = json.load(open(os.path.join(HERE, "certificate.json")))
LINES = []; RES = []
def out(cid, ok, msg):
    RES.append(bool(ok)); LINES.append("%-5s %s  %s" % (cid, "PASS" if ok else "FAIL", msg)); print(LINES[-1], flush=True)

def mut(f):
    c = copy.deepcopy(C0); f(c); return c
def drop_row(c, j):
    del c["inequalities_a_dot_m_le_b"][j]; del c["inequality_labels"][j]; del c["vertex_facet_incidence"][j]
def add_row(c):
    c["inequalities_a_dot_m_le_b"].append({"a": [1, 0, 0, 0, 0, 0, 0, 0], "b": 7})
    c["inequality_labels"].append({"index": 128, "label": "F0", "formula": "m0 <= 7 (corruption)"}); c["vertex_facet_incidence"].append([])
cases = [
 ("NC01", "vertex 0 replaced by (1,1,1,1,1,1,1,29), a point of S that is not a vertex", lambda c: c["vertices"].__setitem__(0, [1, 1, 1, 1, 1, 1, 1, 29])),
 ("NC02", "last inequality deleted (with its label and incidence row)", lambda c: drop_row(c, 127)),
 ("NC03", "redundant inequality m0 <= 7 added", add_row),
 ("NC04", "right-hand side of inequality 5 increased by 1", lambda c: c["inequalities_a_dot_m_le_b"][5].__setitem__("b", c["inequalities_a_dot_m_le_b"][5]["b"] + 1)),
 ("NC05", "one edge removed", lambda c: c["edges"].pop()),
 ("NC06", "edge [0, 78] replaced by a non-edge", lambda c: c["edges"].__setitem__(0, next([u, w] for u in range(79) for w in range(u + 1, 79) if [u, w] not in c["edges"]))),
 ("NC07", "one simplex removed from the triangulation", lambda c: c["triangulation_simplices"].pop()),
 ("NC08", "claimed lattice_points + 1", lambda c: c["claimed"].__setitem__("lattice_points", c["claimed"]["lattice_points"] + 1)),
 ("NC09", "claimed h*: h*_7 - 1 and h*_6 + 1 (sum unchanged)", lambda c: c["claimed"].__setitem__("h_star", c["claimed"]["h_star"][:6] + [c["claimed"]["h_star"][6] + 1, c["claimed"]["h_star"][7] - 1])),
 ("NC10", "characterization k_range [1, 7] instead of [1, 6]", lambda c: c["state_set_definition"]["characterization"].__setitem__("k_range", [1, 7])),
 ("NC11", "claimed f_vector f3 + 1", lambda c: c["claimed"]["f_vector"].__setitem__(3, c["claimed"]["f_vector"][3] + 1)),
 ("NC12", "claimed normalized_volume + 1", lambda c: c["claimed"].__setitem__("normalized_volume", c["claimed"]["normalized_volume"] + 1)),
]
for cid, desc, f in cases:
    d = tempfile.mkdtemp()
    p = os.path.join(d, "certificate.json"); json.dump(mut(f), open(p, "w"))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "verify_independent.py"), p], cwd=d, capture_output=True, text=True)
    fails = [l.split()[0] for l in r.stdout.splitlines() if " FAIL " in l]
    crash = "Traceback" in r.stderr
    out(cid, r.returncode == 1 and fails and not crash, "%s -> verify_independent exit %d, failed checks %s%s" % (desc, r.returncode, fails, " (CRASH)" if crash else ""))
    shutil.rmtree(d)

core = load_core()
V7 = [v[:7] for v in core["vertices"]]; H7 = cert_H7(core); CH7 = {canon_le(a, b) for a, b in H7}
tmp = tempfile.mkdtemp()
rows = [[b] + [-x for x in a] for a, b in H7][1:]
open(os.path.join(tmp, "h.ine"), "w").write("h\nH-representation\nbegin\n%d 8 rational\n" % len(rows) + "".join(" ".join(map(str, r)) + "\n" for r in rows) + "end\n")
subprocess.run(["lrsgmp", "h.ine", "h.out"], cwd=tmp, capture_output=True)
k, l, R = parse_rep(os.path.join(tmp, "h.out"))
pts = {tuple(r[1:]) for r in R if r[0] == 1}; rays = [r for r in R if r[0] == 0]
same = pts == {tuple(Fr(x) for x in v) for v in V7} and not rays
out("EN1", not same, "lrsgmp on the 127 rows without row 0 (m0 >= 0): %d vertices, %d rays -> comparison with the 79 certificate vertices fails as it must" % (len(pts), len(rays)))
pv = V7[1:]
open(os.path.join(tmp, "vneg.ext"), "w").write("v\nV-representation\nbegin\n%d 8 rational\n" % len(pv) + "".join("1 " + " ".join(map(str, p)) + "\n" for p in pv) + "end\n")
# scdd_gmp names its output from the input name; for a one-letter base name (v.ext) it writes v.ext.ine (seen in a test run), so a longer name is used
subprocess.run(["scdd_gmp", "vneg.ext"], cwd=tmp, capture_output=True)
k, l, R = parse_rep(os.path.join(tmp, "vneg.ine"))
EH = {canon_le([-x for x in r[1:]], r[0]) for r in R}
out("EN2", EH != CH7, "scdd_gmp on the 78 vertices without vertex 0: %d inequalities -> comparison with the 128 certificate inequalities fails as it must" % len(EH))
pv = [[1, 1, 1, 1, 1, 1, 1]] + V7[1:]
open(os.path.join(tmp, "n.in"), "w").write("amb_space 7\nvertices %d\n" % len(pv) + "".join(" ".join(map(str, p)) + " 1\n" for p in pv) + "SupportHyperplanes\nVolume\n")
subprocess.run(["normaliz", "-B", "-f", "-x=4", "n"], cwd=tmp, capture_output=True)
txt = open(os.path.join(tmp, "n.out")).read()
Hn = nmz_matrix(txt, r"support hyperplanes of polyhedron \(homogenized\)"); vol = nmz_volume(txt)
EHn = {canon_le([-c for c in h[:7]], h[7]) for h in Hn}
out("EN3", EHn != CH7 and vol != 33693524850, "Normaliz -B with vertex 0 replaced by (1,1,1,1,1,1,1): %d hyperplanes, volume %s -> both comparisons fail as they must" % (len(EHn), vol))
shutil.rmtree(tmp)

nf = RES.count(False)
LINES.append("TOTAL: %d corruptions, %d rejected, %d NOT rejected" % (len(RES), len(RES) - nf, nf)); print(LINES[-1])
open(os.path.join(HERE, "negative_controls.txt"), "w").write("\n".join(LINES) + "\n")
sys.exit(1 if nf else 0)
