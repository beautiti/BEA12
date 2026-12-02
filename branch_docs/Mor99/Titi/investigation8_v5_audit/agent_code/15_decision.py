"""15: decision by the criterion of the spec: deviation = observed value outside [min, max] of Sigma_N; degenerate (min = max = observed) and
undefined quantities excluded; consistent deviation = deviation in the full sequence and in every block where the quantity is defined, same
direction. Case A <=> no consistent deviation. Attribution per component (config_v5.json). Output: 15_decision.json"""
import json, os, glob
OUT = os.environ["OUT"]; CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../config_v5.json")))
files = ["07_facets_boundary.json", "08_hulls_barycenter.json", "09_steps_lags.json", "10_skeleton.json", "11_cells_fibers_rho.json",
         "12_transition_operator.json", "13_theta_caseB.json", "14_feedback_caseC.json"]
allq = {}; counts = {}
for fn in files:
    R = json.load(open(os.path.join(OUT, fn)))["results"]
    for name, x in R["full"].items():
        st = x["status"]; key = f"{fn[:2]} {name}"
        blocks = [R[b].get(name, {}).get("status", "undefined") for b in ("block0", "block1", "block2", "block3")]
        defined = [s for s in blocks if s != "undefined"]
        cons = st in ("above", "below") and len(defined) > 0 and all(s == st for s in defined)
        allq[key] = dict(component=x["component"], full=st, blocks=blocks, consistent=cons, observed=x.get("observed"), min=x.get("min"), max=x.get("max"))
for k, v in allq.items():
    c = counts.setdefault(v["component"], dict(total=0, inside=0, above=0, below=0, degenerate=0, undefined=0, consistent=0))
    c["total"] += 1; c[v["full"]] += 1; c["consistent"] += int(v["consistent"])
cons = {comp: [k for k, v in allq.items() if v["component"] == comp and v["consistent"]] for comp in counts}
coupled = {c: bool(v) for c, v in cons.items()}
verdict = "A" if not any(coupled.values()) else "not A"
att = CFG["decision"]["attribution"]
caseBC = None
if verdict != "A":
    if coupled.get("FEEDBACK"): caseBC = "C (next time coordinate depends on the state: not a skew product)"
    elif coupled.get("PHI") or coupled.get("H") or coupled.get("THETA") or coupled.get("HQ"): caseBC = "B (time-dependent, no feedback from the state to time)"
    else: caseBC = "TRANS only: transition operator without time dependence"
json.dump(dict(verdict=verdict, case_B_vs_C=caseBC, coupled=coupled, attribution={c: att.get(c, c) for c, v in coupled.items() if v},
               counts_full_by_component=counts, consistent_deviations=cons,
               deviations_full_not_consistent={c: [k for k, v in allq.items() if v["component"] == c and v["full"] in ("above", "below") and not v["consistent"]] for c in counts},
               quantities=allq), open(os.path.join(OUT, "15_decision.json"), "w"), indent=1)
print("15 done", verdict, caseBC, {c: len(v) for c, v in cons.items()})
