#!/usr/bin/env python3
# compare_with_old.py - compares certificate.json with the earlier certificate, field by field.
# The earlier certificate is read from git at a fixed commit. Run it from inside the Mor repository.
# Usage: python3 -I compare_with_old.py
import json, hashlib, subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
COMMIT = "a88efff56746487f6b884d4498f04fe832eb379b"
PATH = "branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/certificates/convS_certificate.json"
g = lambda *a: subprocess.check_output(["git", "-C", HERE] + list(a))
raw = g("show", COMMIT + ":" + PATH)
old = json.loads(raw); new = json.load(open(os.path.join(HERE, "certificate.json")))
side = g("show", COMMIT + ":" + PATH + ".sha256").decode().split()[0]
R = []
def out(cid, ok, msg):
    R.append(ok); print("%-3s %s  %s" % (cid, "PASS" if ok else "FAIL", msg))
print("old certificate: %s @ %s" % (PATH, COMMIT))
h = hashlib.sha256(raw).hexdigest()
out("O1", h == side == "6138ff19a4cb80291fac9398f105ed1ca8a610616e2118522b652cca7c1e2f7d",
    "old file: %d bytes, %d line(s), sha256 %s = its .sha256 file" % (len(raw), raw.count(b"\n") + (not raw.endswith(b"\n")), h))
out("O2", sorted(old) == ["claimed", "edges", "inequalities_a_dot_m_le_b", "object", "triangulation_simplices", "vertices"],
    "old keys: %s" % ", ".join(sorted(old)))
for i, k in enumerate(["vertices", "inequalities_a_dot_m_le_b", "edges", "triangulation_simplices"]):
    out("O%d" % (3 + i), old[k] == new[k], "%s: %d entries, identical in order and content" % (k, len(old[k])))
same = all(new["claimed"][k] == v for k, v in old["claimed"].items())
out("O7", same, "every old claimed value is repeated unchanged: %s" % json.dumps(old["claimed"]))
added = sorted(set(new["claimed"]) - set(old["claimed"]))
print("     claimed values added in the new file: %s" % ", ".join(added))
print("     old 'object' text (kept as text only): %s" % old["object"])
print("     the new file replaces 'object' by: definitions (%s), equations_a_dot_m_eq_b %s, source_of_geometric_data"
      % (", ".join(new["definitions"]), json.dumps(new["equations_a_dot_m_eq_b"])))
print("TOTAL: %d checks, %d PASS, %d FAIL" % (len(R), sum(R), len(R) - sum(R)))
sys.exit(0 if all(R) else 1)
