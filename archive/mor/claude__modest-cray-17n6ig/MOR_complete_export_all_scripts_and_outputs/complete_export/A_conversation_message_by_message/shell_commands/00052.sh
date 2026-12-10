# 
# timestamp: 2026-11-13T18:59:36.571Z
cat > /home/user/Mor/investigation3/i3_selftest2.py <<'EOF'
#!/usr/bin/env python3
"""Validation of the full U2 battery (i3_order2.py): sequences whose answer is known by construction.
Every sequence uses the real S11 dates; records are the real records unless a rule overwrites them.
 V0 shuffled real records                                         -> no dependence
 V1 scattering deterministic rule on every step: x_(t+1) = sort(sigma(x_t)), Abc_(t+1) = pi(Abc_t)   (sigma, pi fixed permutations)
 V2 the same rule on every 5th step only (other steps: shuffled real records)
 V3 the rule at lag 3 on every 5th step: x_t = sort(sigma(x_(t-3)))
 V4 weekday dependence: on every 3rd position of the most frequent weekday, a real record containing number 1 is placed
 V5 drift: on every 5th position, the records there are re-ordered by the sum of x (a trend on 20% of positions)
 V6 metric dependence: nearest-neighbour step under d_L1x on every 5th step
Usage: python3 -I i3_selftest2.py <results_dir> <B>"""
import sys, os, json, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
od, B = sys.argv[1], sys.argv[2]
s = json.load(open(os.path.join(od, "s11.json"))); X = s["x"]; A = s["Abc"]; DT = s["date"]; n = len(X)
rng = np.random.default_rng(11); sigma = [0] + (rng.permutation(37) + 1).tolist(); pi = [0] + (rng.permutation(7) + 1).tolist()
rule = lambda x: sorted(sigma[v] for v in x)
base = rng.permutation(n).tolist()
def from_order(o): return [list(X[i]) for i in o], [A[i] for i in o]
seqs = {}
seqs["V0_shuffled"] = from_order(base)
x = [list(X[base[0]])]; a = [A[base[0]]]
for t in range(1, n): x.append(rule(x[-1])); a.append(pi[a[-1]])
seqs["V1_scatter_rule_every_step"] = (x, a)
x, a = from_order(base)
for t in range(1, n):
    if t % 5 == 0: x[t] = rule(x[t - 1]); a[t] = pi[a[t - 1]]
seqs["V2_scatter_rule_every_5th_step"] = (x, a)
x, a = from_order(base)
for t in range(3, n):
    if t % 5 == 0: x[t] = rule(x[t - 3]); a[t] = pi[a[t - 3]]
seqs["V3_scatter_rule_lag3_every_5th_step"] = (x, a)
wd = [datetime.date.fromisoformat(d).weekday() for d in DT]; w0 = max(set(wd), key=wd.count)
o = base[:]; targets = [p for p in range(n) if wd[p] == w0][::3]; tset = set(targets)
donors = [q for q in range(n) if q not in tset and 1 in X[o[q]]]
for pos in targets:
    if 1 in X[o[pos]]: continue
    q = donors.pop(); o[pos], o[q] = o[q], o[pos]
seqs["V4_weekday_number1"] = from_order(o)
o = base[:]; Q = list(range(0, n, 5)); recs = sorted([o[q] for q in Q], key=lambda i: (sum(X[i]), i))
for q, r_ in zip(Q, recs): o[q] = r_
seqs["V5_drift_sum_every_5th"] = from_order(o)
L1 = matrices(X, A)["d_L1x"]; used = np.zeros(n, bool); o = [base[0]]; used[base[0]] = True; it = iter(base[1:])
for t in range(1, n):
    if t % 5 == 0:
        d = L1[o[-1]].astype(float); d[used] = np.inf; j = int(np.argmin(d))
    else:
        j = next(i for i in it if not used[i])
    o.append(j); used[j] = True
seqs["V6_nn_L1x_every_5th"] = from_order(o)
procs = {}
for nm, (x, a) in seqs.items():
    sub = os.path.join(od, "selftest2", nm); os.makedirs(sub, exist_ok=True)
    json.dump(dict(x=x, Abc=a, date=DT), open(os.path.join(sub, "s11.json"), "w"))
    procs[nm] = (sub, subprocess.Popen([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "i3_order2.py"), sub, B, "order2.json"],
                                       stdout=open(os.path.join(sub, "order2_output.txt"), "w"), stderr=subprocess.STDOUT))
summary = {}
for nm, (sub, pr) in procs.items():
    assert pr.wait() == 0, nm
    r = json.load(open(os.path.join(sub, "order2.json")))
    summary[nm] = dict(families_rejected_holm=r["V2_families_rejected_holm"], families_with_maxT_rejection=r["V2_families_with_maxT_rejection"],
                       permutations=int(B), min_p_below_first_holm_threshold=r["V2_min_p_below_first_holm_threshold"])
    print(nm, summary[nm], flush=True)
save(os.path.join(od, "selftest2.json"), summary)
EOF
cd /home/user/Mor/investigation3 && time python3 -I i3_selftest2.py results 2000 2>&1 | tail -8
