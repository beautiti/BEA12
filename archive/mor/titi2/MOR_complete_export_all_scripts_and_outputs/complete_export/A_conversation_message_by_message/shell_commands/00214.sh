# Freeze the approved spec and sign it
# timestamp: 2026-11-14T08:45:57.978Z
cd /home/user/Mor/investigation7 && python3 - <<'EOF'
import json, hashlib, copy
s = json.load(open("spec_v1.json"))
f = copy.deepcopy(s)
f["spec_version"] = "1-approved"
f["status"] = "APPROVED by the user: every item runs exactly as written in this spec. Items whose text pointed to an open decision run to the computable limit stated below; whatever lies beyond the limit is reported as 'not decided' with the exact bound."
lim = {
 "2.5": "levels: level 1 = every period p1 = 2..floor(span/2) (C1) or 2..floor(n/2) (C2) with its constant residue classes; level 2 = every period p2 = 2..floor(r/2) on the residual subsequence (holes, in time order, re-indexed 0..r-1); levels >= 3: not decided (exhaustive search infeasible)",
 "2.7": "exhaustive search over every automaton (DFAO, least-significant digit first) with s <= s_max states: base 2 and Zeckendorf s_max = 5, base 3 s_max = 4, bases 4-6 s_max = 3, bases 7-10 s_max = 2; plus the exact kernel lower bound on the number of states; beyond s_max: not decided",
 "2.8": "exhaustive search over every Mealy machine with s = 1, 2, 3 states (initial state fixed to 0), inputs: slot class (4 symbols) and gap class (5 symbols), every projection; s >= 4: not decided",
 "3.6": "C2: previous k records, k = 1..4; C3: same slot in the previous k weeks, k = 1..4; C1: values at d-h for the k most frequent differences h of T-T, k = 1..4"
}
for it in f["items"]:
    if it["id"] in lim: it["parameters"] = lim[it["id"]]
    if "parameters" in it: it["parameters"] = it["parameters"].replace("PROPOSED: ", "")
f["decisions_needed"] = {k: "resolved by the approval: run as written; open parts run to the computable limit (see items)" for k in s["decisions_needed"]}
f["decisions_needed"]["D6"] = s["decisions_needed"]["D6"]
json.dump(f, open("spec_frozen.json", "w"), ensure_ascii=False, indent=1)
h = hashlib.sha256(open("spec_frozen.json", "rb").read()).hexdigest()
open("spec_frozen.sha256", "w").write(h + "  spec_frozen.json\n")
print(h)
EOF
