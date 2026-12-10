# 03_separation_hulls.py - exact separation / intersection / inclusion on time-induced partitions only (owner's decisions of 2026-11-21).
# Partitions checked (and only these; no counting over 2^(N-1) or Sigma_N):
#   B_state    : states m_n (first 7 coords; m_7 = 36 - sum), the 63 nontrivial binary partitions of the weekday classes {E_0..E_6};
#   B_arrival  : arrival states m_{n+1}, the 31 binary partitions of the 6 transition parts (4 main classes, floor(h/7)>=1 isolated, other q=0);
#   C_feedback : departure states m_n within phi_n in {Tue, Sat, Thu}: main next time coordinate vs the others (3 partitions);
#   inclusion  : conv(E_a) <= conv(E_b) for the 42 ordered weekday pairs.
# Threshold: EACH side of the partition has >= 9 points and full affine span (7). (A side of 1 point is separable iff it is a vertex of the
# union's hull - a statement about one point, not about a class; applying the threshold to the union only would admit it.)
# Separation is hereditary (holds in every subset once it holds on the whole); intersection and (non-)inclusion are not, and are re-checked in
# every chronological sub-segment (k = 2, 3, 4) that itself meets the threshold. Output: out/03_separation_hulls.json
import itertools, collections, time
from common import *
def P7(idx, shift=0): return [M[i + shift, :7].tolist() for i in idx]
def units(scope):
    """returns list of (partition label, positions A, positions B, shift) with positions in the scope's own index (for segments)"""
    out = []
    if scope == "B_state":
        for r in range(1, 7):
            for S in itertools.combinations(range(7), r):
                if 0 not in S: continue                     # each binary partition once (side containing Thu)
                a = [i for i in range(N) if phi[i] in S]; b = [i for i in range(N) if phi[i] not in S]
                out.append(("{%s}|rest" % ",".join(WD[x] for x in S), a, b, 0))
    elif scope == "B_arrival":
        for r in range(1, 6):
            for S in itertools.combinations(PARTS, r):
                if PARTS[0] not in S: continue
                a = [n for n in range(N - 1) if PART[n] in S]; b = [n for n in range(N - 1) if PART[n] not in S]
                out.append(("{%s}|rest" % ",".join(S), a, b, 1))
    else:
        for g, main in ((5, "Tue->Sat|0"), (2, "Sat->Tue|0"), (0, "Thu->Sat|0")):
            a = [n for n in range(N - 1) if phi[n] == g and tcname(TC[n]) == main]
            b = [n for n in range(N - 1) if phi[n] == g and tcname(TC[n]) != main]
            out.append(("%s | %s->other" % (main, WD[g]), a, b, 0))
    return out
def side_ok(X): return len(X) >= TH_POINTS and affdim(X) == 7
def valid(A, B): return side_ok(A) and side_ok(B)          # each side of the time-induced partition: M >= 9, full affine span
inst = []; t0 = time.time()
for scope in ("B_state", "B_arrival", "C_feedback"):
    L = N if scope == "B_state" else N - 1
    for lab, a, b, sh in units(scope):
        A, B = P7(a, sh), P7(b, sh); meets = valid(A, B); s = separate(A, B)
        rec = dict(scope=scope, partition=lab, n_a=len(A), n_b=len(B), affdim_union=affdim(A + B), meets_threshold=meets,
                   separated=s is not None, certificate=(None if s is None else dict(a=s[0], b=s[1])), segments=[])
        if s is None:                                       # intersection: non-hereditary, re-check on sub-segments
            for k, i, seg in segments(L):
                S_ = set(seg); As = P7([x for x in a if x in S_], sh); Bs = P7([x for x in b if x in S_], sh)
                if not valid(As, Bs): continue
                ss = separate(As, Bs)
                rec["segments"].append(dict(k=k, i=i, n_a=len(As), n_b=len(Bs), intersect=ss is None,
                                            certificate=(None if ss is None else dict(a=ss[0], b=ss[1]))))
            rec["intersection_consistent"] = bool(rec["segments"]) and all(x["intersect"] for x in rec["segments"])
        inst.append(rec)
# inclusion conv(E_a) <= conv(E_b) for weekday classes
E = {p: [i for i in range(N) if phi[i] == p] for p in range(7)}
def outside_point(Ai, Bi):
    """first point of A (extreme-first order) not in conv(B), or None if conv(A) <= conv(B)."""
    A = P7(Ai); B = P7(Bi); c = np.mean(A, axis=0)
    for p in sorted(A, key=lambda p: -float(np.abs(np.array(p) - c).sum())):
        if not point_in_hull(p, B): return p
    return None
inc = []
for x, y in itertools.permutations(range(7), 2):
    w = outside_point(E[x], E[y]); rec = dict(a=WD[x], b=WD[y], included=w is None, witness=w, segments=[])
    for k, i, seg in segments(N):
        S_ = set(seg); Ax = [v for v in E[x] if v in S_]; By = [v for v in E[y] if v in S_]
        if not valid(P7(Ax), P7(By)): continue
        ws = outside_point(Ax, By); rec["segments"].append(dict(k=k, i=i, n_a=len(Ax), n_b=len(By), included=ws is None))
    rec["consistent"] = bool(rec["segments"]) and all(sg["included"] == rec["included"] for sg in rec["segments"])
    inc.append(rec)
summ = dict(separations_meeting_threshold=[(r["scope"], r["partition"], r["certificate"]) for r in inst if r["separated"] and r["meets_threshold"]],
            n_partitions={sc: sum(r["scope"] == sc for r in inst) for sc in ("B_state", "B_arrival", "C_feedback")},
            n_separated={sc: sum(r["scope"] == sc and r["separated"] for r in inst) for sc in ("B_state", "B_arrival", "C_feedback")},
            intersection_consistent={sc: sum(r["scope"] == sc and r.get("intersection_consistent", False) for r in inst) for sc in ("B_state", "B_arrival", "C_feedback")},
            inclusions=[(r["a"], r["b"], r["consistent"]) for r in inc if r["included"]],
            non_inclusion_consistent=sum((not r["included"]) and r["consistent"] for r in inc), seconds=round(time.time() - t0, 1))
dump("03_separation_hulls.json", dict(partitions=inst, inclusion=inc, summary=summ))
print(json.dumps(summ, default=str)[:3000])
