# 
# timestamp: 2026-11-13T19:44:04.963Z
cat > /home/user/Mor/investigation3/i3_selftest3.py <<'EOF'
#!/usr/bin/env python3
"""Validation of i3_space.py: for EVERY row of the map, a sequence with a dependence planted in exactly that structure.
All sequences use the real S11 dates and the real records (re-ordered); two rows (C3, H) overwrite x on the planted steps by a rule.
Planted steps: every 5th position unless stated.  Usage: python3 -I i3_selftest3.py <results_dir> <B> <workers>"""
import sys, os, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
od, B, WORKERS = sys.argv[1], sys.argv[2], int(sys.argv[3])
s = json.load(open(os.path.join(od, "s11.json"))); X = s["x"]; A = s["Abc"]; DT = s["date"]; n = len(X)
Xa = np.array(X); rk = (Xa - np.arange(1, 7)).sum(1); Mi = matrices(X, A); K = 6 - Mi["d_J"]; L1x = Mi["d_L1x"]; L1S = Mi["d_L1S"]
LE = (Xa[:, None, :] <= Xa[None, :, :]).all(2); RMEET = (np.minimum(Xa[:, None, :], Xa[None, :, :]) - np.arange(1, 7)).sum(2)
MU = np.array([mu(x) for x in X]); MU_L1x = np.abs(MU[:, None, :] - Xa[None, :, :]).sum(2)
rng = np.random.default_rng(13); base = rng.permutation(n).tolist()
def greedy(is_target, score):
    """score(seq, t) -> array over records (higher = chosen); non-target steps take the next unused record of `base`"""
    used = np.zeros(n, bool); seq = []; it = iter(base)
    for t in range(n):
        if is_target(t):
            sc = score(seq, t).astype(float); sc[used] = -np.inf; j = int(np.argmax(sc))
        else:
            j = next(i for i in it if not used[i])
        seq.append(j); used[j] = True
    return seq
