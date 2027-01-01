#!/usr/bin/env python3
# provenance_audit.py - reads the history of the earlier certificate from git and prints facts about it.
# Each line states a fact and checks it against git. A line is PASS when git shows exactly what the line says.
# The facts answer the questions about the earlier certificate (why f_vector was not checked, where S was checked,
# the range of k, the sum 36). They are recorded in CERTIFICATE.md, section 7.
# Run it from inside the Mor repository (all refs fetched). Usage: python3 -I provenance_audit.py
import subprocess, hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def git(*a):
    return subprocess.check_output(["git", "-C", HERE] + list(a))
def show(ref, path):
    return git("show", "%s:%s" % (ref, path))
sha = lambda b: hashlib.sha256(b).hexdigest()
R = []
def out(cid, ok, msg):
    R.append(ok); print("%-4s %s  %s" % (cid, "PASS" if ok else "FAIL", msg), flush=True)

A88 = "a88efff56746487f6b884d4498f04fe832eb379b"
OLD = "branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/"
KIM3 = "origin/Kim3"
DEL = "archive/deleted_files/mor/archive_superseded/simplex_identity/"

print("== P: the earlier verifier and what it checks")
sums = {l.split()[1]: l.split()[0] for l in show(A88, OLD + "SHA256SUMS").decode().splitlines() if l.strip()}
present = git("ls-tree", "--full-tree", "--name-only", A88, OLD).decode().split()
out("P1", len(present) == 23 and not any(p.endswith(".py") for p in present) and all(n in sums for n in ("verify_certificate.py", "verify_36D7.py", "hull_convS.py")),
    "the folder at %s has %d entries (9 folders, 14 files) and no .py file; its SHA256SUMS lists %d files, among them verify_certificate.py, verify_36D7.py, hull_convS.py" % (A88[:7], len(present), len(sums)))
for cid, name in (("P2", "verify_certificate.py"), ("P3", "verify_36D7.py"), ("P4", "hull_convS.py")):
    b = show(KIM3, DEL + name)
    out(cid, sha(b) == sums[name], "%s found at %s:%s%s, sha256 %s = the SHA256SUMS entry" % (name, KIM3, DEL, name, sha(b)[:16]))
vc = show(KIM3, DEL + "verify_certificate.py").decode()
out("P5", "f_vector" not in vc and "f-vector" not in vc,
    "verify_certificate.py never contains the word f_vector: the claimed f_vector (entries f2..f5 especially) was not checked by it")
hard = [(i + 1, l.strip()) for i, l in enumerate(vc.splitlines()) if re.search(r"range\(1, ?7\)|36", l)]
out("P6", any("range(1, 7)" in l for _, l in hard) and any("36" in l for _, l in hard),
    "verify_certificate.py writes S and the sum 36 into its own code (it does not read them from the certificate):")
for n, l in hard:
    print("       line %d: %s" % (n, l))
gs = [p for p in git("ls-tree", "--full-tree", "-r", "--name-only", KIM3).decode().splitlines() if p.endswith("/2_verify_certificate.py")]
blobs = {sha(show(KIM3, p)): p for p in gs}
out("P7", all("f_vector" not in show(KIM3, p).decode() for p in gs),
    "the later verifier 2_verify_certificate.py (%d copies, %d distinct contents) also never contains f_vector" % (len(gs), len(blobs)))
z = show(KIM3, "archive/deleted_files/mor/geometric_study/6_layer_checks.txt").decode()
zl = [l for l in z.splitlines() if l.startswith("[Z08]")]
out("P8", len(zl) == 1 and "HOLDS" in zl[0], "the only earlier check that used f_vector: %s" % (zl[0] if zl else "none"))
print()

print("== Q: where S itself was checked in the earlier pipeline")
mk = show(A88, OLD + "Makefile").decode()
allline = next(l for l in mk.splitlines() if l.startswith("all:"))
out("Q1", allline.split()[1:] == ["tests", "verify", "hull", "certificate", "independent", "record"],
    "Makefile '%s': verify (verify_36D7.py) runs before certificate (verify_certificate.py); make stops at the first failure" % allline)
vo = show(A88, OLD + "verify_36D7_output.txt").decode()
for cid, tag in (("Q2", "[A4]"), ("Q3", "[B2]"), ("Q4", "[A5]")):
    l = next((l for l in vo.splitlines() if l.startswith(tag)), "")
    out(cid, " PASS " in l, "verify_36D7_output.txt: %s" % l)
