"""16: decision (pure geometry; Sigma_N not used). A constraint = face / half-space / cone / exclusive item that holds for every point
of one time class and fails for a point of another class, meeting the size condition (decision A) and consistency (hereditary, or
checked in each of the 4 blocks). Sources: 07 universal faces, 09 separations, 08 consistent inclusions, 06 and 10 consistent exclusive
items, 10 proper cones; TRANS (time-free): 13 absent j-transitions. Set-invariant quantities (14) are excluded.
Case A <=> no constraint. Output: 16_decision.json"""
import json, os
OUT = os.environ["OUT"]
L = lambda n: json.load(open(os.path.join(OUT, n)))
TC, S6, U7, H8, S9, ST10, C13, I14 = (L(x) for x in ("04_time_classes.json", "06_support.json", "07_universal_faces.json", "08_hulls.json",
                                                     "09_separation.json", "10_steps.json", "13_cells_fibers_rho.json", "14_invariance.json"))
cons = []
for ct in ("phi_classes", "transition_classes"):
    for k, v in U7[ct].items():
        if v["constraint"]: cons.append(dict(source="07 universal face", ctype=ct, cls=k, detail=v))
    for k, v in S9[ct]["pairs"].items():
        if v["separable"]: cons.append(dict(source="09 integer separating hyperplane", ctype=ct, cls=k, detail=v["certificate"]))
    for k, v in H8[ct]["pairs"].items():
        if v["inclusion_consistent"]: cons.append(dict(source="08 consistent inclusion conv(E_a) ⊆ conv(E_b)", ctype=ct, cls=k, detail=v["blocks"]))
    for e in S6[ct]["exclusive_items"]:
        if e["status"] == "consistent": cons.append(dict(source="06 consistent exclusive item", ctype=ct, cls=e["cls"], detail=e))
for e in ST10["exclusive_norm_values"]:
    if e["status"] == "consistent": cons.append(dict(source="10 consistent exclusive norm value", ctype="transition_classes", cls=e["cls"], detail=e))
for k, c in ST10["cones"].items():
    if c.get("counted") and not c.get("cone_is_whole_V0") and c.get("n_other_steps_outside_cone", 0) > 0:
        cons.append(dict(source="10 proper cone of steps", ctype="transition_classes", cls=k, detail=c))
trans = [dict(source="13 absent j-transition (time-free)", detail=a) for a in C13["TRANS_absent_j_transitions"]]
def attrib(c):
    if c["ctype"] == "phi_classes": return "phi: cyclic modulation / rotation"
    return "(phi_n, phi_n+1): phi and h jointly (h < 7 determined by the pair) - not separable"
components = sorted({attrib(c) for c in cons}) + (["TRANS: transition constraint in the cells of the map (operator F)"] if trans else [])
verdict = "A" if not cons and not trans else "not A"
undec = dict(phi_classes=[k for k, v in TC["phi_classes"].items() if not v["meets_condition"]],
             transition_classes=[k for k, v in TC["transition_classes"].items() if not v["meets_condition"]])
json.dump(dict(verdict=verdict, components=components, n_time_constraints=len(cons), time_constraints=cons, trans_constraints=trans,
               classes_below_size_condition=undec, h_ge7_classes_all_below_condition=all(not v["meets_condition"] for k, v in TC["transition_classes"].items() if not k.endswith("|0")),
               set_invariant_quantities_excluded=[k for k, v in I14["quantities"].items() if v["set_invariant"]],
               case_C_note="M = Z7 x P128 x {0..6} has no floor(h/7) coordinate; relevant only to the 7 steps with h >= 7 (all in classes below the size condition)"),
          open(os.path.join(OUT, "16_decision.json"), "w"), indent=1)
print("16 done", verdict, len(cons), len(trans), components)
