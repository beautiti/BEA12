# 07_pigeonhole.py - deterministic (time-blind, cardinality) audit of the entering exclusions of 06.
# For a class c inside a scope group: K_c = number of distinct items of a type (facet / face / j / stratum) that c occupies, K_o = distinct items
# the other classes occupy. If K_o > K_c... more precisely if |items(o) \ items(c)| > 0 is forced whenever K_o > K_c: then the EXISTENCE of an
# exclusion of that type is a consequence of cardinality alone (pigeonhole), whatever the time labels; only WHICH item is excluded is data.
# For exclusive_item of c (= exclusion for the others): forced iff K_c > K_o.
# Also: in a binary partition, "exclusive_item of A" and "exclusion for B" are the same fact (deduplicated count).
# Output: out/07_pigeonhole.json
import collections
from common import *
dec = json.load(open(os.path.join(OUT, "06_decision.json")))
def it(s, typ):
    if typ == "facet": return set(T[s])
    if typ == "face": return {FACE[s]}
    if typ == "j": return {int(J[s])}
    if typ == "f": return {int(F[s])}
    if typ == "dim": return {int(DIM[s])}
    if typ == "stratum": return {"dup" if INN[s] else "r=%d" % F[s]}
def groups():
    g = {}
    g["B_state"] = [[(i, WD[phi[i]]) for i in range(N)]]
    g["B_arrival"] = [[(n + 1, PART[n]) for n in range(N - 1)]]
    g["C_feedback"] = [[(n, (m if tcname(TC[n]) == m else "%s->other" % WD[p])) for n in range(N - 1) if phi[n] == p] for p, m in ((5, "Tue->Sat|0"), (2, "Sat->Tue|0"), (0, "Thu->Sat|0"))]
    g["B_theta"] = [[(n + 1, "(%s, j_n=%d)" % (PART[n], jn)) for n in range(N - 1) if J[n] == jn] for jn in sorted(set(J[:-1].tolist()))]
    return g
G_ = groups(); rows = []; seen = set()
for e in dec["entering"]:
    typ = e["item"].split("=")[0]
    if typ not in ("facet", "face", "j", "f", "dim", "stratum"): continue
    grp = next(gr for gr in G_[e["scope"]] if any(c == e["cls"] for _, c in gr))
    Ic, Io = set(), set()
    for s, c in grp: (Ic if c == e["cls"] else Io).update(it(s, typ))
    binary = len({c for _, c in grp}) == 2
    fact = (e["scope"], typ, e["item"], frozenset({c for _, c in grp}) if binary else e["cls"])
    dup = binary and fact in seen; seen.add(fact)
    rows.append(dict(scope=e["scope"], cls=e["cls"], type=e["type"], item=e["item"], item_type=typ, n=e["n"], K_class=len(Ic), K_others=len(Io),
                     K_others_minus_class=len(Io - Ic), existence_forced_by_cardinality=(len(Io) > len(Ic)) if e["type"] == "exclusion" else (len(Ic) > len(Io)), duplicate_of_binary_counterpart=dup))
agg = collections.Counter((r["scope"], r["item_type"], r["existence_forced_by_cardinality"]) for r in rows if not r["duplicate_of_binary_counterpart"])
not_forced = [r for r in rows if not r["existence_forced_by_cardinality"] and not r["duplicate_of_binary_counterpart"]]
dump("07_pigeonhole.json", dict(rows=rows, summary={"|".join(map(str, k)): v for k, v in sorted(agg.items())},
     n_entering=len(dec["entering"]), n_duplicates=sum(r["duplicate_of_binary_counterpart"] for r in rows), not_forced=not_forced))
print(dict(agg)); print("dups", sum(r["duplicate_of_binary_counterpart"] for r in rows))
for r in not_forced: print(r)
