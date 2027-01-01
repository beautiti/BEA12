#!/usr/bin/env python3
# negative_controls.py - shows that verify.py rejects a damaged certificate.
# It writes damaged copies of certificate.json into a temporary folder, runs verify.py on each copy,
# and records which checks fail. A control passes when verify.py exits with code 1 and the expected check fails.
# certificate.json itself is not changed.
# Usage: python3 -I negative_controls.py
import json, os, subprocess, sys, tempfile, copy
HERE = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(HERE, "certificate.json")))

def m_fvector(c):  c["claimed"]["f_vector"][3] += 1
def m_drop_ineq(c): del c["inequalities_a_dot_m_le_b"][49]; c["claimed"]["n_facets"] = 127
def m_drop_edge(c): del c["edges"][0]; c["claimed"]["n_edges"] = 464
def m_drop_simplex(c): del c["triangulation_simplices"][0]; c["claimed"]["n_simplices"] = 2914
def m_volume(c):   c["claimed"]["normalized_volume"] += 1
def m_size_S(c):   c["claimed"]["size_S"] -= 1
def m_drop_vertex(c):
    k = len(c["vertices"]) - 1
    del c["vertices"][k]
    c["edges"] = [e for e in c["edges"] if k not in e]
    c["triangulation_simplices"] = [s for s in c["triangulation_simplices"] if k not in s]
    c["claimed"].update(n_vertices=k, n_edges=len(c["edges"]), n_simplices=len(c["triangulation_simplices"]))

CONTROLS = [
 ("N1", "f_vector[3] changed from 1775 to 1776", m_fvector, "F2"),
 ("N2", "inequality #50 deleted (claimed n_facets set to 127)", m_drop_ineq, "G5"),
 ("N3", "edge #1 deleted (claimed n_edges set to 464)", m_drop_edge, "G9"),
 ("N4", "simplex #1 deleted (claimed n_simplices set to 2914)", m_drop_simplex, "T2"),
 ("N5", "normalized_volume increased by 1", m_volume, "T2"),
 ("N6", "size_S decreased by 1", m_size_S, "S3"),
 ("N7", "vertex #79 deleted with its edges and simplices; all counts adjusted to match", m_drop_vertex, "G8"),
]
bad = 0
with tempfile.TemporaryDirectory() as td:
    for cid, desc, f, expect in CONTROLS:
        c = copy.deepcopy(base); f(c)
        p = os.path.join(td, cid + ".json"); json.dump(c, open(p, "w"))
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "verify.py"), p], capture_output=True, text=True)
        fails = [ln.split()[0] for ln in r.stdout.splitlines() if len(ln.split()) > 1 and ln.split()[1] == "FAIL"]
        ok = r.returncode == 1 and expect in fails
        bad += not ok
        print("%s %s  damage: %s | verify.py exit %d | failed checks: %s | expected %s among them"
              % (cid, "PASS" if ok else "FAIL", desc, r.returncode, ", ".join(fails), expect), flush=True)
print("TOTAL: %d controls, %d PASS, %d FAIL" % (len(CONTROLS), len(CONTROLS) - bad, bad))
sys.exit(1 if bad else 0)
