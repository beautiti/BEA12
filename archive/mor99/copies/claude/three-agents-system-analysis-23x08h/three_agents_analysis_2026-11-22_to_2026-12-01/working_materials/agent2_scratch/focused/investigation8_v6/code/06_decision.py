# 06_decision.py - decision on time coupling under the owner's decisions of 2026-11-21 (no counting bounds; time-induced partitions;
# dimension thresholds; 100% and every valid chronological sub-segment). Reads out/02-05. Output: out/06_decision.json
import collections
from common import *
ld = lambda f: json.load(open(os.path.join(OUT, f)))
s02, s03, s04, s05 = ld("02_supports.json"), ld("03_separation_hulls.json"), ld("04_cones.json"), ld("05_theta.json")
enter = []
for x in s02["instances"]:
    if x["meets_threshold"] and x["consistent"]:
        enter.append(dict(source="02", scope=x["scope"], type=x["type"], kind=x["kind"], cls=x["cls"], item=x["item"], n=x["n"],
                          theta_kind=("facet/face restriction of m_{n+1}" if x["scope"] == "B_arrival" and x["kind"] == "lattice" else
                                      "order restriction of m_{n+1} (time class alone)" if x["scope"] == "B_arrival" else None)))
for r in s03["partitions"]:
    if r["separated"] and r["meets_threshold"]:
        enter.append(dict(source="03", scope=r["scope"], type="separation", kind="lattice", cls=r["partition"], item=str(r["certificate"]), n=r["n_a"] + r["n_b"],
                          theta_kind="integer half-space separation of m_{n+1}" if r["scope"] == "B_arrival" else None))
for r in s04["parts"]:
    if r["meets_threshold"] and r["proper"] and r["consistent"]:
        enter.append(dict(source="04", scope="B_step", type="cone", kind="lattice", cls=r["part"], item="H-rep", n=r["n"], theta_kind="lattice cone K for v_n"))
for x in s05["consistent"]:
    enter.append(dict(source="05", scope="B_theta", type=x["type"], kind=x["kind"], cls=x["context"], item=x["item"], n=x["n"],
                      n_other_reaching=x["n_other_reaching"], theta_kind=("order restriction on j_{n+1} / stratum given (time class, j_n)" if x["kind"] == "order"
                                                                         else "facet/face restriction of m_{n+1} given (time class, j_n)")))
scopes = {e["scope"] for e in enter}
verdict = "A" if not enter else ("C" if "C_feedback" in scopes else "B")
tab = collections.Counter((e["source"], e["scope"], e["type"], e["kind"]) for e in enter)
rare = sum(1 for e in enter if e.get("n_other_reaching", 99) <= 2)
dump("06_decision.json", dict(
    criterion="owner's decisions of 2026-11-21: time-induced partitions only; thresholds M>=9 (separation, each side, full span), M>=8 (cone); 100% and every valid chronological sub-segment (k=2,3,4); integer lattice coefficients; not from time-blind invariants or L1-L4; no counting bounds, no Sigma_N",
    verdict=verdict,
    no_separation_entering=not any(e["type"] == "separation" for e in enter), no_cone_entering=not any(e["type"] == "cone" for e in enter),
    entering_by_source_scope_type_kind={"|".join(k): v for k, v in sorted(tab.items())},
    kinds=dict(order=sum(e["kind"] == "order" for e in enter), lattice=sum(e["kind"] == "lattice" for e in enter)),
    theta_reduction_kinds_present=sorted({e["theta_kind"] for e in enter if e["theta_kind"]}),
    theta_items_with_other_parts_reaching_at_most_2=rare,
    entering=enter,
    set_invariants_excluded=CFG["set_invariants_excluded"]))
print(verdict, dict(tab), "order/lattice", sum(e["kind"] == "order" for e in enter), sum(e["kind"] == "lattice" for e in enter), "rare", rare)
