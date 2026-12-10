# 08_gate.py - owner's gate rule of 2026-11-22 (A vs C dilemma).
# An exclusion (class c never reaches an item x that the other classes reach) enters the decision only if it is consistent in every valid
# chronological sub-segment (already required in 02/05) AND
#   G1: it is accompanied by a closed geometric constraint on the same class (integer half-space separation, cone in V_0, universal face), OR
#   G2: it exceeds what the class sizes force: (a) not forced by cardinality (K_c >= K_o for an exclusion; for an exclusive item of c, the
#       counterpart exclusion of the others: K_o >= K_c), (b) large class relative to the item space: M_c >= K_type (the minimal reading of
#       M_C >> K; stronger readings only shrink the set), (c) common item: the others reach x at least as often as their mean occupancy per
#       distinct item they occupy.
# Item spaces K_type: facets 128, S-carrying faces 954, j 7, f 7, stratum 8 (S_dup + S_1..S_7), face dimension 8.
# If nothing passes G1 or G2: case A. Output: out/08_gate.json
import collections
from common import *
ld = lambda f: json.load(open(os.path.join(OUT, f)))
dec, pig, s02, s03, s04 = ld("06_decision.json"), ld("07_pigeonhole.json"), ld("02_supports.json"), ld("03_separation_hulls.json"), ld("04_cones.json")
KT = dict(facet=128, face=954, j=7, f=7, stratum=8, dim=8)
# G1 inventory: closed geometric constraints of any time-induced class above threshold
g1 = dict(separations=[r["partition"] for r in s03["partitions"] if r["separated"] and r["meets_threshold"]],
          cones=[r["part"] for r in s04["parts"] if r["meets_threshold"] and r["proper"] and r["consistent"]],
          universal_faces=[x["cls"] for x in s02["instances"] if x["type"] == "universal_facet" and x["meets_threshold"]])
g1_classes = set(sum(g1.values(), []))
def it(s, typ):
    return dict(facet=set(T[s]), face={FACE[s]}, j={int(J[s])}, f={int(F[s])}, dim={int(DIM[s])}, stratum={"dup" if INN[s] else "r=%d" % F[s]})[typ]
groups = {"B_state": [[(i, WD[phi[i]]) for i in range(N)]], "B_arrival": [[(n + 1, PART[n]) for n in range(N - 1)]],
          "C_feedback": [[(n, (m if tcname(TC[n]) == m else "%s->other" % WD[p])) for n in range(N - 1) if phi[n] == p] for p, m in ((5, "Tue->Sat|0"), (2, "Sat->Tue|0"), (0, "Thu->Sat|0"))],
          "B_theta": [[(n + 1, "(%s, j_n=%d)" % (PART[n], jn)) for n in range(N - 1) if J[n] == jn] for jn in sorted(set(J[:-1].tolist()))]}
rows = []
for r in pig["rows"]:
    if r["duplicate_of_binary_counterpart"]: continue
    typ = r["item_type"]; grp = next(g for g in groups[r["scope"]] if any(c == r["cls"] for _, c in g))
    val = r["item"].split("=", 1)[1]
    # excluding class = c for an exclusion, the others for an exclusive item
    excl_is_c = r["type"] == "exclusion"
    occ_ex, occ_in = collections.Counter(), collections.Counter(); M_ex = 0
    for s, c in grp:
        mine = (c == r["cls"]) == excl_is_c
        if mine: M_ex += 1
        for x in it(s, typ): (occ_ex if mine else occ_in)[str(x)[:40]] += 1
    K_ex, K_in = len(occ_ex), len(occ_in)
    reach = sum(v for k, v in occ_in.items() if k == val or (len(val) >= 40 and k.startswith(val)))   # occupancy of x by the reaching side (exact key)
    mean_in = sum(occ_in.values()) / K_in
    a = K_ex >= K_in; b = M_ex >= KT[typ]; cmn = reach >= mean_in
    rows.append(dict(scope=r["scope"], cls=r["cls"], type=r["type"], item=r["item"], item_type=typ, M_excluding=M_ex, K_type=KT[typ],
                     K_excluding=K_ex, K_reaching=K_in, reach_x=reach, mean_reach=round(mean_in, 2),
                     G2a_not_forced=a, G2b_large_class=b, G2c_common_item=cmn, G1=r["cls"] in g1_classes, enters=(r["cls"] in g1_classes) or (a and b and cmn)))
cnt = dict(total=len(rows), G1=sum(x["G1"] for x in rows), G2a=sum(x["G2a_not_forced"] for x in rows), G2b=sum(x["G2b_large_class"] for x in rows),
           G2c=sum(x["G2c_common_item"] for x in rows), G2b_and_G2c=sum(x["G2b_large_class"] and x["G2c_common_item"] for x in rows),
           enters=sum(x["enters"] for x in rows))
verdict = "A" if cnt["enters"] == 0 else ("C" if any(x["enters"] and x["scope"] == "C_feedback" for x in rows) else "B")
dump("08_gate.json", dict(rule="owner's gate rule of 2026-11-22", G1_inventory=g1, counts=cnt, verdict=verdict,
                          b_and_c_but_forced=[x for x in rows if x["G2b_large_class"] and x["G2c_common_item"]], rows=rows))
print(verdict, cnt)
for x in rows:
    if x["G2b_large_class"] and x["G2c_common_item"]: print(x)
