#!/usr/bin/env python3
"""Spec item 9: confirmation of every rule that passed the decision threshold. Split T at the middle day; the rule's
table is fitted on the first half and its description length is evaluated on the second half, against the time-free
code fitted on the first half. Law iff shorter; otherwise reported as a table. Usage: python3 -I s9.py <S11|FULL>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s_lib import *
import numpy as np

DS = sys.argv[1]; dec = json.load(open(os.path.join(OUTROOT, DS, "_decisions.json"))); data = load(DS); C = clocks(data); P = projections(data)
mid = (int(data["d"][0]) + int(data["d"][-1])) // 2; first = data["d"] <= mid
def ctx_from_rule(item, where, rule):
    proj, cls = (where.split("|") + [None])[:2]
    t = None
    if item == "2.2" and cls in ("2.2_C1", "2.2_C2") and rule.startswith("p"): t = C["C1" if cls.endswith("C1") else "C2"] % int(rule[1:])
    if item == "2.9" and cls == "2.9_C5":
        t = {"year": C["year"], "month": C["month"], "day_of_month": C["dom"], "day_of_year": C["doy"]}.get(rule)
        if rule.startswith("digit"): t = C["digits"][:, int(rule[5]) - 1]
    return proj, t
res = []; tried = 0
for f in dec["findings"]:
    proj, ctx = ctx_from_rule(f["item"], f["where"], f["rule"] or "")
    if ctx is None:
        res.append(dict(finding=f, confirmed=None, note="rule type has no automatic second-half evaluation; reported as found, not confirmed")); continue
    v, a = P[proj]; tried += 1
    tab = {}; mode = int(np.bincount(v[first]).argmax())
    for c, x in zip(ctx[first].tolist(), v[first].tolist()): tab.setdefault(c, []).append(x)
    tab = {c: max(set(xs), key=xs.count) for c, xs in tab.items()}
    sec = ~first; e_rule = sum(1 for c, x in zip(ctx[sec].tolist(), v[sec].tolist()) if tab.get(c, mode) != x); e_base = int((v[sec] != mode).sum()); m = int(sec.sum())
    L_rule = exc_code(m, e_rule, a); L_base = exc_code(m, e_base, a)
    res.append(dict(finding=f, second_half_records=m, exceptions_rule=e_rule, exceptions_time_free=e_base, bits_rule_3dp=f3(L_rule), bits_time_free_3dp=f3(L_base), confirmed=L_rule < L_base))
write(DS, "9", dict(middle_day=str(__import__("datetime").date.fromordinal(mid)), findings=len(dec["findings"]), results=res,
                    statement="no rule passed the threshold; nothing to confirm" if not dec["findings"] else "see results"), tried)
print(f"{DS}: findings {len(dec['findings'])}, confirmations evaluated {tried}")
