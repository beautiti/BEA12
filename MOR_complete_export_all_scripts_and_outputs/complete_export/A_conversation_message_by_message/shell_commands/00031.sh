# 
# timestamp: 2026-11-13T18:25:58.407Z
cat > /home/user/Mor/investigation3/i3_selftest.py <<'EOF'
#!/usr/bin/env python3
"""Step 0 (validation): run the U2 test battery on re-orderings of the SAME S11 records whose answer is known by construction.
 P0: a uniformly shuffled order          -> no dependence by construction
 P1: nearest-neighbour chain under d_L1x -> strong lag-1 dependence by construction
 P2: partial chain (every 5th step is a nearest-neighbour step, other steps follow the original order) -> weak dependence
 P3: records grouped by Abc value        -> strong Abc dependence by construction
Usage: python3 -I i3_selftest.py <out_dir> <B>"""
import sys, os, json, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
od, B = sys.argv[1], sys.argv[2]
s = json.load(open(os.path.join(od, "s11.json"))); X = s["x"]; A = s["Abc"]; n = len(X)
L1 = matrices(X, A)["d_L1x"]
def chain(every):
    used = np.zeros(n, bool); seq = [0]; used[0] = True; nxt = 1
    for step in range(1, n):
        if step % every == 0:
            d = L1[seq[-1]].astype(float); d[used] = np.inf; j = int(np.argmin(d))
        else:
            while used[nxt]: nxt += 1
            j = nxt
        seq.append(j); used[j] = True
    return seq
rng = np.random.default_rng(7)
orders = {"P0_shuffled": rng.permutation(n).tolist(), "P1_nn_chain_L1x": chain(1), "P2_partial_chain_every5": chain(5),
          "P3_grouped_by_Abc": sorted(range(n), key=lambda i: (A[i], i))}
summary = {}
for nm, o in orders.items():
    assert sorted(o) == list(range(n))
    sub = os.path.join(od, "selftest", nm); os.makedirs(sub, exist_ok=True)
    json.dump(dict(x=[X[i] for i in o], Abc=[A[i] for i in o]), open(os.path.join(sub, "s11.json"), "w"))
    r = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "i3_order.py"), sub, B], capture_output=True, text=True)
    open(os.path.join(sub, "order_output.txt"), "w").write(r.stdout + r.stderr)
    res = json.load(open(os.path.join(sub, "order.json")))
    summary[nm] = dict(rejected_after_holm=res["O2_rejected_after_holm"], permutations=int(B))
    print(nm, summary[nm], flush=True)
save(os.path.join(od, "selftest.json"), summary)
EOF
sleep 60; grep perm /home/user/Mor/investigation3/results/order_output.txt | tail -1
