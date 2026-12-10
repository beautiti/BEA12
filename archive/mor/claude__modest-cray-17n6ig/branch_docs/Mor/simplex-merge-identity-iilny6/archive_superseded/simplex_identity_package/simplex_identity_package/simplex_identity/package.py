# package.py - builds simplex_identity_package.zip from the COMMITTED state, containing only code that ran to completion
# (with its outputs), the data, and the documents. Code that never ran or does not run is excluded and listed in MANIFEST.md.
# Usage (repository root, after committing):  python3 -I simplex_identity/package.py
import subprocess, hashlib, zipfile, io, sys, datetime
head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
dirty = subprocess.run(["git", "status", "--porcelain", "simplex_identity"], capture_output=True, text=True).stdout.strip()
if dirty: sys.exit("uncommitted changes in simplex_identity - commit first:\n" + dirty)
files = subprocess.run(["git", "ls-files", "simplex_identity", "R1/data/jspreadsheet.xlsx"], capture_output=True, text=True).stdout.split()
EXCLUDE = {
 "simplex_identity/session_scripts/verify_identity.py": "does not run (exit 1, IndentationError); its results are recomputed by verify_36D7.py A1-A6",
 "simplex_identity/RUN_RECORD.txt": "stale: 7 of 9 recorded hashes no longer match the files",
 "simplex_identity/rejected/time_layer_S11.SHA256SUMS": "stale: refers to version 3338a79 and to paths that moved",
 "simplex_identity/docker_ca/.gitkeep": "empty placeholder",
}
NEVER_RAN = {".github/workflows/simplex_identity_reproduce.yml": "never run (requires a manual trigger on GitHub)"}
STATUS = [
 ("simplex_identity/verify_36D7.py", "ran: host (make all, 2422149) and clean container (8e408aa), exit 0, 23 PASS", "verify_36D7_output.txt"),
 ("simplex_identity/hull_convS.py", "ran: host and container, exit 0, 19 PASS", "hull_convS_output.txt, certificates/"),
 ("simplex_identity/verify_certificate.py", "ran: host and container, exit 0, 23 PASS", "verify_certificate_output.txt"),
 ("simplex_identity/independent_check.py", "ran: host and container, exit 0, 11 PASS", "independent_check_output.txt"),
 ("simplex_identity/tests/test_analogues.py", "ran: host and container (make all), passed", "(stdout in reproduction_container_outputs/container.log)"),
 ("simplex_identity/time_layer_v2/time_layer_v2.py", "ran: host (202ea09; live foreground run 14:35:46-14:38:42) and container, exit 0", "time_layer_v2/report.txt, states.csv, transitions.csv"),
 ("simplex_identity/time_layer_v3/time_layer_v3.py", "ran: exit 0 (82.6 s); exact algebraic/geometric section 4 (no statistics)", "time_layer_v3/report.txt, states.csv, transitions.csv"),
 ("simplex_identity/time_layer_v4/time_layer_v4.py", "ran: exit 0 (342.9 s); owner's text read word by word: lattice metric, carrier faces, placing triangulation, face-transition relation, hull containment/intersection, integer separations, cones, decision without added conditions", "time_layer_v4/report.txt, states.csv, transitions.csv, face_transitions.csv"),
 ("simplex_identity/time_layer_v5/time_layer_v5.py", "ran: exit 0 (514 s, commit 9409a24); owner's final decisions: Radon size condition (n >= 8, aff dim 7; n >= k+2 for faces; >= 8 points per exclusive item), 4-block consistency for non-hereditary findings", "time_layer_v5/report.txt, states.csv, transitions.csv, face_transitions.csv"),
 ("simplex_identity/compare_reproduction.py", "ran: host vs container comparison", "REPRODUCTION_REPORT.md"),
 ("simplex_identity/claims_check/verify_claims.py", "ran: exit 0, 37 claims, 36 MATCH, 1 MISMATCH (claim 9.5 was false)", "claims_check/verify_claims_output.txt"),
 ("simplex_identity/session_scripts/verify_data.py", "ran from the repo copy, exit 0", "session_scripts/outputs/verify_data.output.txt"),
 ("simplex_identity/session_scripts/metric_checks.py", "ran from the repo copy, exit 0", "session_scripts/outputs/metric_checks.output.txt"),
 ("simplex_identity/session_scripts/sym.py", "ran from the repo copy, exit 0", "session_scripts/outputs/sym.output.txt"),
 ("simplex_identity/session_scripts/run_*.sh", "ran as launchers in the session (scratchpad paths)", "time_layer_v2/report.txt, reproduction_container_outputs/container.log"),
 ("simplex_identity/Makefile", "ran: make all, exit 0 (host and container)", "SHA256SUMS"),
 ("simplex_identity/Dockerfile", "built and ran the full pipeline, exit 0", "reproduction_container_outputs/"),
 ("simplex_identity/package.py", "ran: produced this archive", "simplex_identity_package.zip"),
 ("simplex_identity/rejected/time_layer_S11.py", "RAN BUT REJECTED by the data owner (version 76b9a9b, exit 0, 6c25567)", "rejected/time_layer_S11_output.txt, *.csv"),
 ("simplex_identity/rejected/test_stats_core.py", "RAN BUT REJECTED (7 passed)", "-"),
]
keep = [f for f in files if f not in EXCLUDE]
man = ["# MANIFEST - simplex_identity_package.zip", "", "built %s UTC from commit %s by simplex_identity/package.py" % (datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d %H:%M"), head), "",
       "## Code that ran (with evidence)", "", "| code | status | outputs |", "|---|---|---|"] + ["| `%s` | %s | %s |" % s for s in STATUS] + \
      ["", "## Excluded from the package", "", "| file | reason |", "|---|---|"] + ["| `%s` | %s |" % kv for kv in list(EXCLUDE.items()) + list(NEVER_RAN.items())] + \
      ["", "## Files in the package (sha256)", "", "```"]
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
    for f in keep:
        data = subprocess.run(["git", "show", "HEAD:" + f], capture_output=True).stdout
        z.writestr("simplex_identity_package/" + f, data); man.append("%s  %s" % (hashlib.sha256(data).hexdigest(), f))
    man.append("```"); z.writestr("simplex_identity_package/MANIFEST.md", "\n".join(man) + "\n")
open("simplex_identity_package.zip", "wb").write(buf.getvalue())
print("package: %d files + MANIFEST.md ; excluded %d ; commit %s ; sha256 %s" % (len(keep), len(EXCLUDE) + len(NEVER_RAN), head, hashlib.sha256(buf.getvalue()).hexdigest()))
