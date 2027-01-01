"""06: support of every time class (set comparison) and items occupied in only one class.
State items: facet, minimal face, j, f, carrier simplex (phi-classes: m_n; transition classes: arrival m_{n+1}).
Transition items: (j_n -> j_{n+1}), (F(m_n) -> F(m_{n+1})).
Exclusive item (decision A): occupied by exactly one class of its type, with >= 8 points of that class, class meets the size condition.
Consistency (decision A, non-hereditary): the finding holds (>= 8 points in the item) in every block where the class meets the size condition;
no such block -> 'undecidable'. Output: 06_support.json"""
import csv, json, os, collections
import numpy as np
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); G = json.load(open(os.path.join(OUT, "05_state_geometry.json")))
TC = json.load(open(os.path.join(OUT, "04_time_classes.json"))); N = len(R)
j = [int(r["j"]) for r in R]; f = [int(r["f"]) for r in R]
blocks = [set(range(a, b + 1)) for a, b, _ in TC["blocks"]]
def state_items(n):
    g = G[n]
    return [("facet", t) for t in g["T"]] + [("face", tuple(g["face"])), ("j", j[n]), ("f", f[n]), ("carrier_simplex", g["carrier_simplex"])]
def step_items(n):  # step n -> n+1
    return [("j_transition", (j[n], j[n + 1])), ("face_transition", (tuple(G[n]["face"]), tuple(G[n + 1]["face"])))]
def class_members(ctype):
    out = {}
    for k, c in TC[ctype].items():
        if ctype == "phi_classes":
            st = c["members"]; sp = [n for n in st if n < N - 1]
        else:
            st = c["arrival_states"]; sp = c["steps"]
        out[k] = dict(states=st, steps=sp, cond=c["meets_condition"], block_cond=[b["meets_condition"] for b in c["blocks"]])
    return out
res = {}
for ctype in ("phi_classes", "transition_classes"):
    CM = class_members(ctype)
    occ = collections.defaultdict(lambda: collections.defaultdict(list))   # item -> class -> list of indices (state n or step n)
    for k, c in CM.items():
        for n in c["states"]:
            for it in state_items(n): occ[it][k].append(n)
        for n in c["steps"]:
            for it in step_items(n): occ[it][k].append(n)
    support = {k: {} for k in CM}
    for it, d in occ.items():
        for k in d: support[k].setdefault(it[0], 0); support[k][it[0]] += 1
    excl = []
    for it, d in occ.items():
        if len(d) != 1: continue
        (k, idx), = d.items()
        if not (CM[k]["cond"] and len(idx) >= 8): continue
        is_state = it[0] in ("facet", "face", "j", "f", "carrier_simplex")
        cons = []
        for bi, b in enumerate(blocks):
            if not CM[k]["block_cond"][bi]: continue
            inb = [n for n in idx if ((n in b) if is_state else (n + 1 in b))]
            cons.append(len(inb) >= 8)
        status = "undecidable" if not cons else ("consistent" if all(cons) else "not consistent")
        excl.append(dict(item_type=it[0], item=str(it[1]), cls=k, count=len(idx), blocks_checked=len(cons), status=status))
    res[ctype] = dict(support_sizes=support, exclusive_items=excl,
                      n_exclusive_consistent=sum(1 for e in excl if e["status"] == "consistent"),
                      n_items_single_class_any_count=sum(1 for d in occ.values() if len(d) == 1))
json.dump(res, open(os.path.join(OUT, "06_support.json"), "w"), indent=1)
print("06 done", {k: (len(v["exclusive_items"]), v["n_exclusive_consistent"]) for k, v in res.items()})
