# 05_theta.py - Theta reduction beyond L1-L4 (owner's decisions of 2026-11-21).
# Baseline (identities of Phi, do not reduce S): L1 v in A7, L2 non-expansion, L3 intra-cell isometry, L4 f = 1 on S_dup, f >= j'+1 on S_dist.
# Given m_n, L1-L4 leave every next state of S possible, so a reduction can only come from the time coordinates.
# Question: does the time part (4 main classes | floor(h/7) >= 1 | other q = 0), conditioned on j_n, exclude from m_{n+1} an item that the
# other parts with the same j_n do reach - an order item (j_{n+1}, stratum S_dup / S_r, f) or a lattice item (facet of P128, S-carrying face)?
# Required: 100% of the transitions of the context, holding in the full series AND in every chronological sub-segment (k = 2, 3, 4) where the
# context has >= 8 transitions (TH_VECTORS); at least one valid sub-segment; the other parts must reach the item in that same sub-segment.
# exclusive_item (only this part reaches the item, given j_n) is recorded too. Output: out/05_theta.json
import collections
from common import *
def items(s):
    return [("j", int(J[s]), "order"), ("stratum", "dup" if INN[s] else "r=%d" % F[s], "order"), ("f", int(F[s]), "order")] + \
           [("facet", k, "lattice") for k in sorted(T[s])] + [("face", FACE[s], "lattice")]
inst = []
segs = segments(N - 1)
for jn in sorted(set(J[:-1].tolist())):
    grp = [n for n in range(N - 1) if J[n] == jn]
    occ = collections.defaultdict(lambda: collections.defaultdict(set)); kind = {}
    for n in grp:
        for typ, val, kd in items(n + 1): occ[(typ, val)][PART[n]].add(n); kind[(typ, val)] = kd
    for p in PARTS:
        mem = {n for n in grp if PART[n] == p}
        if not mem: continue
        for it, d in occ.items():
            inc = d.get(p, set()); oth = set().union(*[v for c, v in d.items() if c != p] or [set()])
            for typ_c, cond in (("exclusion", (not inc) and bool(oth)), ("exclusive_item", bool(inc) and not oth)):
                if not cond: continue
                sr = []
                for k, i, seg in segs:
                    S_ = set(seg); nin = len(mem & S_)
                    if nin < TH_VECTORS: continue
                    a_, o_ = inc & S_, oth & S_
                    sr.append(dict(k=k, i=i, n=nin, holds=(not a_ and bool(o_)) if typ_c == "exclusion" else (bool(a_) and not o_)))
                inst.append(dict(context="(%s, j_n=%d)" % (p, jn), part=p, j_n=jn, type=typ_c, kind=kind[it], item="%s=%s" % (it[0], str(it[1])[:40]),
                                 n=len(mem), n_other_reaching=len(oth), meets_threshold=len(mem) >= TH_VECTORS, segments=sr,
                                 consistent=bool(sr) and all(x["holds"] for x in sr)))
ok = [x for x in inst if x["meets_threshold"] and x["consistent"]]
summ = collections.Counter((x["type"], x["kind"], x["item"].split("=")[0]) for x in ok)
dump("05_theta.json", dict(instances=inst, consistent=ok, summary={"|".join(k): v for k, v in sorted(summ.items())},
                          n_instances=len(inst), n_consistent=len(ok)))
print(len(inst), len(ok)); [print(x["context"], x["type"], x["item"], x["n"], x["n_other_reaching"], [(s["k"], s["i"], s["n"]) for s in x["segments"]]) for x in ok]
