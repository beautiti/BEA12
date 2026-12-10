# 06_decision.py - pure geometric-algebraic decision (Sigma_N outside the decision). A constraint counts iff it holds on the whole
# sequence, (exact counting bound x number of instances in its family) <= epsilon_family, and, if non-hereditary, it holds in every block.
# Case A: nothing counts. Case B: a counted constraint in a B scope, none in C_feedback. Case C: a counted constraint in C_feedback.
# Operator only: counted constraints only in A_operator. Output: out/06_decision.json
import collections
from common import *
inst = []
for fn in ("02_supports.json", "03_separation_hulls.json", "04_cones.json", "05_theta_trans.json"):
    for x in json.load(open(os.path.join(OUT, fn)))["instances"]: x["source"] = fn[:2]; inst.append(x)
fam = collections.defaultdict(list)
for x in inst:
    x["bound"] = Fr(x["bound"]); x["family_bound"] = min(Fr(1), x["bound"] * x["M_family"])
    x["counted"] = bool(x["holds"] and x["family_bound"] <= EPS and (x["hereditary"] or x["blocks_ok"]))
    fam[x["family"]].append(x)
summary = {}
for f, xs in sorted(fam.items()):
    hold = [x for x in xs if x["holds"]]
    best = min(hold, key=lambda x: x["family_bound"]) if hold else None
    summary[f] = dict(M_family=xs[0]["M_family"], instances_listed=len(xs), holding=len(hold), counted=sum(x["counted"] for x in xs),
                      smallest_family_bound=(str(best["family_bound"]) if best else None), smallest_family_bound_float=(float(best["family_bound"]) if best else None),
                      at=(dict(cls=best["cls"], item=best.get("item"), bound=str(best["bound"])) if best else None))
counted = [x for x in inst if x["counted"]]
scopes = {x["scope"] for x in counted}
if not counted: verdict = "A"
elif "C_feedback" in scopes: verdict = "C"
elif scopes & {"B_state", "B_arrival", "B_step", "B_theta"}: verdict = "B"
else: verdict = "operator only (not A, no time dependence)"
dump("06_decision.json", dict(
    criterion="pure geometric-algebraic: exact constraints (supports, faces, hull inclusion, integer separation, cones, Theta) with exact counting bounds; Sigma_N outside the decision (unlike v2 and v5)",
    epsilon_family=str(EPS), verdict=verdict, counted_constraints=[{k: v for k, v in x.items() if k != "certificate"} for x in counted],
    counted_by_scope=dict(collections.Counter(x["scope"] for x in counted)), counted_by_kind=dict(collections.Counter(x["kind"] for x in counted)),
    families=summary, total_instances=len(inst), holding=sum(1 for x in inst if x["holds"]),
    set_invariants_excluded=CFG["set_invariants_excluded"]))
print("06 done", verdict, len(counted), {f: (s["holding"], s["counted"], s["smallest_family_bound_float"]) for f, s in summary.items()})
