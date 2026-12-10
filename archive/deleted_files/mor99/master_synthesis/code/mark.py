# mark.py ID STATUS NOTE - set the status cell of a checklist row (robust to '|' inside the item text).
import sys, re
def mark(i, st, note, path="CHECKLIST.md"):
    L = open(path).read().split("\n"); hit = 0
    for k, l in enumerate(L):
        if l.startswith("| %s | " % i):
            body, status, rest = l.rsplit(" | ", 2)
            old = rest[:-2].rstrip(" |") if rest.endswith(" |") else rest
            old = rest[:-2] if rest.endswith(" |") else rest
            L[k] = "%s | %s | %s |" % (body, st, (old + " — " if old.strip() else "") + note); hit += 1
    assert hit == 1, (i, hit)
    open(path, "w").write("\n".join(L))
if __name__ == "__main__": mark(*sys.argv[1:4])