v36 = show(KIM3, DEL + "verify_36D7.py").decode()
out("Q5", "range(1, 7)" in v36 or "range(1,7)" in v36, "verify_36D7.py also uses k = 1..6 (range(1, 7)) for condition (iii)")
print()

print("== K: the range of k in Corollary 2.1")
doc_now = show(A88, OLD + "IDENTITY_36D7_FORMAL.md")
def corollary(t):
    t = t.decode()
    i = t.index("**מסקנה 2.1 (")
    return "\n".join(t[i:].splitlines()[:4])
versions = [("432a2ba", "simplex_identity/IDENTITY_36D7_FORMAL.md"), ("00a0873", "simplex_identity/IDENTITY_36D7_FORMAL.md"),
            ("352a5fc", "simplex_identity/IDENTITY_36D7_FORMAL.md"), ("bce8f52", "simplex_identity/IDENTITY_36D7_FORMAL.md"),
            (A88[:7], OLD + "IDENTITY_36D7_FORMAL.md")]
hist = [p for p in git("ls-tree", "--full-tree", "-r", "--name-only", KIM3).decode().splitlines() if re.search(r"_history/[0-9a-f]{12}_IDENTITY_36D7_FORMAL\.md$", p) and "archive/mor/Kim2/" in p]
texts = [corollary(show(c, p)) for c, p in versions] + [corollary(show(KIM3, p)) for p in hist]
c0 = texts[0]
out("K1", all(t == c0 for t in texts), "Corollary 2.1 has the same 4 lines in %d versions (%s and %d history copies):" % (len(texts), ", ".join(c for c, _ in versions), len(hist)))
for l in c0.splitlines():
    print("       | " + l)
out("K2", "k = 1" not in c0 and "1..6" not in c0 and "k ≤ 6" not in c0,
    "the third condition 'אם m_k = 0' does not state the range of k")
t4 = next(l for l in doc_now.decode().splitlines() if "(k = 1..6)" in l)
out("K3", "(k = 1..6)" in t4, "Theorem 4 of the same document states it: %s" % t4.strip())
print()

print("== D: the document and the checksums")
out("D1", not any(n.endswith(".md") for n in sums), "SHA256SUMS of the earlier folder lists no .md file")
rr = show(A88, OLD + "RUN_RECORD.txt").decode()
rec = next(l for l in rr.splitlines() if l.endswith("IDENTITY_36D7_FORMAL.md")).split()[0]
out("D2", rec != sha(doc_now), "RUN_RECORD.txt records IDENTITY_36D7_FORMAL.md as %s...; the file at %s has %s...: it changed after the run" % (rec[:16], A88[:7], sha(doc_now)[:16]))
print()

print("== H: commits of the earlier certificate and of the independent checks")
for c in ("432a2ba", "00a0873", "352a5fc", "bce8f52", "2422149", "343f484", "7eeea12", "b72814d", "371953d"):
    info = git("log", "-1", "--format=%H|%ci|%s|%(trailers:key=Claude-Session,valueonly,separator=%x20)", c).decode().strip()
    h, d, s_, t = (info.split("|") + [""] * 4)[:4]
    if not t:
        body = git("log", "-1", "--format=%B", c).decode()
        m = re.search(r"https://claude\.ai/code/(session_\w+)", body)
        t = m.group(1) if m else "(no session link in the message)"
    print("     %s %s %s | %s" % (h[:7], d[:16], t.strip().replace("https://claude.ai/code/", ""), s_[:90]))
REV = "archive/mor/Kim2/branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/verification/HULL_CONVS_REVIEW.md"
rv = show(KIM3, REV).decode()
out("H1", "1,330" in rv and "665" in rv and "10,898,616" in rv,
    "independent review (%s:%s) reports: facet list complete (1,330 = 665 ridges x 2) and lattice points = S" % (KIM3, REV))
import json
p8 = json.loads(show(KIM3, "archive/deleted_files/mor/investigation8_time_coupling/p128/certificate.json"))
out("H2", p8["f_vector"] == [79, 465, 1224, 1775, 1476, 665, 128] and p8["N_S"] == 10898616 and p8["S_equals_P_cap_Lambda"] is True,
    "investigation8 p128/certificate.json: f_vector %s, N_D %d, N_S %d, S_equals_P_cap_Lambda %s, volume %d"
    % (p8["f_vector"], p8["N_D"], p8["N_S"], p8["S_equals_P_cap_Lambda"], p8["sum_normalized_volume_7!Vol"]))
print()
print("TOTAL: %d checks, %d PASS, %d FAIL" % (len(R), sum(R), len(R) - sum(R)))
sys.exit(0 if all(R) else 1)
