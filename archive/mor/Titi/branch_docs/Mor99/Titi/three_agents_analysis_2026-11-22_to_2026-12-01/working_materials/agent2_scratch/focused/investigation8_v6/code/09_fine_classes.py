# 09_fine_classes.py - sensitivity of the decision to the granularity of the transition partition (prompted by the comparison with
# geometric_study/4_time_layer_v6.py, which uses all 22 classes (phi_n, phi_n+1, w)). Here: the 22 classes, each side >= 9 points / >= 8 vectors
# with full span (per-side threshold), exact integer separation of step vectors and of arrival states for every pair, and exact cones.
# All these constraints are hereditary. Output: out/09_fine_classes.json
import itertools, collections
from common import *
cls = collections.defaultdict(list)
for n in range(N - 1): cls[tcname(TC[n])].append(n)
big = sorted(c for c, ix in cls.items() if len(ix) >= TH_POINTS and affdim(V[ix, :7].tolist()) == 7)
seps = []
for a, b in itertools.combinations(big, 2):
    for what, P_ in (("steps v_n", lambda ix: V[ix, :7].tolist()), ("arrival m_n+1", lambda ix: M[[i + 1 for i in ix], :7].tolist())):
        A, B = P_(cls[a]), P_(cls[b])
        if affdim(A) < 7 or affdim(B) < 7: continue
        s = separate(A, B)
        if s: seps.append(dict(what=what, pair="%s | %s" % (a, b), n=[len(A), len(B)], a=s[0], b=s[1]))
cones = []
for c in sorted(cls):
    X = V[cls[c], :7].tolist()
    if len(X) >= TH_VECTORS and irank(X) == 7 and cone_proper(X): cones.append(dict(cls=c, n=len(X)))
dump("09_fine_classes.json", dict(classes_meeting_threshold={c: len(cls[c]) for c in big}, separations=seps, proper_cones=cones))
print({c: len(cls[c]) for c in big}); [print(s["what"], s["pair"], s["n"]) for s in seps]; print(cones)
