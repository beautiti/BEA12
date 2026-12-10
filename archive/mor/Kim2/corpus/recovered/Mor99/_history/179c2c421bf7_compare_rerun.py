# compare_rerun.py - compares the independent rerun of the agent's scripts 07-14 (rerun/out) with the agent's own outputs (out/),
# quantity by quantity, in every scope (full, block0..3): observed, min, max, status; then recomputes the decision from the rerun.
# Output: investigation8_v5_audit/out/compare_rerun.json
import json, os
files = ["07_facets_boundary.json", "08_hulls_barycenter.json", "09_steps_lags.json", "10_skeleton.json", "11_cells_fibers_rho.json",
         "12_transition_operator.json", "13_theta_caseB.json", "14_feedback_caseC.json"]
res = {}; allq = {}
for fn in files:
    a_p, b_p = os.path.join("out", fn), os.path.join("rerun/out", fn)
    if not os.path.exists(b_p): res[fn] = "not rerun (code not supplied)" if fn.startswith("11") else "rerun output missing"; continue
    A = json.load(open(a_p))["results"]; B = json.load(open(b_p))["results"]
    n = diff = 0; ex = []
    for sc in A:
        for q, v in A[sc].items():
            n += 1; w = B.get(sc, {}).get(q)
            same = w is not None and all((abs(v.get(k) - w.get(k)) <= 1e-9 * max(1, abs(v.get(k))) if isinstance(v.get(k), float) else v.get(k) == w.get(k)) for k in ("observed", "min", "max", "status"))
            if not same: diff += 1; ex.append([sc, q, v, w])
    extra = sum(1 for sc in B for q in B[sc] if q not in A.get(sc, {}))
    res[fn] = dict(entries=n, identical=n - diff, different=diff, extra_in_rerun=extra, examples=ex[:5])
    for q, v in B["full"].items():
        bl = [B[b].get(q, {}).get("status", "undefined") for b in ("block0", "block1", "block2", "block3")]; de = [s for s in bl if s != "undefined"]
        allq[fn[:2] + " " + q] = v["status"] in ("above", "below") and len(de) > 0 and all(s == v["status"] for s in de)
res["decision_from_rerun"] = dict(quantities=len(allq), consistent_deviations=sum(allq.values()), note="file 11 not rerun: its code was not supplied")
json.dump(res, open("out/compare_rerun.json", "w"), indent=1)
print(json.dumps({k: (v if isinstance(v, str) else {kk: vv for kk, vv in v.items() if kk != "examples"}) for k, v in res.items()}, indent=1))