every5 = lambda lo: (lambda t: t >= lo and t % 5 == 0)
first_ok = lambda mask: np.where(mask, 1.0, 0.0) - np.arange(n) * 0 + 0  # placeholder (not used)
orders = {}
orders["S00_shuffled|none"] = base[:]
orders["S_A2_pairs_gap50|A2"] = greedy(every5(50), lambda q, t: K[q[t - 50]])
orders["S_B_johnson_gap7|B"] = greedy(every5(7), lambda q, t: K[q[t - 7]])
o = base[:]; Q = list(range(0, n, 5)); r_ = sorted([o[i] for i in Q], key=lambda i: (rk[i], i))
for i, j in zip(Q, r_): o[i] = j
orders["S_C1_rank_drift|C1"] = o
pref = -np.argsort(np.argsort(base)).astype(float)                    # earlier in `base` = higher score
orders["S_C2_above_previous|C2"] = greedy(every5(1), lambda q, t: np.where(LE[q[t - 1]], 1e6, 0) + pref)
orders["S_C4_meet_previous|C4"] = greedy(every5(1), lambda q, t: RMEET[q[t - 1]])
o = base[:]; top = [i for i in np.argsort(rk)[-n // 10:]]; Q = list(range(0, n, 10))[:len(top)]
top_sorted = sorted(top, key=lambda i: rk[i]); pos = {j: k for k, j in enumerate(o)}
for qi, rec in zip(Q, top_sorted):
    k = pos[rec]; o[qi], o[k] = o[k], o[qi]; pos[o[qi]] = qi; pos[o[k]] = k
orders["S_C5_rising_top_records|C5"] = o
orders["S_D_gaps_gap100|D"] = greedy(every5(100), lambda q, t: -L1S[q[t - 100]])
orders["S_E_mu_previous|E"] = greedy(every5(1), lambda q, t: -MU_L1x[q[t - 1]])
orders["S_F_abc_from_x|F"] = greedy(every5(1), lambda q, t: np.where(np.array(A) == (X[q[t - 1]][0] % 7) + 1, 1e6, 0) + pref)
rg = np.random.default_rng(17); earlier = {t: int(rg.integers(0, t - 1)) for t in range(2, n)}
orders["S_G_return_to_random_earlier|G"] = greedy(every5(2), lambda q, t: -L1x[q[earlier[t]]])
seqs = {k: ([list(X[i]) for i in o], [A[i] for i in o]) for k, o in orders.items()}
for k, o in orders.items(): assert sorted(o) == list(range(n)), k
c = [5, 10, 15, 20, 25, 30]
x, a = [list(X[i]) for i in base], [A[i] for i in base]
for t in range(5, n, 5): x[t] = [max(u, v) for u, v in zip(x[t - 1], c)]          # isotone map: join with a fixed c
seqs["S_C3_isotone_join_map|C3"] = (x, a)
x, a = [list(X[i]) for i in base], [A[i] for i in base]; rh = np.random.default_rng(19)
for t in range(5, n, 5):
    aa, bb = int(rh.integers(1, 37)), int(rh.integers(0, 37)); x[t] = sorted(((aa * (v - 1) + bb) % 37) + 1 for v in x[t - 1])
seqs["S_H_affine_mod37_varying|H"] = (x, a)
x, a = [list(X[i]) for i in base], [A[i] for i in base]
for t in range(5, n, 5): x[t] = sorted(x[t - 1]); x[t] = sorted(((v - 1 + 0) % 37) + 1 for v in x[t])   # placeholder copy (not used)
env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
jobs = list(seqs.items()); running = {}; summary = {}; here = os.path.dirname(os.path.abspath(__file__))
def launch(nm, xa):
    sub = os.path.join(od, "selftest3", nm.split("|")[0]); os.makedirs(sub, exist_ok=True)
    json.dump(dict(x=xa[0], Abc=xa[1], date=DT), open(os.path.join(sub, "s11.json"), "w"))
    return sub, subprocess.Popen([sys.executable, "-I", os.path.join(here, "i3_space.py"), sub, B, "space.json"],
                                 stdout=open(os.path.join(sub, "space_output.txt"), "w"), stderr=subprocess.STDOUT, env=env)
while jobs or running:
    while jobs and len(running) < WORKERS:
        nm, xa = jobs.pop(0); running[nm] = launch(nm, xa)
    for nm in list(running):
        sub, pr = running[nm]
        if pr.poll() is not None:
            assert pr.returncode == 0, nm; del running[nm]
            r = json.load(open(os.path.join(sub, "space.json"))); tag, target = nm.split("|")
            rows_holm = sorted({r["W2_family_results"][f]["row"] for f in r["W3_families_rejected_holm"]})
            rows_maxT = sorted({r["W2_family_results"][f]["row"] for f in r["W3_families_with_maxT_rejection"]})
            summary[tag] = dict(target_row=target, rows_rejected_holm=rows_holm, rows_with_maxT_rejection=rows_maxT,
                                target_detected=(target in rows_holm or target in rows_maxT) if target != "none" else None,
                                any_rejection=bool(rows_holm or rows_maxT), permutations=int(B), min_p_below_first_holm_threshold=r["W3_min_p_below_first_holm_threshold"])
            print(tag, summary[tag], flush=True)
    time.sleep(2)
save(os.path.join(od, "selftest3.json"), dict(sorted(summary.items())))
EOF
cd /home/user/Mor/investigation3 && python3 - <<'EOF'
# remove the two placeholder lines (not used) before running
p="i3_selftest3.py"; s=open(p).read()
s=s.replace('first_ok = lambda mask: np.where(mask, 1.0, 0.0) - np.arange(n) * 0 + 0  # placeholder (not used)\n','')
s=s.replace('x, a = [list(X[i]) for i in base], [A[i] for i in base]\nfor t in range(5, n, 5): x[t] = sorted(x[t - 1]); x[t] = sorted(((v - 1 + 0) % 37) + 1 for v in x[t])   # placeholder copy (not used)\n','')
open(p,"w").write(s)
EOF
grep -c placeholder i3_selftest3.py; python3 -I -c "import ast;ast.parse(open('i3_selftest3.py').read())" && echo syntax-ok
