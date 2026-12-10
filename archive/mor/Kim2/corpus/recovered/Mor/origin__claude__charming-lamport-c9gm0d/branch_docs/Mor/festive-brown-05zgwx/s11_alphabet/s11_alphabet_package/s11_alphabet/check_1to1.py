# check_1to1: every script *.py in s11_alphabet has exactly one output <name>_output.txt, every output has its script,
# every output is newer than its script, no output contains a Python traceback; prints sha256 of data, scripts, outputs.
import os, hashlib, glob, sys
D = "s11_alphabet"
py = sorted(os.path.basename(p)[:-3] for p in glob.glob(D + "/*.py"))
out = sorted(os.path.basename(p)[:-11] for p in glob.glob(D + "/*_output.txt"))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
print("data R1/data/jspreadsheet.xlsx sha256", sha("R1/data/jspreadsheet.xlsx"))
print("scripts:", len(py), "; outputs:", len(out))
missing_out = [p for p in py if p not in out]
orphan_out = [o for o in out if o not in py]
print("scripts without output:", missing_out)
print("outputs without script:", orphan_out)
bad = []
for p in py:
    if p in out:
        s, o = D + "/" + p + ".py", D + "/" + p + "_output.txt"
        stale = p != "check_1to1" and os.path.getmtime(o) < os.path.getmtime(s)
        tb = "Traceback (most recent call last)" in open(o, encoding="utf-8", errors="replace").read()
        if stale or tb: bad.append((p, "stale" if stale else "", "traceback" if tb else ""))
        print("  %-36s script %s  output %s" % (p, sha(s)[:16], sha(o)[:16] if p != "check_1to1" else "(this file)"))
print("stale or failed outputs:", bad)
ok = not missing_out and not orphan_out and not bad
print("1:1 CHECK:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
