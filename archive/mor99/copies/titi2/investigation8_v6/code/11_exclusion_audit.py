# 11_exclusion_audit.py - independent reproduction and audit of the 217 exclusions of geometric_study/4_time_layer_v6 (batch 9 version):
# exclusion = (class c, item x) with c never on x, |c| >= 9 and #points of the other classes on x >= 9 (owner's rule, config 'exclusion').
# Items: carrier face (tight-facet set), cell j, fibre f; classes: phi for states; 22 time classes for transitions (source / target).
# Audit (exact, deterministic): (a) existence forced by cardinality (pigeonhole: K_c < K_others => some exclusion exists whatever the labels);
# (b) chronological consistency: in each sub-segment of the partitions k = 2, 3, 4 where c has >= 9 points AND the others have >= 9 points
# on x, does c still avoid x? (exclusion is not hereditary in the second clause); (c) count of valid sub-segments.
import collections
from common import *
def run(label, items, classes, positions, L):
    occ = collections.defaultdict(collections.Counter); size = collections.Counter(classes)
    pos = collections.defaultdict(list)
    for it, cl, p in zip(items, classes, positions): occ[it][cl] += 1; pos[(it, cl)].append(p)
    cpos = collections.defaultdict(list)
    for cl, p in zip(classes, positions): cpos[cl].append(p)
    K = {cl: len({it for it in occ if occ[it].get(cl, 0)}) for cl in size}; Kall = len(occ)
    out = []
    for it, cnt in occ.items():
        for cl in size:
            if cnt.get(cl, 0) == 0 and size[cl] >= TH_POINTS and sum(cnt.values()) >= TH_POINTS:
                oth = [p for c2 in cnt for p in pos[(it, c2)]]
                Ko = len({i for i in occ if any(v for c2, v in occ[i].items() if c2 != cl)})
                segs = []
                for k, i, seg in segments(L):
                    S_ = set(seg); nc = sum(1 for p in cpos[cl] if p in S_); no = sum(1 for p in oth if p in S_)
                    if nc >= TH_POINTS and no >= TH_POINTS: segs.append((k, i))
                out.append(dict(label=label, item=str(it)[:40], cls=cl, n=size[cl], others=sum(cnt.values()), K_class=K[cl], K_others=Ko,
                                forced=K[cl] < Ko, valid_segments=len(segs)))
    return out
FA = [FACE[s] for s in range(N)]
TCn = [tcname(t) for t in TC]
R = []
R += run("carrier face", FA, [WD[p] for p in phi], list(range(N)), N)
R += run("cell j", J.tolist(), [WD[p] for p in phi], list(range(N)), N)
R += run("fibre size f", F.tolist(), [WD[p] for p in phi], list(range(N)), N)
for lab, seq, sh in (("source face m_n", FA, 0), ("target face m_n+1", FA, 1), ("source cell j_n", J.tolist(), 0), ("target cell j_n+1", J.tolist(), 1),
                     ("source fibre f_n", F.tolist(), 0), ("target fibre f_n+1", F.tolist(), 1)):
    R += run(lab, [seq[n + sh] for n in range(N - 1)], TCn, list(range(N - 1)), N - 1)
c = collections.Counter(r["label"] for r in R)
summ = dict(total=len(R), by_label=dict(c), forced_by_cardinality=sum(r["forced"] for r in R),
            with_at_least_one_valid_subsegment=sum(r["valid_segments"] > 0 for r in R),
            not_forced=[r for r in R if not r["forced"]])
dump("11_exclusion_audit.json", dict(summary=summ, rows=R))
print(len(R), dict(c)); print("forced", summ["forced_by_cardinality"], "valid-seg>0", summ["with_at_least_one_valid_subsegment"]); print([ (r["label"],r["cls"],r["item"],r["n"],r["K_class"],r["K_others"]) for r in summ["not_forced"]][:10])
