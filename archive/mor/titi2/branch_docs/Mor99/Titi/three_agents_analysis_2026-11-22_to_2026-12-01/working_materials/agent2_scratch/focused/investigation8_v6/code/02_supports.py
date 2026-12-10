# 02_supports.py - supports of the time-induced classes (owner's decisions of 2026-11-21), exact.
# Scopes and classes: B_state = states m_n by weekday phi_n (7 classes); B_arrival = arrival states m_{n+1} by transition part
# (Sat->Tue, Tue->Sat, Tue->Thu, Thu->Sat, the 7 transitions with floor(h/7) >= 1, the other floor(h/7) = 0 transitions);
# C_feedback = departure states m_n, within phi_n in {Tue, Sat, Thu}: main next time coordinate vs the others.
# Constraints: universal (every member on facet F / same value: hereditary); exclusive item and exclusion (the class never occupies an item that
# the others occupy): checked on the full sequence and in every chronological sub-segment (k = 2, 3, 4 equal parts) in which the class has
# >= 9 points; at least one valid sub-segment is required. Threshold: class >= 9 points. Output: out/02_supports.json
import collections
from common import *
def items(s):
    strat = "dup" if INN[s] else "r=%d" % F[s]
    return [("facet", k, "lattice") for k in sorted(T[s])] + [("face", FACE[s], "lattice"), ("dim", int(DIM[s]), "lattice"),
            ("j", int(J[s]), "order"), ("f", int(F[s]), "order"), ("inner", int(INN[s]), "order"), ("stratum", strat, "order")]
def scope_units(scope):
    """list of groups; a group = list of (position for segments, source state index, class)"""
    if scope == "B_state": return [[(i, i, WD[phi[i]]) for i in range(N)]]
    if scope == "B_arrival": return [[(n, n + 1, PART[n]) for n in range(N - 1)]]
    out = []
    for g, main in ((5, "Tue->Sat|0"), (2, "Sat->Tue|0"), (0, "Thu->Sat|0")):
        out.append([(n, n, (main if tcname(TC[n]) == main else "%s->other" % WD[g])) for n in range(N - 1) if phi[n] == g])
    return out
def analyse(grp, scope, L):
    inst = []; segs = segments(L)
    cls = collections.defaultdict(list)
    for pos, s, c in grp: cls[c].append((pos, s))
    occ = collections.defaultdict(lambda: collections.defaultdict(set)); kind = {}
    for pos, s, c in grp:
        for typ, val, kd in items(s): occ[(typ, val)][c].add(pos); kind[(typ, val)] = kd
    allpos = {pos for pos, _, _ in grp}
    for c, mem in cls.items():
        n = len(mem); meets = n >= TH_POINTS; mpos = {p for p, _ in mem}
        # universal: every member occupies the item, not every unit does
        for it, d in occ.items():
            if len(d.get(c, ())) == n and sum(len(v) for v in d.values()) < len(grp):
                inst.append(dict(scope=scope, type="universal_" + ("facet" if it[0] == "facet" else "value"), kind=kind[it], cls=c, item="%s=%s" % (it[0], str(it[1])[:50]),
                                 n=n, meets_threshold=meets, hereditary=True, holds=True, segments=[], consistent=True))
        # exclusive / exclusion, with sub-segment consistency
        for it, d in occ.items():
            inc = d.get(c, set()); oth = set().union(*[v for cc, v in d.items() if cc != c]) if len(d) > (1 if c in d else 0) else set()
            for typ_c, cond in (("exclusive_item", bool(inc) and not oth), ("exclusion", (not inc) and bool(oth))):
                if not cond: continue
                segres = []
                for k, i, seg in segs:
                    S_ = set(seg); nin = len(mpos & S_)
                    if nin < TH_POINTS: continue
                    a_, o_ = inc & S_, oth & S_
                    ok = (bool(a_) and not o_) if typ_c == "exclusive_item" else (not a_ and bool(o_))
                    segres.append(dict(k=k, i=i, n_class=nin, holds=ok))
                inst.append(dict(scope=scope, type=typ_c, kind=kind[it], cls=c, item="%s=%s" % (it[0], str(it[1])[:50]), n=n, meets_threshold=meets,
                                 hereditary=False, holds=True, segments=segres, consistent=bool(segres) and all(x["holds"] for x in segres)))
    return inst
inst = []
for scope in ("B_state", "B_arrival", "C_feedback"):
    L = N if scope == "B_state" else N - 1
    for grp in scope_units(scope): inst += analyse(grp, scope, L)
summ = collections.Counter((x["scope"], x["type"], x["meets_threshold"], x["consistent"]) for x in inst)
dump("02_supports.json", dict(instances=inst, summary={"%s|%s|threshold=%s|consistent=%s" % k: v for k, v in sorted(summ.items())}))
print("02 done", len(inst), {k: v for k, v in summ.items() if k[2] and k[3]})
