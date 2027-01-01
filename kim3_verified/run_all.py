"""kim3_verified/run_all.py - runs every check and writes one output: kim3_verified/verify_out.txt.

Run from the repository root:  python3 -I kim3_verified/run_all.py
Engines used: lrs, cddlib-GMP (pycddlib cdd.gmp), Normaliz.  A missing engine is reported as SKIPPED, never as PASS.
Every failed check stops the run with exit status 1.  A claim without a check is printed as OPEN.
"""
import os
import platform
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from common import Report, sha256_file, inp  # noqa: E402
import p128_check, space_check, time_layer_check, theta_verified, xhat_verified  # noqa: E402


def engine_versions():
    out = {"python": platform.python_version()}
    try:
        import cdd
        out["pycddlib"] = getattr(cdd, "__version__", "installed")
    except ImportError:
        out["pycddlib"] = "missing"
    for exe, args in (("lrs", None), ("normaliz", ["--version"])):
        p = shutil.which(exe)
        if not p:
            out[exe] = "missing"; continue
        if args:
            r = subprocess.run([p] + args, capture_output=True, text=True)
            out[exe] = (r.stdout or r.stderr).splitlines()[0].strip()
        else:
            out[exe] = p
    return out


def main():
    T0 = time.time()
    R = Report(os.path.join(HERE, "verify_out.txt"))
    R.line("kim3_verified/verify_out.txt - exact checks of theta.py, xhat.py and 4_time_layer_v6 (standard: 2_verify_certificate.py)")
    R.line("engines: %s" % engine_versions())
    for line in open(inp("SOURCES.tsv")).read().splitlines()[1:]:
        f, repo, commit, path, sha = line.split("\t")
        ok = sha256_file(inp(f)) == sha
        R.ok("SRC", ok, "inputs/%s = %s %s:%s sha256 %s" % (f, repo, commit[:7], path, sha))
    p128_check.run(R)
    space_check.run(R)
    time_layer_check.run(R)
    theta_verified.run(R)
    xhat_verified.run(R)
    R.line("\nsummary: %s" % R.n)
    R.line("all checks passed ; total time %.0fs" % (time.time() - T0))


if __name__ == "__main__":
    main()
