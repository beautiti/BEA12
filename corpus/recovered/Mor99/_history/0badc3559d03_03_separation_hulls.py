# 03_separation_hulls.py - exact strict separation by an integer hyperplane (cddlib, GMP) between classes, the exactly equivalent
# hull-intersection status, and exact hull inclusion conv(E_a) <= conv(E_b) (point-in-hull LPs, blocks-checked), with Cover's counting
# bound for separation and the vertex bound for inclusion.
# Scopes: B_state (m_n by phi_n), B_arrival (m_{n+1} by class), B_step (v_n by class), C_feedback (m_n by class, pairs within one phi_n).
# Output: out/03_separation_hulls.json
import itertools, collections, time
from common import *
def classes(scope):
    d = collections.defaultdict(list)
    if scope == "B_state":
        for i in range(N): d[WD[phi[i]]].append(i)
    else:
        for n in range(N - 1): d[tcname(TC[n])].append(n)
    return dict(d)
def pts(scope, idx):
    if scope == "B_state" or scope == "C_feedback": return [M[i, :7].tolist() for i in idx]
    if scope == "B_arrival": return [M[i + 1, :7].tolist() for i in idx]
    if scope == "B_step": return [V[i, :7].tolist() for i in idx]
def cover_bound(n, na, d):
    return min(Fr(1), frac(2 * sum(C(n - 1, k) for k in range(d + 1)), C(n, na)))
def included(A, B):
    """exact: every point of A in conv(B); extreme points of A tried first."""
    A = sorted(A, key=lambda p: -sum(abs(x - y) for x, y in zip(p, np.mean(A, axis=0))))
    for p in A:
        if not in_hull(p, B): return False
    return True
inst = []; t0 = time.time()
for scope in ("B_state", "B_arrival", "B_step", "C_feedback"):
    cl = classes(scope); names = sorted(cl)
    pairs = [(a, b) for a, b in itertools.combinations(names, 2)
             if scope != "C_feedback" or a.split("->")[0] == b.split("->")[0]]
    for a, b in pairs:
        A, B = pts(scope, cl[a]), pts(scope, cl[b]); n = len(A) + len(B); d = affdim(A + B)
        s = separate(A, B)
        inst.append(dict(scope=scope, type="separation", kind="lattice", cls="%s | %s" % (a, b), n_a=len(A), n_b=len(B), affdim_union=d,
                         holds=s is not None, certificate=(None if s is None else dict(a=s[0], b=s[1])), hulls_intersect=s is None,
                         hereditary=True, blocks_ok=True, bound=cover_bound(n, len(A), d), family="separation:" + scope))
        if s is None:                                    # intersecting hulls: inclusion possible
            for x, y, X, Y in ((a, b, A, B), (b, a, B, A)):
                inc = included(X, Y); bound = None; ok = True
                if inc:
                    U = X + Y; f0 = sum(1 for i, p in enumerate(U) if not in_hull(p, U[:i] + U[i + 1:]))
                    bound = frac(C(len(U) - f0, len(X)), C(len(U), len(X)))
                    for Bk in BLOCKS:
                        Bs = set(Bk); Xi = [p for i, p in zip(cl[x], X) if i in Bs]; Yi = [p for i, p in zip(cl[y], Y) if i in Bs]
                        if Xi and Yi: ok &= included(Xi, Yi)
                inst.append(dict(scope=scope, type="inclusion", kind="lattice", cls="conv(%s) <= conv(%s)" % (x, y), n_a=len(X), n_b=len(Y),
                                 holds=inc, hereditary=False, blocks_ok=ok, bound=(bound if bound is not None else Fr(1)), family="inclusion:" + scope))
    print(scope, len(pairs), "pairs", "%.0fs" % (time.time() - t0), flush=True)
tested = collections.Counter(x["family"] for x in inst)
for x in inst: x["M_family"] = tested[x["family"]]
dump("03_separation_hulls.json", dict(instances=inst, tested_per_family=dict(tested),
     holding_per_family=dict(collections.Counter(x["family"] for x in inst if x["holds"]))))
print("03 done", dict(collections.Counter(x["family"] for x in inst if x["holds"])))
