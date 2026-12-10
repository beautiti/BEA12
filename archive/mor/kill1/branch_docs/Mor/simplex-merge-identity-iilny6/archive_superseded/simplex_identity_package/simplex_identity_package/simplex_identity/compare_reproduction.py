# compare_reproduction.py - compare the outputs of two independent runs (e.g. host vs. clean container).
# Only wall-clock durations are removed before comparison ("(123s)", "total time 123s", "[45s]"); every number,
# table and decision must otherwise be identical. Exit status 1 on any difference.
# Usage: python3 -I simplex_identity/compare_reproduction.py <dir_run_A> <dir_run_B>
import sys, re, os, hashlib
FILES = ["verify_36D7_output.txt", "hull_convS_output.txt", "verify_certificate_output.txt", "independent_check_output.txt",
         "time_layer_v2/report.txt", "time_layer_v2/states.csv", "time_layer_v2/transitions.csv", "certificates/convS_certificate.json"]
TIME = [re.compile(p) for p in (r"\(\d+(\.\d+)?s\)", r"\[\d+(\.\d+)?s\]", r"total time \d+(\.\d+)?s", r"time \d+s", r"real\s+\S+", r"user\s+\S+", r"sys\s+\S+", r"\d+m\d+\.\d+s")]
def norm(txt):
    txt = "\n".join(l for l in txt.splitlines() if not l.startswith("exit status:"))   # line appended by the host runner, not by the script
    for p in TIME: txt = p.sub("<time>", txt)
    return txt
bad = 0
for f in FILES:
    a, b = os.path.join(sys.argv[1], f), os.path.join(sys.argv[2], f)
    if not (os.path.exists(a) and os.path.exists(b)): print("MISSING  %s" % f); bad += 1; continue
    ta, tb = norm(open(a, encoding="utf-8").read()), norm(open(b, encoding="utf-8").read())
    same = ta == tb
    if not same:
        la, lb = ta.splitlines(), tb.splitlines(); diff = [i for i in range(max(len(la), len(lb))) if (la[i] if i < len(la) else None) != (lb[i] if i < len(lb) else None)]
        print("DIFFER   %-40s %d differing lines, first at line %d:\n   A: %s\n   B: %s" % (f, len(diff), diff[0] + 1, (la[diff[0]] if diff[0] < len(la) else "<none>")[:200], (lb[diff[0]] if diff[0] < len(lb) else "<none>")[:200]))
        bad += 1
    else:
        print("IDENTICAL %-40s sha256(normalised) %s" % (f, hashlib.sha256(ta.encode()).hexdigest()[:16]))
print("RESULT: %s" % ("all outputs identical after removing wall-clock durations" if not bad else "%d file(s) differ or are missing" % bad))
sys.exit(1 if bad else 0)
